"""My First Day at Work Went PERFECTLY. The LYING NARRATOR (owner, 2026-12-31): the voice lies with full confidence, the picture tells the truth. Voice of the channel, energy of speed2/. About 4 minutes. id | words with directions | picture.
Two riddles run under it: what is in order number twelve? why was there a truck full of mattresses?
Answer of both: Mom. He took the job for her birthday; she stood behind a lamp post at nine o'clock because she was worried, and followed the flying shop all day.
RULE FOR THE PICTURES: Mom's RED SWEATER (sunglasses, headscarf) is somewhere in the background of b01 b04 c01 c04 c05 c07 e01 e06, small but findable; g03 shows the same pictures again and flies into the corner. The viewers count her.
The lies turn: first they hide a catastrophe, then (e04, f02) they hide something kind."""
import re
LANG='en'
SAY_='''
a01|[cheerful, very confident, fast] My first day at work went PERFECTLY!|He falls out of the sky, screaming, a squashed pizza box in his arms; far above him a whole pizza shop hangs under a giant ball of dough.
a02|[proud, fast] I was on time. I was polite. And I did NOT destroy the city!|Three hits: a clock 9:47 and a door flying off; a boss with his head in the dough; the town square under cheese, a helicopter stuck in it like a fly.
a03|[as a warm, curious mother] So! How was your day? [much too fast] Fine! Normal! Why?!|Kitchen, evening. Mom in a red sweater turns round. He stands in the door: the cap smokes, a pigeon sits on it, the backpack behind him growls.
a04|[quick, conspiratorial] She doesn't know. [excited] And she will NEVER find out!|Behind her the television starts: BREAKING NEWS, the flying shop. He throws himself in front of it and smiles.
b01|[proud] I got there early!|9:47. He hangs on the back of a bus on a skateboard, flies through the shop's window. (red sweater behind a lamp post)
b02|[sweet] My boss is a very calm man.|The boss roars: caps fly off, glasses burst, his own moustache bends in the wind.
b03|[as a huge angry boss, shouting] ONE spoon of yeast! ONE! [innocent] So I took one spoon.|He nods, turns round, and picks up a wooden pizza shovel as long as himself. Heaped.
b04|[amused] The dough was a little shy at first.|It looks over the edge of the bowl. Eats the clock. The chair. The phone, which rings inside. (red sweater at the window)
b05|[cheerful] A health inspector came. And he really got INTO it!|A thin man with a clipboard. Cut: only two legs stick out of the dough; a hand comes out and ticks a box.
c01|[excited, building up] And after that, business went UP!|The dough breaks through the roof, the oven roars into it like into a hot air balloon. The shop tears itself out of the street, pipes and all. (red sweater drops her shopping bag)
c02|[thrilled, loud] Like, REALLY up!|The widest picture of the film: the shop above the clouds, guests still at their tables, the boss hanging from the doormat by one hand.
c03|[very fast, proud] I delivered eleven pizzas in nine minutes! No traffic at ALL!|He stands in the open door and throws; every box opens a napkin as a parachute.
c04|[playful] And every pizza found somebody.|A statue gets a hat. A police car gets a windscreen. A wedding cake gets a third floor. A bald man at the bus stop is very pleased. (red sweater in the wedding)
c05|[warmly] People even ran out of their houses, to wave at us!|They run for their lives, arms in the air. (one red sweater runs the other way, towards the shop)
c06|[casual] And I made new friends. [as a polite old lady on a plane] Excuse me, young man. Do you have one without olives?|An airliner flies beside the shop, window to window. A slice changes sides on the shovel.
c07|[deadpan] The police came, too. Just to say hello. [shouting through a megaphone] LAND! THE! PIZZERIA!|A helicopter; one string of cheese gets into its rotor and winds it up like a yo-yo. (red sweater on a roof, with binoculars)
d01|[as the mother, suspicious] And what's in your bag? [much too fast] Nothing! Homework!|Kitchen. The backpack crawls across the floor. He sits down on it. It lifts him.
d02|[quick, a little quieter] There was one order I didn't deliver. Number twelve. [too casual] It's not important!|He pushes a crushed box under the table with his foot, and looks at her back a moment too long.
e01|[tense, fast] Then we had a tiny technical problem.|The needle of the church tower. The dough: pfffff. The shop shoots across the sky like a balloon somebody let go. (red sweater in the driver's seat of a truck)
e02|[shouting, voice cracking] But I was NOT scared!|His face, sideways, cheeks in the wind, screaming.
e03|[breathless, very fast] Everything slid to the door! Box number twelve slid to the door! My BOSS slid to the door! [as the boss, panicking] KID! HELP!|One hand holds the oven. One hand is free. The box on the left, the boss on the right, both go over the edge.
e04|[slower, tense] I had one free hand. [cold, casual] So I saved the pizza.|He takes the BOSS. The box falls out of the door, and he looks after it.
e05|[light, quick] And then my shift was over. So I went home!|He puts the boss down, takes three steps, and jumps out of the shop after the box. (the first picture of the film, now from behind)
e06|[amazed, fast] And I landed REALLY softly! There was a truck. Full of mattresses. Right THERE! [laughing] What are the chances?!|He falls, catches the box, the street comes up; a truck brakes under him in smoke. Feathers. A door closes, a red sleeve.
f01|[warm, simple] Mom put one plate on the table. [as the mother, a little too cheerful] No, no. Nothing special today!|Behind her on the calendar the day has a tiny heart, very small, in pencil. She pushes a drawer shut: one candle.
f02|[soft, stubborn] So I told her. I forgot your birthday.|He puts the box on the table. The ticket says: No. 12. For MOM. Inside: the ugliest pizza in the world, and it is a heart.
f03|[softer] And I did NOT take a job for it.|A week ago: he counts coins in his hand, eleven cents; a sign in the shop window: ONE DAY OF WORK = ONE PIZZA.
f04|[as the mother, voice breaking, laughing] I'm not crying! It's the onions!|There are no onions. She holds him so hard that the pigeon has to leave.
f05|[amused, warm] You see? It runs in the family.|Over her shoulder he sees something: a feather in her hair. Dough on her sleeve.
g01|[curious, slowly] And how was YOUR day, Mom? [as the mother, much too fast] Boring! I never left the house!|The keys of a truck fall out of her pocket.
g02|[slow, realizing] Wait. [faster] Wait, wait, wait. A red sweater.|His eyes go wide.
g03|[very fast, building up] Behind the LAMP POST! At the WEDDING! On the ROOF! In the TRUCK!|The pictures we have already seen; the camera flies into the corner of each: she was there every time.
g04|[thrilled, then warm] She was there since nine o'clock! ALL day!|Morning: she fixes his cap, says bye, closes the door, counts to three, takes sunglasses and runs after him.
g05|[as the mother, tender] I wasn't worried, she says. Not for one second.|She drives a stolen mattress truck through a fence, crying, looking up, arms out of the window.
h01|[warm, happy] We ate the pizza. It was cold, it was flat, and there was a feather in it. [simple, sincere] Best pizza of my life. And that one is TRUE.|The two at the table, one candle. For the first time the voice and the picture say the same.
h02|[as the boss, roaring] KID! [scared, small] My boss. [as the boss] Tomorrow! Nine o'clock! And bring the big spoon!|The boss at the door, dough on his head; behind him a queue round the whole block: FLYING PIZZA.
h03|[cheerful, very confident] So. Nothing happened! And I did NOT bring any dough home!|The backpack bursts. The dough finds the stove. The lamp begins to swing. Outside the window the street sinks.
h04|[playful, fast] And how many times did YOU see her? Go back and count! I'll wait.|From far away: their house rises over the town in the moonlight, two people at the table in the lit window, still eating. The pigeon flies beside it.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; assert all(len(r)==3 for r in R); SAY={r[0]:r[1] for r in R}; PIC={r[0]:r[2] for r in R}; plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in SAY.items()]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('a','bcdefgh')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__':
    w=sum(len(l['tx'].split()) for l in L); f=lambda p:sum(len(SAY[i])+2 for i in SAY if i[0] in p); print(len(L),'lines',w,'words, about',round(w/2.65/60,1),'minutes; credits: opening',round(f('a')*.45),'all',round(f('abcdefgh')*.45))
