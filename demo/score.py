"""Single timeline for picture and sound."""
import soundfile as sf
import os,sys; B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,B+'../engine')
def dur(i): return sf.info(f'{B}audio/{i}.wav').duration
FPS=24; Q=lambda x: round(x*FPS)/FPS
V={}; SH=[]
def cut(name,t1): t0=SH[-1][2] if SH else 0.; SH.append((name,t0,Q(t1)))
def say(i,t): V[i]=Q(t); return t+dur(i)
e=say('n1',.35);           cut('wide',V['n1']+1.75); cut('pull',e+.12)
e=say('n2',e+.16);         cut('read',V['n2']+dur('n2')*.55); cut('date',e+.02); cut('board',e+.72)
cut('eyes',SH[-1][2]+.72)
e=say('n3',SH[-1][2]+.10); cut('line',V['n3']+dur('n3')*.66); cut('window',e+.22)
e=say('n4',e+.28);         cut('lookup',V['n4']+dur('n4')*.40); cut('clock',e+.18)
e=say('f1',e+.30);         cut('friend',e+.12)
cut('tense',SH[-1][2]+1.35); cut('tick',SH[-1][2]+.85)
TICK=SH[-1][1]+.38
cut('smash',SH[-1][2]+.92); HIT=Q(SH[-1][1]+.46)
cut('slow',SH[-1][2]+1.75)
e=say('n6',SH[-1][2]+.38); cut('class',V['n6']+dur('n6')*.30); cut('after',V['n6']+dur('n6')*.58); cut('floor',V['n6']+dur('n6')*.80); cut('after2',e+.35)
e=say('n7',e+.25);         cut('newline',e+.95); INK=V['n7']+dur('n7')*.52
e=say('n8',SH[-1][2]+.05); cut('eyes2',e+.15)
e=say('n9',e+.40);         cut('behind',e+.25); FLICK=V['n9']+dur('n9')*.30
b=SH[-1][2]; e=say('b1',b+.62); cut('door',e+.30)
cut('last',SH[-1][2]+.62); cut('title',SH[-1][2]+2.3)
END=SH[-1][2]; S={n:(a,b) for n,a,b in SH}
if __name__=='__main__':
    for n,a,b in SH: print('%-8s %6.2f %6.2f  %.2f'%(n,a,b,b-a))
    print(V,'HIT',HIT,'END',END)
