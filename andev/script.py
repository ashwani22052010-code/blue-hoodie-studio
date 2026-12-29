"""test studio for animals and the places of 'hear'"""
LANG='en'; L=[dict(id=f'{k}{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for k in 'adp' for i in range(1,25)]
finish=0; VOICES={}; PITCH=dict(e=(85,150)); SPEED=dict(e=.97); PAUSE={}
L+=[dict(id=f'q{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,25)]
