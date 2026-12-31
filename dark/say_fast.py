"""The opening of 'dark' directed like speed/say.py (owner, 2026-12-31: the voice of dark/ did not sound like speed2/: same voice, but whispered and low, middle pitch 134 Hz in the first line against 246). NOT spoken yet: waits for the owner's yes (credits)."""
SAY=dict(
a01="[amazed, fast] Seven o'clock. Your alarm rings! You open the curtains. [shocked, loud] And it's STILL NIGHT?!",
a02="[fast, nervous] Eight o'clock. Night! Nine o'clock. NIGHT! [whispers] Ten.",
a03="[very fast, breathless] It's not a cloud! It's not an eclipse! [amazed, loud] The sun just... DIDN'T COME!",
a04="[excited, building up] In seven days, this whole town will have ONE light left. One! [intense] And it will be up to YOU, if it goes out.",
b01="[energetic, amused] But yesterday, you didn't know that! Yesterday, the sun was in your face, and you said what you always say. [groaning] Five more minutes!")
if __name__=='__main__':
    import re; from script import L; T={l['id']:l['tx'] for l in L}; n=lambda t:[re.sub('[^a-z0-9]','',w.lower()) for w in re.sub(r'\[[^\]]*\]',' ',t).split()]
    assert all(n(SAY[i])==n(T[i]) for i in SAY); c=len('\n\n'.join(SAY.values())); print('OK',c,'characters, about',round(c*.45),'credits')
