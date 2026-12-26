import sys; sys.argv=['x','none']; exec(open('ep1/render.py').read().split("if __name__")[0].replace("os.path.abspath(__file__)","'/home/user/blue-hoodie-studio/ep1/render.py'"))
import post
for ids in([68,130],[129,134]):
    st=SHOTS[ids[0]]['set'] if ids[0]!=129 else 'str'; T=Stage(E,st); os.makedirs('/tmp/j',exist_ok=True); L=[SHOTS[i] for i in ids if SHOTS[i]['set']==st]
    for s in L: T.plate(s,f'/tmp/j/p{s["i"]}.png',res=(1056,594),spp=6)
    T.go_live(960,540,6)
    for s in L:
        T.use(s,f'/tmp/j/p{s["i"]}.png')
        for q in(.05,.5,.95): t=s['t0']+q*(s['t1']-s['t0']); f=f'/tmp/j/t{s["i"]}_{q}.png'; T.frame(s,t,f); from PIL import Image; im=Image.open(f).convert('RGB').resize((1920,1080)); Image.fromarray(np.clip(post.grade(im,s,t),0,255).astype('u1')).resize((640,360)).save(f)
