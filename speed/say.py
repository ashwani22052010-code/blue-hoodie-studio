"""The narration of 'speed' with directions for ElevenLabs (eleven_v4). The words are exactly those of script.py; only tags, capitals and punctuation are added."""
SAY=dict(
a01="[amazed, fast] What if your watch didn't tell the time? [excited] What if it told your LEGS, how fast to run?!",
a02="[warmly] It's from your little sister. [playful] Five hundred. [impressed] Twenty thousand! [thrilled, loud] Or ONE HUNDRED THOUSAND, kilometres an hour!",
a03="[whispers] She says... never touch the last one.",
b01="[energetic sports commentator] Race day! The fastest boys in school! [flat, amused] And... you.",
b02="[sly] Click. [smug] Five hundred.",
b03="[tense, slowly] On your marks... Get set... [shouts] GO! [casually] Finished.",
b04="[deadpan] The man hasn't even closed his mouth yet. And you've already eaten the medal. [giggles] It was chocolate.",
c01="[bored] The school bus? [cheeky] You pass it backwards. [laughing] Waving!",
c02="[excited, building up] So you find something BIGGER. The express train! [whispers] Click. [intense] Twenty thousand.",
c03="[very fast, breathless] Once around the train! Twice around the train! [amused] And on the third lap, you bring the driver a cup of tea.",
c04="[relaxed, smug] When the train reaches the station, you're already on the bench. You've finished the newspaper.",
d01="[dark, low, slowly] And then... there's only one number left.",
d02="[shouting, exhilarated] Desert! Ocean! South Pole! HOME!",
d03="[out of breath] Once around the whole world, in twenty-four minutes. [alarmed] Your shoes are on FIRE! [puzzled, quiet] And somebody followed you home.",
d04="[softly, tenderly] Then your sister takes your hand. And you turn it all the way down. To four. [moved, gently] Because that's how fast she walks. And you don't want to miss a step.")
# room for the pictures: silence put in after word number k (seconds)
BREATH=dict(b02={0:.20},c01={2:.15,6:.28},c02={7:.25,8:.32},d02={0:.24,1:.24,3:.30})
# the picture comes before the word (seconds)
LEAD=dict(c01={3:.36},c02={8:.26})
