# Library: everything already built

Use these names in `shots.py`. How to add to it: see [CLAUDE.md](CLAUDE.md). Pictures are made by `python engine/library.py`.

## The main cast
**[CHARACTERS.md](CHARACTERS.md)**: 13 people from the owner's sheets, 103 poses, 38 things. Use these in new films.

![everyone](library/family.jpg)

## People of episode 1 (`cast`)
![people](library/people.jpg)

| name | who |
|---|---|
| `hero` | the Boy in Blue Hoodie |
| `fut` | the hero from tomorrow: torn hoodie, plaster, bruises |
| `kab` / `kabc` / `kab2` | Kabir, best friend: normal / in chappals / hurt, in a torn blue hoodie |
| `mom` | the hero's mother |
| `gud` | little girl with a balloon |
| `dev`, `sam`, `ria`, `zoya` | classmates |

Everyone can be any size (`SC`) and wear any colour, hair (`messy neat pony bob bun`), glasses, freckles.

## Expressions (`f:`)
![faces](library/faces.jpg)

## Gestures (`g:`) and body positions (`b:`)
![gestures](library/gestures.jpg)

Also: `mv='walk'` and `mv='run'` with `v=(x,y)` speed, lip movement by itself from the voice file.

## Things (`T.P.<name>`)
![things](library/props.jpg)

Also `letter=` (a paper on which words write themselves), a wall clock that can show any time, and a glass pane to look through. The breaking window, flying glass and cricket bat are in `demo/film.py`.

## Places (`set` / `mood`)
### `cls` classroom
![classroom](library/place_cls.jpg)
### `cor` school corridor
![corridor](library/place_cor.jpg)
### `bed` bedroom
![bedroom](library/place_bed.jpg)
### `str` street: school gate, bus stop, shops, zebra crossing
![street](library/place_str.jpg)
### `hall` family home: window, shelf with a toffee jar, family photos, wall clock, table, arch to the kitchen. Moods `day`, `sad`
![hall](library/place_hall.jpg)
### `roof` roof at night: stars, moon, clothes line, cot, water tank, city. Mood `dark`
![roof](library/place_roof.jpg)
### `mela` fair in a field: stage, four stalls, gate, strings of bulbs. Moods `day` (bulbs off), `dusk` (all lit)
![mela](library/place_mela.jpg)

### `kit` mother's kitchen: a table with everything on it, detailed enough for somebody one inch tall; height marks on the door post. Moods `day`, `lamp`
![kitchen](library/place_kit.jpg)

New moods: `bed` also has `day` (morning), `hall` also has `night`.

These are in `engine/places.py`. A turning big wheel for the fair: `big_wheel()` in `ep2/shots.py`.

## More things (`hold=`), since episode 2
`toffee toffee2 toffee3 toffees` (heap), `toffeeC` (for close-ups), `dholak`, `lights` (coil of bulbs), `ladder`, `wheel wheelstand cabin cabin2 cabin3`.

## Movement that runs by itself (`loop=`), `engine/acting.py`
`wave strum drum dhol knit stir laugh dance roll sob talk toss`. `toss` with `hold=[('football','T',...)]`: the hand really throws and catches the ball. People also shift their weight, look about, and their feet do not slide when they walk.

## Since episode 3
Things: `bigplant`, `chappal`, `sock`, `pencil`, `coin`, `photo`, `milk`, `kheer` (a big bowl), `phone1 phone2 phone4` (chat on the screen), `letter0`..`letter5` (a note being written).
Acting: `grow=(when,new size[,seconds])` or a list: a person pops smaller or bigger; `yak=(from,to)`: lips move while the narrator speaks for them; `ride=('mother','R',(dx,dy,dz))`: stands on a hand; `zto=` with `z=`: moves up or down; `hop=1`; `loop='snore'`, `'climb'`. A person faced with a point, `P(at,(x,y),...)`, turns a little to the camera by itself.
Pictures over the film: `hud=(inches before, after[, when])`, a tailor's tape in the corner.

## Added with test1
- People: engine/extras.py (26 townspeople). Hair: short, side, curly.
- Things: `bus` (school bus, 21 long, +x forward), `cup`, `cupbroken`.

