"""Everybody else in the world. A street, a school, a shop is never empty. Each name is a person with own hair, body and clothes; use them like the main cast.
stu0-stu11 students (even boys, odd girls), kidA kidB small ones, teach (madam), sir, guard, chai (tea man), shop (shopkeeper), aunty0-2, uncle0-2, worker"""
from people import PEOPLE,P_
BLK,BRN,DBR,GRY='#24222E','#4A2E22','#33241F','#B9BABF'
_b=lambda **k: dict(dict(leg=.80,tor=.86,w=.90,d=.92,aw=.90,lw=.90,hand=.92,shoe=.92),**k); _g=lambda **k: dict(dict(leg=.80,tor=.78,w=.80,d=.86,form='girl',bust=.05,aw=.86,lw=.80,hipw=.92,hand=.88,shoe=.90),**k)
L1=lambda **k: dict(dict(ey=-.06,by=.26,my=-.52),**k); NAVY,SKY='#2C3C66','#EAF1F8'
def add(n,**k): PEOPLE.setdefault(n,P_(**k))
SH=['short','curly','side','short','side','curly']; HC=[BLK,BLK,DBR,BRN,BLK,DBR]; JK=[None,None,'#8B2F3A',None,'#2F6B55',None]
for i in range(6):
    j=dict(jacket='zip',jc=JK[i],gap=(.40,.39,.36),slv='band',slc=JK[i],collar='flap') if JK[i] else dict(collar='shirt',shirt=SKY,sleeve='short' if i%3==0 else None,slv='band')
    add(f'stu{2*i}',b=_b(leg=.76+.02*(i%3),w=.86+.05*(i%2),belly=.10*(i==5)),sc=1.02+.035*(i%4),top=SKY,cloth='shirt',pants=NAVY,legs='straight',legt='trouser',shoe='#22222A',feet='leather',hair=SH[i],hairc=HC[i],pack=('#C8452F','#2E7D6B','#4A4E9A','#D99A22','#7A3E72','#3A6EA5')[i],glass='thin' if i==3 else None,lay=L1(lash=0),**{k:v for k,v in j.items() if v is not None})
HG=['close','mother','sister','close','grandma','mother']
for i in range(6):
    h=HG[i]; ad=dict(tie=('#D8433E','#2F8F6B','#E0A326')[i%3],clip='#D8433E',bow=HC[(i+2)%6],petal=HC[(i+2)%6],pin='#D8433E',band='#D8433E')
    add(f'stu{2*i+1}',b=_g(leg=.76+.02*(i%3),**(dict(form='girl') if h!='sister' else {})),sc=1.03+.03*(i%4),top=SKY,cloth='shirt',slv='band',collar='shirt',shirt=SKY,skirt=dict(col=NAVY,top=.92,hem=1.12,drop=.34,line='#1D2948'),shoe='#22222A',feet='flat',hair=h,hairc=HC[(i+2)%6],plain=1,cols=ad,pack=('#D9568A','#3A6EA5','#8E5AA8','#2E7D6B','#D98A22','#B5443A')[i],glass='round' if i==4 else None,lay=L1(lash=1,cx=.55,cy=-.34,bl=.9,**(dict(ey=-.14,by=.14,my=-.58) if h=='grandma' else dict(ey=-.12,by=.20))))
S_=dict(leg=.46,tor=.42,w=.70,d=.72,form='kid',arm=.62,aw=.62,lw=.72,hand=.60,shoe=.64,neck=1.10,nk=.22,hipw=.86)
add('kidA',b=S_,sc=1.10,top=SKY,cloth='shirt',sleeve='short',pants=NAVY,legs='straight',shoe='#22222A',hair='short',hairc=BLK,lay=dict(ey=-.13,by=.17,my=-.50)); add('kidB',b=S_,sc=1.06,top=SKY,cloth='shirt',sleeve='short',overall=NAVY,pants=NAVY,legs='straight',shoe='#22222A',hair='sister',hairc=DBR,cols=dict(tie='#FFC83B',clip='#FFC83B'),lay=dict(ey=-.13,by=.17,my=-.50,lash=1,cx=.60,cy=-.38,bl=1.))
W=lambda **k: dict(dict(leg=.84,tor=.82,w=.90,d=.96,form='girl',bust=.12,aw=.92,hand=.88,shoe=.95),**k)
def lady(n,top,long,shawl,hair,hc,w=.92,glass=None,sc=1.17,pet='#F4F4F0'): add(n,b=W(w=w,d=w+.04,belly=.06*(w>.95)),sc=sc,top=top,cloth='blouse',slv='rib',skirt=dict(col=long,top=.96,hem=1.10,drop=.98,line='#3A2A34'),shoe='#7A4A2C',feet='low',hair=hair,hairc=hc,plain=1,cols=dict(pin='#E0A326',petal=pet,band=hc,bow=hc,tie=hc),shawl=shawl,glass=glass,lay=dict(ey=-.13,by=.16,my=-.58,cx=.60,cy=-.42,bl=.8,lash=1,brow=.8))
lady('teach','#B5443A','#E9C46A','#E9C46A','grandma',BLK,.88,'thin',1.18); lady('aunty0','#2E7D6B','#D9568A','#D9568A','grandma',BLK,1.02); lady('aunty1','#8E5AA8','#3A6EA5','#F2B632','mother',DBR,.92); lady('aunty2','#D98A22','#7A3E72','#7A3E72','grandma',GRY,1.0,'round',1.12)
def man(n,top,cloth,pants,hair,hc,sc=1.24,w=.94,tache=None,**k): add(n,b=_b(leg=.79,tor=.90,w=w,d=w+.04,form='stout' if w>.98 else 'boy',belly=.12*(w>.98),hand=1.,shoe=1.),sc=sc,top=top,cloth=cloth,slv='rolled' if k.pop('roll',0) else 'band',pants=pants,legs='straight',legt='trouser',shoe='#4A3428',feet='leather',hair=hair,hairc=hc,tache=tache,tachec=hc if tache else None,lay=dict(ey=-.04,by=.32,my=-.62,tz=-.42,er=.90,brow=.95,wr=1),**{a:b for a,b in k.items() if b is not None})
man('sir','#F2EFE6','shirt','#5A4A3E','side',BLK,collar='shirt',shirt='#F2EFE6',glass='thin'); man('guard','#9C8A5A','shirt','#6E6040','cap','#6E6040',tache='walrus',w=1.0,collar='shirt',shirt='#9C8A5A',cols=dict(strap='#E0A326',bill='#4E4430')); man('chai','#E7DDC4','undertee','#6B7A8C','curly',BLK,tache='walrus',w=1.02,scarf='#D8433E',apron=dict(col='#7FA8B8',drop=1.1)); man('shop','#7FB0C8','shirt','#5A4A3E','dad',GRY,tache='walrus',w=1.04,collar='shirt',shirt='#7FB0C8',glass='round')
man('uncle0','#D98A22','sweatervest','#4A4E5A','short',BLK,collar='shirt',shirt='#F2EFE6',slc='#F2EFE6'); man('uncle1','#F2EFE6','shirt','#3A4256','side',DBR,collar='shirt',shirt='#F2EFE6',tache='handle'); man('uncle2','#5B8C5A','sweater','#6B5A48','grandpa',GRY,sc=1.20,glass='round'); man('worker','#E8742A','tee','#3E4A5C','short',BLK,sc=1.18)
for v in PEOPLE.values():
    for k in [k for k,x in v.items() if x is None]: del v[k]
