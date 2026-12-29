"""What if your watch could make you run at 100,000 km/h? A short film (about 85 seconds), English, one narrator. Topic of the owner, 2026-12-29:
the sister gives him a watch that sets how fast he runs; at 500 he has finished the race when the starter says go; the school bus he passes backwards; round the express train three times; then once round the world.
Planted: 'never touch the last one', the penguin, the sister's small steps."""
LANG='en'
RAW='''
a01|close to the microphone, amazed, fast|What if your watch didn't tell the time? What if it told your legs, how fast to run?
a02|warm, light, a present|It's from your little sister. Five hundred. Twenty thousand. Or one hundred thousand, kilometres an hour.
a03|whisper, a warning|She says, never touch the last one.
b01|quick, playful, like a sports reporter|Race day. The fastest boys in school. And you.
b02|quiet, a grin|Click. Five hundred.
b03|slow and tense, then very fast|On your marks. Get set. Go! Finished.
b04|deadpan, amused|The man hasn't even closed his mouth yet. And you've already eaten the medal. It was chocolate.
c01|bored, cheeky|The school bus? You pass it backwards. Waving.
c02|building, big|So you find something bigger. The express train. Click. Twenty thousand.
c03|very fast, rhythmic, building|Once around the train. Twice around the train. And on the third lap, you bring the driver a cup of tea.
c04|dry, slow, amused|When the train reaches the station, you're already on the bench. You've finished the newspaper.
d01|low, dangerous, slow|And then, there's only one number left.
d02|explosive, breathless|Desert! Ocean! South Pole! Home!
d03|out of breath, then deadpan|Once around the whole world, in twenty-four minutes. Your shoes are on fire. And somebody followed you home.
d04|soft, warm, slow, intimate|Then your sister takes your hand. And you turn it all the way down. To four. Because that's how fast she walks. And you don't want to miss a step.
'''
L=[dict(zip(('id','who','how','tx'),(lambda a:(a[0],'e',a[1],a[2]))(r.split('|')))) for r in RAW.strip().split('\n')]
VOICES={}; PITCH=dict(e=(85,150)); SPEED=dict(e=.97)
PAUSE={}
if __name__=='__main__': print(len(L),'lines',sum(len(l['tx'].split()) for l in L),'words')
