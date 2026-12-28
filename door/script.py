"""What if one door could take you anywhere? One narrator, English, one minute. Hook of three worlds, one rule, three strangers, and the last door of all."""
LANG='en'
RAW='''
a01|close to the microphone, curious, a grin|You open your bedroom door, and there's a desert.
a02|startled, quick, funny, then amazed|You shut it. You open it again. Snow. Again. A garden, above the clouds.
a03|low, mysterious, storyteller|What if one door, could take you anywhere in the world?
a04|secretive, slow, clear|One rule. It never opens where you want. It opens, where somebody needs you.
b01|amused storyteller, dry at the end|In the desert, a man's camel won't stand up. You push. You pull. Turns out, she just wanted your toast.
c01|soft, tender|In the snow, a little girl missed the last train. She doesn't need saving. She just needs someone, to wait with her.
d01|warm, gentle, slow at the end|In a workshop, an old man's hands shake too much, to paint the last smile. So you hold them, steady.
e01|quick, happy, building|Every morning, a new door. Every night, a new friend.
f01|excited, breathless|Then one night, you're ready for anything. Goggles. Rope. Maybe a volcano.
f02|puzzled, flat, disappointed|You open the door. And it's, your own living room.
f03|annoyed at first, then suddenly quiet|You think it's broken. Until you see Grandpa. Alone. With a chess board, set for two.
f04|whispering, soft, moved|He sets it for two, every single night.
g01|warm, slow, intimate|The door was never broken. It just took you, the long way home.
'''
L=[dict(zip(('id','who','how','tx'),(lambda a:(a[0],'e',a[1],a[2]))(r.split('|')))) for r in RAW.strip().split('\n')]
VOICES={}; PITCH=dict(e=(85,150)); SPEED=dict(e=.97)
PAUSE={}
if __name__=='__main__': print(len(L),'lines',sum(len(l['tx'].split()) for l in L),'words')
