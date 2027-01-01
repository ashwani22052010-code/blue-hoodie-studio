"""Faces of the cast, drawn like the owner's model sheets (sheets/*.webp).
Two kinds of eyes, as on the sheets: small black ovals with a glint for everyday life, big outlined ones only for shock, fear and joy.
Coordinates: x to the right, y up, 1 = head radius, (0,0) = middle of the face."""
import cairo,math,numpy as np
import toon
from toon import FACE,FS
TAU=math.tau
# new switches; the old faces of episode 1 do not know them and are not changed by them
FACE.update(ek=None,ekL=None,ekR=None,mk=None,sk=0.,bags=0.,tears=0.,crease=0.,hatch=0.,band=0.,red=0.,lines=0.,puff=0.,nose=0.,bt=1.,drool=0.,shd=0.)
# where things sit on each kind of head: eyes, brows, mouth, cheeks
LAY=dict(ex=.365,ey=.03,by=.45,my=-.47,cx=.59,cy=-.24,er=1.,bg=None,wr=0,bl=0.,lash=0,brow=1.,smile=0,tooth=(1,1,1),soot=0)
INK=(.120,.030,.400)
def pface(p,res=1024,lay=None):
    q=dict(FACE); q.update(ms=.5,mw=.28,blush=0.); q.update({k:v for k,v in p.items() if k in FACE}); P=type('P',(),q); Y=dict(LAY); Y.update(lay or {}); Y=type('L',(),Y)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,res,res); c=cairo.Context(s); c.scale(res/(2*FS),-res/(2*FS)); c.translate(FS+P.fx,-FS+P.fy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    K=lambda a=1.: c.set_source_rgba(*INK,a)
    def el(x,y,a,b): c.save(); c.translate(x,y); c.scale(max(a,1e-4),max(b,1e-4)); c.arc(0,0,1,0,TAU); c.restore()
    def line(pts,w): c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*v) for v in pts[1:]]; c.stroke()
    def curve(p0,p1,p2,p3,w): c.set_line_width(w); c.move_to(*p0); c.curve_to(*p1,*p2,*p3); c.stroke()
    # ---- skin tones under everything
    if Y.soot:      # ash on a face after a bang: soft grey smudges, the face stays white (never a dark face)
        r_=np.random.default_rng(int(Y.soot))
        for bx_,by_,s_ in((-.52,-.30,.20),(.60,-.10,.17),(.10,.62,.24),(-.30,.55,.13),(.34,-.72,.15),(-.70,.20,.12),(.52,.45,.12)):
            for _ in range(5): x_,y_,q_=bx_+r_.uniform(-.10,.10),by_+r_.uniform(-.07,.07),s_*r_.uniform(.5,1.); c.set_source_rgba(.42,.41,.48,.34); el(x_,y_,q_*1.25,q_*.72); c.fill()
    if P.gloom>0:
        g=cairo.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,.45,.48,.78,.60*P.gloom); g.add_color_stop_rgba(.5,.45,.48,.78,.36*P.gloom); g.add_color_stop_rgba(1,.45,.48,.78,0); c.save(); c.translate(0,Y.ey+.14); c.scale(.85,.48); c.set_source(g); c.arc(0,0,1,0,TAU); c.fill(); c.restore()
    if P.red>0:
        g=cairo.RadialGradient(0,Y.cy+.12,0,0,Y.cy+.12,.95); g.add_color_stop_rgba(0,.96,.42,.42,.62*P.red); g.add_color_stop_rgba(.55,.97,.55,.53,.42*P.red); g.add_color_stop_rgba(1,.97,.7,.7,0); c.save(); c.scale(1,.55); c.translate(0,(Y.cy+.1)*.8); c.set_source(g); c.arc(0,Y.cy+.12,.95,0,TAU); c.fill(); c.restore()
    bl=max(P.blush,Y.bl)
    if P.band>0:   # one blush from cheek to cheek
        g=cairo.RadialGradient(0,0,0,0,0,1); [g.add_color_stop_rgba(a,.98,.58,.56,b*P.band) for a,b in((0,.72),(.6,.55),(1,0))]; c.save(); c.translate(0,Y.cy+.02); c.scale(.86,.25); c.set_source(g); c.arc(0,0,1,0,TAU); c.fill(); c.restore()
        c.set_source_rgba(.86,.36,.36,.85*P.band)
        for i in range(12): x=-.62+i*.113; line([(x-.035,Y.cy-.055),(x+.045,Y.cy+.065)],.016)
    elif bl>0:
        for x in(-Y.cx,Y.cx):
            c.save(); c.translate(x,Y.cy); c.scale(1,.66); g=cairo.RadialGradient(0,0,0,0,0,.20); g.add_color_stop_rgba(0,.98,.62,.60,.72*bl); g.add_color_stop_rgba(.6,.98,.66,.64,.52*bl); g.add_color_stop_rgba(1,.98,.7,.7,0); c.set_source(g); c.arc(0,0,.20,0,TAU); c.fill(); c.restore()
            if P.hatch>0:
                c.set_source_rgba(.86,.36,.36,.9*P.hatch)
                for i in(-1,0,1): line([(x+i*.075-.03,Y.cy-.05),(x+i*.075+.04,Y.cy+.06)],.018)
    if P.freckle:
        c.set_source_rgba(.75,.42,.30,.8)
        for x in(-1,1):
            for a,b in((.50,0),(.60,-.05),(.69,.01),(.56,-.11)): el(x*a,Y.cy+.06+b,.017,.017); c.fill()
    if Y.wr:   # the years: forehead, corners of the eyes, beside the mouth
        c.set_source_rgba(.62,.62,.68,.85)
        for i,(y,w) in enumerate(((.70,.17),(.625,.28))[:1+(Y.wr>1)]): curve((-w,y-.012),(-w*.4,y+.03),(w*.4,y+.03),(w,y-.012),.016)
        for x in(-1,1):
            curve((x*.36,-.30),(x*.44,-.38),(x*.47,-.46),(x*.45,-.56),.017)
            if Y.wr>1: [line([(x*.80,Y.ey+a),(x*.88,Y.ey+b)],.014) for a,b in((-.10,-.07),(-.17,-.18))]; curve((x*(Y.ex-.13),Y.ey-.20),(x*Y.ex,Y.ey-.235),(x*(Y.ex+.08),Y.ey-.22),(x*(Y.ex+.14),Y.ey-.18),.013)
    if P.hurt>0:
        c.set_line_width(.026)
        for x,y,a,l in((-.66,.02,.5,.20),(-.60,-.05,.5,.16),(.52,-.52,-.7,.17),(.60,-.50,-.7,.12)): c.set_source_rgba(.78,.12,.12,P.hurt); c.move_to(x-l/2*math.cos(a),y-l/2*math.sin(a)); c.line_to(x+l/2*math.cos(a),y+l/2*math.sin(a)); c.stroke()
        for x,y,r in((.70,.22,.17),(-.35,-.72,.15),(.05,.86,.16)):
            g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,.25,.20,.18,.55*P.hurt); g.add_color_stop_rgba(1,.25,.2,.18,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
        c.save(); c.translate(.34,.80); c.rotate(-.5); c.rectangle(-.20,-.065,.40,.13); c.set_source_rgba(.93,.74,.55,1); c.fill_preserve(); K(); c.set_line_width(.022); c.stroke(); c.rectangle(-.06,-.065,.12,.13); c.set_source_rgba(.84,.62,.44,1); c.fill(); c.restore()
    if P.nose>0: K(.8); curve((.02,Y.ey-.16),(.075,Y.ey-.22),(.07,Y.ey-.29),(-.005,Y.ey-.28),.018)
    # ---- eyes
    for sd,o in((-1,P.oL),(1,P.oR)):
        x,y=sd*Y.ex,Y.ey; ek=(P.ekL if sd<0 else P.ekR) or P.ek or ({'happy':'happy','closed':'closed','squeeze':'squeeze'}.get(P.eye,'dot')); gx,gy=P.gx*.075,P.gy*.07
        def lashes(px,py,rx,ry,n=2,dn=False):
            K()
            for i in range(n): a=(.35+.42*i)*(1 if not dn else -.6); line([(px+sd*rx*math.cos(a),py+ry*math.sin(a)),(px+sd*(rx+.075)*math.cos(a)+sd*.015,py+(ry+.075)*math.sin(a))],.026)
        if o<=.06 and ek not in('happy','squeeze','shut'): ek='closed'
        if P.bags>0:
            c.set_source_rgba(.70,.69,.84,.75*P.bags); c.move_to(x-.19,y-.05); c.curve_to(x-.12,y-.20,x+.12,y-.20,x+.19,y-.05); c.curve_to(x+.08,y-.11,x-.08,y-.11,x-.19,y-.05); c.fill(); K(.75*P.bags); curve((x-.11,y-.125),(x-.05,y-.165),(x+.06,y-.165),(x+.12,y-.115),.018)
        if ek=='dot':
            rx,ry=.088*Y.er*min(1.15,P.ps),.158*Y.er*min(1.2,max(.10,o))*(1+.0*P.es); px,py=x+gx,y+gy; c.save()
            if abs(P.lid)>.01 or P.low>0:   # a frown leans on the eye
                yy=py+ry*(1-1.0*min(1,abs(P.lid)*1.6)); sl=P.lid*sd*.6; c.move_to(px-.5,yy-sl*.5); c.line_to(px+.5,yy+sl*.5); c.line_to(px+.5,py-.6); c.line_to(px-.5,py-.6); c.close_path(); c.clip()
            el(px,py,rx,ry); K(); c.fill()
            if Y.er>1.2:      # big glossy eyes: a warmer bottom, one large and one small light
                c.save(); el(px,py,rx,ry); c.clip(); g=cairo.RadialGradient(px,py-ry*.75,0,px,py-ry*.75,ry*1.1); g.add_color_stop_rgba(0,.36,.20,.80,.75); g.add_color_stop_rgba(1,.36,.20,.80,0); c.set_source(g); c.paint(); c.restore()
                if o>.45: c.set_source_rgb(1,1,1); el(px-rx*.30,py+ry*.42,rx*.34,ry*.25*min(1,o)); c.fill(); el(px+rx*.34,py-ry*.40,rx*.16,ry*.115); c.fill()
            elif o>.45: el(px-.022*Y.er,py+ry*.42,.030*Y.er,.050*Y.er*min(1,o)); c.set_source_rgb(1,1,1); c.fill()
            c.restore()
            if P.low>0: K(); curve((x-.15,y-ry*.75),(x-.06,y-ry*1.25),(x+.06,y-ry*1.25),(x+.15,y-ry*.75),.020)
            if Y.lash or P.lash: lashes(px,py+.02,rx,ry*.9)
        elif ek in('wide','joy'):
            jo=ek=='joy'; rx,ry=.232*P.es*Y.er,.285*P.es*Y.er*(1 if not jo else .98); c.save()
            if jo: c.move_to(x-1,y-ry*.42); c.curve_to(x-.12,y-ry*.42+.07,x+.12,y-ry*.42+.07,x+1,y-ry*.42); c.line_to(x+1,y+1); c.line_to(x-1,y+1); c.close_path(); c.clip()
            el(x,y,rx,ry); c.set_source_rgb(1,1,1); c.fill_preserve(); c.save(); c.clip(); px,py=x-sd*.05*(1-min(1,abs(P.gx)))+P.gx*.12,y+P.gy*.12-(0 if jo else .01); a,b=(.098,.165) if jo else(.072*P.ps,.108*P.ps); el(px,py,a,b); K(); c.fill()
            el(px-.028,py+b*.42,a*.36,b*.32); c.set_source_rgb(1,1,1); c.fill()
            if jo: el(px+.035,py-b*.42,a*.24,b*.18); c.fill()
            c.restore(); K(); c.set_line_width(.030); el(x,y,rx,ry); c.stroke(); c.restore()
            if jo: K(); curve((x-rx*.86,y-ry*.42),(x-.08,y-ry*.42+.06),(x+.08,y-ry*.42+.06),(x+rx*.86,y-ry*.42),.026)
            elif P.gloom>.3: K(.7); curve((x-.10,y-ry-.05),(x-.03,y-ry-.085),(x+.05,y-ry-.08),(x+.13,y-ry-.03),.016)
            if Y.lash or P.lash: lashes(x,y,rx,ry)
        elif ek=='half':   # flat lid, cool or bored
            l=P.lid*sd*.55; ry=.135*Y.er; hw=.165; K(); c.save(); c.move_to(x-1,y-l*1+.02); c.line_to(x+1,y+l*1+.02); c.line_to(x+1,y-1); c.line_to(x-1,y-1); c.close_path(); c.clip(); el(x+gx,y+.02,.092*Y.er,ry); c.fill()
            el(x+gx-.028,y-.035,.020,.026); c.set_source_rgb(1,1,1); c.fill(); c.restore(); K(); line([(x-hw,y+.02-l*hw),(x+hw,y+.02+l*hw)],.044)
            if Y.lash or P.lash: line([(x+sd*hw,y+.02+l*hw*sd),(x+sd*(hw+.07),y+.065+l*hw*sd)],.024)
        elif ek=='tired':
            K(); c.save(); c.move_to(x-1,y+sd*.22); c.line_to(x+1,y-sd*.22); c.line_to(x+1,y-1); c.line_to(x-1,y-1); c.close_path(); c.clip(); el(x+gx,y+.01,.088*Y.er,.105*Y.er); c.fill(); c.restore(); curve((x-.18,y+sd*.040-.005),(x-.06,y+sd*.018+.03),(x+.06,y-sd*.018+.03),(x+.18,y-sd*.040-.005),.040)
        elif ek=='happy':
            K(); curve((x-.165,y-.055),(x-.10,y+.115),(x+.10,y+.115),(x+.165,y-.055),.044)
            if Y.lash or P.lash: [line([(x+sd*(.135+.022*i),y+.028-.038*i),(x+sd*(.225+.012*i),y+.072-.062*i)],.024) for i in(0,1)]
        elif ek=='closed':
            K(); curve((x-.165,y+.02),(x-.09,y-.095),(x+.09,y-.095),(x+.165,y+.02),.042)
            if Y.lash or P.lash: line([(x+sd*.13,y-.03),(x+sd*.205,y-.075)],.024)
        elif ek=='shut':    # crying hard
            K(); curve((x-.19,y-sd*.045),(x-.08,y+.095),(x+.08,y+.095),(x+.19,y+sd*.045),.052)
        elif ek=='squeeze':
            K(); line([(x+sd*.155,y+.105),(x-sd*.115,y+.005),(x+sd*.155,y-.075)],.044)
        elif ek=='star':
            rx,ry=.185*Y.er,.235*Y.er; el(x,y,rx,ry); c.set_source_rgb(1,1,1); c.fill_preserve(); K(); c.set_line_width(.028); c.stroke(); el(x,y-.005,rx*.80,ry*.82); K(); c.fill(); c.set_source_rgb(1,1,1)
            r1=.115; c.move_to(x,y+r1*1.25); [c.curve_to(x+a1*.02,y+b1*.02,x+a1*.02,y+b1*.02,x+a2,y+b2) for a1,b1,a2,b2 in((1,1,r1,0),(1,-1,0,-r1*1.25),(-1,-1,-r1,0),(-1,1,0,r1*1.25))]; c.fill(); lashes(x,y,rx,ry)
        elif ek=='gloss':
            el(x,y,.150,.165); K(); c.fill(); c.set_source_rgb(1,1,1); el(x-.045,y+.060,.052,.058); c.fill(); el(x+.055,y-.005,.024,.028); c.fill(); el(x-.01,y-.085,.030,.026); c.fill()
        elif ek=='dizzy':
            K(); c.set_line_width(.028); el(x,y,.21,.23); c.set_source_rgb(1,1,1); c.fill_preserve(); K(); c.stroke(); c.move_to(x,y); [c.line_to(x+.0105*i*math.cos(i*.62),y+.0115*i*math.sin(i*.62)) for i in range(1,20)]; c.stroke()
        if P.shd: continue
        # ---- brow
        h=P.bh+(P.bl if sd<0 else P.br); W=.36*Y.brow; bx=sd*(Y.ex+.02); by=Y.by+.13*h; tw=(P.ba)*.27; pts=[]
        for i in range(17):
            u=i/16; pts.append((bx+sd*(u-.5)*W,by+tw*(u-.5)+P.bc*.105*(1-(2*u-1)**2)-P.bc*.03*u*u,(.008+.030*math.sin(math.pi*min(1,.16+u*.80))**.8)*P.bt))
        if Y.bg:   # bushy grey brows
            pts=[(a,b,.022+.040*math.sin(math.pi*(.10+.80*u/16))**.6) for u,(a,b,_) in enumerate(pts)]
        up=[(a,b+w) for a,b,w in pts]; dn=[(a,b-w) for a,b,w in pts][::-1]; c.move_to(*up[0]); [c.line_to(*v) for v in up[1:]+dn]; c.close_path()
        if Y.bg: c.set_source_rgb(*Y.bg); c.fill_preserve(); K(); c.set_line_width(.026); c.stroke()
        else: K(); c.fill_preserve(); c.set_line_width(.012); c.stroke()
    if P.crease>0:
        K(.75*P.crease)
        for x in(-1,1): curve((x*.075,Y.by-.02),(x*.045,Y.by+.02),(x*.045,Y.by+.07),(x*.085,Y.by+.12),.018)
    # ---- mouth
    mx,my=P.mx,Y.my+P.my; w=P.mw; n=41; U=np.linspace(-1,1,n); mk=P.mk; RED=(.37,.115,.125); TNG=(.90,.40,.41)
    cen=my+P.ms*.17*(U**2-.55)+P.sk*.085*U+P.wob*.035*np.sin(U*8+P.t*9)
    def shape(top,bot,teeth=0.,tong=1.,ox=0.,lw=.034,fill=RED,mid=None):
        poly=[(mx+ox+u*w,v) for u,v in zip(U,top)]+[(mx+ox+u*w,v) for u,v in zip(U[::-1],bot[::-1])]; path=lambda:(c.move_to(*poly[0]),[c.line_to(*v) for v in poly[1:]],c.close_path())
        path(); c.set_source_rgb(*fill); c.fill_preserve(); c.save(); c.clip(); lo,hi=bot.min(),top.max()
        if tong: el(mx+ox+.02*P.sk,lo+.015,w*.60*tong,(hi-lo)*.40); c.set_source_rgb(*TNG); c.fill();
        if teeth: b=top-teeth*(1-.30*U*U); t=[(mx+ox+u*w,v+.1) for u,v in zip(U,top)]+[(mx+ox+u*w,v) for u,v in zip(U[::-1],b[::-1])]; c.move_to(*t[0]); [c.line_to(*v) for v in t[1:]]; c.close_path(); c.set_source_rgb(*Y.tooth); c.fill_preserve(); K(); c.set_line_width(.018); c.stroke()
        if mid is not None: K(); c.set_line_width(.020); c.move_to(mx+ox-w,mid[0]); [c.line_to(mx+ox+u*w,v) for u,v in zip(U,mid)]; c.stroke()
        c.restore(); path(); K(); c.set_line_width(lw); c.stroke()
    ar=np.sqrt(np.clip(1-U**2,0,1))
    if mk=='o':
        a=np.sqrt(np.clip(1-U**2,0,1)); H=.20*max(.35,P.mo)*1.45; shape(my-.02+a*H,my-.02-a*H*1.05,0,1.1)
    elif mk=='yell':      # shocked: the jaw drops, leaning a little
        a=ar; H=.36*max(.5,P.mo); c.save(); c.translate(mx,my-.02); c.rotate(-.10); c.translate(-mx,-(my-.02)); shape(my+.02+a*H*.80,my-.04-a*H,0,1.05); c.restore()
    elif mk=='wail':      # bell shape, corners down, a strip of teeth
        m=max(.45,P.mo); top=my+.15*m-.05*np.abs(U)**3; k=np.clip(1-np.abs(U)**5,0,1); bot=my-.02-.20*m*k+.02*np.cos(U*3); top=np.where(np.abs(U)>.60,top-(np.abs(U)-.60)*.42*m,top); shape(top+.0,np.minimum(bot,top-.004),.055,1.0)
    elif mk=='grin':      # closed teeth, smiling
        top=cen+ar**.75*.02; bot=cen-ar**.72*(.235*max(.55,P.mo or .8)); shape(top,bot,0,0,fill=Y.tooth,mid=(top+bot)/2+.012*U)
    elif mk=='gnash':     # clenched teeth
        k=np.clip(1-np.abs(U)**6,0,1); top=my+.085*k+.018*np.sin(U*4)+P.sk*.10*U; bot=my-.105*k+.018*np.sin(U*4+.6)+P.sk*.10*U; shape(top,bot,0,0,fill=Y.tooth,mid=(top+bot)/2+.010*np.sin(U*7)); K(.8); [line([(mx+u*w,my+.05+P.sk*.1*u),(mx+u*w*1.01,my-.055+P.sk*.1*u)],.012) for u in(-.78,.80)]
    elif mk=='sad':       # small, open, drooping
        top=my+.085*ar**.8-.03*U*U; bot=my-.045*ar**.5-.035*U*U+.030*(1-U*U); shape(top,np.minimum(bot,top-.003),0,.95)
    elif mk=='pout':
        K(); c.set_line_width(.034); c.move_to(mx-w,my+.035); c.curve_to(mx-w*.5,my+.02,mx-w*.35,my-.05,mx,my+.0); c.curve_to(mx+w*.35,my-.05,mx+w*.5,my+.02,mx+w,my+.035); c.stroke()
        for sd in(-1,1): curve((mx+sd*(w+.015),my+.085),(mx+sd*(w-.02),my+.05),(mx+sd*(w-.02),my-.0),(mx+sd*(w+.03),my-.05),.026)
    elif mk in('tongue','lick'):
        if mk=='tongue':
            top=cen+.0; bot=cen-ar**.8*.17; shape(top,bot,0,0); tx=mx+.06; c.move_to(tx-.125,my-.10); c.curve_to(tx-.14,my-.30,tx-.13,my-.43,tx+.01,my-.44); c.curve_to(tx+.14,my-.44,tx+.14,my-.28,tx+.13,my-.04); c.set_source_rgb(*TNG); c.fill_preserve(); K(); c.set_line_width(.030); c.stroke(); line([(tx+.01,my-.12),(tx+.0,my-.28)],.020); [line([(mx+sd*(w+.012)-sd*.02,cen[0 if sd<0 else -1]-.045),(mx+sd*(w+.012)+sd*.015,cen[0 if sd<0 else -1]+.045)],.028) for sd in(-1,1)]
        else:
            K(); line([(mx+u*w,v) for u,v in zip(U,cen)],.034); e=1 if P.sk>=0 else -1; tx,ty=mx+e*w*.60,cen[int(n*(.5+.30*e))]; c.move_to(tx-.075,ty+.005); c.curve_to(tx-.085,ty-.13,tx+.085,ty-.14,tx+.080,ty+.015); c.close_path(); c.set_source_rgb(*TNG); c.fill_preserve(); K(); c.set_line_width(.028); c.stroke()
    elif mk=='grit':      # teeth together, wide: a laugh out of fear, a pain that is held back
        k=np.clip(1-np.abs(U)**5,0,1); b_=my+P.ms*.10*(U**2-.4)+P.sk*.09*U; top=b_+.075*k; bot=b_-.095*k; shape(top,bot,0,0,fill=Y.tooth,mid=(top+bot)/2); K(.75); [line([(mx+u*w,np.interp(u,U,top)-.012),(mx+u*w,np.interp(u,U,bot)+.012)],.012) for u in(-.72,-.44,-.15,.15,.44,.72)]
        for sd in(-1,1): e_=np.interp(sd,U,b_); curve((mx+sd*(w+.03),e_+.06),(mx+sd*(w+.055),e_+.02),(mx+sd*(w+.055),e_-.03),(mx+sd*(w+.03),e_-.06),.022)
    elif mk=='tremble':   # a smile that nearly breaks
        K(); line([(mx+u*w,v+.020*math.sin(u*15+P.t*11)) for u,v in zip(U,cen)],.036); line([(mx-.07,my-.17),(mx+.0,my-.155),(mx+.07,my-.17)],.018)
    elif mk=='bite':      # the upper teeth hold the lower lip
        K(); line([(mx+u*w,v) for u,v in zip(U,cen)],.034); y0=float(np.interp(0,U,cen)); c.move_to(mx-.085,y0+.004); c.line_to(mx-.078,y0-.070); c.curve_to(mx-.03,y0-.085,mx+.03,y0-.085,mx+.078,y0-.070); c.line_to(mx+.085,y0+.004); c.close_path(); c.set_source_rgb(*Y.tooth); c.fill_preserve(); K(); c.set_line_width(.020); c.stroke(); line([(mx,y0),(mx,y0-.078)],.013); curve((mx-.13,y0-.125),(mx-.05,y0-.165),(mx+.05,y0-.165),(mx+.13,y0-.125),.022)
    elif mk=='snarl':     # one corner of the lip goes up
        q_=np.clip(U,0,1); top=cen+.075*q_*(1-q_)*4*.8+.012; bot=cen-.030*(1-U*U); shape(top,np.minimum(bot,top-.004),0,0,fill=(1,1,1)); K(.7); [line([(mx+u*w,np.interp(u,U,top)),(mx+u*w,np.interp(u,U,bot))],.012) for u in(.28,.55)]; curve((mx+w*.55,my+.20),(mx+w*.95,my+.17),(mx+w*1.1,my+.10),(mx+w*1.15,my+.03),.018)
    elif mk=='chatter':   # so cold that the teeth knock
        z=.012*math.sin(P.t*46); zz=lambda y:[(mx+(i/8-.5)*2*w,y+(.022 if i%2 else -.022)) for i in range(9)]; a_,b_=zz(my+.055+z),zz(my-.065-z); c.move_to(*a_[0]); [c.line_to(*v) for v in a_[1:]+b_[::-1]]; c.close_path(); c.set_source_rgb(*Y.tooth); c.fill_preserve(); K(); c.set_line_width(.028); c.stroke(); line([(mx-w*.94,my),(mx+w*.94,my)],.016)
    elif mk=='gulp':      # a dry mouth, a lump in the throat
        K(); line([(mx+u*w,my-.012*math.cos(u*3.1)) for u in U],.036); [curve((mx+sd*(w+.02),my+.045),(mx+sd*(w+.05),my+.015),(mx+sd*(w+.05),my-.015),(mx+sd*(w+.02),my-.045),.024) for sd in(-1,1)]; curve((mx-.05,my-.20),(mx-.02,my-.235),(mx+.03,my-.235),(mx+.06,my-.20),.018)
    elif mk=='wavy': K(); line([(mx+u*w,my+.03*math.sin(u*9.5)-.03*u*u) for u in U],.034)
    elif P.mo<.06:
        K(); line([(mx+u*w,v) for u,v in zip(U,cen)],.034*P.bt**.0)
        if P.sk>.25: e=1; ex,ey=mx+w,cen[-1]; curve((ex-.035,ey+.045),(ex+.0,ey+.03),(ex+.02,ey-.0),(ex+.025,ey-.03),.026)
    else:                 # open: laughing, talking, singing
        a=ar**.62; top=cen+ar*.05*P.mo*(1-.9*max(0,P.ms)); bot=cen-a*(.60*P.mo); shape(top,bot,(.095*min(1,P.mo*1.7) if P.teeth else 0),1.0)
    if P.puff>0: K(.6*P.puff); [curve((sd*.55,my+.12),(sd*.62,my+.06),(sd*.62,my-.02),(sd*.56,my-.07),.016) for sd in(-1,1)]
    if P.drool>0: el(mx+w+.03,my-.12,.055,.055); c.set_source_rgba(.86,.94,1,.8); c.fill_preserve(); c.set_source_rgb(.55,.70,.85); c.set_line_width(.014); c.stroke()
    # ---- tears and sweat over everything
    if P.tears>0:      # water stands in the eye, a drop swells on the lid, sticks, runs down the cheek and leaves a wet line
        q=P.tears; import cairo as ca
        for sd in(-1,1):
            ex,ey=sd*(Y.ex+.02),Y.ey; sh=.5+.5*math.sin(P.t*7+sd)
            g=ca.LinearGradient(0,ey-.17,0,ey-.06); g.add_color_stop_rgba(0,.60,.82,.98,.95); g.add_color_stop_rgba(1,.80,.93,1,.0); c.move_to(ex-.16,ey-.085); c.curve_to(ex-.09,ey-.205,ex+.09,ey-.205,ex+.16,ey-.085); c.curve_to(ex+.07,ey-.13+.012*sh,ex-.07,ey-.13-.012*sh,ex-.16,ey-.085); c.close_path(); c.set_source(g); c.fill(); el(ex-.05+.05*sh,ey-.148,.030,.013); c.set_source_rgba(1,1,1,.95); c.fill()
            for n in range(1 if q<.7 else 2):
                T=3.1 if q<.7 else 2.5; f=((P.t+sd*.62+n*T*.5+9)/T)%1; x0=ex+sd*(.05-.10*n); path=lambda v:(x0+sd*(.05*v+.085*v*v)+.008*math.sin(v*9),ey-.165-(1.02+.06*n)*v)
                if f<.30: a=f/.30; r=.012+.040*a; v=0.; al=1.
                else: a=(f-.30)/.62; r=.052; k_=min(1,a); v=k_+.045*math.sin(k_*3*2*math.pi)*(1-k_); v=max(0,min(1.,v*v*.55+v*.45)); al=1. if a<1 else max(0,1-(a-1)*9)
                if f>=.30:   # the wet line behind it
                    m=22; fade=al*(1 if a<.8 else max(.0,1-(a-.8)*2.2)); pts=[path(v*w/(m-1)) for w in range(m)]
                    for w in range(m-1): b_=w/(m-1); c.set_line_width(.016+.022*b_); c.set_source_rgba(.66,.85,.97,(.18+.42*b_)*fade); c.move_to(*pts[w]); c.line_to(*pts[w+1]); c.stroke()
                x,y=path(v); y-=r*.6
                if v<.985: bead(c,x,y,r,al,min(1,.55+v),sd*.10*v)
    if P.sweat>0:
        for i,(x,y,r) in enumerate(((.80,.36,.075),(-.86,.26,.06),(.90,-.06,.05),(-.70,.66,.05))):
            f=min(1,max(0,P.sweat*4-i));
            if f>.35: drop(c,x,y-.10*((P.t*.45+i*.31)%1),r*f,0)
    return s
def bead(c,x,y,r,al=1.,st=1.,tilt=0):
    """a real drop: see-through, dark towards the light, a bright caustic below, a small window of light"""
    import cairo as ca
    c.save(); c.translate(x,y); c.rotate(-tilt); h=r*(1.0+.95*st); c.move_to(0,h); c.curve_to(r*.42,h*.45,r,r*.35,r,-r*.12); c.arc_negative(0,-r*.12,r,0,math.pi); c.curve_to(-r,r*.35,-r*.42,h*.45,0,h); c.close_path()
    g=ca.LinearGradient(0,h,0,-r*1.1); g.add_color_stop_rgba(0,.52,.76,.94,.75*al); g.add_color_stop_rgba(.55,.70,.88,.99,.88*al); g.add_color_stop_rgba(1,.93,.985,1,.97*al); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.25,.50,.74,.75*al); c.set_line_width(max(.006,r*.17)); c.stroke()
    c.save(); c.translate(-r*.34,r*.10); c.rotate(.3); c.scale(.6,1); c.arc(0,0,r*.27,0,7); c.restore(); c.set_source_rgba(1,1,1,.98*al); c.fill(); c.arc(r*.30,-r*.52,r*.13,0,7); c.set_source_rgba(1,1,1,.8*al); c.fill(); c.restore()
