# The cast

![everyone](library/family.jpg)

These 13 people come from the owner's own model sheets (`sheets/`). **From episode 2 on, use only them** (plus the places and things in [LIBRARY.md](LIBRARY.md)). The older people of episode 1 (`hero kab mom gud dev sam ria zoya`) stay as they are for that story.

**Since 2026-12-28 everybody has the new body**: clothes close to the body, arms laid on from above, legs like tubes under the hem, a ball with three rod-like fingers and a thumb for a hand (from close by a soft hand with nails), small shoes. Mother, Father, Grandma and Grandpa have new clothes (red sweater, green sweater, violet cardigan, brown cardigan; all with trousers). The sheets below still show the older clothes until `engine/model_sheet.py` has been run again. How to move them: `beat=` in `CLAUDE.md`.

## How to use them in `shots.py`
```python
cast=dict(rocker=dict(at=(2,0), rot=.3, b='stand', k=[], pose='rockout'))   # a pose from the sheets, with its things
cast=dict(mother=dict(at=(0,0), rot=0, b='stand', k=[(.4,.3,'f:worried')], f='warm', g='chin'))   # own mix: expression f, gesture g, changes k
```
- `pose`: a name from the lists below. Anybody can use anybody's pose (`boy` with `pose='kick'`). `f` beside it changes only the face. `empty=1` leaves its things out.
- `hold=[('bottle','R',(0,-.1,.4),(-20,0,0),1.)]`: any thing in hand `L` or `R` (as seen from the front), on the body `B` or on the floor `F`: (thing, where, offset, turn in degrees, size).
- `on` / `off`: `shades`, `phones`, `neckphones`, `glass`, `nopack`.
- `mv='walk'` or `'run'` with `v=(x,y)`, `say=<line>`, `k=` work for everyone. All old gestures `g:` fit every body by themselves.
- Bodies differ: to put a hand exactly somewhere, look at a still first.
- After a change to a person: `python engine/model_sheet.py <name>` redraws their sheet (`engine/family.py` the group photo); compare it with the owner's in `sheets/`.

## All expressions (work on every face)
`neutral`, `smile`, `warm`, `gentle`, `wise`, `happy`, `friendly`, `excited`, `hyped`, `laughing`, `cheering`, `giggling`, `chuckling`, `singing`, `loving`, `proud`, `content`, `wink`, `playful`, `teasing`, `shocked`, `surprised`, `startled`, `amazed`, `scared`, `nervous`, `panicked`, `worried`, `confused`, `curious`, `thinking`, `thoughtful`, `crying`, `tearful`, `sad`, `nostalgic`, `tired`, `sleepy`, `asleep`, `bored`, `angry`, `furious`, `stern`, `serious`, `grumpy`, `determined`, `focused`, `concentrating`, `competitive`, `tongueout`, `smirk`, `smug`, `unimpressed`, `confident`, `mischievous`, `shy`, `cool`, `blushing`, `embarrassed`, `pouting`, `rocking`, `shout`, `giddy`, `dizzy`, `tasting`

## Things from the sheets
![things](library/things.jpg)

`football`, `duffel`, `guitar`, `guitarcase`, `amp`, `drums`, `drumstick`, `bottle`, `needle`, `basket`, `rockingchair`, `knitting`, `scarf`, `yarn`, `spatula`, `pan`, `cloche`, `spoon`, `pie`, `whisk`, `ladle`, `bowl`, `pot`, `skateboard`, `skateboard2`, `groceries`, `newspaper`, `cane`, `armchair`, `teddy`, `bunny`, `train`, `blocks`, `book`, `openbook`, `notepad`, `paper`, `bench`

## `boy`: Boy in Blue Hoodie (the hero)
Plain white ball head, no hair or ears. Blue hoodie with light blue strings and front pocket, dark navy joggers, blue and white sneakers.

