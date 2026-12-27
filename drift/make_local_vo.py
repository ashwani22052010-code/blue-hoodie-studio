#!/usr/bin/env python3
"""Generate English narration WAVs and tight word timings for drift using local Kokoro v1.0 ONNX.

Outputs (48 kHz mono PCM_16, trimmed, inner pauses capped, broadcast EQ, RMS ~0.12):
  - drift/audio/<id>.wav for all 25 lines in drift/script.py (never touches ref_e.wav)
  - drift/words.json mapping line id -> [[start_s, end_s], ...] per whitespace word
"""
import argparse
import difflib
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort
import soundfile as sf
from misaki import espeak
from scipy.signal import resample_poly, sosfiltfilt

DRIFT_DIR = Path(__file__).resolve().parent
AUDIO_DIR = DRIFT_DIR / "audio"
MODEL_DIR = Path.home() / "pov-models" / "kokoro-multi-lang-v1_0"

SRC_SR = 24000
DST_SR = 48000
SAMPLES_PER_FRAME = 600  # Kokoro pred_dur frame size at 24 kHz (25 ms)
MAX_PAUSE_S = 0.28       # Cap inner silences
TARGET_RMS = 0.12        # Match studio/cut.py active RMS
VOICE_INDEX = 14         # am_fenrir: warm, expressive, energetic US male narrator
VOICE_NAME = "am_fenrir"
DEFAULT_BASE_SPEED = 0.865

# Subtle acting-note speed multipliers (relative to base speed) to preserve story pacing.
ACTING_SPEED = {
    "a01": 0.96,  # curious, grin
    "a02": 1.04,  # crisp, quick
    "a03": 1.00,  # amused storyteller
    "b01": 0.97,  # dry, comic
    "b02": 1.03,  # calling from downstairs
    "b03": 1.05,  # quick, cheeky
    "b04": 0.95,  # lowering voice, realising the rule
    "c01": 0.99,  # warm, brisk
    "c02": 1.02,  # playful, funny
    "c03": 0.93,  # soft, tender
    "c04": 1.04,  # building comic energy
    "c05": 1.03,  # delighted, big, comic
    "d01": 0.99,  # warm, breezy
    "d02": 0.94,  # vivid, calm
    "d03": 1.02,  # cheering little sister
    "d04": 1.06,  # fast, tense
    "d05": 1.05,  # breathless, rising fear
    "e01": 0.93,  # quiet, wide wonder
    "e02": 0.92,  # whisper, cool awe
    "e03": 0.95,  # soft, building warmth
    "e04": 1.05,  # urgent, warm
    "e05": 0.92,  # soft, steady, loving
    "e06": 0.91,  # slow, tender, relieved
    "f01": 0.93,  # warm, intimate
    "f02": 0.97,  # dry, smiling, classic button gag
}


def load_tokens(tokens_path: Path) -> dict[str, int]:
    toks: dict[str, int] = {}
    with open(tokens_path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            ch, idx = line.rsplit(" ", 1)
            toks[ch] = int(idx)
    return toks


def load_voices(voices_path: Path) -> np.ndarray:
    raw = np.fromfile(voices_path, dtype=np.float32)
    n_voices = raw.size // (510 * 256)
    return raw.reshape(n_voices, 510, 1, 256)


def biquad_peaking_sos(fc: float, gain_db: float, q: float, fs: float) -> np.ndarray:
    a = 10.0 ** (gain_db / 40.0)
    w0 = 2.0 * np.pi * fc / fs
    alpha = np.sin(w0) / (2.0 * q)
    cos_w0 = np.cos(w0)
    b0 = 1.0 + alpha * a
    b1 = -2.0 * cos_w0
    b2 = 1.0 - alpha * a
    a0 = 1.0 + alpha / a
    a1 = -2.0 * cos_w0
    a2 = 1.0 - alpha / a
    return np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]], dtype=np.float64)


def biquad_highpass_sos(fc: float, q: float, fs: float) -> np.ndarray:
    w0 = 2.0 * np.pi * fc / fs
    alpha = np.sin(w0) / (2.0 * q)
    cos_w0 = np.cos(w0)
    b0 = (1.0 + cos_w0) * 0.5
    b1 = -(1.0 + cos_w0)
    b2 = (1.0 + cos_w0) * 0.5
    a0 = 1.0 + alpha
    a1 = -2.0 * cos_w0
    a2 = 1.0 - alpha
    return np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]], dtype=np.float64)


def apply_broadcast_eq(y: np.ndarray, fs: int = DST_SR) -> np.ndarray:
    """Gentle warmth & clarity: 75 Hz HPF, subtle 180 Hz warmth, 3.2 kHz presence."""
    x = y.astype(np.float64)
    sos = np.vstack([
        biquad_highpass_sos(75.0, 0.707, fs),
        biquad_peaking_sos(180.0, 1.5, 1.0, fs),
        biquad_peaking_sos(3200.0, 2.0, 1.1, fs),
    ])
    return sosfiltfilt(sos, x).astype(np.float32)


