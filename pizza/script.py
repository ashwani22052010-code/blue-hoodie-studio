"""My First Day at Work Went PERFECTLY. The LYING NARRATOR (owner, 2026-12-31): the voice lies with full confidence, the picture tells the truth. Voice of the channel, energy of speed2/. 8 minutes and a bit (owner, 2026-12-31: 8-10 minutes, 1080p). id | words with directions | picture.
Two riddles run under it: what is in order number twelve? why was there a truck full of mattresses?
Answer of both: Mom. He took the job for her birthday; she stood behind a lamp post at nine o'clock because she was worried, and followed the flying shop all day.
RULE FOR THE PICTURES: Mom in her RED SWEATER (sunglasses, headscarf) is small but findable in the pictures marked RED 1-6 (and nowhere else); k03 shows them again and flies into the corner. The viewers count: 6 (the pinned comment gives the answer a day later).
The lies turn: first they hide a catastrophe, then (e04, f02) they hide something kind."""
import re
LANG='en'
SAY_='''a01|[cheerful, very confident, fast] My first day at work went PERFECTLY!|He falls out of the sky, screaming, a squashed pizza box in his arms; far above him a whole pizza shop hangs under a giant ball of dough.
a02|[proud, fast] I was on time. I was polite. And I did NOT destroy the city!|Three hits: a clock 9:47 and a door flying off; a boss with his head in the dough; the town square under cheese, a helicopter stuck in it like a fly.
a03|[as a warm, curious mother] So! How was your day? [much too fast] Fine! Normal! Why?!|Kitchen, evening. Mom in a red sweater turns round. He stands in the door: the cap smokes, a pigeon sits on it, the backpack behind him growls.
a04|[quick, conspiratorial] She doesn't know. [excited] And she will NEVER find out!|Behind her the television starts: BREAKING NEWS, the flying shop. He throws himself in front of it and smiles.
b01|[proud] I got there early!|9:47. He hangs on the back of a bus on a skateboard, flies through the shop's window. RED 1: behind the lamp post
b02|[sweet] My boss is a very calm man.|The boss roars: caps fly off, glasses burst, his own moustache bends in the wind.
b03|[as a huge angry boss, shouting] Rule one! NEVER burn a pizza! Rule two! NEVER feed the pigeon! Rule three! ONE spoon of yeast! ONE!|Three pictures of three fingers, each closer; at the last one his finger pushes the boy's nose flat.
b04|[innocent] So I took one spoon.|He nods, turns round and picks up a wooden pizza shovel as long as himself. Heaped.
b05|[quick] And I did not feed the pigeon.|The pigeon has a whole slice in its beak and his cap on its head. From now on it works here.
b06|[amused] The dough was a little shy at first.|It looks over the edge of the bowl. Sinks back. Looks again.
b07|[cheerful] And then it got curious.|It eats the clock. The chair. The telephone, which goes on ringing inside.
b08|[much too fast] I told my boss right away! [casual] Everything's fine in there!|He stands with his back against the kitchen door, arms spread, smiling, sweating. The door behind him breathes.
b09|[cheerful] A health inspector came. And he really got INTO it!|A thin man with a clipboard goes in. Cut: only two legs stick out of the dough.
b10|[proud] He even wrote us a note!|A hand comes out of the dough and holds up a card: HELP.
b11|[cheerful] And I cleaned up everything!|With a broom he pushes the dough under the carpet. The carpet lifts him up to the ceiling.
c01|[tense, fast] Dough doesn't like it warm. So I closed the oven.|He pulls; the handle comes off; the oven door falls open, a sun inside.
c02|[excited, building up] And after that, business went UP!|The dough breaks through the roof, the hot air roars into it like into a balloon. The shop tears itself out of the street, pipes and all. RED 2: she drops her shopping bag
c03|[thrilled, loud] Like, REALLY up!|The widest picture: the shop above the clouds under a moon of dough.
c07|[reasonable] We only took ONE wall with us. Nobody needed it.|The hole in the street. In the house next door a man in his bathtub, open to the whole town. He pulls up the foam.
c04|[amused] Table four didn't even notice. [as a sweet old man] Ah, Margaret! What a view!|An old couple with a candle; behind the window a cloud, a stork, a mountain.
c05|[casual] My boss went outside, to get some fresh air.|He hangs from the doormat by one hand, two thousand feet over the town.
c06|[shaky, too fast] And I stayed completely calm!|He breathes into a paper bag. So does the pigeon.
c08|[bright] And the weather was lovely! [shouting over the storm] A little fresh, maybe!|A thundercloud from inside. Rain through the roof, tablecloths fly, the boss swings on his doormat like a flag.
c09|[amazed] And the lightning was a big help. It smelled... WONDERFUL!|Lightning runs over the dough: a golden crust. Everybody stops being afraid for one second and sniffs.
d01|[as the mother, friendly] Was it busy? [much too fast] No! Very quiet! Almost boring!|Kitchen. Behind her the television: LIVE, the flying shop. He turns it off with his foot. It comes on again.
d02|[quick] And then the phone rang. [too casual] Wrong number!|The screen says BOSS (47 missed calls). He drops it into the soup. The soup rings.
d03|[as the mother, caring] And did you eat something? [quick] Yes! A light lunch!|He eats his way out of a white wall of dough, head first. Beside him the inspector's shoes.
d04|[as the mother, friendly] And your boss? Is he nice? [sweet] We're very close!|The boss hangs on the boy's leg with both arms, over the clouds.
e01|[urgent, fast] Eleven orders! And my boss has one more rule. [as the boss, from far below, shouting] A PIZZA! IS NEVER! LATE!|Eleven tickets on the rail. The boss shouts it up from the doormat.
e02|[innocent] So I took the stairs.|He opens the door: no stairs. Clouds. He looks at the napkins. He looks at the pigeon.
e03|[very fast, proud] I delivered eleven pizzas in nine minutes! No traffic at ALL!|He throws; every box opens a napkin as a parachute; a whole sky of small red and white umbrellas.
e04|[playful, quick] And every pizza found somebody!|A statue gets a hat. A police car gets a windscreen. A wedding cake gets a third floor. RED 3: she stands among the wedding guests
e05|[as a football commentator, screaming] He's got the ball! He saves it! [normal, amused] No. That was number six.|A goalkeeper flies and catches a pizza. The ball rolls past him into the goal.
e06|[charming] Number eight went to a very hungry gentleman.|The zoo. A tiger with a napkin round his neck.
e09|[as a police officer on the radio, shouting] They're getting away! They're getting AWAY! [casual] Number nine. Extra cheese.|Two bank robbers in a fast car; the pizza hits the windscreen; the car sits in the fountain, the money sails down.
e10|[whispering, like in a church] Number ten went to a museum. [amused] They still don't know that it's a pizza.|It hangs in a golden frame. Ten people nod. One of them cries.
e07|[warmly] And people ran out of their houses, just to wave at us!|They run for their lives, arms in the air. RED 4: one woman runs the other way, towards the shop
e08|[casual] I even made friends. [as a polite old lady] Excuse me, young man. Do you have one without olives?|An airliner flies beside the shop, window to window. A slice changes sides on the shovel.
e11|[surprised, happy] And by the way, we won a balloon race! By accident!|Forty coloured balloons, a ribbon in the sky; a shop goes through it backwards. The pigeon gets the medal.
f01|[casual] The police came, too. Just to say hello. [shouting through a megaphone] LAND! THE! PIZZERIA!|A helicopter comes up out of the clouds like a shark.
f02|[as the boy, shouting back] GOOD IDEA! HOW?!|He, the pigeon and table four look at the walls: no brake, no steering wheel. An oven.
f03|[quick] So they threw us a rope. That was very nice of them.|The dough eats the rope like spaghetti. The helicopter gets closer. And closer. RED 5: on a roof below, with binoculars
f04|[too casual] Nobody got hurt.|The pilot sits up to his chest in dough beside the inspector. They shake hands.
f08|[as a breathless TV reporter] Sir! SIR! Are you in control of this restaurant? [very cheerful] COMPLETELY!|A microphone on a very long pole. Behind him the pigeon stirs, the boss swings past the window, something burns.
f05|[nervous] And then I read the recipe. Very carefully. [small] For the first time.|A greasy page. One spoon. And at the bottom, very small: DOUBLES EVERY HOUR.
f10|[curious] The pigeon had an idea. [screaming] NOT THAT ONE!|The pigeon pulls the gas lever. The shop makes a loop. Table four holds on to its soup.
f06|[fast, counting, panic growing] Two o'clock, a house. Three o'clock, a stadium. Five o'clock, the whole city! [tiny voice] And at midnight?|Drawn with a finger in the flour: bigger circles; then the earth as a ball of dough with the moon as an olive.
f07|[as the boss, roaring] KID! How much yeast did you take?! [very small] One spoon.|He holds up the shovel.
f09|[as a proud mayor, through a loudspeaker] Citizens! Stay calm! And bring... a FORK!|The town square. The shadow of the dough moves over it. Ten thousand people lift ten thousand forks.
f11|[tense] It was five to six. [fast] And I still had ONE pizza to deliver!|All tickets are gone but one. He looks at the clock in the dough, at the ticket, at the town below. Number twelve.
g01|[as the mother, suspicious] And what's in your bag? [much too fast] Nothing! Homework!|Kitchen. The backpack crawls across the floor. He sits down on it. It lifts him.
g04|[as the mother, slowly] And what... is that on your head? [much too fast] A hat!|Coo, says the hat.
g02|[quicker, a little quieter] There was one order I didn't deliver. Number twelve. [too casual] It's not important!|He pushes a crushed box under the table with his foot, and looks at her back a moment too long.
g03|[as the mother, slowly] You're hiding something. [voice cracking, high] ME?!|Her face, close. His face, closer. A drop runs down. The bag burps.
h01|[heroic] Somebody had to climb up there and let the air out. So I volunteered!|The boss pushes him. He pushes the pigeon. The pigeon pushes him. Two forks, a tablecloth as a cape.
h02|[strained] It wasn't high at all!|A white wall that never ends, a very small blue figure with two forks, clouds far below.
h03|[breathless] And I did NOT look down.|He looks down.
h08|[friendly] On the way up, I met somebody. [as an exhausted mountaineer, happy] Is this... Mount Everest? [polite] No, sir. Margherita.|A man in a red climbing suit with ice in his beard plants a flag in the dough.
h04|[quiet, amazed] And then I was on top. And for one moment, nobody shouted.|Above everything: a golden sea of clouds, the dough like a moon under him, the sun going down. The pigeon sits down beside him.
h05|[warm, simple] I could see our street. I could see our kitchen. The light was on.|Far below one small yellow window. He takes ticket number twelve out of his pocket and looks at it. Puts it back.
h06|[gently] So I made a very small hole.|He pokes with the fork. Pfff. Nothing. He turns to go. Behind him a crack runs across the whole moon.
i01|[tense, fast] And then we had a tiny technical problem!|The dough: PFFFFF. The shop shoots across the sky like a balloon somebody let go.
i02|[shouting, voice cracking] But I was NOT scared!|His face, sideways, cheeks in the wind, screaming.
i03|[amused] Table four asked for the bill.|The old couple upside down, the candle burns upside down, he still holds her hand.
i04|[breathless, very fast] Everything slid to the door! Box number twelve slid to the door! My BOSS slid to the door! [as the boss, panicking] KID! HELP!|One hand holds the oven. One hand is free. The box on the left, the boss on the right, both go over the edge.
i05|[slower, tense] I had one free hand. [cold, casual] So I saved the pizza.|He takes the BOSS. The box falls out of the door, and he looks after it.
i06|[light, quick] And then my shift was over. So I went home!|He puts the boss down, takes three steps, and jumps out of the shop after the box. (the first picture of the film, now we understand it)
i07|[amazed, fast] And I landed REALLY softly! There was a truck. Full of mattresses. Right THERE! [laughing] What are the chances?!|He catches the box in the air, the street comes up; a truck brakes under him in smoke. Feathers. A door closes, a red sleeve. RED 6
i08|[proud] And the shop landed, too! Exactly where it was before! [quick] Almost.|It sits on top of the town hall like a hat. The dough lies over the square like snow. The inspector climbs out and holds up a card: 10.
i10|[proud] And I did NOT feed a whole city. For free!|One table through the whole town: police, robbers, bride, goalkeeper, the lady from the plane, the tiger with his napkin.
i09|[as the sweet old man] Very fast service, he said.|Table four steps out of the door arm in arm and leaves a coin.
i11|[quick] And my boss said, he never wants to see me again.|The boss looks at him. The moustache shakes. He lifts him off the ground and will not stop hugging him.
j01|[confident] So. That was my day. Perfect! [slower] And Mom put one plate on the table. [as the mother, a little too cheerful] No, no. Nothing special today!|Behind her on the calendar the day has a tiny heart, very small, in pencil. She pushes a drawer shut: one candle.
j02|[soft, stubborn] So I told her. I forgot your birthday.|He puts the box on the table. The ticket says: No. 12. For MOM. Inside: the ugliest pizza in the world, and it is a heart.
j03|[softer] And I did NOT take a job for it.|A week ago: eleven cents in his hand; a sign in the shop window: ONE DAY OF WORK = ONE PIZZA.
j04|[as the mother, voice breaking, laughing] I'm not crying! It's the onions!|There are no onions. She holds him so hard that the pigeon has to leave.
j05|[amused, warm] You see? It runs in the family.|Over her shoulder he sees something: a feather in her hair. Dough on her sleeve.
k01|[curious, slowly] And how was YOUR day, Mom? [as the mother, much too fast] Boring! I never left the house!|The keys of a truck fall out of her pocket.
k02|[slow, realizing] Wait. [faster] Wait, wait, wait. A red sweater.|His eyes go wide.
k03|[very fast, building up] Behind the LAMP POST! At the WEDDING! On the ROOF! In the TRUCK!|The pictures we have already seen; the camera flies into the corner of each: she was there every time.
k04|[thrilled, then warm] She was there since nine o'clock! ALL day!|Morning: she fixes his cap, closes the door, counts to three, takes sunglasses and runs after him.
k05|[building up, moved] I took the bus. She took a bike! I flew over the river. She took a boat! And when everybody ran away... [warm] she ran the other way.|Each as fast as the words; the last one long: the whole street runs towards us, one red sweater runs against them.
k07|[amazed, laughing, moved] My mother is afraid of boats! She's afraid of heights! She can't even DRIVE!|She rows in circles. She crawls over a roof on her belly, binoculars in her teeth. She drives the truck through a chicken stall, eyes shut.
k06|[as the mother, tender] I wasn't worried, she says. Not for one second.|She drives the truck through a fence, crying, looking up, both arms out of the window.
l01|[warm, happy] We ate the pizza. It was cold, it was flat, and there was a feather in it. [simple, sincere] Best pizza of my life. And that one is TRUE.|The two at the table, one candle. For the first time the voice and the picture say the same.
l02|[as the boss, roaring] KID! [scared, small] My boss. [as the boss] Tomorrow! Nine o'clock! And bring the BIG spoon!|The boss at the door, dough on his head; behind him a queue round the whole block: FLYING PIZZA.
l03|[cheerful, very confident] So. Nothing happened! And I did NOT bring any dough home!|The backpack bursts. The dough finds the stove. The lamp begins to swing. Outside the window the street sinks.
l04|[playful, fast] And how many times did YOU see her? Go back and count! I'll wait.|From far away: their house rises over the town in the moonlight, two people at the table in the lit window, still eating.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; assert all(len(r)==3 for r in R); SAY={r[0]:r[1] for r in R}; PIC={r[0]:r[2] for r in R}; plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in SAY.items()]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('a','bcde','fgh','ijkl')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__':
    w=sum(len(l['tx'].split()) for l in L); n=sum(len(re.sub('[^a-zA-Z0-9]','',l['tx'])) for l in L); print(len(L),'lines',w,'words',n,'letters: voice about',round(n/10.6),'s; credits by part:',{p:round(sum(len(SAY[i])+2 for i in SAY if i[0] in p)*.44) for p in PARTS})
