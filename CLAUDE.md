# Blue Hoodie Studio: how to make a film from this repository

A YouTube story channel of "What If" films in a 3D cartoon world. The hero is the **Boy in Blue Hoodie**.
The owner writes Hindi/Hinglish: reply in simple Hinglish, short. They work from a tablet, so never ask them to run commands.

## What the owner wants from every film
- Demo-level detail, real acting, original stories, spoken Hindi ("tum" narration), no captions.
- **Cinematic camera**: it always moves, sizes and angles change from shot to shot, whole bodies are seen. Close-ups of a face only for the few strongest lines.
- **2K (2560x1440)**, finished file under this repository's **Releases** (chat previews lose quality).
- All heavy rendering on **GitHub Actions** in many parts, never in the chat's own machine.
- New places, people and props are added to `engine/` as stories need them. The owner can send sketches: match them exactly.

**Read `QUALITY.md` first: the owner's full list of what must be right in every film.**

**The main language is English (owner, 2026-12-27); Hindi films are on the side. Example of a whole film in the newest way: `touch/`.**

## The newest way (since `touch/`, 2026-12-27): read this before writing shots
- **`studio/cine.py`** is the director. `from cine import *`; `B('line',('',shot),('a spoken word',shot),…)` cuts on words (`studio/align.py` finds when each word is spoken); `K('mcu','boy',az=20,h=.3,move='push')` frames people by itself (sizes xcu cu mcu ms mws ws xws; moves push pull orbit truck crane rise follow hand). Every shot has its own camera and its own room photographs.
- **Holding**: `hold=[(thing,'R'|'L'|'LR',grip,(turn),size)]` the thing stays in the hand; `take=[dict(th=,hand=,grip=,world=1,keys=[(q,(x,y,z),(turn))],on=(q0,q1))]` it is reached for, gripped, moved, put down; `touch=[dict(hand=,who=,at='cheek|forehead|head|shoulder|back|hand|arm')]`. The fingers close on the real surface by themselves (`engine/hands.py`); a new thing needs one line in `GRIPS`.
- **Bodies** (`engine/walk.py`): `mv='walk'|'run'` with `walk=` a style, `start=1 stop=1 via=[…]`; `seat=height` (with `sit=(q0,q1)`, `rise=`, `legs='cross|tuck|bed'`); `lie=1`. Feet never slide.
- **Places**: `engine/land.py` (home den town yard klas coach cell site depot hamlet bureau ward), built with `engine/kitbox.py`. **Things that move**: `engine/moving.py` (traffic, drive, train, dog, cow, birds, kite, rain, dust, leaves).
- **Crowds**: `crowd(names,area,…)`; people of a crowd carry `bg=1` and step out of the way of the camera. See `touch/people_here.py` for a street, a school yard, a class, a bus, a platform.
- **Look at everything** with `FILM=x python studio/look.py a01-b03 out.jpg .3,.9`, then **`studio/check.py`** (hands that miss, heads that overlap, faces hidden, empty places, wrong clocks). `check=1` in `go/render.txt` stops the release when a fault is left.
- Order: script -> `go/voice.txt` -> places and shots while the voices bake -> `cut.py`, `align.py` -> `check.py` -> `go/photos.txt` -> `sound.py` -> `go/render.txt`.
- A hung voice machine: run its lines again with `ids=` on another branch at once.

## Hard rules since `light/` (owner, 2026-12-27, after the first English film)
1. **Bodies are hard.** `engine/solid.py` runs after every pose: hands, forearms, held things, heads, other people, walls and tables stop at the skin. Never switch it off for a shot that shows hands. Two hands on one thing get two different places by themselves (`hands.pair`). Wrists have a limit. `studio/check.py` measures it (`SOLID` faults, depth in body units); 0 faults before a render.
2. **Every piece has its own line** (`Fast.pieces`): finger from finger, arm from body, hand from cheek. This is what makes the reference look solid.
3. **New pictures every time.** Read `USED.md` first: a place that was in an earlier film comes back only when the story needs exactly that place. Every film brings at least three places nobody has seen. The reference clips change the place every few seconds; so do we. Never copy their places.
4. **Detail as if the camera went close**: vehicles from `engine/vehicles.py` (jeep, cars, boats), worn paint (`coast.worn`), stone (`coast.rocky`, `slabs`), trees leaf by leaf (`coast.treer`), nets, ropes, crates.
5. **Nothing stands still**: sea, fog, beams, fire, smoke, dust (`engine/fx.py`: `sea=`, `fog=`, `fx.fire`, `fx.mist`, `fx.dustcloud`), flags, washing and curtains (`vehicles.cloth`, `flag`), boats on the swell (`vehicles.afloat`), springs (`Jeep`).
6. **What the references do** (studied frame by frame): a pose is reached quickly and then held; the camera moves slowly while people act; big hand inserts; wide pictures with a crowd; the place tells half of the story.
7. New ways to act: `stair=dict(k0=,k1=)` climbs real steps, `trip=dict(q=,h=,up=)` falls and gets up, `'in':(vehicle,seat)` rides or stands on a boat, `wind=` pulls at strings and hair.
8. Before a big render: one shot through the whole chain on this machine (`photos.py`, then `render.py job 0/1` with `PART=list ALSO=<i>`).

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

