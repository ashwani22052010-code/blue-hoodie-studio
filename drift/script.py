"""What if gravity forgot only you? One narrator, English. 2-minute film: hook, rule, old cinema gag, hilltop windmill turn, starry observatory heart, button gag."""
LANG='en'
RAW='''
a01|close to the microphone, curious, a grin|What if gravity forgot only you?
a02|playful, crisp, quick|Not your phone. Not your popcorn. Just you.
a03|amused storyteller|Seven in the morning. You yawn, and bump straight into the ceiling fan.
b01|dry, comic|The pillow falls. You just hang there, like a lost balloon.
b02|imitating a mom calling from downstairs|Hurry down! Breakfast is getting cold!
b03|quick, cheeky, funny|So you stuff six textbooks, a cricket bat, and one confused cat into your bag.
b04|lowering voice, realising the rule|Turns out, panic lifts you higher. Holding someone's hand keeps you down.
c01|warm, brisk|Friday night: the old cinema. Red velvet seats. Giant screen. Glowing projector beam.
c02|playful, funny|Dad buckles you in with two belts and hands you giant popcorn.
c03|soft, tender|Mom whispers, don't worry, I've got you, and takes your hand.
c04|building comic energy|Your sister cracks a terrible joke. You laugh, let go, and drift into the beam.
c05|delighted, big, comic|A giant blue hoodie dances across the screen. Everybody cheers. They think it's three D.
d01|warm, breezy|Saturday evening, you're sick of ropes. Dad drives everyone to the hilltop windmill.
d02|vivid, calm|Golden grass. Spinning sails. And a sudden gust nobody saw coming.
d03|imitating a cheering little sister|Your sister holds your ankle rope like a kite. Higher! she yells.
d04|fast, tense|Then the wind hits. The rope snaps out of her hand.
d05|breathless, rising fear|You shoot past the sails. Your stomach flips. Panic lifts you faster.
e01|quiet, wide wonder|The wind carries you to the stone observatory above the ridge.
e02|whisper, cool awe|Inside the open dome. Cold stars above. Brass telescope below.
e03|soft, building warmth|Down the hill, one tiny flashlight runs toward you. Then two. Then three.
e04|urgent, warm|Mom bursts in, out of breath. She ignores the rope.
e05|soft, steady, loving|She just reaches up, warm and sure. You don't have to fight it. I've got you.
e06|slow, tender, relieved|You stop kicking. You take her hand. Slowly, your shoes touch the stone.
f01|warm, intimate|Heavy never felt so good. Gravity remembered you the second you let yourself be held.
f02|dry, smiling, classic button gag|Everything's back to normal. Until the next morning, when your little sister hits the ceiling fan.
'''
L=[dict(zip(('id','who','how','tx'),(lambda a:(a[0],'e',a[1],a[2]))(r.split('|')))) for r in RAW.strip().split('\n')]
VOICES={}; PITCH=dict(e=(85,150)); SPEED=dict(e=.95)
PAUSE={}
if __name__=='__main__': print(len(L),'lines',sum(len(l['tx'].split()) for l in L),'words')