def drop(c,x,y,r,tilt=0):
    c.save(); c.translate(x,y); c.rotate(-tilt); c.move_to(0,r*1.9); c.curve_to(r*.5,r*.9,r,r*.4,r,-r*.1); c.arc_negative(0,-r*.1,r,0,math.pi); c.curve_to(-r,r*.4,-r*.5,r*.9,0,r*1.9); c.close_path(); c.set_source_rgb(.66,.86,.98); c.fill_preserve(); c.set_source_rgb(.18,.42,.66); c.set_line_width(.018); c.stroke(); c.arc(-r*.3,0,r*.25,0,7); c.set_source_rgb(1,1,1); c.fill(); c.restore()

# ------------------------------------------------------------------ every expression on the sheets, by its name there
_=dict
EXPR=dict(
 neutral=_(ms=.55,mw=.28,bc=.9), smile=_(ms=.75,mw=.30,bc=1.,bh=.1), warm=_(ms=.80,mw=.27,bc=1.,bh=.1,blush=1.), gentle=_(ms=.6,mw=.26,bc=.9), wise=_(ek='happy',ms=.7,mw=.30,bc=.8),
 happy=_(ms=1.,mo=.66,mw=.44,bh=.45,bc=1.,blush=1.), friendly=_(mk='grin',ms=.9,mo=.9,mw=.33,bh=.35,bc=1.), excited=_(ek='joy',ms=1.,mo=.68,mw=.43,bh=.85,bc=1.,blush=1.,hatch=1.), hyped=_(ms=1.,mo=.74,mw=.43,bh=.5,bc=1.1,blush=1.,hatch=1.,ps=1.1),
 laughing=_(ek='happy',ms=1.,mo=.80,mw=.53,bh=.55,bc=1.,blush=1.,hatch=1.), cheering=_(ek='happy',ms=1.,mo=.78,mw=.44,bh=.5,bc=1.,blush=1.), giggling=_(ek='happy',ms=1.,mo=.56,mw=.34,bh=.4,bc=1.,blush=1.,hatch=1.), chuckling=_(ek='happy',ms=1.,mo=.60,mw=.36,bh=.3,bc=.8), singing=_(ek='happy',ms=.7,mo=.85,mw=.38,bh=.6,bc=1.),
 loving=_(ek='happy',ms=.85,mw=.24,bh=.35,bc=1.,blush=1.,hatch=1.), proud=_(ek='happy',ms=1.,mw=.34,bh=.3,bc=1.,blush=1.), content=_(ek='closed',ms=.8,mw=.26,bh=.35,bc=1.), wink=_(ekR='squeeze',mk='grin',ms=.9,mo=.95,mw=.33,sk=.45,bl=.6,br=-.5,bc=.9), playful=_(ekR='happy',mk='lick',ms=.7,mw=.26,sk=.55,bl=.5,br=.1,bc=1.), teasing=_(ekL='squeeze',mk='tongue',ms=1.,mw=.42,bl=-.4,br=.7,bc=.9),
 shocked=_(ek='wide',es=1.02,ps=1.05,mk='yell',mo=1.,mw=.20,bh=1.15,bc=1.1,mx=.02), surprised=_(bh=.95,bc=1.2,mk='o',mo=.78,mw=.145,my=-.03), startled=_(ek='wide',es=.98,ps=.62,mk='wail',mo=.95,mw=.29,bh=1.1,bc=1.), amazed=_(ek='star',mk='o',mo=.95,mw=.16,my=-.03,bh=1.1,bc=1.1,blush=1.), scared=_(ek='wide',es=.98,ps=.62,mk='wail',mo=.85,mw=.33,ba=-.85,bh=.75,bc=.5,crease=1.,gloom=1.,sweat=.8), nervous=_(ba=-.7,bh=.45,bc=.6,mk='wail',mo=.62,mw=.27,sweat=.8,crease=.7), panicked=_(ba=-.8,bh=.4,bc=.6,mk='wail',mo=.80,mw=.27,sweat=1.,red=.85,crease=.8),
 worried=_(ba=-.75,bh=.35,bc=.6,mk='sad',mw=.17,sweat=.0), confused=_(bl=-.05,br=.75,ba=-.25,bc=.9,ms=-.55,mw=.17,sk=.45,mx=.06), curious=_(bl=-.3,br=.75,ba=-.25,bc=.9,ms=-.5,mw=.11,sk=.35,mx=.04), thinking=_(bl=.75,br=-.05,ba=-.15,bc=.95,ms=-.55,mw=.16,mx=-.03,my=.04,gx=.35,gy=.25), thoughtful=_(bl=.5,br=-.45,ba=.1,bc=.8,ms=-.5,mw=.15,gx=.35),
 crying=_(ek='shut',ba=-1.05,bh=.65,bc=.6,crease=1.,tears=1.,mk='wail',mo=.92,mw=.31), tearful=_(ek='gloss',ba=-.95,bh=.45,bc=.6,tears=.85,mk='wavy',mw=.23,blush=.4), sad=_(ek='closed',ba=-.85,bh=.35,bc=.6,ms=-.75,mw=.17,blush=.6), nostalgic=_(ba=-.8,bh=.2,bc=.6,oL=.72,oR=.72,ms=.45,mw=.26,sk=.2), tired=_(ek='tired',ba=-.75,bh=.35,bc=.5,bags=1.,mk='sad',mw=.18), sleepy=_(ek='tired',ba=-.55,bh=.5,bc=.4,bags=.8,mk='o',mo=.62,mw=.11,my=-.05,drool=1.), asleep=_(ek='closed',ba=-.25,bh=.1,bc=.5,mk='o',mo=.40,mw=.08,my=-.04), bored=_(ek='tired',ba=-.6,bh=.55,bc=.5,bags=.45,mk='sad',mw=.26,my=-.04),
 angry=_(ba=1.15,bh=-1.25,bc=.0,bt=1.45,lid=.42,crease=1.,mk='gnash',mw=.31,blush=.9), furious=_(ba=1.2,bh=-1.2,bc=0,bt=1.6,lid=.45,crease=1.,ms=-.2,mo=.75,mw=.28), stern=_(ek='half',lid=.45,ba=.95,bh=-1.0,bc=.1,bt=1.2,crease=1.,ms=-.75,mw=.13), serious=_(ek='half',lid=.40,ba=.85,bh=-.95,bc=.05,bt=1.2,crease=1.,ms=-.6,mw=.16), grumpy=_(ek='half',lid=.35,ba=.95,bh=-1.0,bc=.05,bt=1.2,crease=1.,ms=-1.,mw=.28),
 determined=_(ba=1.,bh=-.95,bc=.05,bt=1.35,lid=.34,ms=.65,mw=.21,sk=.30,mx=.04), focused=_(ba=1.,bh=-.95,bc=.05,bt=1.25,lid=.34,ms=-.5,mw=.14,sk=.25,mx=.03), concentrating=_(ba=.8,bh=-.75,bc=.05,bt=1.1,ms=-.5,mw=.12,sk=.25,mx=.04), competitive=_(ba=1.,bh=-.95,bc=.05,bt=1.4,lid=.34,mk='grin',ms=.75,mo=1.,mw=.33,sk=.45,mx=.05), tongueout=_(ekL='squeeze',ba=.7,bh=-.8,bc=.05,crease=.8,mk='lick',ms=.3,mw=.24,sk=-.2),
 smirk=_(ek='half',bh=.15,bc=.9,ms=.7,mw=.24,sk=.55,mx=.05), smug=_(ek='half',bl=-.45,br=.55,bc=.8,ms=.75,mw=.25,sk=.60,mx=.05), unimpressed=_(ek='half',bh=-.35,bc=.0,ms=-.15,mw=.20,sk=.12), confident=_(ek='half',bl=-.35,br=.75,ba=.45,bc=.6,mk='grin',ms=.8,mo=1.,mw=.36,sk=.25), mischievous=_(ek='half',bl=-.35,br=.85,ba=.15,bc=.9,ms=.7,mw=.21,sk=.60,mx=.06,gx=-.3), shy=_(ek='half',ba=-.35,bh=.25,bc=.6,ms=.65,mw=.17,sk=.45,mx=.06,blush=.7,hatch=1.), cool=_(bh=.2,bc=.8,ms=.7,mw=.22,sk=.45,mx=.04),
 blushing=_(ba=-.65,bh=.25,bc=.7,band=1.,ms=.75,mw=.16), embarrassed=_(ba=-.7,bh=.35,bc=.6,red=.55,hatch=1.,blush=1.,mk='gnash',mw=.24,sk=.35,sweat=.7), pouting=_(ek='half',lid=.25,ba=.75,bh=-.75,bc=.1,crease=.8,mk='pout',mw=.13,blush=1.,puff=1.),
 rocking=_(ek='squeeze',ba=.75,bh=-.35,bc=.1,crease=.6,ms=.45,mo=.95,mw=.36,sk=.35), shout=_(ba=-.2,bh=.6,mo=1.,mw=.30,ms=.05,bc=1.), giddy=_(ek='squeeze',ba=-.5,bh=.3,bc=.7,ms=.8,mo=.66,mw=.30,sk=.3), dizzy=_(ek='dizzy',ba=-.7,bh=.6,mk='wavy',mw=.24,sweat=.7), tasting=_(ek='closed',bh=.5,bc=1.,mk='o',mo=.34,mw=.075,my=-.06))
# words the older scripts use, so that both ways of writing work
EXPR.update(grin=EXPR['happy'],laugh=EXPR['laughing'],shock=EXPR['shocked'],terror=EXPR['scared'],think=EXPR['thinking'],resolve=EXPR['focused'],tender=EXPR['nostalgic'],annoyed=EXPR['unimpressed'],closed=EXPR['content'],cry=EXPR['tearful'])
# ... and every face that is on no sheet, mixed for the moment: f='sad.6 brave.5 tears' (feel.py)
import feel
EXPR=feel.Faces(EXPR)