- Owner's sheet: [boy_1_expanded_poses.webp](sheets/boy_1_expanded_poses.webp), [boy_2_turnaround.webp](sheets/boy_2_turnaround.webp), [boy_3_poses_expressions.webp](sheets/boy_3_poses_expressions.webp)
- Expressions on the sheet: `happy`, `shocked`, `crying`, `angry`, `blushing`, `excited`, `confused`, `laughing`, `thinking`, `tired`, `determined`, `scared`
- Poses: `running`, `jumping`, `sitting`, `pointing`, `waving`, `walking`, `thinking`, `tripping`, `celebrating`, `tired`, `armscrossed`, `stop`

![boy](library/cast_boy.jpg)

## `mother`: Mom (mother)
White hair to the chin that turns out at the ends, side parting, orange flower, yellow bow behind. Red sweater, blue skirt, red flat shoes. Gentle, warm; pink cheeks.

- Owner's sheet: [mother.webp](sheets/mother.webp)
- Expressions on the sheet: `warm`, `laughing`, `worried`, `surprised`, `loving`, `determined`, `tired`, `tearful`, `proud`
- Poses: `waving`, `groceries`, `cooking`, `walking`, `clapping`, `guiding`, `kneeling`

![mother](library/cast_mother.jpg)

## `father`: Dad (father)
Bald on top, grey hair round the back, grey brows, thick grey moustache, thin rectangular glasses, small nose. Olive cardigan over a cream shirt, dark slate trousers, brown leather shoes. A little belly.

- Owner's sheet: [father.webp](sheets/father.webp)
- Expressions on the sheet: `gentle`, `proud`, `surprised`, `stern`, `tired`, `happy`, `laughing`, `thoughtful`
- Poses: `hips`, `waving`, `newspaper`, `cooking`, `bellylaugh`, `walking`, `armscrossed`, `cheering`

![father](library/cast_father.jpg)

## `grandpa`: Grandpa (dada ji)
Like Dad but older: lighter hair, round glasses, wrinkles, stoops. Brown cardigan, tan waistcoat, cream shirt, dark brown trousers. Always near his wooden cane.

- Owner's sheet: [grandpa.webp](sheets/grandpa.webp)
- Expressions on the sheet: `wise`, `nostalgic`, `surprised`, `grumpy`, `proud`, `asleep`, `chuckling`
- Poses: `cane`, `leaning`, `waving`, `walking`, `armchair`, `story`, `lookback`

![grandpa](library/cast_grandpa.jpg)

## `grandma`: Grandma (dadi ji)
Grey hair parted in the middle, bun with a pin and a flower, round glasses, pink cheeks. Mauve blouse, lavender knitted shawl with fringe, plum skirt, brown slippers. Short and round. She knits.

- Owner's sheet: [grandma_and_chef.webp](sheets/grandma_and_chef.webp)
- Expressions on the sheet: `laughing`, `surprised`, `warm`, `sad`, `wise`, `stern`
- Poses: `needles`, `yarnwalk`, `knitting`, `joy`, `scarf`, `thanks`, `bowl`

![grandma](library/cast_grandma.jpg)

## `sister`: Little sister (chhoti behen)
Two white pigtails with red beads, red clip, fringe, big cheeks and lashes. White T-shirt, yellow dungarees with rolled ends, red sneakers. About half the hero's height; big head, tiny body.

- Owner's sheet: [sister.webp](sheets/sister.webp)
- Expressions on the sheet: `giggling`, `pouting`, `amazed`, `crying`, `sleepy`, `mischievous`, `laughing`, `blushing`
- Poses: `jump`, `skipping`, `waving`, `playing`, `dancing`, `running`, `teddy`, `tripped`

![sister](library/cast_sister.jpg)

## `best`: Best friend (boy) (best dost)
Green cap worn backwards with a yellow strap. Green college jacket with cream sleeves and a yellow B in front and behind, white T-shirt, blue jeans, green sneakers with yellow laces. Loud, playful.

- Owner's sheet: [best.webp](sheets/best.webp)
- Expressions on the sheet: `confident`, `hyped`, `shocked`, `teasing`, `confused`, `determined`, `laughing`, `smug`
- Poses: `fistbump`, `highfive`, `running`, `leaning`, `cheering`, `skating`, `giggling`