def normalize_text(text: str) -> str:
    return text


def char_spans_for_words(
    g2p: espeak.EspeakG2P,
    words: list[str],
    ps: str,
    kept_char_indices: list[int],
) -> list[tuple[int, int]]:
    """Map each whitespace-delimited word to a [start_tok, end_tok) span inside `ids`.

    Uses full-sentence phoneme chunks when aligned, falling back to proportional
    sub-splitting when espeak merges function words (e.g. 'in the' -> 'ɪnðə').
    """
    n_tok = len(kept_char_indices)
    idx_map = {ci: ti for ti, ci in enumerate(kept_char_indices)}

    # Split full phoneme string into non-space chunks (preserving punctuation attached to words).
    chunks: list[tuple[int, int, str]] = []
    for m in re.finditer(r"\S+", ps):
        c0, c1 = m.start(), m.end()
        t_list = [idx_map[ci] for ci in range(c0, c1) if ci in idx_map]
        if t_list:
            chunks.append((t_list[0], t_list[-1] + 1, m.group(0)))

    # If chunk count matches word count cleanly, direct 1-to-1 mapping.
    if len(chunks) == len(words):
        return [(a, b) for a, b, _ in chunks]

    # Otherwise, phonemize each word independently and align concatenated chars to `ps`.
    word_ps: list[str] = []
    for w in words:
        wp, _ = g2p(w)
        wp = re.sub(r"\s+", "", wp or "")
        if not wp:
            wp = w
        word_ps.append(wp)

    # Build character-to-word mapping for non-space chars of the word-by-word concatenation.
    concat_chars: list[str] = []
    concat_word: list[int] = []
    for wi, wp in enumerate(word_ps):
        for ch in wp:
            concat_chars.append(ch)
            concat_word.append(wi)

    # Non-space chars of the sentence phoneme string mapped to token index.
    sent_chars: list[str] = []
    sent_tok: list[int] = []
    for ci in kept_char_indices:
        ch = ps[ci]
        if not ch.isspace():
            sent_chars.append(ch)
            sent_tok.append(idx_map[ci])

    tok_to_word = [-1] * n_tok
    sm = difflib.SequenceMatcher(None, "".join(sent_chars), "".join(concat_chars), autojunk=False)
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            tok_to_word[sent_tok[a + k]] = concat_word[b + k]

    # Fill gaps by nearest neighbor (monotonically).
    last_w = 0
    for ti in range(n_tok):
        if tok_to_word[ti] == -1:
            if not ps[kept_char_indices[ti]].isspace():
                tok_to_word[ti] = last_w
        else:
            last_w = tok_to_word[ti]

    spans: list[tuple[int, int]] = []
    for wi in range(len(words)):
        ts = [ti for ti, wj in enumerate(tok_to_word) if wj == wi]
        if ts:
            spans.append((ts[0], ts[-1] + 1))
        else:
            prev_end = spans[-1][1] if spans else 0
            spans.append((prev_end, min(n_tok, prev_end + 1)))
    return spans


def synthesize_line(
    sess: ort.InferenceSession,
    g2p: espeak.EspeakG2P,
    toks: dict[str, int],
    voice_table: np.ndarray,
    text: str,
    speed: float,
) -> tuple[np.ndarray, list[tuple[float, float]]]:
    """Synthesize one line at 24 kHz and return (audio, word_spans_in_seconds)."""
    words = text.split()
    tts_text = normalize_text(text)
    ps, _ = g2p(tts_text)
    if not ps:
        raise RuntimeError(f"G2P returned empty string for: {text!r}")

    kept_char_indices = [ci for ci, ch in enumerate(ps) if ch in toks]
    ids = [toks[ps[ci]] for ci in kept_char_indices]
    tokens = np.array([[0] + ids + [0]], dtype=np.int64)
    style = voice_table[min(len(ids), 509)]

    audio, pred_dur = sess.run(
        None,
        {
            "tokens": tokens,
            "style": style,
            "speed": np.array([float(speed)], dtype=np.float32),
        },
    )
    y = np.asarray(audio, dtype=np.float32).reshape(-1)
    dur = np.asarray(pred_dur, dtype=np.int64).reshape(-1)

    # Compute exact sample boundaries for each input token in `tokens`.
    # Token 0 is leading pad; ids[i] corresponds to dur[i + 1].
    cum_samples = np.concatenate([[0], np.cumsum(dur) * SAMPLES_PER_FRAME])
    scale = len(y) / max(1, int(cum_samples[-1]))

    # Re-align `words` against `tts_text` if normalization changed token count (e.g. 'three D' -> '3D').
    if len(tts_text.split()) == len(words):
        spans_tok = char_spans_for_words(g2p, tts_text.split(), ps, kept_char_indices)
    else:
        tts_words = tts_text.split()
        raw_spans = char_spans_for_words(g2p, tts_words, ps, kept_char_indices)
        # Map tts_words back to original `words` (handles 'three D' <-> '3D').
        spans_tok = []
        wi = 0
        for tw, sp in zip(tts_words, raw_spans):
            if tw == "3D" and wi + 1 < len(words) and words[wi].lower() == "three" and words[wi + 1].upper().startswith("D"):
                mid = (sp[0] + sp[1]) // 2
                spans_tok.append((sp[0], max(sp[0] + 1, mid)))
                spans_tok.append((min(sp[1] - 1, max(sp[0] + 1, mid)), sp[1]))
                wi += 2
            else:
                spans_tok.append(sp)
                wi += 1
        while len(spans_tok) < len(words):
            last_end = spans_tok[-1][1] if spans_tok else 0
            spans_tok.append((last_end, last_end))

    word_times_src: list[tuple[float, float]] = []
    for t0, t1 in spans_tok[: len(words)]:
        s0 = int(round(cum_samples[t0 + 1] * scale))
        s1 = int(round(cum_samples[min(t1 + 1, len(cum_samples) - 1)] * scale))
        word_times_src.append((s0 / SRC_SR, s1 / SRC_SR))

    return y, word_times_src


