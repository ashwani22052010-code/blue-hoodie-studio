"""opening + 199 clips + end card, one sound track.   join.py audio | end | join <folder with clips> <out.mp4>"""
import os,sys,subprocess,glob,re,math,shutil; HERE=os.path.dirname(os.path.abspath(__file__)); CWD=os.getcwd(); os.chdir(HERE)   # paths given by the caller belong to CWD
import post,numpy as np; from post import *; from shots import SHOTS,V,START,END0,END; from PIL import ImageDraw,ImageFont
K=W/1920; FT=lambda f,s:ImageFont.truetype(f'../engine/fonts/{f}.ttf',round(s*K)); ENC=['-c:v','libx264','-crf','15','-preset','medium','-bf','0','-g','48','-pix_fmt','yuv420p','-video_track_timescale','12288','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']; NO=25
def card(t):
    u=t-END0; im=Image.new('RGB',(W,H),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(120,1080,104): d.line((0,y*K,W,y*K),fill=(176,200,226),width=round(4*K))
    d.line((250*K,0,250*K,H),fill=(232,140,140),width=round(5*K))
    def wr(s,y,sz,c,t0,dd):
        global Image
        f=FT('kalam-latin-700',sz); w=d.textlength(s,font=f); L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text(((W-w)/2,y*K),s,font=f,fill=255); p=max(0,min(1,(u-t0)/dd)); L.paste(0,(int((W-w)/2+(w+14*K)*p),0,W,H)); return Image.composite(Image.new('RGB',(W,H),c),im,L)
    im=wr('Kal ki Chitthi',210,190,(150,14,20),.25,.8); im=wr('Tum bhaagoge...',520,104,(28,48,140),V['z01']-END0+1.9,.7); im=wr('ya aankhein band karoge?',660,104,(28,48,140),V['z01']-END0+2.9,.9); im=wr('Part 2 jald',850,84,(90,90,100),END-END0-2.1,.5)
    z=1+.012*u; cw,ch=W/z,H/z; im=im.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2)); return np.asarray(im,'f4')*vg(.24)*min(1,u/.1)*max(0,min(1,(END-t)/.7))
def enc_card(out,only=None):
    if only is not None: Image.fromarray(np.clip(card(only),0,255).astype('u1')).save('/tmp/card.png'); return
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',*ENC,out],stdin=subprocess.PIPE)
    for f in range(round(END0*24),round(END*24)): p.stdin.write(np.clip(card(f/24)+GR[(f//2)%6],0,255).astype('u1').tobytes())
    p.stdin.close(); assert p.wait()==0
def probe(f): w,h,n=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:3]; return int(w),int(h),int(n)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='card': enc_card(None,END-1.0)
    if m=='audio':   # opening sound + episode sound -> track.m4a, kept in the repository
        subprocess.run(f"ffmpeg -y -loglevel error -i {os.path.join(CWD,sys.argv[2])} -i /tmp/ep_mix.wav -filter_complex '[0]atrim=0:{round(START*24)/24},asetpts=N/SR/TB,aformat=channel_layouts=stereo[a];[1]aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1' -c:a aac -b:a 320k track.m4a",shell=True,check=True)
    if m=='join':
        import score_len as sl; D,out=[os.path.join(CWD,x) for x in sys.argv[2:4]]; enc_card(D+'/end.mp4')
        want=[(f'o{i:02d}',n) for i,n in enumerate(sl.opening())]+[(f"{s['i']:03d}",round(s['t1']*24)-round(s['t0']*24)) for s in SHOTS]+[('end',round(END*24)-round(END0*24))]
        bad=[]
        for f,n in want:
            p=f'{D}/{f}.mp4'
            if not os.path.exists(p): bad.append((f,'missing')); continue
            q=probe(p)
            if q!=(W,H,n): bad.append((f,q,'should be',(W,H,n)))
        print('clips',len(want),'BAD',bad)
        if bad: sys.exit(1)
        open(D+'/l.txt','w').write(''.join(f"file '{D}/{f}.mp4'\n" for f,_ in want))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',D+'/l.txt','-i','track.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out],check=True); print('FILM',probe(out),'expected',sum(n for _,n in want),'frames',round(os.path.getsize(out)/1e6),'MB')
