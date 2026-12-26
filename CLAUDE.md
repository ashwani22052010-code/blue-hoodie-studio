# Blue Hoodie Studio: how to make a film from this repository

A YouTube story channel of "What If" films in a 3D cartoon world. The hero is the **Boy in Blue Hoodie**.
The owner writes Hindi/Hinglish: reply in simple Hinglish, short. They work from a tablet, so never ask them to run commands.

## What the owner wants from every film
- Demo-level detail, real acting, original stories, spoken Hindi ("tum" narration), no captions.
- **Cinematic camera**: it always moves, sizes and angles change from shot to shot, whole bodies are seen. Close-ups of a face only for the few strongest lines.
- **2K (2560x1440)**, finished file under this repository's **Releases** (chat previews lose quality).
- All heavy rendering on **GitHub Actions** in many parts, never in the chat's own machine.
- New places, people and props are added to `engine/` as stories need them. The owner can send sketches: match them exactly.

## Map
| file | what it is |
|---|---|
| `engine/toon.py` | the characters: body, hoodie, hair, faces, hands, shoes, cel shading, outlines |
| `engine/world.py`, `engine/sets.py` | places. `SETS` has `cls` classroom, `cor` school corridor, `bed` bedroom, `str` street with shops and school gate |
| `engine/ep.py` | `CAST` (who looks how), `G` gestures, `F` expressions, `B` body positions, props, camera, room projection |
| `ep1/script.py` | the lines: id, who, how it is said, words |
| `ep1/voice.py`, `voice.go` | voices with VoxCPM2 (open model, voices are described in words, nobody is copied). Pushing `voice.go` makes them on GitHub |
| `ep1/shots.py` | every shot: who, where, acting. Shot lengths come from the voice files |
| `ep1/direct.py` | the director: turns each shot into a real camera move, avoids walls and people in the way, writes `cams.json`. Hand-made exceptions are in `force.json` |
| `ep1/sound.py` | music (FluidR3 instruments), footsteps and effects, mix. Then `join.py audio` writes `track.m4a` |
| `ep1/render.py`, `render.go` | final frames. Pushing `render.go` starts the farm |
| `ep1/join.py` | checks every clip's size and length and joins the film |
| `demo/` | the first 41 seconds of episode 1 (older script format, same engine) |

## Making a new episode
1. Copy `ep1/` to `ep2/` without `audio/`, `cams.json`, `force.json`, `track.m4a`. Point the paths in `.github/workflows/*.yml` at the new folder. `join.py` and `START` in `shots.py` expect the `demo/` opening: a new episode has none, so set `START=0` and take the opening out of `join.py` and out of `render.go` (`opening=none`).
2. Write the story and `script.py`. Tell the owner the story in a few lines first if they did not give one.
3. Voices: push `voice.go` (see `voice.yml`), fetch with `getvoice.sh`, trim with `cut.py`, check with `hear.py`.
4. `shots.py`: acting and places. `dry.py` runs every frame's maths without rendering.
5. `direct.py`, then look at stills of the start and end of every shot (`q.sh`), and fix what is hidden or cut off in `force.json`.
6. `sound.py`, then `join.py audio`.
7. **Run one whole part locally at `WIDTH=640` before the farm** (`WIDTH=640 python ep1/render.py job 0/80`): a wrong folder once cost a full run.
8. Set `name=` in `render.go`, push. The film appears under Releases by itself; a small copy goes to the `check` branch, look at it before telling the owner it is done.

## render.go
`n` parts, `only` part numbers to redo (blank = all, `none` = no part), `opening` 0-7 (blank = all, `none`), `from` run number whose finished clips are reused, `name` of the release.
If a part fails: fix it, then push `only=<that part>`, `opening=none`, `from=<id of the first run>`.

## Local setup
`apt install libcairo2-dev pkg-config libraqm0 ffmpeg fluidsynth fluid-soundfont-gm`, `pip install bpy==5.0.1 numpy pillow scipy pycairo soundfile mido` (Python 3.11), fonts from `engine/fonts` into `~/.fonts`. The helper scripts call `/opt/bl/bin/python`: make a venv there or change the path.

The repository is public so that GitHub's machines are free and 20 run at once. Never put keys, names or e-mail addresses in it.
