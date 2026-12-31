"""Not a film: a few test shots to look at how people are drawn (hands, lines, shadows, faces). FILM=lookdev DRAFT=1 python studio/look.py t1-t8 out.jpg"""
LANG='en'
L=[dict(id=f't{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,9)]
VOICES={}; PITCH={}; SPEED=dict(e=1.); PAUSE={}
L+=[dict(id=f'g{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,9)]      # g: how things are gripped
L+=[dict(id=f'c{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,5)]      # c: the other people
L+=[dict(id=f's{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,3)]      # s: shoes from near
L+=[dict(id=f'r{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,26)]
L+=[dict(id=f'w{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,17)]      # r: the body from all sides and in motion
L+=[dict(id=f'x{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,5)]
L+=[dict(id=f'h{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,5)]
L+=[dict(id=f'k{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,5)]
L+=[dict(id=f'v{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,5)]
L+=[dict(id=f'j{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,4)]
L+=[dict(id=f'q{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,19)]
L+=[dict(id=f'y{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,26)]
L+=[dict(id=f'w{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,17)]
L+=[dict(id=f'a{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,17)]      # a: ages of the hero, trousers of the women, the walk
L+=[dict(id=f'd{i}',who='e',how='',tx='one two three four five six seven eight nine ten') for i in range(1,13)]      # d: the dragon Toast, small to huge