- 2026-12-26, after watching episode 1: a clock must always have hands; clothes and shoes must follow the story (Kabir still had shoes on after they were stolen); a hand must move with the ball it throws. Everything else was liked. Faster rendering must not bring faults.
- 2026-12-26: a film should use several different places and both family and friends.

- 2026-12-26: long films (12-13 min) in the manner of the two reference recordings: **one narrator speaks everything**, a cut about every 2 seconds, every sentence has its own visual joke, a strange rule -> its fun -> its price -> a turn that touches the heart, original topics. **No written cards or notebook pages** (no title card, no end card, no report card). Use only the characters the story really needs, not all 13.

- 2026-12-27, after watching episode 3 (channel name: **Keshu Parthu**):
  - The tears look cheap and unreal: a new kind is needed before anybody cries again.
  - People who talk must look at each other: eyes, then head, then shoulders, with nods and turns. In episode 3 the mother stared to one side while the boy spoke to her.
  - Whoever stands on a hand or a thing must touch it; nobody may float or go into an object. `studio/inside.py` must know every place and be run for every film.
  - Pictures and recordings of the owner are examples of a STYLE. Do not copy their places, clothes and things again and again. Give people clothes and things that fit the scene.
  - Do not reuse a place only because it exists (the fair and the classroom had no part in episode 3). Each place must be needed by the story.

- 2026-12-28, with three reference recordings: **no film before the people look right.** Solid 3D, not a sheet of paper; clean and HD; no part of the body in another; fingers that really grip. The recordings show the wanted LOOK only: never copy their places, clothes, people or stories.
  - How it is done now: `engine/lines.py` draws ONE smooth violet line round every piece (nobody uses the old hull line any more, only airy things); `FS_` in `fast.py` gives a clean crescent of shadow and a band of light on sleeves (`STREAK` in `people.py`); `hoodie_tex` draws ribs, seams, pocket and folds.
  - The Boy: bigger head, shorter soft body, thicker round fingers, big glossy eyes (`er=1.42`). The other 12 have the new lines, light and hands, but still their old bodies until the owner says yes.
  - `lookdev/` is the test studio (t: pictures, g: grips, c: the cast). Run it after every change to people: `FILM=lookdev DRAFT=1 WIDTH=1280 python studio/look.py t1-c4 out.jpg`.

