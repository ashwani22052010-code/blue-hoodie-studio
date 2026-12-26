"""The owner's sheets, answered in 3D: python engine/model_sheet.py [names]  -> library/cast_<name>.jpg (all round, expressions, poses)"""
import sys,os,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); want=sys.argv[1:]; sys.argv=['x']
from rigbase import reset; from people import *; from things import *; import toon; from poses import POSES; from PIL import Image as PI,ImageDraw as PD,ImageFont as PF
FACES=dict(boy='happy shocked crying angry blushing excited confused laughing thinking tired determined scared',sporty='determined cheering tired focused laughing competitive',rocker='cool rocking surprised shy concentrating singing',grandma='laughing surprised warm sad wise stern',chef='happy furious tasting panicked laughing wink',cool='smirk unimpressed surprised wink serious bored cool',mother='warm laughing worried surprised loving determined tired tearful proud',father='gentle proud surprised stern tired happy laughing thoughtful',grandpa='wise nostalgic surprised grumpy proud asleep chuckling',sister='giggling pouting amazed crying sleepy mischievous laughing blushing',best='confident hyped shocked teasing confused determined laughing smug',close='friendly excited competitive blushing surprised playful laughing pouting',nerd='curious happy nervous tongueout embarrassed content thinking startled')
def strike(T,A,name,rot0=0.):
    q=POSES[A.who][name]; p={k:v for k,v in q['p'].items() if k not in('gx','gy')}; p['z']=p.get('z',0)*A.sc; p['rot']=p.get('rot',0)+rot0; A.pose(**p); f=dict(EXPR[q['f']]); f.update({k:v for k,v in q['p'].items() if k in('gx','gy')}); s=set(A.on); A.on=(s|set(q['on']))-({'neckphones'} if 'phones' in q['on'] else set()); A.face(**f); A.vis(True); A.on=s; T.hide(); place(T,A,q['th'])
if __name__=='__main__':
    reset(); s=bpy.context.scene; [x.clear() for x in(toon.LN,toon.TN,toon.USERS,toon.IMG,toon.OLD)]
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.82,.88,.91,1); cam=D.cameras.new('c'); co=link(D.objects.new('c',cam)); s.camera=co
    s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=8; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=24; c.use_adaptive_sampling=False; s.render.use_persistent_data=True; s.view_settings.view_transform='Standard'
    def snap(W,H,z,d,lens=85): cam.lens=lens; co.location=(0,-d,z); co.rotation_euler=(math.pi/2,0,0); toon.CAM[0]=(0,-d,z); set_light((-.30,-.62,.74)); s.render.resolution_x=W; s.render.resolution_y=H; p=f'/tmp/ms_{os.getpid()}.png'; s.render.filepath=p; bpy.ops.render.render(write_still=True); return PI.open(p).convert('RGB')
    FT=PF.truetype(HERE+'/fonts/kalam-latin-700.ttf',26); os.makedirs(HERE+'/../library',exist_ok=True)
    for n in want or list(PEOPLE):
        A=Person(n); T=Things(); F_=FACES[n].split(); Q=list(POSES[n]); W=1920; cw,ch=480,620; fc=min(9,len(F_)); fw=W//fc if len(F_)<=9 else W//6; fr=-(-len(F_)*fw//W); pw=W//4; pr=-(-len(Q)//4); fh=int(fw*.95); ph=560
        I=PI.new('RGB',(W,60+ch+fr*(fh+34)+pr*(ph+34)),(233,241,245)); d=PD.Draw(I); d.text((24,14),n,font=FT,fill=(20,30,60)); top=A.sc*(A.hz0+1.1)+(1.2 if n=='chef' else .7 if n=='grandma' else .3)
        for i,r in enumerate((0,.6,1.52,math.pi)): A.pose(rot=r); A.face(**EXPR['neutral']); A.vis(True); T.hide(); I.paste(snap(cw,ch,top/2,top*2.95),(i*cw,60))
        y=60+ch
        for i,f in enumerate(F_): A.pose(rot=.12); s0=set(A.on); A.on|={'shades'} if f=='cool' else set(); A.face(**EXPR[f]); A.vis(True); A.on=s0; I.paste(snap(fw,fh,A.sc*(A.hz0+.12),A.sc*8.2),(i*fw%W,y+i*fw//W*(fh+34))); d.text((i*fw%W+20,y+i*fw//W*(fh+34)+fh),f,font=FT,fill=(20,30,60))
        y+=fr*(fh+34)
        for i,q in enumerate(Q): strike(T,A,q); I.paste(snap(pw,ph,top*.50+.25,max(8.,top)*3.05),(i%4*pw,y+i//4*(ph+34))); d.text((i%4*pw+20,y+i//4*(ph+34)+ph),q,font=FT,fill=(20,30,60))
        A.vis(False); T.hide(); I.save(HERE+f'/../library/cast_{n}.jpg',quality=90); print('SHEET',n,flush=True)
