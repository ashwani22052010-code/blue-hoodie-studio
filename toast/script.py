"""We NEVER Had a Dragon. The LYING NARRATOR, second film. An old inspector with a notebook sits in the burnt living room; the brother and his little sister sit on what is left of the sofa and deny everything. About 4 minutes. id | words with directions | picture.
The machine of this story: everything he says is NOT true, so when it gets beautiful or sad, the same little word 'not' tells the truth ("It was NOT the best night of my life").
The title turns: 'We never had a dragon' is what he once shouted at Toast himself, to make him fly away and be safe.
Second turn: the inspector had one too (Biscuit). For forty years he has written NO DRAGON for hundreds of children.
At g01 voice and picture agree for the first time: nothing comes. That is why it hurts.
Toast: burnt orange, cream belly, wings that are too small, eyes like the hero's; four sizes: kitten, cow, house, hill."""
import re
LANG='en'
SAY_='''
a01|[cheerful, much too fast] No, sir! We NEVER had a dragon!|Two children smile on a smoking sofa. The camera goes back: the wall behind them has a hole in the exact shape of a dragon, wings and all.
a02|[innocent, quick] And his name was definitely NOT Toast.|The sister pushes a collar as big as a tractor tyre behind the sofa. The tag swings: TOAST.
a03|[as a dry old inspector] And what is THAT? [much too fast] That's our new pool!|A footprint in the garden, five metres long, full of water. The sister is already swimming in it.
a04|[excited, conspiratorial] He wrote everything down. So listen! This is what did NOT happen!|The pencil. The old man's eye over the notebook. The hole in the wall becomes the way into the story.
b01|[lively, fast] In spring, I did NOT find an egg!|He runs down the street with a pram. In it an egg as big as a washing machine, glowing.
b02|[innocent] We kept it somewhere nice and cool.|The oven, 400 degrees, light on. Two faces behind the glass. A crack.
b03|[amazed, warm] And NOTHING looked at me, with the biggest eyes in the world.|A wet little head with a piece of shell as a hat. They look at each other. He sneezes: the boy's eyebrows are gone.
b04|[amused] Nothing made us breakfast.|One small flame along a slice of bread: perfect. The two children look at each other: that's his name.
b05|[as the mother, slowly] What... is that? [much too fast] A cat! [as the mother] It has WINGS! [much too fast] It's a FAST cat!|Paper ears, whiskers of drinking straws. He tries to say meow. The curtain burns.
c01|[quick, casual] He only grew a little.|The same door frame with pencil marks: kitten, dog, cow, then only a knee.
c02|[fast, building up] He did not eat my homework! Or my desk! Or the school BUS!|Bite. Bite. The bell of the bus rings in his belly; the driver looks out between the teeth and waves.
c03|[cheerful] The swimming pool was only a LITTLE bit warm.|He jumps in. Forty people sit in soup up to their necks; the lifeguard throws in a carrot.
c04|[as an angry neighbour, shouting] Something ate my CAR! [sweet] Maybe it was the wind.|Behind the fence somebody burps. A steering wheel rolls into the picture.
c05|[proud, quick] And at night, we were ALWAYS in bed.|True: the bed is tied to his back with washing lines. He opens his wings.
c06|[thrilled, loud] We did NOT fly over the ocean! We did NOT race the lightning! [laughing] We did NOT steal a cloud!|The biggest pictures of the film: the roof, the harbour, the moon in the sea; a storm that they outrun; the sister with a piece of cloud in a jam jar.
c07|[warm, full of wonder] And it was NOT... the best night of my life.|The three on a cloud, the whole world asleep below. He leans against the warm neck.
d01|[tense, fast] And nobody saw us. NOBODY!|A phone. Ten phones. Every screen in the shop window: a dark shape in front of the moon.
d02|[dark, fast] The next morning, some very FRIENDLY men came.|Black trucks, nets, a cage as big as a church. One of them smiles with too many teeth.
d03|[tense] They only wanted to look at him.|On the side of the cage a poster: a dragon in chains. TICKETS 40 DOLLARS. TWO SHOWS A DAY.
d04|[breathless, very fast] And we hid him REALLY well!|He sits in the garden with a sheet over him and lamps in his horns: a Christmas tree, in June. The tail wags.
d05|[as a smiling cold man] Tomorrow, we open every door. [tense, low] And Toast would never leave us. NEVER.|Night. The giant head sleeps in the hole where the window was, one claw round their bed.
d06|[urgent] Keep him, and they take him. Or make him go. [direct, close] What would YOU do?|The boy looks at the lights of the trucks, then at the sleeping face.
e01|[quiet, shaking] I took him up the hill. I said: fly! [small, sad laugh] He thought it was a game.|He brings the boy a stick. It is a tree. He wags.
e02|[shouting, voice breaking] GO AWAY! I don't WANT you!|The tail stops.
e03|[screaming, crying] We NEVER HAD A DRAGON!|The ears go down. In the two big eyes stands a very small boy in a blue hoodie. (the title)
e04|[very small, flat] And I did not cry.|The wind of two wings lies down in the grass. He stands there with the tree. The sister takes his hand.
f01|[tight, brave] So no, sir. We never had a dragon.|The burnt living room. It is very quiet. The pencil has stopped.
f02|[slow, simple] The old man closed his notebook. He looked at the hole. He looked at me. [as the dry old inspector, gently] Good. [softly] Me neither.|He takes off his hat.
f03|[as the old inspector, warm, trembling] And his name was not Biscuit.|An old photograph with soft corners: a boy in short trousers, a dog's lead in his hand, and behind him, much too big for the picture, a knee with scales.
f04|[amazed, building up] FORTY years! House after house! And he always writes the same two words! NO! DRAGON!|The notebook runs through his thumb: every page NO DRAGON, and in every corner a small drawing: blue ones, fat ones, one with glasses. Hundreds.
f05|[hopeful, quick] Do they come back? [as the old inspector, smiling] Leave the window open.|He puts on his hat, steps out through the dragon, and waters the pool.
g01|[simple, honest] The first night, nothing came. The second night, nothing came.|And nothing comes. The curtain. The boy asleep on the windowsill, a slice of bread beside him.
g02|[slow, wonder growing] And on the eighth morning... [thrilled] there was NO toast on my window!|A slice of toast. Perfect. It still steams.
g03|[shouting with joy] And there was NOBODY on the roof!|He leans out and looks up. The whole roof opens one eye.
g04|[laughing, happy] And he did NOT bring three little ones!|Three small heads over the gutter. One sneezes. There go the eyebrows.
h01|[warm] And the old man? He did not find anything on HIS window, either.|A small flat, a man of seventy in pyjamas. On the windowsill: one biscuit, burnt black. He puts his hand over his mouth.
h02|[fast, very confident] So if anybody asks: you saw NOTHING! No egg, no wings, no dragon!|The friendly men stand in the street with an empty cage. Every neighbour shakes his head. Out of every house hangs a different tail.
h03|[playful, whispering] Write it in the comments: I saw nothing.|The inspector's stamp comes down: NO DRAGON. The paper begins to smoke.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; assert all(len(r)==3 for r in R); SAY={r[0]:r[1] for r in R}; PIC={r[0]:r[2] for r in R}; plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in SAY.items()]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('a','bcdefgh')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__':
    w=sum(len(l['tx'].split()) for l in L); f=lambda p:sum(len(SAY[i])+2 for i in SAY if i[0] in p); print(len(L),'lines',w,'words, about',round(w/2.65/60,1),'minutes; credits: opening',round(f('a')*.45),'all',round(f('abcdefgh')*.45))