![best](library/cast_best.jpg)

## `close`: Close friend (girl) (close friend)
White hair with a fringe, long side locks and a high ponytail with a red band. Yellow hoodie, brown bag across the body, rolled blue jeans, red sneakers. Rides a purple skateboard.

- Owner's sheet: [close.webp](sheets/close.webp)
- Expressions on the sheet: `friendly`, `excited`, `competitive`, `blushing`, `surprised`, `playful`, `laughing`, `pouting`
- Poses: `board`, `carry`, `riding`, `ollie`, `walking`, `leaning`, `cheering`

![close](library/cast_close.jpg)

## `cool`: Cool friend (cool dost)
Orange ribbed beanie, sleepy eyes, half a smile. Open orange jacket over a white T-shirt, dark jeans with rips, orange sneakers. Sunglasses: `on=['shades']`.

- Owner's sheet: [cool.webp](sheets/cool.webp)
- Expressions on the sheet: `smirk`, `unimpressed`, `surprised`, `wink`, `serious`, `bored`, `cool`
- Poses: `pockets`, `walking`, `leaning`, `thumbsup`, `shades`, `armscrossed`, `skating`, `beanie`, `chilling`, `sup`

![cool](library/cast_cool.jpg)

## `nerd`: Nerdy friend (padhaku dost)
Thick dark square glasses. Purple sweater vest over a lilac shirt, dark trousers, brown shoes, dark purple backpack (`off`: write `on=['nopack']`), brown book.

- Owner's sheet: [nerd.webp](sheets/nerd.webp)
- Expressions on the sheet: `curious`, `happy`, `nervous`, `tongueout`, `embarrassed`, `content`, `thinking`, `startled`
- Poses: `book`, `reading`, `glasses`, `raisinghand`, `notes`, `startled`, `thinking`

![nerd](library/cast_nerd.jpg)

## `sporty`: Sporty girl (khiladi)
Teal headband, white ponytail high at the back. Teal tracksuit with white stripes and a zip, white shoes. Football always close.

- Owner's sheet: [sporty_and_rocker.webp](sheets/sporty_and_rocker.webp)
- Expressions on the sheet: `determined`, `cheering`, `tired`, `focused`, `laughing`, `competitive`
- Poses: `ballfoot`, `dribbling`, `kick`, `cheer`, `stretch`, `underarm`, `drink`, `drumming`

![sporty](library/cast_sporty.jpg)

## `rocker`: Musician boy (musician)
Three white flicks of hair in front. Black leather jacket, dusty purple T-shirt, charcoal jeans rolled up, black sneakers, headphones round the neck (`on=['phones']` puts them on). Red electric guitar.

- Owner's sheet: [sporty_and_rocker.webp](sheets/sporty_and_rocker.webp)
- Expressions on the sheet: `cool`, `rocking`, `surprised`, `shy`, `concentrating`, `singing`
- Poses: `playing`, `confident`, `rockout`, `onamp`, `carrying`, `leap`, `pockets`, `drink`

![rocker](library/cast_rocker.jpg)

## `chef`: Chef uncle (chef uncle)
Tall white chef hat, curled grey moustache, no glasses. White jacket with rolled sleeves, red neckerchief, white apron tied behind, slate trousers, brown shoes. Big, jolly.

- Owner's sheet: [grandma_and_chef.webp](sheets/grandma_and_chef.webp)
- Expressions on the sheet: `happy`, `furious`, `tasting`, `panicked`, `laughing`, `wink`
- Poses: `ready`, `frying`, `serving`, `tasting`, `pie`, `dancing`, `thumbsup`

![chef](library/cast_chef.jpg)

## Choices made while building
- Grandma's skin is white, as her palette says; in the drawing it is peach.
- The best friend's shoes have no brand mark.
- The sheets show the sister once in a skirt (dancing) and Mom and Dad once in an apron (cooking): they wear their usual clothes here.
- Marks drawn round a head on the sheets (hearts, lightning, question mark, light bulb, Zzz) are not built yet.