## Since the film `touch` (2026-12-27)
- Places: home (kitchen + living room; day dawn night lamp), den (bedroom), town (market street, bus stop, park; day rain gold), yard (school, three floors, cricket), klas (classroom; day night), coach (city bus / night train; day night), cell (poor room), site (building site), depot (railway platform), hamlet (village), bureau (office at night), ward (hospital room).
- People: tot (hero as a small child) gopi tiny oldie nurse lass rider mason late lover stiff youngpa gran boyg (gloves).
- Things with a grip: cup glass plate rope bat cricketball pen pencil book openbook phone money note4 ticket key paperbag umbrella umbrellac tiffin tiffinc remote jar cookie shoe1 redshoe chalk satchel satchel2 briefbag brick stack kettle spool nib guitar teddy fish spoon football polep momhand.
- Moving: car1-5 auto bike1-2 cycle cart bus railcoach, dog (sits, runs), cow, birds, kite, rain, dust, leaves.

## Since the film `light` (2026-12-27)
- Places (`engine/coast.py`): cape (harbour), cliff (road on the edge), spire (stairs of the lighthouse), lantern (lamp room; night, lamp, dawn), cottage (Grandpa's room with a fire), brine (open sea).
- Vehicles and boats (`engine/vehicles.py`): Jeep (springs, lights, dust, seats: driver next back), car1-5 (doors, chrome, seats, driver), trawler trawler2 trawler3 skiff.
- Living: sea, fog, beacon, fire, smoke, mist, splash, dustcloud, cloth, flag, gulls.
- People: sailor (Father in oilskin), boys (hero with sooty hands), salt, skipper, netta.
- Things: match, matchbox, lantern, swheel. Building stones: worn, rocky, slabs, tufts, treer, rope, coil, bollard, tyre, crate, net, netheap, barrel, tower.

## Since the film `mom` (2026-12-27)
- Places (`engine/dream.py`): jungle (his room, overgrown: trees, vines, waterfall), lane (house with porch, garden, street; day grey gold night dawn), bank (the same with banknotes for leaves), moon (craters, the earth), arena (stadium, 50,000 people, boards), above (over the clouds; day gold).
- Creatures and things (`engine/wonder.py`): tigw0-11 tigroar tigpeek, kitten cat1-3 cat1s cat3s, pup1-3, parrot, cake (14 candles), balr baly balb balg (balloons), iceb, plane (with pilot), photocam, bedp (a bed to drag), root1 root2, sweater, dummy, bun, bill_ note4g, star1, blade, sqeye (square eyes), ladder2, stool, slice, note1.
- Live helpers: onhead, onhand (fire on a sleeve), candles, falling (cats and dogs), billrain, drops, backclock (a clock that runs backwards), tigerrun, busround, ballpath, flashes, Slide (somebody rides a bicycle).
- People: boyk (hero in socks), motherb (Mother without her sweater), babe (hero as a baby), mayor, baldy, ply0-5 (players), doc.
- **Somebody one can see through**: `ghost=dict(mother=.4)` on a shot (a number or f(q,t)), `glow=.42` makes the person shine like light. Also for things: `ghost={'iceb':.5}`.
- A long neck: `k=[(.2,.7,dict(hz=26.))]`. A giant: `sc=4.2`.

## Behind the red door (film `door`, 2026-12-28)
![places](library/place_door.jpg)

Places in `engine/farland.py` (set / moods): `dune` desert camp with tent, oasis, palms (day gold night) · `snowstop` a little station in deep snow (night dawn) · `teahill` tea terraces above the clouds; look to the south (dawn day) · `toyshop` a toymaker's workshop (lamp day) · `study` sitting room with a fire, two armchairs, a chess table (lamp day). `stat(name,...)` puts any thing of `things.py` into a place for good.

People in `extras.py`, made like the new Boy: `trader` (turban, beard), `snowkid` (bobble hat, braids, mittens), `toyman` (old toymaker), `dada` (grandfather, flat cap, grey beard), `picker picker2 picker3` (tea pickers). New hair: `turban bobble flatcap kerchief tufts`, and `beard='short|full'`.

Things and helpers in `engine/doorway.py`: `door(at,r=,a=how far open,deep=1)` the red door with his bedroom behind it (`deep=1` for somebody who stands in it) · `camel_(at,up=(q0,q1))` a camel that chews, kneels, gets up · `snowfall()` · `onback(thing,who)` · `paint()` a doll whose smile is painted · things `toast goggles ropecoil brush chess kingw kingb knightw pawnw basketb saddle camst`.

## The long way behind the red door (film `wait`, 2026-12-28)
![places](library/place_wait.jpg)

Places in `engine/waitland.py`: `orbit` a space station, the earth in the window · `pickles` Walter's kitchen, jars up to the ceiling · `floe` the penguins' ice · `crater` a ledge inside a volcano. New moods: `snowstop` `'storm'` (all lamps out), `study` `'cold'` (a house that has forgotten somebody).

People in `extras.py`: `rosie` (the girl in the yellow hat: Grandma as a child; `rosie1` has given one mitten away), `lampboy` (Grandpa as a boy), `walter`, `astro`. Hair `boycap helmet`; `gloved=(0,1)` puts mittens on hands.

Things in `engine/waitkit.py`: `pjar pjaro plid` (pickle jar, open jar, lid) `bell tin mitten apple popc` (popcorn) `flamingo flipper goggleh` (goggles in the hand, loose strap) `scarfh` (a scarf that hangs over a hand) `hammer driver_ screwbox saltp bowls souppot pancake gframe nail coats holedoor drift snowbit sandp tearb`. Live: `lookout(at,k)` the red door in his room with any place behind it · `jars()` · `pengu()` · `train(x(q))` a steam train with light and steam · `Line(x)` a place on the moving engine for somebody to stand · `prints()` footprints · `blow()` a blizzard · `onfeet()`. Cameras for all these places: `wait/kit.py`.

## From `hear/` (animals that talk, 2026-12-28)
![places](library/place_hear.jpg)
Places (`engine/hearland.py`, set / moods): `foyer` front hall with stairs, coats, clock and a door that really opens (`hdoor_(a)`; day lamp night storm) · `river` path, stone bridge, old water mill, meadow (day gold) · `flood` the same under water, bridge broken, `floodx` without the mill (storm; `millfall_()` lets it fall) · `loft` straw under the mill's roof (storm) · `zoo` penguins, camels, gate (day) · `townn` the market street at night (night storm).
Animals that act (`engine/animals.py`), in `livefx=`: `dog_('biscuit'|'luna'|'pup0-4'|'stray0-5',(x,y),r,pose='stand sit lie sleep walk run swim',look=,talk=(q0,q1),f='calm sad happy proud sly shocked tired angry shy love',to=,lid=)`, `cat_('madam'|'ginger',…)`, `bird_('pigeon0-3'|'crow'|'sparrow',…,pose='stand fly')`, `cow_('cow0-5',…)`, `rat_`, `fish_(at,z)` (Gerald in his bowl), `flock(centre,n,'pigeon'|'crow')`. r: 0 looks east, -pi/2 to the camera in the south. A camera `K(2.7,(x,y,z),…)` near an animal's head finds the head itself (`sh_` in `hear/kit.py`).
People: `mia` (Mia, brown hair, coral sweater). Things (`engine/hearkit.py`): `dbowl dbowle` (BISCUIT's bowl, full, empty) `rball` red ball `hnote` notebook with hearts `keysr teeth juice tissue dquilt cwall` (garden wall) `bigstraw slipr plank`; live: `wire_ drops_ flash_` (lightning) `hearts_ pups_` (puppies in a hoodie) `broken_`.

### Built for `drop/` (gravity stops for ten minutes)
![drop](library/place_drop.jpg)

Places (`engine/dropland.py`, set / moods): `square` the town square: fountain, town hall with a clock tower whose clock shows the shot's `clock=`, open bell tower (put `towbell` at (0,34.4,41.4)), café, stand, benches (day gold storm) · `lostroom` the lost property office with counter and shelves (day) · `skytown` the whole town seen from above, between clouds (gold storm) · `incloud` inside a thunder cloud (storm).
People: `dadup` (father after a year in the sky, full beard), `bride groom bellm` (`dropkit.py`).
Things (`engine/dropkit.py`): umbrellas `umb0`-`umb8`, `umbd` (yellow with a duck), `umbr` (big red) · `flowerbig` / `flowerall` 411 umbrellas sewn together, with / without the hole (`flower_(at,hole,s,open_)`) · `pplane` paper plane · `onemore lastone` its letter · `pianog` grand piano · `matt sofab ktable` · `sock0-5 hat0-5` · `rodf bflynet boot soupball knot sheetb scarfpile towbell string1`.
Live: `F0(at,z,rot,f,dz=,roll=,pitch=)` **somebody who floats** · `tumble_([(thing,x,y,z,s)],up=,fall=,g=,spin=)` things that float or fall · `rainstop_` rain that stands in the air · `scarf_([points],w,sag,n)` a scarf from hand to hand (a point may be `('boy',(x,y,z))` or a function of q) · `belt_('boy',z,knots=)` its knots round the waist · `umbrellas_ fly_ string_`.

## Added 2026-12-29
- **Mixed faces** (`engine/feel.py`): `f='<feeling>.<0-9> ...'`, 30 names in `feel.NAMED`; picture: `library/faces_mixed.jpg`.
- `pups_(n=5)` + `p=CARRY`: whole puppies in both arms; dog pose `held`.

## Added with `speed/` (2026-12-29), picture: `library/speed.jpg`
- Places (`engine/speedland.py`): `sportday` (start x=-44, finish x=52, lanes `LANES`), `rails` (track y=0, road y=-17, station x=112; day, gold).
- Things (`engine/speedkit.py`): `express_(x or f(q,t), n=)` red express train, `sbus_(x or f)` detailed school bus, `giftw` gift box, `sflag` starter's flag, `medalc` / `medalb` chocolate medal, `tape_` finish ribbon (`cut=`).
- **Speed**: `bolt_([points], q0, dur, who=, hide=)` somebody becomes a streak of light, `orbit_(…)` laps round something that moves, `wind_`, `sparks_`, `footfire_` burning shoes, `skid_`; `wake_`, `glow_` in `speed/kit.py`.
- **The speed watch**: `on=['watch'], spd='s500'` or `[(q,'s500'),(q,'s20k')]` (names in `SPD`, any `(number, share of the dial)`); insert camera `WI()`, finger at the crown `TURN()` in `speed/shots.py`.
- People: `run0`-`run4`, runners in coloured shirts.

## Built for `blink` (2026-12-30)
Places (`engine/blinkland.py`): `mars` (day, gold = the sun goes down blue), `rings` (Saturn), `astra` (the far planet), `seabed`, `homef` (`home` eight years later).
People: `sisb` (the sister at 13), `sisk` (the sister in her socks), `mumo` / `dado` (the parents eight years older).
Things (`engine/blinkkit.py`): `draw0-5` (a child's drawings), `drawback`, `dbox`, `crayon`, `slice`, `gflower`, `dtue` / `dwed`, `ycup`, `bcup`, `soupb`; live: `pop_`, `gone_`, `moth_`, `chum_` (small creature), `whale_`, `dome_` (glass bell), `steam_`, `fireflies_`, `bubbles_`, `fishes_`, `drawings_`.

## Built for `dark` (2026-12-31)
Places (`engine/darkland.py`): `elm` (moods day gold night | snow out1 out2 dark dim dawn = with snow), `lampr` (white yellow orange dawn), `gymn` (stove dawn), `hill` (lit dark dawn), `pond`, `sunsp` (on off), `dend` (star day gold dawn). `snowed(W)` / `setsnow(W,k)`: snow for any place.
People (`engine/darkkit.py`): `ned` (old man with the lamp), `ada` / `adag` (his daughter, now / eleven years ago), `busman`, `pilota`, `fisha-d` (oilskins), `grump`, `sunman`, `sci0-2` (white coats), `coat0-13`, `wee0-9` (winter clothes), `boyw` `sisw` `mumw` `dadw` (scarves).
Things: `sbike` with `bike_(at,rot,rps)` and `pedal=rps` in the cast, `wire_`, `hat_(who)`, `breath_(who)`, `photo_(k)`, `valise`, `lorry_` (truck with firewood and lights), `rooster_`, `bflowers_`, `ray_` (light on its way to the earth), `lampstar_`, `chute_`; in `dark/kit.py`: `curtain_`, `alarm_`, `sundisc_`, `DMOON`, `COVUP` (blanket over the head).

## Built for `toast` and `pizza` (2026-12-31)
Dragons (`engine/dragon.py`): `drg_(who,at,rot,s=,age=0..3,pose=sit|stand|walk|lie|fly,look,f,lid,jaw,wing,wear,col=collar,hc=head place,key=)` for `toast`, `biscuit_`, `tiny0-2`; `flame_`; `Flier(path,size,age,...)` with `.fx`, `.on(x,y,z)`, `.rider(...)`.
Places (`engine/dragonland.py`): `ruin` (day night grey), `bath`, `gorge` (storm), `flat` (night dawn), `abovn` (night gold day). (`engine/pizzaland.py`): `pizzeria` (day sky storm gold), `gallery`.
People (`engine/toastkit.py`): inspector `insp` `insph` `inspp`, `smile` `smiles`, `goon0-3`, `vet` `vets`, `bad` (neighbour), `prof` `profs`, `soot0-5`, `swim0-11`, `guardl`, `boyn` `boyp` `boyso` `sisn` `sisp` `mumc`. (`engine/pizzakit.py`): `bruno` (the boss), `boyc` (apron), `healt`, `marg`, `arth`, `cop0-1`, `heliman`, `repo`, `rob0-1`, `keeper`, `plady`, `bride`, `groom`, `climb`, `momd` (mother outside).
Things (`toastkit`): pram, bread `brd0-1`, `biscuit`-cookie, cage `cageb`, poster, notebooks `nbook0-7`, `stampn`, `toaster2`, `tstand`, live `egg_ cwings_ flip_ sneeze_ bolt_l inked_ rainfall_ moon_ busm_ beamsearch_`. (`pizzakit`): `pza pzh pbox pboxo peel bowlb recp tick12 cardh card10 megap micp polcar statu warch npkp hab0-5 gmedal forkb mtruck bpack capx housex`, live `dough_` (grows, looks, eats), `Shop(path,...)` (the flying shop: `.fx`, `.on(x,y,z)`), `heli_ cheese_ flour_ chutes_ coins_ pige_` (the pigeon).
Sound (`studio/tunekit.py`): `theme()` + `tune oom groove tip spy run_ ost drums roll pad gliss drops stab tada wah lift`, and about sixty noises: a dragon of any size (`roar purr chirp_ sneeze flaps stomp chomp burp snore`), `crash splashy skid thunder rainy cheer gasp whistle_down boing quack coo phone engine` ... A new film only needs its own melody and the times.


## Built for `dino` (2027-01-01): things with real materials
**Materials (`engine/tiles.py`, `engine/mats.py`)**: every colour of a thing can have a material: `new('name','#C43A30','worn')`. Kinds: wood woodv plank plankv paint worn car steel chrome cast rust rubber plastic leather cloth canvas velvet card brick stone plaster concrete bone marble terr paper gold glass clay. They are laid on by the renderer from three sides (no uv needed), with relief, shine, worn edges. `from mats import *` last in the kit: the old things get them as well.
The T-Rex (`engine/rex.py`): `rex_('rex',at,r,s=,age=0..1,pose=stand|walk|run|sit|lie|sleep|bow|beg,tong=,jaw=,bite=[(thing,size,(dx,dy,dz),(rx,ry,rz))],wear=[...],roll=)`; painted skin in textures; `INF[key]` = where his head and back are.
Places (`engine/dinoland.py`): `licence` (an old office with a counter), `musea` (museum hall with the skeleton 36 long, gallery, skylight; night day), `musfront` (its front; night dusk), `ring` (dog show on a lawn; day gold). `solid(grids,M,mats)` puts a live thing into the photograph of a place.
People: `clerk`, `bone` `bonem` `boney` (the professor old, in the middle, young), `ngd` (night guard), `mailm`, `burg`, `judge`, `teaman`, `docx`, `flatn`, `tour0-5`, `fatherg` (Dad with glasses), `icem`. Dogs: `tank` (the smallest dog of the world).
Things (`engine/dinokit.py`): doghouse bowlx ballx toothx eggx eggc stampx padx bellx mother mbase form0-10 formd clip0-10 `clock_` (a wall clock with a ticking hand) canx cano vacx duckx digger diggb mailvan(bitten) mailvang dresser rockb mailb sofax skiffb thtree tree0 cagetr cagedr podium brush1-2 washgate vasey pedst knight mammoth mleaf (bronze door) tlight0-1 bedx rosette torchx mugx needlex tbrush licx lampy_. `bitten(grids,...)` takes a bite out of anything. In `dino/kit.py`: a real bicycle (`bikex`, `BIKEF`, `BIKER`), barrow, costume of boxes, leash, `NOTESF` (a tune to be seen), `BALLFLY`, `VASE`, `KNFALL`, `TORCHB`, wear: `hatw duckw foamw bushw capw shadew earsw sockw letterw`.
**Drafts of a whole film in colour in about ten minutes**: push `go/look.txt` (film, shots, q) -> branch `looks` with sheets and `fails.txt`.
