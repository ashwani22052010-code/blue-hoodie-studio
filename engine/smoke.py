import time; t=time.time(); from world import *; import toon
reset(); W=build(); s=bpy.context.scene; A=Char('boy'); set_light((-.35,-.66,.67)); A.pose(x=HERO[0],y=HERO[1],pz=-1.5,fL=(-.6,-1.35,0),fR=(.6,-1.35,0)); A.face(); print('T build',round(time.time()-t,1),flush=True)
def r(n):
    t=time.time(); s.render.filepath=f'/tmp/{n}.png'; bpy.ops.render.render(write_still=True); print('T',n,round(time.time()-t,1),flush=True)
look(W['cam'],(-3.4,-5.5,5.6),(-7.4,3.4,5.0),35); plate_setup(2112,1188,16); r('smoke_plate')
for o in W['world_objs']: o.hide_render=True
c=s.cycles; c.samples=10; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=24; s.render.resolution_x=1920; s.render.resolution_y=1080
for i in range(3): A.pose(x=HERO[0],y=HERO[1],pz=-1.5,cp=.05*i); r('smoke_live%d'%i)
