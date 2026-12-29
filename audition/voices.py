"""Audition for the narrator (owner, 2026-12-29: the old voice is not good enough). Every voice speaks the same five lines, so they can be compared.
eng: vox = designed and spoken by VoxCPM2; qwd = designed by Qwen3-TTS, spoken by VoxCPM2; qwc = a stock speaker of Qwen3-TTS. All voices are invented from words or come with the open model; nobody is copied."""
REFTX="Everybody in this town had a secret. Mine was a little bigger than most. And on the day it finally got out, nothing was ever the same again."
V=[
 ('old',   'ref','speed/audio/ref_e.wav',(70,170)),
 ('cinema','vox','A man in his forties with a deep, rich, resonant cinematic voice, American accent, movie trailer narrator, commanding, full of suspense, crisp studio recording close to the microphone',(65,135)),
 ('young', 'vox','An energetic young man in his twenties, bright, charismatic American YouTube storyteller, fast, playful, very expressive, smiling voice, crisp studio recording',(95,200)),
 ('brit',  'vox','A British man in his fifties, elegant documentary narrator, warm, textured, wise, dry humour, precise diction, crisp studio recording',(70,150)),
 ('woman', 'vox','A young woman, warm, lively, expressive American storyteller, clear, magnetic, full of wonder, crisp studio recording',(155,290)),
 ('cinema2','qwd','A deep, rich, resonant male voice in his forties with an American accent. A cinematic movie narrator: commanding, intense, full of suspense, dramatic changes of pace and volume.',(65,140)),
 ('young2','qwd','A charismatic young man, about 25, American accent, bright medium voice. A top YouTube storyteller: energetic, playful, very expressive, quick, with a smile in the voice and dramatic pauses.',(90,200)),
 ('ryan',  'qwc','Ryan',(65,260)),
 ('aiden', 'qwc','Aiden',(65,260)),
]
LINES=[
 ('1','amazed, fast, gripping, full of energy',"What if your watch didn't tell the time? What if it told your legs, how fast to run?"),
 ('2','slow and tense, then suddenly very fast and loud',"On your marks. Get set. Go! Finished."),
 ('3','deadpan, amused, dry humour',"The man hasn't even closed his mouth yet. And you've already eaten the medal. It was chocolate."),
 ('4','low, dangerous, slow, suspense',"And then, there's only one number left."),
 ('5','soft, warm, tender, moved',"Then your sister takes your hand. And you turn it all the way down. To four. Because that's how fast she walks."),
]
