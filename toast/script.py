"""We NEVER Had a Dragon. The LYING NARRATOR, second film. An old inspector with a notebook sits in the burnt living room; the brother and his little sister sit on what is left of the sofa and deny everything. 8 minutes and a bit (owner, 2026-12-31: 8-10 minutes, 1080p). id | words with directions | picture.
The machine of this story: everything he says is NOT true, so when it gets beautiful or sad, the same little word 'not' tells the truth ("It was NOT the best night of my life").
The title turns: 'We never had a dragon' is what he once shouted at Toast himself, to make him fly away and be safe.
Second turn: the inspector had one too (Biscuit). For forty years he has written NO DRAGON for hundreds of children.
At g01 voice and picture agree for the first time: nothing comes. That is why it hurts.
Toast: burnt orange, cream belly, wings that are too small, eyes like the hero's; four sizes: kitten, cow, house, hill."""
import re
LANG='en'
SAY_='''a01|[cheerful, much too fast] No, sir! We NEVER had a dragon!|Two children smile on a smoking sofa. The camera goes back: the wall behind them has a hole in the exact shape of a dragon, wings and all.
a02|[innocent, quick] And his name was definitely NOT Toast.|The sister pushes a collar as big as a tractor tyre behind the sofa. The tag swings: TOAST.
a03|[as a dry old inspector] And what is THAT? [much too fast] That's our new pool!|A footprint in the garden, five metres long, full of water. The sister is already swimming in it.
a04|[excited, conspiratorial] He wrote everything down. So listen! This is what did NOT happen!|The pencil. The old man's eye over the notebook. The hole in the wall becomes the way into the story.
b01|[lively, fast] In spring, I did NOT find an egg!|He runs down the street with a pram. In it an egg as big as a washing machine, glowing.
b02|[casual] It was a rock. A normal, boring rock.|The rock hums. The rock snores. A duck sits on it and gets bounced off.
b03|[innocent] And we kept it somewhere nice and cool.|The oven, light on. Two faces behind the glass. A crack.
b04|[amazed, warm] And NOTHING looked at me, with the biggest eyes in the world.|A wet little head with a piece of shell as a hat. They look at each other for a long time.
b05|[quick] He did not sneeze.|He sneezes. The boy's eyebrows are gone.
b06|[amused] And nothing made us breakfast.|One small flame along a slice of bread: perfect. Brother and sister look at each other: that's his name.
b12|[as the mother, from far away] What's burning?! [both, innocent] The sun!|Three heads look out from behind the kitchen table; the smallest one is smoking.
b07|[reasonable] My sister said: we can't keep him. And I said the same!|They hold him from both sides and will not let go. She has already knitted a collar.
b08|[as the mother, slowly] What... is that? [much too fast] A cat! [as the mother] It has WINGS! [much too fast] It's a FAST cat!|Paper ears, whiskers of drinking straws. He tries to say meow. The curtain burns.
b10|[quick] The doctor said, he's a very healthy cat. [as a nervous doctor] Say... aaah? [too casual] And the doctor is fine.|A lamp, a tongue, a flash. The doctor, smoke all round him, ash on his nose, no eyebrows; the stethoscope drips.
b09|[as the mother, tired] Fine. But he sleeps outside! [sweet] So he slept outside.|Night. The bed: brother, sister, dragon in the middle, all three snore. A smoke ring.
c01|[quick, casual] He only grew a little.|The same door frame with pencil marks: kitten, dog, cow, then only a knee.
c02|[fast] We gave him normal cat food.|One tin. A shopping trolley. A truck that tips.
c03|[proud] And he did NOT have a job.|A stand on the pavement: TOAST 1 DOLLAR. One breath, forty sandwiches. The queue goes round the corner.
c09|[proud] He could fly right away!|The garage roof. He jumps. The washing line. Again: a birthday cake. Again: the duck pond. The duck is not amused.
c10|[warm, quick] And I never showed him how.|The boy on the roof with cardboard wings: like this! He jumps. Something catches him by the hood, one hand above the grass.
c11|[boasting] And he was never afraid of ANYTHING!|As big as a cow he hides behind the little sister. In front of her: the duck.
c04|[fast, building up] He did not eat my homework! Or my desk! Or the school BUS!|Bite. Bite. The bell of the bus rings in his belly; the driver waves out between the teeth.
c05|[amused] And my teacher noticed nothing. [as a confused teacher] You're... new here, aren't you?|Last row: a dragon in a school tie, knees at his ears, a very small pencil. The teacher's hair smokes.
c12|[proud] And our class photo turned out really nice!|Twenty-five children and a teacher, ash on their noses, no eyebrows, hair on end, big smiles. In the last row the tip of a wing.
c06|[cheerful] The swimming pool was only a LITTLE bit warm.|He jumps in. Forty people sit in soup up to their necks; the lifeguard throws in a carrot.
c07|[as an angry neighbour, shouting] Something ate my CAR! [sweet] Maybe it was the wind.|Behind the fence somebody burps. A steering wheel rolls into the picture.
c08|[quieter, simple] And one day, when nobody wanted to sit with me... nobody came.|Rain, a bus stop, the boy alone on the bench. Then it stops raining, only on him: a wing as big as a roof.
d01|[proud, quick] And at night, we were ALWAYS in bed.|True: the bed is tied to his back with washing lines. He opens his wings.
d02|[thrilled, loud] We did NOT fly over the ocean! We did NOT race the lightning! [laughing] We did NOT steal a cloud!|The biggest pictures of the film: the moon in the sea; a storm that they outrun; the sister with a piece of cloud in a jam jar.
d10|[proud] And my little sister was scared to death. [as the tiny girl, wild with joy] FASTER!|She stands on his head, arms wide, held by nothing but one of his fins.
d03|[playful] And we did not wave at the astronauts.|A window in space. An astronaut with a floating sandwich. A bed goes by, two children wave. He looks at his sandwich.
d04|[warm, full of wonder] And it was NOT... the best night of my life.|The three on a cloud, the whole world asleep below. He leans against the warm neck.
d05|[soft, warm] And I never promised him anything.|A small finger round a very big claw: a promise.
d06|[tense, fast] And then there was the storm. And the old bridge broke. And on the bridge, was the school BUS.|Rain, lightning, a river far below. The bus hangs over the edge, its lights go up and down.
d07|[urgent] My teacher was in it! The neighbor! Half of my street!|Faces behind wet glass. A child's hand on the window.
d08|[breathless] And nobody came. [building up] Nobody came FAST! Nobody held forty people up in the air! [warm] And nobody put them down. Very, very gently.|The cable breaks. The bus falls. Two claws close round it. Wings as wide as the river. A field, a small bump.
d09|[quiet, amazed] And they all saw him. And nobody said a word.|They stand in the rain and look up. The neighbour takes off his hat. Toast gives him back the steering wheel.
e01|[tense, fast] And nobody had a phone. NOBODY!|One phone. Ten phones. Every screen in the shop window: a dark shape in front of the lightning.
e02|[dark, fast] The next morning, some very FRIENDLY men came.|Black trucks, nets, a cage as big as a church.
e03|[uneasy] Their boss was Mister Smile. And he had the nicest smile in the world.|Golden teeth. He steps on a flower and does not notice.
e04|[tense] He only wanted to look at him.|On the side of the cage a poster: a dragon in chains. TICKETS 40 DOLLARS. TWO SHOWS A DAY.
e05|[as a smiling cold man] Have you seen a dragon, little girl? [as a tiny innocent girl] What's a dragon?|Behind her a tail as thick as a tree wags. She steps on it.
e06|[breathless, very fast] And we hid him REALLY well!|He sits in the garden with lamps in his horns: a Christmas tree. In June.
e07|[fast, building up] On Tuesday, he was a hill! On Wednesday, he was a bouncy castle! [laughing] On Thursday, he was my GRANDMOTHER!|A hill with a flag that breathes. Children jump on his belly. A headscarf, glasses, knitting: Mister Smile drinks tea with her.
e10|[sweet] And my sister was very polite to him.|Under the table she ties his shoelaces together. He gets up. The footprint pool.
e08|[too casual] And Mister Smile noticed nothing.|His tea boils by itself. On the carpet lies one orange scale. He puts it into his pocket. He smiles.
e11|[tense] And Mister Smile had a machine. It could smell a dragon through ten walls! [quick, proud] We had Grandpa's socks.|A thing on wheels with a nose of brass. It sniffs. It turns green. It falls over.
e09|[as a smiling cold man, low] Tomorrow, we open every door.|All his men turn on their lamps at once.
f01|[quiet, tense] And Toast would never leave us. NEVER.|Night. The giant head sleeps in the hole where the window was, one claw round their bed.
f02|[urgent, close] Keep him, and they take him. Or make him go. [direct] What would YOU do?|The boy looks at the lights of the trucks, then at the sleeping face.
g01|[quiet, shaking] I took him up the hill. I said: fly! [small, sad laugh] He thought it was a game.|He brings the boy a stick. It is a tree. He wags.
g02|[voice breaking] I said: go home! And he lay down. Right next to me.|He curls up round the boy and closes his eyes.
g03|[shouting, voice breaking] GO AWAY! I don't WANT you!|The tail stops.
g04|[screaming, crying] We NEVER HAD A DRAGON!|The fins go down. In the two big eyes stands a very small boy in a blue hoodie. (the title)
g05|[very small, flat] And I did not cry.|The wind of two wings lies down in the grass. He stands there with the tree. The sister takes his hand.
g06|[flat, tired] In the morning, they opened every door. They found nothing. [very quiet] We won.|Boots, lamps, open cupboards. The two children stand in the hole that has the shape of a dragon.
h01|[tight, brave] So no, sir. We never had a dragon.|The burnt living room. It is very quiet. The pencil has stopped.
h02|[slow, simple] The old man closed his notebook. He looked at the hole. He looked at me. [as a dry old inspector, gently] Good. [softly] Me neither.|He takes off his hat.
h07|[as the old inspector, very gently] And what did he like to eat? This... cat? [small] Toast. [as the old inspector, softly] Hm. Mine liked biscuits.|The two look at each other. A smile that is forty years old.
h03|[as the old inspector, warm, trembling] And his name was not Biscuit.|An old photograph with soft corners: a boy in short trousers, and behind him, much too big for the picture, a blue knee with scales.
h04|[as the old inspector, smiling, sad] He was not blue. He was not afraid of thunder. And I never sent him away, on a hill.|Old colours: a blue dragon under a much too small bed in a storm; a boy who pats his nose; the same hill, the same shout.
h05|[amazed, building up] FORTY years! House after house! And he always writes the same two words! NO! DRAGON!|The notebook runs through his thumb: every page NO DRAGON, and in every corner a small drawing: a green one, a fat one, one with glasses. Hundreds.
h06|[hopeful, quick] Do they come back? [as the old inspector, smiling] Leave the window open.|He puts on his hat, steps out through the dragon, and waves at the sister in the pool.
i01|[simple, honest] The first night, nothing came. The second night, nothing came.|And nothing comes. The curtain. The boy asleep on the windowsill.
i02|[simple] I put out a slice of bread, every evening. And every morning, it was still bread.|Evening, morning, evening, morning: the slice, white and cold. Rain on it.
i10|[flat] And my mother bought a toaster. [very small] It's a good toaster.|Pling. Two perfect slices. Nobody at the table takes one.
i08|[matter of fact] My mother never looked out of the window. Not once.|Night. She stands in the garden in her coat, with a tin of cat food, and looks up.
i09|[amused, warm] And the neighbor did NOT put his new car in the street. With a ribbon on it.|A small new car with a big red ribbon. The neighbour behind the curtain.
i03|[as a tiny sad girl] Did he forget us? [small, lying badly] Who?|Both look at the sky.
i04|[slow, wonder growing] And on the eighth morning... [thrilled] there was NO toast on my window!|A slice of toast. Perfect. It still steams.
i05|[shouting with joy] And there was NOBODY on the roof! [laughing] And he was NOT any bigger!|He leans out and looks up. The whole roof opens one eye. The camera goes back, and back, and back: the street lies in his arm.
i06|[laughing, crying] And I did NOT miss him!|He runs along a neck like along a road and throws himself round a nose as big as a car.
i07|[laughing, happy] And he did NOT bring three little ones!|Three small heads over the gutter. One sneezes. There go the eyebrows.
j01|[sudden, tense] But Mister Smile was waiting.|A hundred lamps go on. The biggest cage in the world.
j02|[as the cold man, screaming in triumph] I KNEW it! THAT! Is! A DRAGON!|His finger points up, and up, and up. The whole street stands in pyjamas at the garden gates.
j03|[slow, tense] And it was very quiet. And my mother looked up, at forty tons of fire and teeth. [as the mother, calmly] That's our cat.|She crosses her arms.
j04|[as the angry neighbour, shouting] What car? I never HAD a car! [as the confused teacher] And that's my best student!|One after the other steps forward: the neighbour with his steering wheel, the teacher with smoking hair, the lifeguard with a carrot.
j05|[thrilled, building up] The whole street! EVERYBODY lied! [warm] It was the most beautiful thing I never saw.|They stand in one line in front of him, arms crossed: very small people before a very big dragon.
j06|[as the dry old inspector] And I say... NO! DRAGON!|He is suddenly there, opens his notebook and stamps the words on Mister Smile's forehead.
j07|[amused] And then somebody sneezed. [sweet] Maybe it was the wind.|One of the little ones. Mister Smile stands there in his underwear, smoking, without eyebrows, without a smile.
k01|[warm] And the old man? He did not find anything on HIS window, either.|A small flat, a man of seventy in pyjamas. On the windowsill: one biscuit, burnt black. He puts his hand over his mouth. Outside something blue breathes.
k02|[fast, very confident] So if anybody asks: you saw NOTHING! No egg, no wings, no dragon!|Every neighbour smiles and shakes his head. Out of every house hangs a different tail.
k03|[playful, whispering] Write it in the comments: I saw nothing.|The bed flies past the moon, the two wave at us. The picture begins to smoke at one corner.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; assert all(len(r)==3 for r in R); SAY={r[0]:r[1] for r in R}; PIC={r[0]:r[2] for r in R}; plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in SAY.items()]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('a','bcd','efg','hijk')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__':
    w=sum(len(l['tx'].split()) for l in L); n=sum(len(re.sub('[^a-zA-Z0-9]','',l['tx'])) for l in L); print(len(L),'lines',w,'words',n,'letters: voice about',round(n/10.6),'s; credits by part:',{p:round(sum(len(SAY[i])+2 for i in SAY if i[0] in p)*.44) for p in PARTS})
