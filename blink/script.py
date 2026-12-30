"""What if you could teleport anywhere? One narrator (Knox), English, 9-10 minutes. The first film of the owner's channel (2026-12-30). He chooses himself where he goes.
Truth under it: he does not jump, he travels as fast as light. For him a blink, for everybody else the whole way: moon 1.3 s, Mars 12 minutes, Saturn 80 minutes, the nearest star more than four years (one way).
Planted: the watch that is 'slow'; 'It has to be the exact picture'; the classroom of yesterday (a picture can also be a WHEN); 'Can I come?' - 'Next time.'; the bread; the sister who draws; 7:42, the moth at the lamp.
Paid: eight and a half years; he cannot picture the evening because he never looked; she drew it every night; she says 'Next time.'; she writes 'You owe me eight birthdays.'
Tags in [] direct the voice (ElevenLabs v4); tx is the same without them."""
import re
LANG='en'
SAY_='''
a01|[amazed, close to the microphone] What if you could be anywhere... in the blink of an eye?
a02|[fast, thrilled] Blink. The moon! Blink. The bottom of the sea! Blink. A volcano! [panicking] Wrong. Wrong! Blink!
a03|[playful] No tickets. No traffic. No... are we there yet?
a04|[low, serious] But this power has a price. And nobody tells you. It's been ticking on your wrist, the whole time.
a05|[whispers] And when you finally look at it... someone has been waiting for you, for a very... very long time.
b01|[relaxed, storyteller] It starts with a glass of water. It's night. You're thirsty. And the kitchen is so, so far away.
b02|[lazy, dreamy] So you close your eyes, and you just picture it. The blue cup. The dripping tap. The cold floor.
b03|[startled] Blink. [slowly] The floor... is cold.
b04|[amused] So you do what anybody would do. You go back to bed. The same way.
b05|[excited] Next morning, you try something bigger. The beach! You picture sand. Sun. A palm tree. Blink!
b06|[deadpan] You forgot the sea.
b07|[dry, funny] A camel looks at you. You look at the camel. Neither of you was ready for this.
b08|[clear, a little mysterious] So that's the rule. It has to be the exact picture. Not almost. Exact.
b09|[warm] And when you land back in your room, with sand in your hair, your little sister is standing there. With a crayon.
b10|[as a tiny excited girl] Can I come? [casual] Next time, you say.
c01|[urgent, fast] One minute to eight. You're not dressed. You're not even awake. And the school is two miles away.
c02|[grinning] You brush your teeth. You take your time. You picture the classroom. Blink!
c03|[smug] Eight o'clock. In your seat. Not even breathing hard.
c04|[confused, slower] But the date on the board says Tuesday. And today... is Wednesday.
c05|[puzzled] Your best friend tells you a joke. The same joke as yesterday. In the same words.
c06|[thinking, quiet] And then you get it. You pictured the classroom... the way it was yesterday.
c07|[shrugging it off] Weird. You blink again, you're back in Wednesday, and you never think about it again. [low] But you should. Remember that.
c08|[excited, very fast] Because now, you want everything! Breakfast on a cloud! Homework at the South Pole! The big final? Best seat in the house!
c09|[laughing] Okay. Maybe a little too close.
c10|[whispers, amazed] And then, one night, you look up. And you think... why not?
c11|[in awe, slowly] The moon. You hold your breath. No wind. No sound. Just your own heart. And the whole world, hanging there, like a blue marble.
c12|[casual] Four seconds. Then, blink. Home. And your watch is three seconds slow. [dry] Cheap watch.
c13|[as a tiny excited girl] Were you on the moon? Can I come? [distracted] Next time. I promise.
d01|[tense] And then, one afternoon, you hear a scream.
d02|[fast, dramatic] An old man. His foot is stuck in the rails. And the express train doesn't stop here. It never stops here.
d03|[very fast, tense] Three. Two. One. [shouts] Blink!
d04|[calm, amused] He's sitting on a bench. He's holding your hand. He still has his eyes closed.
d05|[proud, excited] And you feel ten feet tall. So you listen for more.
d06|[fast, heroic] A fisherman, in a storm, a hundred miles from land. Blink. Got you! Blink. Dry socks.
d07|[fast, heroic] A lost man in the desert. One more step, and he falls. Blink. Water!
d08|[tense, then gentle] A little boy, on the roof of a burning house. He won't jump. So you sit down next to him. Close your eyes, you say. Think of your mum.
d09|[soft] Blink.
d10|[proud] Nobody knows your name. The newspapers just say: a boy... in a blue hoodie.
d11|[warm, a little sad] And every evening, your sister sits at the table, and draws. The soup. The lamp. You. And every evening, she asks.
d12|[as a tiny hopeful girl] Can I come now? [hurried] Next time! I'm saving the world.
e01|[restless, hungry] But the world gets small, when you can cross it in a blink. So you look further.
e02|[amazed] Mars! Everything is red. The sand, the rocks, the sky. Only the sunset... is blue.
e03|[casual] You stay for ten seconds. Blink. And your dinner is cold.
e04|[as an annoyed mum] Twenty-four minutes! We've been calling you for twenty-four minutes!
e05|[confused] But... you were gone ten seconds.
e06|[breathless wonder] Saturn! You run along the rings. Every stone is ice, and every stone is as big as a house. It's like running across a frozen river, in the sky.
e07|[uneasy, quiet] And when you come home, the house is dark. Everybody's asleep. And your sister is asleep too. At the table. Next to your plate.
e08|[suspicious, slow] Your watch says, twelve past seven. The clock on the wall says, ten.
e09|[whispers, tense] The further you go, the more is missing. You can see it. You're so close. But you're fourteen. And you're tired. And you go to bed.
f01|[calm, gentle] The next evening. Seven forty-two. Soup. Everybody's there. For once, you're there too.
f02|[dreamy, tempted] And in the window, there's a star. The nearest one of all. And around it, there's a planet. You've seen the picture.
f03|[quick, tempting] Five seconds there. Five seconds back. The soup won't even get cold.
f04|[as a tiny hopeful girl] Can I come? [cheerful, hurried] Next time! I'll be right back. Don't touch my bread!
f05|[very low, slowly] One blink. [whispers] What would you do?
f06|[whispers] You blink.
g01|[overwhelmed, slowly] Oh... wow.
g02|[in awe] The sun is red, and it fills half the sky. The trees glow in the dark. And over your head, something enormous swims through the clouds... and sings.
g03|[laughing with joy] The grass lights up wherever you step! And something very small, with very big eyes, has decided that you're its best friend.
g04|[softer, a little lonely] It's the most beautiful place that anybody has ever seen. And you turn around, to say: look! [very quiet] And there's nobody there.
g05|[tender] So you pick a flower. A glowing one. For her. Next time, you think. Next time, I'll take her with me.
g06|[light] You look at your watch. Eleven seconds. Blink.
h01|[confused, quiet] The soup is gone.
h02|[uneasy, slowly] The table is a different table. The wall is a different colour. And there's a girl in the kitchen. She's as tall as you are.
h03|[slow, realising] She has two white ponytails. And she drops her cup.
h04|[as a teenage girl, voice breaking] You said... you'd be right back.
h05|[stunned, whispers] Your little sister... isn't little any more.
h06|[quiet, heavy] Eight and a half years. She was five. Now she's thirteen.
h07|[slow, clear, sad] Because you never jumped at all. You travelled. As fast as light. For you, it's a blink. For everybody else... it's the whole way.
h08|[quiet, faster, piecing it together] The moon: three seconds. Mars: twenty-four minutes. And to that star, even light needs more than four years. There. And back.
h09|[very soft, sad] Your mum has grey hair now. Your dad still leaves the porch light on. There were eight birthday cakes. Nobody blew out the candles.
h10|[tender, almost laughing, almost crying] And on the table, under a glass, there's a slice of bread. It's as hard as a stone. [whispers] Nobody touched it.
i01|[sudden hope, fast] And then, you remember. Tuesday! The classroom! You once went back to yesterday. Because you pictured yesterday!
i02|[hopeful, urgent] So you close your eyes. That evening. The kitchen. Come on! What was on the table? What colour was the cup? What was she wearing?
i03|[slow, devastated] And you don't know.
i04|[ashamed, whispers] You were there. But you weren't looking. You were already gone.
i05|[quiet, tender] And your sister goes to the cupboard. And she takes out a box.
i06|[in awe, soft] Drawings. Hundreds of drawings. And every single one of them, is the same evening.
i07|[gentle, wondering] The yellow cup. The spoon in the soup. The moth at the lamp. Seven forty-two. And a boy, in a blue hoodie, with his eyes already half closed.
i08|[as a teenage girl, brave, tearful] I drew it every night. So that I wouldn't forget where to find you.
i09|[breaking voice] Come with me, you say.
i10|[as a teenage girl, smiling through tears] She smiles. And she says: next time.
i11|[whispers] And you look at her drawing. At every line. You've never looked at anything like that before. [pause] Blink.
j01|[holding breath, whispers] A moth... bumps against the lamp.
j02|[relieved, trembling, warm] The soup is hot. Seven forty-two. And there she is. Five years old. With soup on her nose.
j03|[as a tiny hopeful girl] Can I come?
j04|[very soft, moved] And you look at her. You really look.
j05|[warm, sure] Yes, you say. Now.
j06|[happy, quiet wonder] The moon. Two pairs of socks. One small hand in yours. There and back, it costs you three seconds.
j07|[tender] And they're the best three seconds of your life.
j08|[quiet, curious] Later, you find a piece of paper in your pocket. It's the drawing. You turn it over. And on the back, in a handwriting she doesn't have yet, it says...
j09|[as a teenage girl, grinning] You owe me eight birthdays.
j10|[friendly, close] So. If you could go anywhere, in one blink... where would you go? And who would you take with you? Write it in the comments.
j11|[deadpan] Oh. And she ate the bread.
'''
R=[r.split('|') for r in SAY_.strip().split('\n')]; SAY=dict(R); plain=lambda t: ' '.join(re.sub(r'\[[^\]]*\]',' ',t).split())
L=[dict(id=i,who='e',how='',tx=plain(t)) for i,t in R]
VOICES={}; PITCH={}; SPEED=dict(e=1.); PAUSE={}; BREATH={}; LEAD={}; PARTS=('abc','def','ghij')      # three requests, act by act
CUTS=dict(e05=72.24)      # where a line really begins (seconds in its part), when the machine is wrong
PACE=13.0      # letters a second: normal speech (owner: 'a little too fast')
PAUSE={l['id']:.62 for l in L}
if __name__=='__main__': w=sum(len(l['tx'].split()) for l in L); t=sum(len(x)+2 for x in SAY.values()); print(len(L),'lines',w,'words, about',round(w/2.32/60,1),'minutes,',t,'characters, about',round(t*.44),'credits')