def trim_and_cap_pauses(
    y: np.ndarray,
    word_times: list[tuple[float, float]],
    sr: int = DST_SR,
    max_pause_s: float = MAX_PAUSE_S,
) -> tuple[np.ndarray, list[list[float]]]:
    """Trim leading/trailing silence, cap inner pauses to max_pause_s, and remap word timestamps."""
    h = int(sr * 0.01)  # 10 ms hop
    n_hops = len(y) // h
    if n_hops < 2:
        return y, [[round(a, 2), round(b, 2)] for a, b in word_times]

    en = np.array([np.sqrt(np.mean(y[i * h : (i + 1) * h] ** 2)) for i in range(n_hops)])
    thr = max(0.004, float(np.percentile(en, 95)) * 0.05)
    active = en > thr
    ix = np.where(active)[0]
    if len(ix) == 0:
        return y, [[round(a, 2), round(b, 2)] for a, b in word_times]

    a = max(0, int(ix[0]) - 2)           # ~20 ms lead pad
    b = min(n_hops, int(ix[-1]) + 7)     # ~70 ms tail pad
    mx = max(1, int(round(max_pause_s * 100)))

    keep_hops: list[int] = []
    i = a
    while i < b:
        if active[i]:
            keep_hops.append(i)
            i += 1
            continue
        j = i
        while j < b and not active[j]:
            j += 1
        n = j - i
        if n <= mx:
            keep_hops.extend(range(i, j))
        else:
            keep_hops.extend(range(i, i + mx // 2))
            keep_hops.extend(range(j - (mx - mx // 2), j))
        i = j

    # Build old_hop -> new_hop mapping (for clamping timestamps cleanly through removed hops).
    old_to_new = np.full(n_hops + 1, -1, dtype=np.int64)
    for new_i, old_i in enumerate(keep_hops):
        old_to_new[old_i] = new_i
    # Forward-fill gaps with the next kept hop index (or total kept count at the end).
    next_val = len(keep_hops)
    for old_i in range(n_hops, -1, -1):
        if old_to_new[old_i] == -1:
            old_to_new[old_i] = next_val
        else:
            next_val = old_to_new[old_i]

    z = np.concatenate([y[k * h : (k + 1) * h] for k in keep_hops]).astype(np.float32)
    dur_s = len(z) / sr

    mapped: list[list[float]] = []
    prev_end = 0.0
    for s_old, e_old in word_times:
        hs = int(np.clip(round(s_old * 100), 0, n_hops))
        he = int(np.clip(round(e_old * 100), 0, n_hops))
        s_new = float(old_to_new[hs]) * 0.01
        e_new = float(old_to_new[he]) * 0.01
        s_new = max(prev_end, min(s_new, dur_s))
        e_new = max(s_new + 0.02, min(e_new, dur_s)) if s_new + 0.02 <= dur_s else dur_s
        mapped.append([round(s_new, 2), round(e_new, 2)])
        prev_end = s_new

    # Refine first word to start at 0.00 (matches studio/words.json convention) or real onset.
    if mapped:
        mapped[0][0] = 0.0
        if mapped[0][1] < mapped[0][0]:
            mapped[0][1] = mapped[0][0]
        # Ensure strict monotonicity and bounds.
        for idx in range(len(mapped)):
            mapped[idx][0] = round(max(0.0, min(mapped[idx][0], dur_s)), 2)
            mapped[idx][1] = round(max(mapped[idx][0], min(mapped[idx][1], dur_s)), 2)
            if idx > 0 and mapped[idx][0] < mapped[idx - 1][0]:
                mapped[idx][0] = mapped[idx - 1][0]
                mapped[idx][1] = max(mapped[idx][0], mapped[idx][1])

    return z, mapped


def polish_audio(z: np.ndarray, sr: int = DST_SR) -> np.ndarray:
    """Apply broadcast EQ, smooth edge fades, active RMS normalization, and gentle soft-limit."""
    z = apply_broadcast_eq(z, fs=sr)
    n_in = min(240, len(z) // 4)    # 5 ms fade-in
    n_out = min(480, len(z) // 4)   # 10 ms fade-out
    if n_in > 0:
        z[:n_in] *= np.linspace(0.0, 1.0, n_in, dtype=np.float32)
    if n_out > 0:
        z[-n_out:] *= np.linspace(1.0, 0.0, n_out, dtype=np.float32)

    act = np.abs(z) > 0.02
    rms = float(np.sqrt(np.mean(z[act] ** 2))) if np.any(act) else float(np.sqrt(np.mean(z ** 2)))
    if rms > 1e-6:
        z = z * (TARGET_RMS / rms)

    # Transparent soft clip above 0.85 to tame rare plosive spikes while keeping RMS ~0.12.
    peak = float(np.max(np.abs(z)))
    if peak > 0.92:
        z = np.tanh(z / 0.95) * 0.95
    return np.clip(z, -1.0, 1.0).astype(np.float32)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--voice", type=int, default=VOICE_INDEX, help="Speaker index in voices.bin")
    parser.add_argument("--speed", type=float, default=DEFAULT_BASE_SPEED, help="Base narration speed")
    args = parser.parse_args()

    sys.path.insert(0, str(DRIFT_DIR))
    from script import L  # noqa: E402

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    toks = load_tokens(MODEL_DIR / "tokens.txt")
    voices = load_voices(MODEL_DIR / "voices.bin")
    voice_table = voices[args.voice]

    sess = ort.InferenceSession(str(MODEL_DIR / "model.onnx"), providers=["CPUExecutionProvider"])
    meta = sess.get_modelmeta().custom_metadata_map
    id2sp = dict(pair.split("->") for pair in meta.get("id2speaker", "").split(",") if "->" in pair)
    sp_name = id2sp.get(str(args.voice), VOICE_NAME)

    g2p = espeak.EspeakG2P(language="en-us")

    print(f"Voice: {args.voice} ({sp_name}), base_speed={args.speed:.3f}, lines={len(L)}", flush=True)
    t_start = time.time()
    words_out: dict[str, list[list[float]]] = {}
    total_spoken = 0.0

    for l in L:
        lid = l["id"]
        if lid == "ref_e":
            continue
        spd = args.speed * ACTING_SPEED.get(lid, 1.0)
        y24, w_src = synthesize_line(sess, g2p, toks, voice_table, l["tx"], speed=spd)
        y48 = resample_poly(y24, DST_SR // SRC_SR, 1).astype(np.float32)
        z, w_mapped = trim_and_cap_pauses(y48, w_src, sr=DST_SR, max_pause_s=MAX_PAUSE_S)
        z = polish_audio(z, sr=DST_SR)

        out_wav = AUDIO_DIR / f"{lid}.wav"
        sf.write(str(out_wav), z, DST_SR, subtype="PCM_16")

        dur_s = len(z) / DST_SR
        total_spoken += dur_s
        words_out[lid] = w_mapped
        assert len(w_mapped) == len(l["tx"].split()), (lid, len(w_mapped), len(l["tx"].split()))
        act = np.abs(z) > 0.02
        rms = float(np.sqrt(np.mean(z[act] ** 2))) if np.any(act) else 0.0
        print(f"  {lid}: dur={dur_s:5.2f}s  spd={spd:.2f}  rms={rms:.3f}  peak={np.max(np.abs(z)):.3f}  words={len(w_mapped):2d}", flush=True)

    words_path = DRIFT_DIR / "words.json"
    with open(words_path, "w", encoding="utf-8") as f:
        json.dump(words_out, f, indent=2)

    elapsed = time.time() - t_start
    pad_44 = total_spoken + len(L) * 0.44
    pad_48 = total_spoken + len(L) * 0.48
    print(f"\nDone in {elapsed:.1f}s")
    print(f"Total spoken audio : {total_spoken:.2f}s across {len(L)} lines")
    print(f"Est. film w/ 0.44s : {pad_44:.2f}s (target 115-122s)")
    print(f"Est. film w/ 0.48s : {pad_48:.2f}s (studio/cine.py default pre=.14, post=.34)")
    print(f"Wrote words.json   : {words_path} ({len(words_out)} lines)")


if __name__ == "__main__":
    main()
