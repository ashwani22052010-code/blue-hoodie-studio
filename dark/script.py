"""What if the sun didn't rise tomorrow? One narrator (the channel's voice), English, about 6 minutes. Written 2026-12-30; waits for the owner's yes before the voice is made.
First film was watched 1:32 of 9:20: so trouble in the first sentence, something new every 15-20 seconds, a clock (day 1 ... day 7).
Truth under it: the old man's lamp burned for eleven years and nobody could see it, because there was too much light. The one who should see it comes home on the only night that is dark enough.
Planted: the lamp that burns at noon; the bicycle without wheels; the photograph turned to the wall; 'five more minutes'; the sister who says good night to the sun; light needs eight minutes; the truck with firewood that never came.
Choice: the town wants the bicycle for one warm hour. Paid: he is alone in the cold and pedals. Everyone who is lost walks to the lamp; the truck too.
Science: light 8 min 20 s; no moon without the sun; stars at noon; about 0 F on average after a week; plants stop at once.
Tags in [] direct the voice (ElevenLabs v4); tx is the same without them."""
import re
LANG='en'
SAY_='''
a01|[urgent, close to the microphone] Seven o'clock. Your alarm rings. You open the curtains. And it's still night.
a02|[uneasy] Eight o'clock. Night. Nine o'clock. Night. [whispers] Ten.
a03|[fast, tense] It's not a cloud. It's not an eclipse. The sun just... didn't come.
a04|[low, serious] In seven days, this whole town will have one light left. One. And it will be up to you, if it goes out.
b01|[casual, amused] But yesterday, you didn't know that. Yesterday, the sun was in your face, and you said what you always say. [groaning] Five more minutes!
b02|[playful] Too hot. Too bright. Close the curtain. Only your little sister waves at it, every evening. [as a tiny sweet girl] Good night, sun!
b03|[amused, curious] And then there's the old man across the street. He has a lamp in his window. It's always on. At night. In the morning. [deadpan] At noon.
b04|[laughing] The whole street laughs about it. Who needs a lamp, in the sun?
c01|[excited] Day one. No sun... no school! Best day ever!
c02|[amazed] There are stars at lunchtime. The rooster has a nervous breakdown. [deadpan] And the man who sells sunglasses, goes home early.
c03|[curious, slower] You look for the moon. It's gone too. It never had any light of its own.
c04|[quiet, a little scary] And here's the strange part. Light needs eight minutes, to get from the sun to you. So when it went out... for eight whole minutes, nobody knew.
c05|[tense] Day two. It snows. [surprised] In July.
c06|[fast] Day three. The flowers are black. The lake is hard. A flashlight costs more than a bicycle. And a bicycle, costs more than a car.
c07|[dark, slow] Day four. The power lines freeze. And one by one... the windows go out. [whispers] Click. Click. Click.
c08|[whispers] All of them. Except one.
d01|[suspicious] The old man's lamp. How? There's no power in the whole town!
d02|[sneaky, whispers] So you cross the street. You push the door open. And you hear it. [rhythmic] Whirr. Whirr. Whirr.
d03|[astonished] He's sitting on a bicycle. It has no wheels. Just a wire, that goes up to the lamp. He's eighty years old. And he's pedaling.
d04|[confused] Why? you ask. [as a tired, stubborn old man] It must not go out. [normal, quiet] That's all he says.
d05|[softly, curious] There's a photo on the wall. But it's turned around.
e01|[grim] Day six. Ten degrees. Everybody is in the school gym now. One stove. Two hundred people. And the truck with the firewood, never came.
e02|[tense] It's out there, somewhere. Lost. Like everybody who was on the road, when the lights went out.
e03|[anxious, fast] And then, somebody says it. The bicycle! It could run a heater! One warm hour, for everybody!
e04|[as an angry man] He's wasting it! On a lamp! In a window! For nobody!
e05|[quiet, tense] They send you. Because he likes you. Get the bike, they say.
e06|[shocked, soft] But when you open the door, there's no whirr. The old man is on the floor. His hands are like ice. And the lamp... is turning orange.
e07|[as a weak old man, whispering] Please. One more night. [normal, whispers] And he looks at the photo.
e08|[very slow, low] One warm hour, for two hundred people. Or one little lamp, for somebody who never came. [whispers] What would you do?
f01|[breathless, determined] You get on the bike.
f02|[straining] Whirr. The lamp turns yellow. Whirr. The lamp turns white. Your sister puts her blanket on the old man. And then she puts her hat on you.
f03|[tired, quiet] Midnight. One o'clock. Three o'clock. You can't feel your feet. Nobody's coming. Of course, nobody's coming.
f04|[whispers, sudden] Knock. Knock.
f05|[amazed] A bus driver. With thirty children. We were lost, he says. For three days. And then we saw a light.
f06|[faster, growing joy] Knock! A nurse! Knock! Four fishermen, and a dog! Knock! A pilot! [laughing] Still wearing her parachute!
f07|[thrilled, building up] And then, two big headlights, coming down the hill. The truck! [shouting with joy] The firewood!
f08|[in awe] In a world with no lights at all... you can see one small lamp, from forty miles away.
g01|[soft, slow] It's almost morning, when there's one more knock. A very quiet one.
g02|[gentle] A woman, with an old suitcase, and snow in her hair. She doesn't look at you. She looks at the lamp.
g03|[tender, slowly] And your sister turns the photo around. It's a girl. Eleven years younger. With the same eyes.
g04|[quiet, sad] They had a fight, once. Go, he said. And don't come back. She went. And that same night... he put a lamp in the window.
g05|[as a woman, voice breaking] I drove past that hill every single year, she says. I looked for my house. I could never find it. [whispers] There were so many lights.
g06|[very soft, moved] Eleven years, it was on. And nobody could see it. [pause] It had to get this dark.
g07|[as an old man, crying, tender] You're late, he says. [warm] And he holds her, and he doesn't let go.
h01|[exhausted, gentle] And you're still pedaling. Six fifty-two. Your legs are shaking. You think: it's never going to get light again.
h02|[whispers, wonder] But here's what you don't know. It's already on its way.
h03|[warm, slowly rising] It left the sun a moment ago. It's crossing the dark, right now. And it needs... eight minutes.
h04|[soft] So don't stop yet.
h05|[whispers] Seven o'clock.
h06|[overwhelmed, joyful] And two hundred people stand in the snow, with their eyes closed, and their faces up. [soft] And nobody says: too bright.
h07|[amused] Why did it go out? The scientists have eleven explanations. Your sister has one. [as a tiny serious girl] It was tired. And nobody ever said thank you.
h08|[warm, close] So if it's dark where you are right now... keep your lamp on. Somebody might be looking for it. [friendly] And who would you leave it on for? Tell me in the comments.
h09|[relaxed, smiling] The next morning. Seven o'clock. The sun is in your face. And you smile, and you say: thank you.
h10|[groaning, sleepy] Five more minutes.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; SAY=dict(R); plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in R]
VOICES={}; PITCH={}; SPEED=dict(e=1.); BREATH={}; LEAD={}; PARTS=('abcd','efgh')
PAUSE={l['id']:.5 for l in L}
if __name__=='__main__': w=sum(len(l['tx'].split()) for l in L); t=sum(len(x)+2 for x in SAY.values()); print(len(L),'lines',w,'words, about',round(w/2.35/60,1),'minutes,',t,'characters, about',round(t*.44),'credits')
