"""Our Dog Is Definitely NOT a Dinosaur. The LYING NARRATOR, third film. The counter of the dog licence office: a form with ten questions, a clerk, a clock (16:50, they close at five), a professor with a cage. 8 minutes and a bit. id | words with directions |
The machine of this story: everything he says is a lie and the picture shows the truth. At question nine he says 'Okay. THAT was a lie.' and from there on voice and picture agree, until the last line, where the little word NOT is true again the other way round: 'And she did NOT throw it back.'
What is early funny and late useful: Rex plays dead so well ('I don't know who he learned it from': from his mother, the skeleton). The ice cream truck he ate still plays in his belly: it gives him away in the museum. The ball. Dad's lost glasses (in March; they come back at the end; he looks; he takes them off again).
The professor dug for the mother for thirty years. He alone knows exactly what Rex is. He tells the lie that saves him.
Rex: green, scales, a red collar with a bone; puppy in a sock drawer, then a door, then a house. Every night he carries his ball to the museum and waits for her to throw it."""
import re
LANG='en'
SAY_='''a01|[cheerful, much too fast] No, ma'am! Our dog is definitely NOT a dinosaur!|The boy beams over the counter. Behind him the whole window is one yellow eye. It blinks.
a02|[innocent, quick] He's just... big-boned!|Outside: Rex sits on a parked car. His tail wags: a street lamp falls.
a03|[as a dry old clerk] Ten questions. One wrong answer, and he goes to the museum.|The form with ten empty boxes. Beside her the professor, with a cage on wheels and a tape measure. The clock: ten to five.
a04|[excited] So I told her the truth! The WHOLE truth!|Behind his back: all fingers crossed. Rex outside crosses his claws too.
b01|[as the dry clerk] Name? [innocent, quick] Rex! It's short for... REXINGTON!|Her pen stops. The bone on the collar.
b02|[as the dry clerk] Where did you get him? [casual] In a shop! Like every dog!|The museum shop: a basket, 'ROCKS, 5 dollars'. One of them wobbles.
b03|[amused] He was half price! Because he was moving.|He carries the egg past the guard; it kicks.
b04|[amazed, warm] And three days later, in my sock drawer, there was a completely normal puppy!|The drawer. An egg cracks. A wet green head with a striped sock on it. They look at each other.
b08|[warm, lively] He was so TINY! He fit in my HOOD!|A green nose looks out of the blue hood, over his shoulder. Then the hood tears.
b05|[proud, fast] He brought the newspaper! On the FIRST day!|And the letterbox. And the garden gate, still on it.
b06|[lively] Dad said: no pets! But Dad lost his GLASSES in March. [as a tender father] Aww. Good boy!|Dad pats the wrong end.
b07|[cheerful, fast] And he was house-trained in ONE week! And I ALWAYS clean up after him!|A little bag. A wheelbarrow. A digger.
c01|[as the dry clerk] Breed? [innocent] Labrador! ...Mostly.|The door frame with pencil marks: Monday, Tuesday, Wednesday; the last one is on the ceiling.
c02|[casual] He only grew a LITTLE!|The dog house: he fits. He looks out. He wears it. It is a hat.
c03|[lively, fast] In April, he slept on my bed! In May, my bed slept on HIM!|Night: the bed with the sleeping boy rises and falls on a green back.
c04|[lively] Every morning, I take him for a walk! He does NOT take ME!|The leash is tight, the boy flies behind it like a kite.
c05|[excited] And he's scared of the vacuum cleaner! SEE? DOG!|The little round vacuum cleaner comes out of the door. A mountain with a tail hides behind a tree as thin as a pole.
c07|[cheerful, fast] And bath time? He LOVES bath time!|The car wash. Brushes, foam, a rubber duck. A man in the next car looks, and closes his window.
c06|[warm, lively] And when there's thunder, he sleeps under my bed. ALL of him.|Lightning. The whole house stands on his back, tilted.
d01|[as the dry clerk] What does he eat? [innocent] Dog food! One can a day!|The can is as big as a water tower; a crane puts it down. The opener is a chainsaw.
d02|[quick] And he NEVER begs at the table!|The roof of the kitchen is lifted. One huge head looks in. Dad gives it a pea.
d05|[innocent] And he only chews on his OWN toys!|In a neat row: a shoe, a sofa, a bicycle, a boat, the other half of a boat.
d03|[much too fast] And he did NOT eat the ice cream truck!|He hiccups. Out of his belly comes the song of the ice cream truck.
d04|[innocent] That's... his phone!|Everybody in the office listens to the song.
e01|[as the dry clerk] Any tricks? [thrilled, loud] ALL of them!|A sign with a list.
e02|[as a dog trainer, loud] SIT!|He sits. The street jumps.
e03|[lively] FETCH! I throw a stick, he brings me a stick!|A whole tree with a tree house. In it a man with a cup of tea.
e04|[amused] SHAKE! We're still working on that one.|The arm is too short. He tries the other one. In the end: one finger.
e05|[thrilled, fast] ROLL OVER! And he ALWAYS says sorry!|From above: a flat garden, a flat fence, a flat neighbor.
e06|[casual, a little slower] And play dead. He's REALLY good at that. I don't know who he learned it from.|He lies there, quite still, in the pose of a fossil.
e07|[lively] In July, he learned to SWIM! And NOBODY took a picture!|A lake. A long neck in the mist. Forty tourists, forty flashes.
e08|[amused] And for Halloween, he went as a DINOSAUR! [pause] He came second.|On the winners' steps: a very small boy in a very bad dinosaur costume is first. Rex claps; his hands do not meet.
f01|[as the dry clerk] Does he bite? [shocked] NEVER!|The mail van, with a piece missing in the shape of a mouth.
f02|[innocent] And the mailman just LOVES him!|The mailman runs.
f03|[cheerful, fast] By summer, we had the fastest mail in the COUNTRY!|The mailman rides on Rex; letters fly into every box.
f04|[proud] And he's a great guard dog! Nobody EVER broke in!|A burglar climbs in at the window. He lights his lamp. Teeth, teeth, teeth.
f05|[innocent] Well. ONE.|In the morning he sits in the dog house with a cup of cocoa and does not want to come out.
g01|[as the dry clerk] Good with other dogs? [proud] They all look UP to him!|All the dogs of the park in one tree. One chihuahua stays on the ground and barks. Rex climbs the tree too.
g05|[lively] And his best friend is called... TANK!|Tank is the chihuahua. He sleeps on Rex's nose and growls at the moon.
g02|[excited] And at the dog show, NOBODY noticed a thing!|He wears two floppy ears on a band. Nobody breathes.
g03|[as a nervous show announcer, loud] Best smile! Best tail! Best... EVERYTHING! Please don't eat me!|The judge gives him the ribbon on a very long pole.
g04|[as the dry clerk] And his shots? [quick] All done! Only the doctor cried.|The needle is a corkscrew. The doctor sits on the lamp.
h01|[as a proud professor, loud] NONSENSE! It's a DINOSAUR! What is THIS?! [innocent] ...A banana?|He holds a tooth as long as his arm.
h02|[as the dry clerk] Banana. Next question.|She writes it down. The clock: three minutes to five.
h03|[as a proud professor, fast] It has SCALES! [quick] Dry skin! [as the professor, louder] It has a TAIL! [quick] So do dogs! [as the professor, shouting] It is THIRTY FEET TALL! [innocent] He's standing UP!|Ping-pong: left, right, left, right; the clerk's head goes with it.
h04|[as the dry clerk] Does he bark? [nervous, quick] ...Sure! Rex! SPEAK!|He takes a breath. All the papers fly to the window.
h05|[amazed] And he said... WOOF!|Very small, very high. Under the window sill sits the chihuahua.
i01|[as the dry clerk] And where does he sleep?|For the first time he does not answer. He looks at the window.
i02|[honest, warm] In his dog house. All night. [pause] Okay. THAT was a lie.|The empty dog house in the moonlight, much too small. The ball is gone as well.
i03|[intrigued] Because every night, at ten, he got up. Very, VERY quietly.|A giant on tiptoe between the houses. Hiccup: the song! He holds his mouth shut with his foot.
i04|[intrigued] And every morning he was back. With dust on his nose.|White dust. The boy wipes it off and looks at his finger.
i05|[curious, fast] Maybe he had a secret job! Maybe he had a GIRLFRIEND!|Rex with a cap in front of a night club. Rex with flowers before a giraffe.
i06|[excited] So one night, I followed him.|Pyjamas, bicycle, a lamp. Far ahead a tail goes round the corner.
i09|[fast, excited] Past the park! Past my school! Past my BEDTIME!|The big shadow over the walls, the small bicycle behind it.
i07|[amazed] He didn't chase cats. He didn't dig. He knew EXACTLY where he was going.|The ball in his teeth, like an egg. He waits at the red light.
i08|[as a friendly old night guard] Evening, Rex.|The big door of the museum opens. He wipes his feet.
j01|[amazed, warm] And there she was.|Moonlight. Bones, higher than a house. The sign: MOTHER. Found with one egg.
j11|[amazed, warm] The sign said: MOTHER. Found with one egg.|The brass plate in the light of his lamp.
j12|[honest] One egg. ...Half price.|He looks at the sign. He looks at Rex. He remembers the basket in the shop.
j02|[honest, warm] He put his ball down. Right in front of her.|He pushes it a little closer with his nose.
j03|[warm] And he sat. Like a good boy.|He sits as straight as he can. His tail wags. The ball. Her empty eyes.
j04|[warm, trembling] He was waiting for her to throw it.|The tail wags slower.
j05|[as a friendly old night guard] Every night, kid. Since March.|The guard holds his cap.
j06|[warm] And then he played dead. Right next to her. Just like Mom.|He lies down in her pose, under her jaw.
j07|[honest] And I didn't know what to say. So I picked up the ball.|A small hand, a big ball with the marks of teeth.
j08|[thrilled, loud] And I THREW it!|He wakes. He looks at the ball. At the boy. At HER. He thinks that she did it.
j09|[amused, warm] And we broke NOTHING!|A vase. Another vase. A knight in armour.
j10|[intrigued] And somebody saw us.|On the gallery: the professor with a lamp.
k01|[as a proud professor] I SAW him! In MY museum! Mother and child! Behind glass! FOREVER!|The clock: one minute to five. He pulls the lever: the cage on the truck opens.
k02|[honest, warm] And nobody had to push him. He went in all by himself. He's a good boy.|He has to duck. He turns round twice, like a dog in a basket. The door falls shut.
k03|[as the dry clerk] Professor. You are the expert. Is this dog... a dinosaur?|Nobody breathes. The pen over the last box. The second hand.
k04|[honest, warm] And Rex put his ball down. Right in front of HIM.|It rolls between the bars and stops against a polished shoe.
k05|[warm, trembling] And he sat. And he waited.|The tail wags. Two big eyes.
k06|[warm] Thirty years, he had dug for her. Bone by bone. With a toothbrush.|The desert: he is young, then he has a beard, then it is white.
k07|[honest, warm] And in thirty years, nobody ever asked him to play.|His hand over the ball. It shakes.
k08|[as the old professor, moved] That... is a Labrador.|He holds the ball with both hands.
k09|[as the dry clerk] ...Mostly.|The stamp comes down. DOG.
k10|[thrilled, loud] And he THREW it!|The ball flies over the roofs. The cage has no door any more.
k11|[as the dry clerk] Last question. Any family?|The pen waits.
k12|[honest, warm] Yes, ma'am. LOTS.|Dad, the mailman, the guard, the burglar, the chihuahua, the professor: all around one big head.
l01|[lively] And Dad found his GLASSES!|Hiccup: the song, and the glasses fall out. He puts them on. He looks up. For a long time.
l02|[as a tender father, moved] ...Good boy.|He takes them off again.
l06|[as the dry clerk] Next year, bring a smaller dog.|She hands him the licence through the window; it is as small as a stamp on Rex's claw.
l03|[warm, lively] And there's a new sign at the museum.|DOGS ALLOWED. After ten.
l04|[warm] And every night, he still brings her his ball.|They sleep all three: the boy on Rex, Rex under her jaw.
l05|[innocent, smiling] And she did NOT throw it back.|The ball lies between her claws. It moves. It rolls, all alone, to his nose. One eye opens.
m01|[as the dry clerk] NEXT! [as a sweet little girl] This is our hamster!|The door. A mammoth, with a bow.'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; assert all(len(r)==3 for r in R); SAY={r[0]:r[1] for r in R}; PIC={r[0]:r[2] for r in R}; plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in SAY.items()]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('ab','cde','fgh','ijklm')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__':
    w=sum(len(l['tx'].split()) for l in L); n=sum(len(re.sub('[^a-zA-Z0-9]','',l['tx'])) for l in L); print(len(L),'lines',w,'words',n,'letters: voice about',round(n/10.6),'s; credits by part:',{p:round(sum(len(SAY[i])+2 for i in SAY if i[0] in p)*.44) for p in PARTS})
