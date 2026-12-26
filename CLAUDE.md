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
| `engine/library.py`, `library/` | makes and holds the picture catalogue |
| `studio/`, `engine/places.py`, `engine/acting.py` | tools for every new film; hall, roof and fair; living movement |
| `demo/` | the first 41 seconds of episode 1 (older script format, same engine) |

## The cast
**[CHARACTERS.md](CHARACTERS.md): read it before writing any story.** 13 people from the owner's own sheets, with looks, expressions, poses and things, and how to use them in a shot. New films use only these people unless the owner says otherwise. `engine/people.py` builds them, `faces.py` draws the faces, `poses.py` and `things.py` hold the poses and things, `model_sheet.py` makes the check sheets.

## The library: look here before building anything
[LIBRARY.md](LIBRARY.md) shows pictures of every person, expression, gesture, thing and place already built, with the name to use in `shots.py`. They are 3D, so they can be shown again from any new angle, in any light, doing anything.
- **Use what exists.** Build only what the story needs and the library lacks.
- **Everything new goes into `engine/`, never into one episode's folder**: people in `CAST`/`SC`/`FX`, expressions in `F`, gestures in `G`, body positions in `B`, things in `Props` (all in `ep.py`), places in `sets.py` + `SETS` (and their room limits in `BOX` in `direct.py`).
- An episode is not finished until `python engine/library.py <what changed>` has been run, `LIBRARY.md` has the new names, and both are pushed.
- Never change how an existing person or place looks unless the owner asks: viewers know them.

## Stories that touch the heart
- One clear feeling a film (friendship, guilt, a mother's love, fear of losing someone). Decide it first; every scene serves it.
- Begin inside the problem in the first 3 seconds. A new question or turn about every 30 seconds; the last turn changes how the beginning is understood.
- Small true details make people feel (a toffee hidden from a friend, chappals on the wrong day), not big words. Show it in a face or a hand before the narrator says it.
- Leave silence before and after the strongest line. Let the music stop there.
- It must feel made by people: uneven rhythm, held looks, mistakes in movement, no template captions or effects.
- Original stories only. The style may be like other channels, never their story, words or characters.

## The owner's wishes (add every new one here, with the date)
- 2026-12-26: whole bodies and a moving, cinematic camera, not only faces. 2K. Files on GitHub.
- 2026-12-26: faster rendering, but never by lowering the picture quality.
- 2026-12-26: save every scene, object, person and place so that later films reuse them and nothing is built twice.
- 2026-12-26: the owner sent 11 character sheets (kept in `sheets/`): from the next film on use exactly these people, in full detail.
- 2026-12-26: more sheets are coming: places (school, college, hospital, streets), dogs and other things. Keep each in `sheets/`, build it in `engine/`, show it in the library.

- 2026-12-26: **render in 20 parts (`n=20`)**, because 20 machines run at once. Not 60 or 80.
- 2026-12-26: movement, expressions and places as real and alive as possible, in the look of the sheets.
- 2026-12-26: the owner's pictures are examples, not a limit: add or redesign whatever the script and the scene need.
- 2026-12-26: other chats may add pictures and build things here too. The owner also wants to make videos from a phone without Claude, with the Gemini API on GitHub (not built yet).

## If you are a chat that adds pictures or things
- New pictures go to `sheets/inbox/` (see the note there). A picture alone changes nothing in a film: it has to be built in `engine/`.
- Pull first, commit small, push to `main`. Never force-push: another chat may be working at the same time.
- **Do not touch `ep1/render.go` or `voice.go`** unless a film is to be rendered: pushing them starts 20 machines.
- Do not change people, places or things that exist. Look at a still of what you built before you push it.

## Making a new episode
1. Copy `ep1/` to `ep2/` without `audio/`, `cams.json`, `force.json`, `track.m4a`. Point the paths in `.github/workflows/*.yml` at the new folder. `join.py` and `START` in `shots.py` expect the `demo/` opening: a new episode has none, so set `START=0` and take the opening out of `join.py` and out of `render.go` (`opening=none`).
2. Write the story and `script.py`. Tell the owner the story in a few lines first if they did not give one.
3. Voices: push `voice.go` (see `voice.yml`), fetch with `getvoice.sh`, trim with `cut.py`, check with `hear.py`.
4. `shots.py`: acting and places. `dry.py` runs every frame's maths without rendering.
5. `direct.py`, then look at stills of the start and end of every shot (`q.sh`), and fix what is hidden or cut off in `force.json`.
6. `sound.py`, then `join.py audio`.
7. **Run one whole part locally at `WIDTH=640` before the farm** (`WIDTH=640 python ep1/render.py job 0/20`): a wrong folder once cost a full run.
8. Set `name=` in `render.go`, push. The film appears under Releases by itself; a small copy goes to the `check` branch, look at it before telling the owner it is done: a contact sheet of the whole film, and `python ep1/look.py check.mp4` for things that turned black.

## render.go
`n` parts (use 20), `only` part numbers to redo (blank = all, `none` = no part), `opening` 0-7 (blank = all, `none`), `from` run numbers (comma between them, oldest first) whose finished clips are reused; with `only=none` and `opening=none` it only joins, `name` of the release.
If a part fails: fix it, then push `only=<that part>`, `opening=none`, `from=<id of the first run>`.

## Local setup
`apt install libcairo2-dev pkg-config libraqm0 ffmpeg fluidsynth fluid-soundfont-gm`, `pip install bpy==5.0.1 numpy pillow scipy pycairo soundfile mido` (Python 3.11), fonts from `engine/fonts` into `~/.fonts`. The helper scripts call `/opt/bl/bin/python`: make a venv there or change the path.

## Speed (measured 2026-12-26, 4 cores, 2K)
A frame takes about 5 s, a room photo about 35 s, three photos a shot. Free GitHub accounts get 20 machines at once, so more parts than that wait in line; that is normal. `only=` runs parts in the order given: put the longest first. Before changing the renderer for speed, compare old and new frames in numbers: above 45 dB nobody can see a difference.

The repository is public so that GitHub's machines are free and 20 run at once. Never put keys, names or e-mail addresses in it.
