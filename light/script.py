"""What if one night the lighthouse went dark, and your father was still out at sea? One narrator, English. The test film of the hard bodies, the living sea and the new places."""
LANG='en'
RAW='''
a01|low, close, storyteller, a little tense|What if, one night, the lighthouse went dark, and your father was still out at sea?
a02|warm, bright, morning|In your village, everybody knows that light. The boats know it. The gulls know it.
a03|proud, warm|Grandpa has lit it every single evening, for fifty one years.
a04|quieter, worried|But tonight, Grandpa can't get up. And the fog is coming in early.
b01|quick, breathless|So you run. Past the nets. Past the barrels.
b02|amused, quick|Uncle's old jeep gets you up the hill. Mostly.
c01|serious, a deep breath|One hundred and ninety nine steps.
c02|short, painful|On number one hundred and twelve, you fall.
c03|quiet, stubborn|You get up.
d01|hushed, cold|At the top, the lamp is cold. The storm has broken the window. And you have three matches.
d02|very short, tense|The first one. Gone.
d03|very short, more tense|The second one. Gone.
d04|whisper, tender, slow|The last one, you hold like it's alive.
d05|whisper, wonder|And then... light.
e01|low, awe|Far out there, in the black water, one small boat turns around.
e02|soft, tired, brave|You don't sleep. You just stand there, and you keep it burning.
f01|gentle, morning, relief|In the morning, the fog is gone. And there's a boat in the harbour.
f02|very soft, moved|He never asks who lit the lamp. He just looks at your hands.
'''
L=[dict(zip(('id','who','how','tx'),(lambda a:(a[0],'e',a[1],a[2]))(r.split('|')))) for r in RAW.strip().split('\n')]
VOICES={}; PITCH=dict(e=(85,150)); SPEED=dict(e=.95)
PAUSE={}
if __name__=='__main__': print(len(L),'lines',sum(len(l['tx'].split()) for l in L),'words')