- 2026-12-28, after the pictures of the new Boy: **his look is approved, keep it.** A thing must be held as a real human holds it, no arm turned the wrong way (the book and the bat were wrong). `grasp.twist` measures it, `studio/check.py` reports `TWIST`. A closed book: `('book',hand,'main')` = fingers behind it, thumb in front; `'side'` = carried under the arm. A bat: blade up (`(180,18,0)`).
- 2026-12-28: **the 12 other sheet people are only examples of a type.** Make new people for every story (see the end of `extras.py`), do not work on the old ones, do not use exactly the same person again and again.
- 2026-12-28: new topic, new places every time, built so that a later long film can use them. First 1-minute film: `door/` (example of the newest way).
- 2026-12-28, after watching `door/` (he liked it): **no light version any more**, only the original file goes to Releases. **The check runs with every render** (4 machines; `check=0` switches it off). The slice of toast in the first shots was held in an ugly way: do not show a flat thing like that.
- 2026-12-28: **right the first time.** Too much time went into scenes that had to be done again. Plan every shot (who, where, what the hand does, where the camera stands, what could be in front of it) before writing it; try new holds and new places alone first, then write all shots; look at every shot once as a draft before the farm starts.
- 2026-12-28: next is a film of 10-12 minutes on the topic of `door/` (one door that opens where somebody needs you), with the people and places that exist and new ones where the story needs them. He first sends scripts of a very successful channel: learn from them how the audience is held (hook, pace, turns, pictures), never copy story, words or characters. Do not start before they are here.
- 2026-12-28, the long film `wait/` (11 minutes, the red door): the main cast's own family (father, mother, sister, grandma, grandpa) stays the family of the Boy in every film; whoever is new is built in `engine/` and kept. Four scripts of a big channel were studied: what was learned from them is in `STORY.md`.
- **How a long film is made in one go now (example `wait/`)**: `kit.py` holds every place's cameras, moods and habits (who sits where, the knob, the door); `shots.py` only acts. Then `studio/frame.py` (`SHARE=k/4 OUT=dir`) looks at every shot in grey, without room photographs, and names heads cut off, faces hidden or turned away, a door leaf in front of the lens; new holds, hugs and hands on a face are tried alone first (explicit arms `A_(…)`, not `touch`, when two people stand close); then `check.py`, then the farm.
- **A machine that hangs twice on the same share is a faulty shot, not a slow machine** (`wait/` 66: a picture without any person or line; repaired in `lines.ink`, and a crash now ends the job instead of hanging). Every shot without people is run once through `render.py job` here before the farm starts.
- 2026-12-28, after watching `wait/`: not enough detail, not smooth, every picture alike, bad noises at 9:21 and 9:58. **First the characters, then films.** What he wants, and how it is done now (`lookdev/` r, x, z show it):
  - **Clothes lie on the body**, straight down to a clean hem, no shawls, no flaps, no folds drawn on them (`FORM`, `close_fit` in `people.py`). Everybody goes through `close_fit`, new people too.
  - **Arms are laid on from above**: two capsules (upper arm, forearm), a round shoulder on the body. **Legs are straight tubes that come out from under the hem**; the hem goes up on the lap when somebody sits (`c.vb`).
  - **Hands: a palm, three round fingers and a thumb, small beside the arm** (`engine/hands.py`). A ball or a flat circle instead of the palm was tried on the same evening and he did not want it: never again. Palm and fingers may be made smaller, the forearm and the wrist must not get thin. From far `hands.grids` (simple pieces), from near `hands.near`: one smooth clean skin, **not a single line, fold or nail on it**. `ep.apply` chooses once for every shot (`nearhand=` moves the limit).
  - **Joints** (`Person.pose`, tests `lookdev/` j1-j3): the shoulder is no nail, it rises with the arm, comes forward, gives way to the middle; reaching with one hand turns the chest; the elbow finds its side by itself when `eL/eR` is not given; the hand rolls by nature when `dL/dR` is not given or hangs down (palms to the thighs, to the ground in front, to the people when raised); the forearm turns with the hand; no wrist bends over 1.2.
  - **2026-12-28: he approved this hand and rig ("ab mujhe haath pasand aaya"): keep it, and everybody has the same quality.** All people share `Person.pose` and `hands.py`; `lookdev/` q1-q18 shows 18 others (arms round, cup, umbrella, spoon, jar). Whoever is new in `engine/` goes through the same test, 0 faults.
  - **A pole or a rope that hangs**: `ROPED()` in `lookdev/shots.py`: the rope is a `take` with `hand=''`, the hands take an unseen `finger` with grips `right`/`left`, turned `(0,-90,where he looks)`; `ct=` seconds in which the fingers close.
  - A watch: `on=['watch']` (left wrist, shows the shot's `clock=`); to show it: `aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.75,eL=(-1,-.1,-.5)`.
  - **One hand round somebody's finger**: `take=[dict(th='finger',hand='R',grip='front',world=1,of=('boy','R',0,.60),keys=[(0,(0,0,0),(0,0,0))],on=(.15,1))]` follows the real finger 0 of the boy's right hand (`kR='point'`). A big person squats (`pz=-1.25,cp=.30`), see `lookdev/` v3, v4.
  - A thumb never goes through a thin thing (`Body.hit`).
  - **Small clean shoes** (`small_grids`), half under the trouser leg.
  - **Snap, a little too far, stand**: `beat=[(.2,dict(f='laughing',aR=(..),kR='open',cp=-.1)),(.6,dict(..))]` in the cast (`Ep.beats`). Hips first, then arms, head, fingers. Every shot longer than a second gets at least one beat; no pose is only held from beginning to end.
  - A rope that is pulled: `hold=[('rope','LR',('pulll','pullr'),(0,-8,-120),1.15)]`, it leaves beside the right hip. A thing that goes through the body pushes the hand far away: turn the thing, do not push the arm.
  - `engine/fast.py` draws people from their own grids twice as fine (`toon.finer`); soft shadows of people on people; the background stays clear.
  - Music: a long chord under the tune must change with the tune (`lay_pads` in `wait/sound.py`); no howling wind, no noise as loud as the voice.
  - Still open: rooms and things with more detail, more cinematic pictures (big places, crowds, extreme angles, fast cuts). He will send more reference recordings.
- 2026-12-28, night: topic 1 of his choice, `hear/` (What if you could hear what ANIMALS really say?). His wishes: hook, suspense and twist at a crazy level, cinematic camera, fast cuts, **2K**, English for everybody (it will be dubbed: French, Spanish, German, Italian, Portuguese, so no jokes that only work in English), a girl friend whose dog tells the hero that she likes him, objects built once and kept in the library, a narrator's voice that may be used commercially.
- **Checking happens on GitHub, not in the chat** (it costs him credit): push `go/check.txt` (film=, shots=) -> branch `checks` with `report.txt` and sheets of every shot. `go/align.txt` finds the time of the words there too -> branch `words-<film>`. When a machine stops, repair and start it again without asking.
- 2026-12-29: he was angry that a machine "hangs". It did not hang: GitHub's machines differ in speed up to three times, and shots with many people or animals in 2K cost 10-45 seconds a frame. Now `film.yml` stops a machine after 100 minutes, keeps every finished clip (`done_<shot>`), the job `rest` lists what is missing and `again` gives it to up to 20 fresh machines, then the film is joined by itself. For 2K leave `only=` blank so that this works.
- 2026-12-29: topic 7, `drop/` (What if GRAVITY stopped for ten minutes every day?), 9 minutes, **1080p**, made while he was at school: script, voices, words, check, photographs, sound, release without asking. `drop/kit.py`, `shots.py`, `shots2.py` are the pattern for people who float (`F0`), a scarf that is held (`scarf_`), two people side by side in the air (`TW_`: never one behind the other, the face is lost), a hand that takes a hand (`touch=[dict(hand='L',who='boy',at='hand')]`).
- **2026-12-29, after watching `hear/` and `drop/`: "ab video badhiya ban raha hai".** What he wants from now on, and how it is done:
  - **Faces for the moment, not only the ones of his sheets.** `engine/feel.py`: `f='sad.6 brave.5 tears'`, `f='joy.6 fear.5 left'`, or a name of `feel.NAMED` (brave_smile, through_tears, caught, cringe, suspicious ...), in the cast and in every `beat`. Ask for every shot: what two things does he feel right now? The sheet faces are only for the simple cases.
  - **Nothing between the legs.** The seat of the trousers is a flat piece of the legs (`Person._seat`), no line, no bulge. Test: `lookdev/` y1-y12.
  - **Women wear straight trousers like the men**, no wide skirts (`close_fit` turns every `skirt=` into trousers).
  - **The father is young**: dark brown hair, trimmed beard, no glasses. Grandpa alone has grey hair and glasses.
  - **An animal in somebody's arms shows its whole body**: `livefx=[pups_(n=1..5)]` with `p=CARRY` (`engine/hearkit.py`), never only heads that stick out of clothes.
  - No ink round legs that stand in water (`Fast.pieces(sea=)`). Heads are not cut off by the picture.
  - Every new film: faster movement, bolder camera angles and cuts, the highest detail. **When a story needs them, build them in full detail** (not before): business people in real suits and dresses, a beggar in a beggar's clothes; cars of the kind of a big SUV, a long luxury limousine, a grand saloon and a hypercar (own shapes, no brand badges); food (dal, rice, vegetables, pasta, momos) with every grain and steam.
- 2026-12-29: his own topic, `speed/` (a watch that sets how fast you run: race, school bus, express train, once round the world), 80 seconds, 2K. Example for short films with fast motion: a streak of light instead of a runner nobody could see (`bolt_`), a still moment before every start, the answer already standing there in the next picture.
- **2026-12-29, after watching `speed/` ("crazy level, bawaal"): the hands once more, for everybody.** This replaces the finger part of the notes of 2026-12-28:
  - **Fingers straight, slender, clean**: no swelling at a joint, no ring at the tip, no ball where they grow out of the palm, no line on them (`hands.digit`, `R_=.0655`). Every finger is one piece from inside the palm to the tip; its root lies along the palm, so a fist has a smooth back. `hands.skin` lets the light run over palm and fingers as over one skin (`Skin.nrm`, asked by `Fast.fine`). Empty hands (`relax`, `loose`, `open`, `flat`) are nearly straight.
  - **A hand closes finger after finger**, the little one first, the thumb last (`shape(('mix',…))`); it opens the other way round.
  - **One sleeve from shoulder to cuff** (`Person._sleeve`): a real elbow, a point outside, one soft hollow inside; the cloth turns with the hand. **The elbow follows the hand** (`Person._turn`): the forearm turns 75 degrees, the rest comes from the shoulder and the elbow swings with it.
  - Tests: `lookdev/` w1-w16 (from close by), then g, q, v, j; `check.py` 0 faults. Inserts where one hand works on the other: the still hand is a `fist`, the working one comes from the front, the fingertip is measured (`speed/shots.py` `TURN`, `TB`).
  - A newspaper is held by its edges, thumbs to the reader: `hold=[('newspaper','LR',('main','other'),(-14,0,0),1.12)]`.
- **2026-12-29: no shadow on anybody who is alive.** People and animals are clean, bright paint: no crescent on the face, no shadow of the head on the shirt, of an arm on the body, of the sun or a tree. Things and rooms keep their shadows, and people still have their shadow on the ground, so that nobody floats. `alive_()` in `engine/fast.py` decides who lives (new animals made of `BUILD` things: add the name to `LIVE`); `lines.SHADE` falls on things only.
- **2026-12-29: every piece of cloth has exactly one colour.** A blue hoodie is deep blue everywhere: no band of light on collar, sleeves or knees, no lighter stitches, no darker cuff, hem or pocket. Only the ink lines (pocket, hem, cuff) stay. Clothes that really have two colours (a striped track suit, a varsity jacket) keep them. No coloured light (`glow_`) strong enough to change the colour of the clothes.
- **2026-12-30: the narrator now comes from ElevenLabs** (`studio/eleven.py`, model `eleven_v4`, the owner has a paid Creator plan with 121,000 credits a month). It runs in the session, not on GitHub; the key is saved in the environment, never in a file. Tags in the text direct the voice ([whispers], [excited], [deadpan], [pause]); `say` also returns the time of every word (checked: mostly within 0.1 s), so `go/voice.txt` and `go/align.txt` are not needed. Measured cost: about 0.44 credits a character. Audition voices of the open models: `audition/`.
- **2026-12-30: ages of the hero:** `babe` (about 1, `on=['paci']` = with a dummy), `tot` (5), `lad` (10), `boy` (now). The younger, the bigger and lower the eyes, the rounder the body, red cheeks, two little hairs on the head of the two youngest. Whenever a story goes back to his childhood, use these.
- **2026-12-30: women, Grandma too, wear trousers that lie close on the leg** (`legs='slim'`), never anything wide, in the air neither. **Father has no beard.** Steps are quicker (`walk.STYLE`: shorter steps, more arm and bounce); in new shots let people also cover more ground: about 4 units a second for a normal walk, not 3.
- **2026-12-30: ElevenLabs credits are his: no auditions, no tests, no second takes "to see" without asking.** He picks the voice himself in their Voice Library and gives its name or voice ID. Write and check the whole script first, then speak it once; repair only lines that are really wrong.
- 2026-12-30: **two narrators are tried on `speed/`**: `speed1/` and `speed2/` (links to `speed/`, own `audio/`, `words.json`, `track.m4a`); he chose the second one (see below). The way that costs least: `say.py` (the words of `script.py` + tags) -> `studio/narrate.py check` (free) -> `say <voice id>` ONE time for the whole film (kept as `audio/full.mp3`) -> `cut` as often as needed (`BREATH` = more silence, `LEAD` = picture before the word). 192 words cost 680 credits.
- 2026-12-30: his reference for the narrator (a recording of another channel's film, sound in Hindi): a young man, high energy, plays all the people himself (the father shouts, the child squeaks), pitch jumps from about 140 to 430 Hz, loud and even, hardly a pause. We look for a voice of that KIND; the voice of the person in the recording is not copied. None of the 16 voices tried so far comes near it.
- 2026-12-30: his plan for the channel: ordinary home and school + ONE thing from the future; in every film a moment where the viewer must decide ("What would YOU do?"), then a hidden price and a twist. First proposal: the clone who went to school (the mark is on YOUR wrist). The look of the hero stays for now.
- **2026-12-30, after hearing `speed2/`: THE narrator of the channel is `2sHDtJ9vNUL5hWA3s9kc` ("dil ko chhu gaya, ekdam yahi awaaz chahiye"). Every film from now on speaks with this voice**, only `blink/` keeps the first one (Knox). He heard it in its natural pace, with the settings of `studio/eleven.py` (stability .35, similarity .8, eleven_v4) and tags as in `speed/say.py`: keep exactly that, no `PACE` for this voice unless he asks.
- 2026-12-30: the voice before that was Knox (`fcIq3w0vHfdGR6gA3DHr`, only in `blink/` and `speed1/`), but his natural pace is a little too fast for the owner: `PACE=13.0` in `script.py` slows every quick line down without changing the pitch (`studio/narrate.py cut`), `PAUSE` .62 leaves the breaths.
- 2026-12-30: `blink/` (What if you could teleport anywhere?), 9:20, 255 shots, 2K, the FIRST film he uploads; story, voice (once, 3,935 credits), places, shots, music in one go while he was at school. The hero chooses himself; real science as the hidden price (he travels as fast as light); a rule that is funny early (the exact picture, yesterday's classroom) is the rescue late. **The blink**: `I(shot)` opens and `O(shot)` closes eyelids over the picture (`lid=` in `fast.py`), `pop_`/`gone_` (`blinkkit.py`) bring and take a person with what he holds.
- **2026-12-31, numbers of the first upload (`blink/`, channel "It's You", audience USA) after 8 hours: click rate 6.4 %, 88 % from suggested videos, but watched only 1:32 of 9:20.** So from now on: trouble in the first sentence, something new every 15-20 seconds, a clock that runs ("day one ... day six"), 5-6 minutes instead of 9. Of the ideas offered he chose "the sun does not rise" (made: `dark/`); still on the list, not chosen yet: every sleep costs a year, everybody hears your thoughts, forgotten at midnight, a floor that does not exist, you shrink every hour, your shadow stops following you, everybody's last message.
- 2026-12-31: `dark/` (What if the SUN didn't rise tomorrow?), 5:40, 168 shots, voice once 2,543 credits. New: `darkland.snowed(W)` + `setsnow` puts snow on everything that looks up in ANY place; `stars()` a sky without a moon; people `coat0-13`, `wee0-9` dressed for winter; `pedal=` turns the feet on `bike_`. The street `elm` needs 5 GB of memory: never more than one process of it here together with others.
- 2026-12-31: **two bars that cross must not have the same thickness** (window bars): two faces in one plane give black squares in the photograph. Repaired in `kitbox.room`, `darkland.oldhouse` and the lane of `dream.py`; new windows: the horizontal bar a little thinner. A hand that pulls a blanket over the head stays under it (`UNDER` in `dark/shots.py`). A picture on a wall hangs clear of the curtain (in `dark/` its left edge shows between the folds). The last check of a joined film: two moments of EVERY shot on a sheet, and the sound against `track.m4a`.
- **2026-12-31, after hearing `dark/`: "does not sound like the second speed film".** Same voice ID, settings and mix; the DIRECTION was wrong: whispers, low, slow, sad tags. Middle pitch 184 Hz in `speed2/`, 140 and 128 in `dark/`; the first line 246 against 134. For him the voice IS the energy: write tags like `speed/say.py` ([amazed, fast] [excited] [thrilled, loud] [shouts], capitals on the strong word, !), quiet lines only as short contrast. After `cut`, compare the pitch of the lines with `speed2/` BEFORE any picture is made, and let him hear the opening first.
- 2026-12-31: he uploads `dark/` as it is; its voice is NOT made again. **Next film: the energy of `speed2/` from the first line to the last** (pattern: `dark/say_fast.py`, `dark/audio2/open.mp3`: first line 235 Hz, he heard it and said fine, "pay attention next time"). Speak the opening first (about 260 credits), compare with `speed2/`, let him hear it, then the rest.
- 2026-12-31: second channel, Hindi: **"It's Sakha"** (audience India, sakha = friend). First video there: `ep3/` (Har Jhooth Par Ek Inch, 12:00, old look of the people). Logo and banner: `channel/sakha/` (`make.py`; hero from `studio/cutout.py`, `ONLY=waving PX=2000`). "It's You" stays the English channel.
- **2026-12-31, a new format he loves: THE LYING NARRATOR.** The voice lies with full confidence, the picture tells the truth. He chose two: `pizza/` ("My First Day at Work Went PERFECTLY") and `toast/` ("We NEVER Had a Dragon"), wants them so gripping that nobody can skip, cinematic angles, crazy scenes, the channel's voice. `script.py` of both holds words with directions AND the picture of every line (`PIC`); two riddles run under each film, the last turn sends the viewer back to the beginning. The openings (`audio/full_a`, 265 credits together) are spoken; the rest (`narrate.py say <voice> bcdefgh`) waits for his yes. More ideas of that format he was given: hamster, little brother in a rocket, library book, "I told the TRUTH today".
- 2026-12-31: `engine/dragon.py`: Toast (`drg_`), age 0 kitten ... 3 giant, poses sit stand walk lie fly; Biscuit (blue) and three little ones; `lookdev/` d1-d8 shows him.
- 2026-12-31: `toast/` (8:05, 241 shots) and `pizza/` (8:09, 236 shots), 1080p, made in one go on his order "both, do not ask, voice only once" (5,723 credits together). A lying narrator needs silent scenes between the lines (about 100 of 485 seconds): the picture alone, two to four shots, a joke with a beginning and an end. `pizza/`: the mother (`momd`) is in exactly six pictures before the truth, each time with three notes of a celesta (`RED` in `sound.py`); count them again after every change.
- 2026-12-31, two faults of the engine found and repaired: a tilted camera (`roll=` in `CM`/`K`) was dropped in `ep.cam`; the lid of the sky was smaller than a wide sky ring (`places.sky_ring`), a pale gap showed when a low camera looked up.
- 2026-12-31: **a test render writes into `<film>/seg/`; never commit it.** Two small test clips of `toast/` went into the repository, every machine uploaded them again and the join stopped (wrong size). `*/seg/` and `*/photos/` are ignored now; `git status` before a commit that goes to the farm.
- 2026-12-31: **what only the joined film shows** (13 of 477 shots of `toast/` and `pizza/` had to be made again): a person inside a wall, a black edge where the camera went further than its three photographs saw, a thing of the place that passes the lens between two photographs, a chair before the last picture, eleven tickets with the same number. So after joining: two moments of every shot small, the middle of every shot at 480 pixels, and a list of sudden jumps inside a shot. Camera paths that turn AND change the lens stay short.
- **2027-01-01, after watching `toast/` and `pizza/`: "the detailing was a little too little, objects were not well defined; next time much more detail".** True when seen large: the things built new for these films are smooth shapes in one flat colour (police car `polcar` without windows and doors, `mtruck` with two circles as lamps, `toaster2` a red box, `cageb`, `sniffer`, `heli`, `shopx`), beside them the old car of `vehicles.py` (grille, bumper, lamps with glass, wipers, mirrors, number plate) and the photographed rooms look finished. **The car of `vehicles.py` is the measure for every thing from now on:** real parts (joints, handles, screws, hinges, lamps with glass, labels), a texture for every material (wood grain, painted metal with worn edges, rust, cloth, brick), light and shade on it. A thing that fills more than a tenth of a picture is first drawn alone in `lookdev/` from three sides, large, beside that car; only then shots are written. No new film reuses the simple things above before they are built again.
- 2027-01-01, `dino/` ("Our Dog Is Definitely NOT a Dinosaur"), made with that wish: every thing now has a **material** (`engine/mats.py`: wood grain, worn paint, brushed steel, cloth, bone ...) and is built of its real parts. Rules learned: (1) build every thing alone first and look at it large; (2) star imports hide the director's names (`K`, `PI_`): after writing a kit compare the names with `cine`; (3) new people go through `close_fit` and lose a `tachec` that is None; (4) the camera in `elm` stays north of y=-32.6 and between x=-12.5 and 11.5 (houses, two big trees), `kit.elm` does it by itself; (5) a thing in the mouth of an animal must be bigger than the mouth, else nobody sees it; (6) coloured drafts of all shots come from 18 machines with `go/look.txt`, do not wait for them here; (7) silent sketches between the lines carry names (`mk('hat')`) so that `sound.py` finds them after every change.
- 2027-01-01, what the drafts of `dino/` showed (39 of 261 cameras corrected before the farm started, 40 new photographs instead of a second render): (8) a tiny sweat drop looked like a mole on the cheek, `faces.py` draws it only when it is big enough; (9) dust motes between the lens and a face look like dirt on the skin, `moving.dust` takes `eye=` and keeps them behind the people; (10) a head thirty feet up is cut off first: with a giant in the picture check his head, not the boy's; (11) a wall, post or tree in front of the lens: look at the first and the last moment, the camera travels; (12) something that flies and is held by a leash: the leash ends in the fists of `hold`, not near them; (13) smears at the edge of a draft come from drafts having only one photograph, they are gone in the film.
- `sound.py` of an eight minute film needs 5 GB of memory: not together with two `elm` drawings.
- **Never a dark face as a joke** (after a bang, soot, coal): it reads as mocking people. After an explosion the face stays white with a few grey smudges (`lay soot=n`), eyebrows gone, hair on end, smoke.
- No speech model at hand? `studio/pauses.py` finds the time of the words from the breaths.

## Continuity: check before rendering
Go through the shots in order and write down, for each person: shoes and clothes, what is in which hand, tears or injuries, where they stand. After something is lost, given or stolen it must be so in every later shot. Clock time (`clock=(h,m)` in a shot) must fit the scene. Anything thrown, played or held moves together with the hand (`loop=`). Look at three moments of every shot, not one.

## If you are a chat that adds pictures or things
- New pictures go to `sheets/inbox/` (see the note there). A picture alone changes nothing in a film: it has to be built in `engine/`.
- Pull first, commit small, push to `main`. Never force-push: another chat may be working at the same time.
- **Do not touch `ep1/render.go`, `voice.go`, `go/voice.txt` or `go/render.txt`** unless a film is to be rendered: pushing them starts 20 machines.
- Do not change people, places or things that exist. Look at a still of what you built before you push it.

## The fast way (since episode 3, example `ep3/`): a 12 minute film in about an hour and a half
- `script.py` with one narrator -> `go/voice.txt` (20 machines). `setups.py`: every camera has a name and is used again and again; `shots.py` names a camera, never a position.
- **Draft everything here, in minutes, before any big render:** `WIDTH=640 SPP=4 PHOTOS=/tmp/ph3 FILM=ep3 python studio/photos.py 0/1` (small photographs, once), then `DRAFT=1 PHOTOS=/tmp/ph3 FILM=ep3 python studio/draft.py kit .1,.5,.9 /tmp/d` for every place and `studio/sheet.py`. Look at EVERY shot: faces turned away, heads cut off, people out of the picture, things in front.
- `go/photos.txt`: the farm takes the real photographs (once per camera, without people). `go/render.txt` with `photos=<run number>` and `width=1920`: live pictures with the fast renderer (`engine/fast.py`), sound, Releases.
- 1080p is the owner's choice for long films (2026-12-26), because of the time.

## Making a new film (tools in `studio/`, example `ep2/`)
`ep1/` and `demo/` are finished: leave them. Every tool takes the folder of the film: `FILM=ep3 python studio/...`
1. New folder with `script.py` (lines, voices, speeds) and the old voices `ep2/audio/ref_?.wav`. Tell the owner the story in a few lines.
2. Voices: write `go/voice.txt` (`film=`, `branch=`, `ids=` blank for all), push. Fetch the branches `<branch>-0..7` into `audio/`, then `studio/cut.py`.
3. `shots.py` (see `ep2/shots.py`; helpers in `studio/film.py`). Shot lengths come from the voices. `DRAFT=1` allows stills before the voices exist.
4. `studio/direct.py` makes the cameras (`cams.json`), then `studio/q.sh "hall mela" .1,.5,.9 out.png 6` shows stills. Fix, repeat. Do the continuity check.
5. `sound.py` with `studio/soundkit.py` writes `track.m4a`.
6. Run one part here first: `WIDTH=640 FILM=ep3 python studio/render.py job 0/20`.
7. Write `go/render.txt` (`film`, `n=20`, `only`, `from`, `name`), push. The file appears under Releases, a small copy on the branch `check`: look at a contact sheet and run `ep1/look.py` on it before saying it is done.

`part=silent` renders only the shots without a voice, at once, while the voices are still being made; later `part=spoken` with `from=<that run>` makes the rest and joins (`part=` blank: everything); `also=29` adds shots to redo to that part. `part=list` with `also=12,40` makes only those shots and joins them with `from=`: the way to repair a few shots of a finished film (`n` = 1 for one place). The Devanagari font has no hyphen. **Before rendering, `python studio/inside.py` must print nothing**: it finds people who stand in or walk through furniture. `only` = part numbers to redo (blank all, `none` only joins), `from` = earlier run numbers whose clips are reused. In every shot three frames are rendered a second time with a fresh renderer; if they differ, the shot is made again without the shortcut (`REDO` in the log).

## Local setup
`apt install libcairo2-dev pkg-config libraqm0 ffmpeg fluidsynth fluid-soundfont-gm`, `pip install bpy==5.0.1 numpy pillow scipy pycairo soundfile mido` (Python 3.11), fonts from `engine/fonts` into `~/.fonts`. The helper scripts call `/opt/bl/bin/python`: make a venv there or change the path.

## Speed (measured 2026-12-26, 4 cores, 2K)
A frame takes about 5 s, a room photo about 35 s, three photos a shot. Free GitHub accounts get 20 machines at once, so more parts than that wait in line; that is normal. `only=` runs parts in the order given: put the longest first. Before changing the renderer for speed, compare old and new frames in numbers: above 45 dB nobody can see a difference.

The repository is public so that GitHub's machines are free and 20 run at once. Never put keys, names or e-mail addresses in it.

## The world is alive (owner's wish, 2026-12-26; test1/ shows how)
- **Never an empty place.** Before writing a shot ask: who is really here at this hour, what are they doing, what stands around? School: pupils in uniform, teacher, guard, parents, school bus. Shops: keeper and customers. Fair: a crowd. Office, hospital, station, plane, sea, jungle: the same question each time. Do this without being told; the owner expects full responsibility for the whole production.
- Crowd people live in `engine/extras.py` (stu0-11, kidA/B, teach, sir, guard, chai, shop, aunty0-2, uncle0-2, worker). Add new ones there for new places. References show a style: do not copy their places or clothes, and do not use a place again without a reason in the story.
- **`life=1` on a shot** switches on `engine/life.py`: `look='mother'` or a point, `turn=` when they start looking, `look0=` before that, `talk='warm|shy|lively|table'` hands of the speaker, `yak=(q0,q1)` when they speak, `steady=1` no glancing away. A listener nods by himself. In a talk two people always look at each other; `look` at a point a little towards the camera shows more of the face.
- Tears (`tears`) are now single drops with a wet line. Whoever stands on a palm (`ride`) stands on the real skin of the hand.
- **`FILM=x python studio/collide.py`** before every render: nobody inside people, bus (`solid=`) or furniture.
- The clock on the wall must fit the story (`clock=(7,45)`), a face must not have closed eyes for a whole shot, and both faces of a talk must be seen: wide, over his shoulder, over hers.
- Steps: story in ten lines -> one picture per scene -> first minute -> whole film after the owner's yes.

**No trembling**: `solid.track()` works out every hand of a shot before it is rendered and smooths the way (render.py calls it). A still (`look.py`) does not show trembling: measure it (second difference of the hand from frame to frame; under .03 for somebody who stands).

**The way that worked best (`mom/`, 2026-12-27; the owner asked for titles and thumbnails in the manner of the big channel)**
- Title first: family + one impossible sentence + one word in capitals ("What If EVERYTHING Your MOM Said Came TRUE?"). The thumbnail shows the sentence and its absurd result in one picture (`mom/thumb.py`: speech bubble, terrified hero, the impossible thing).
- Hook: four worlds in the first five seconds, then a clock. Gags that grow. A twist that is planted early (his headphones) and explains everything at the end. The last gag after the hug.
- `ckall.py`-style checking: split `SHOTS=` over four processes; look at EVERY shot at two moments (`look.py a01-b03 out.jpg .25,.85`), not one.
- Cuts on words: the word must be the FIRST time it stands in the line ("You said, just", not "You said"), otherwise the cut comes far too early.
- On a boat use `move='follow'`: the swell carries people out of a fixed picture.
