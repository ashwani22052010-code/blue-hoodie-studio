"""opening (the demo) + 199 clips + end card, one sound track"""
import os,sys,subprocess,glob,re,math; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import post,numpy as np; from post import *; from shots import SHOTS,V,START,END0,END; from PIL import ImageDraw,ImageFont
D='/home/user/hoodie-demo/'; FT=lambda f,s:ImageFont.truetype(f'../engine/fonts/{f}.ttf',s); ENC=['-c:v','libx264','-crf','17','-preset','medium','-bf','0','-g','48','-pix_fmt','yuv420p','-video_track_timescale','12288','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def card(t):
    u=t-END0; im=Image.new('RGB',(W,H),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(120,H,104): d.line((0,y,W,y),fill=(176,200,226),width=4)
    d.line((250,0,250,H),fill=(232,140,140),width=5)
    def wr(s,y,sz,c,t0,dd):
        global Image
        f=FT('kalam-latin-700',sz); w=d.textlength(s,font=f); L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text(((W-w)/2,y),s,font=f,fill=255); p=max(0,min(1,(u-t0)/dd)); L.paste(0,(int((W-w)/2+(w+14)*p),0,W,H)); return Image.composite(Image.new('RGB',(W,H),c),im,L)
    im=wr('Kal ki Chitthi',210,190,(150,14,20),.25,.8); im=wr('Tum bhaagoge...',520,104,(28,48,140),V['z01']-END0+1.9,.7); im=wr('ya aankhein band karoge?',660,104,(28,48,140),V['z01']-END0+2.9,.9); im=wr('Part 2 jald',850,84,(90,90,100),END-END0-2.1,.5)
    z=1+.012*u; cw,ch=W/z,H/z; im=im.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2)); return np.asarray(im,'f4')*vg(.24)*min(1,u/.1)*max(0,min(1,(END-t)/.7))
def enc_card(out,only=None):
    if only is not None: Image.fromarray(np.clip(card(only),0,255).astype('u1')).save('/tmp/card.png'); return
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',*ENC,out],stdin=subprocess.PIPE)
    for f in range(round(END0*24),round(END*24)): p.stdin.write(np.clip(card(f/24)+GR[(f//2)%6],0,255).astype('u1').tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    m=sys.argv[1]; os.makedirs('/tmp/out',exist_ok=True)
    if m=='card': enc_card(None,END-1.0)
    if m=='prep': enc_card('/tmp/out/end.mp4'); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'Kal_Ki_Chitthi_demo.mp4','-an','-frames:v',str(round(START*24)),*ENC,'/tmp/out/open.mp4'],check=True)
    if m=='join':
        S=[f'/tmp/out/seg/{s["i"]:03d}.mp4' for s in SHOTS]; miss=[s for s in S if not os.path.exists(s)]; print('missing',len(miss),miss[:9])
        if miss and 'force' not in sys.argv: sys.exit(1)
        open('/tmp/out/l.txt','w').write(''.join(f"file '{f}'\n" for f in ['/tmp/out/open.mp4',*[s for s in S if s not in miss],'/tmp/out/end.mp4']))
        subprocess.run(f"ffmpeg -y -loglevel error -i {D}audio/mix.wav -i /tmp/ep_mix.wav -filter_complex '[0]atrim=0:{round(START*24)/24},asetpts=N/SR/TB,aformat=channel_layouts=stereo[a];[1]aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1' /tmp/out/all.wav",shell=True,check=True)
        subprocess.run('ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/out/l.txt -i /tmp/out/all.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart /tmp/out/ep1.mp4',shell=True,check=True)
