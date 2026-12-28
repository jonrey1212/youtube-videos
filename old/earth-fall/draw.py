import cairocffi as C,numpy as np,math,random,sys
from tl import *
WW,HH,FPS=1080,1920,30
pi=math.pi;INK=(.07,.06,.12)
def h(x):return tuple(int(x[i:i+2],16)/255 for i in(0,2,4))
cl=lambda x,a=0,b=1:max(a,min(b,x))
def sm(x,a,b):
    x=cl((x-a)/(b-a));return x*x*(3-2*x)
def back(x):
    x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
mix=lambda a,b,k:tuple(p+(q-p)*k for p,q in zip(a,b))
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def fs(c,f,w=7):
    c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
def poly(c,p):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
def text(c,s,x,y,size,col=(1,1,1),font='Anton',al=.5,o=None,a=1):
    c.select_font_face(font,0,0);c.set_font_size(size);e=c.text_extents(s)
    X=x-e[4]*al
    if o:
        c.move_to(X,y);c.text_path(s);c.set_line_join(1);c.set_source_rgba(*INK,a);c.set_line_width(o);c.stroke()
    c.move_to(X,y);c.set_source_rgba(*col,a);c.show_text(s);return e[4]
OR,ORD,SC,SKIN=h('ff7a1a'),h('d95508'),h('19c8c0'),h('f2b98c')
def limb(c,x,y,a1,l1,a2,l2,w,col,end,er):
    x1,y1=x+l1*math.cos(a1),y+l1*math.sin(a1);x2,y2=x1+l2*math.cos(a2),y1+l2*math.sin(a2)
    c.set_line_cap(1);c.set_line_join(1)
    for ww,cc in((w+13,INK),(w,col)):
        c.move_to(x,y);c.line_to(x1,y1);c.line_to(x2,y2);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
    ell(c,x2,y2,er,er);fs(c,end,6);return x2,y2
def hero(c,x,y,s=1,rot=0,t=0,wind=1,fear=1,reach=0,look=(0,0),up=1):
    """up=1: air rushes upward past him (falling). reach 0..1 stretches right arm to the right"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    f=wind*math.sin(t*23)*.13;g=wind*math.cos(t*19)*.13;d=-1 if up>0 else 1
    # scarf
    amp=14+10*wind;L=70+150*wind
    for ww,cc in((36,INK),(23,SC)):
        c.move_to(-8,-42)
        for k in range(1,13):
            q=k/12;c.line_to(-14-46*q+amp*q*math.sin(t*(4+12*wind)-q*6),-42+q*(d*L*min(1,wind*2.5)+(1-min(1,wind*2.5))*75))
        c.set_line_width(ww);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*cc);c.stroke()
    u=.55*wind*d
    limb(c,-20,48,pi*.62+f,52,pi*.72-u*.5+g,50,33,ORD,h('3b2f4a'),21)
    limb(c,20,48,pi*.38+g,52,pi*.25+u*.5+f,50,33,ORD,h('3b2f4a'),21)
    limb(c,-34,-22,pi*1.02+u*.35+f,46,pi*1.12+u*.6+g,44,27,OR,h('ffe9d0'),17)
    a=(0-u*.35)*(1-reach)+.4*reach;b=(-.35-u*.6+f)*(1-reach)+.62*reach
    hand=limb(c,34,-22,a,46+16*reach,b,44+30*reach,27,OR,h('ffe9d0'),17)
    # torso
    c.new_sub_path();r=30
    for ax,ay,s0 in((40-r,-45+r,-pi/2),(38-r,58-r,0),(-38+r,58-r,pi/2),(-40+r,-45+r,pi)):c.arc(ax,ay,r,s0,s0+pi/2)
    c.close_path();fs(c,OR)
    c.rectangle(-37,20,74,13);c.set_source_rgb(*h('3b2f4a'));c.fill();c.rectangle(-10,17,20,19);fs(c,h('ffd23f'),4)
    # collar scarf
    c.move_to(-26,-44);c.line_to(26,-44)
    for ww,cc in((36,INK),(23,SC)):
        c.move_to(-24,-45);c.line_to(24,-45);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
    # head
    ell(c,0,-93,45,45);fs(c,SKIN)
    lx,ly=look
    c.new_sub_path();c.arc(0,-97,47,pi*1.0,pi*2.0);c.close_path();fs(c,ORD)
    ell(c,0,-146,14,14);fs(c,h('ffe9d0'),6)
    for sx in(-17,17):
        ell(c,sx+lx*3,-84+ly*3,15,15+3*fear);fs(c,(1,1,1),5)
        ell(c,sx+lx*9,-84+ly*8,6,6);c.set_source_rgb(*INK);c.fill()
    m=.35+.65*fear;ell(c,lx*5,-58+ly*3,4+7*m,2+9*m*(1+.15*math.sin(t*30)*wind));c.set_source_rgb(*h('5a1420'));c.fill()
    c.restore()
rng=random.Random(4)
STARS=[(rng.random()*WW,rng.random()*HH,rng.random()*2.6+.8,rng.random()*6) for _ in range(170)]
def space(c,t):
    g=C.LinearGradient(0,0,0,HH);g.add_color_stop_rgb(0,*h('0b0a24'));g.add_color_stop_rgb(1,*h('24104a'));c.set_source(g);c.paint()
    for x,y,r,p in STARS:
        c.set_source_rgba(1,1,1,.45+.4*math.sin(t*3+p));c.arc(x,y,r,0,2*pi);c.fill()
LAY=[(1,h('6d4331'),'CRUST'),(.985,h('c23b2a'),'MANTLE'),(.546,h('ff8a1f'),'OUTER CORE'),(.192,h('ffe37a'),'INNER CORE')]
BL=[[(-.75,-.5),(-.3,-.72),(.1,-.55),(-.05,-.2),(-.35,.05),(-.55,-.1)],[(.25,-.1),(.6,-.3),(.85,.05),(.55,.55),(.3,.35)],[(-.5,.4),(-.2,.35),(-.25,.75),(-.45,.7)]]
def globe(c,x,y,R,t,rot=0,shaft=0,wid=26):
    g=C.RadialGradient(x,y,R*.95,x,y,R*1.25);g.add_color_stop_rgba(0,.35,.75,1,.6);g.add_color_stop_rgba(1,.35,.75,1,0);c.set_source(g);c.arc(x,y,R*1.25,0,2*pi);c.fill()
    c.save();c.translate(x,y);c.rotate(rot)
    ell(c,0,0,R,R);fs(c,h('1f8fe0'),10)
    # coast bumps on rim, then cutaway
    for k in range(9):
        a=k*2*pi/9+.3;w=[.3,.16,.24][k%3];c.arc(0,0,R-3,a-w,a+w);c.arc_negative(0,0,R*.9,a+w,a-w);c.close_path();c.set_source_rgb(*h('3fbf6a'));c.fill()
    ell(c,0,0,R*.93,R*.93);fs(c,LAY[0][1],6)
    for q,col in((.89,LAY[1][1]),(.72,h('dd5426')),(.52,LAY[2][1]),(.21,LAY[3][1])):
        ell(c,0,0,R*q,R*q);c.set_source_rgb(*col);c.fill()
    c.rotate(shaft);c.rectangle(-wid/2,-R-6,wid,2*R+12);c.set_source_rgb(*h('150d22'));c.fill();c.restore()
# ---- shaft
HX=540;HY=860;SW=235
TR=np.load('traj.npy') # t,z,v each second
def phys(sec):
    return np.interp(sec,TR[:,0],TR[:,1]),-np.interp(sec,TR[:,0],TR[:,2])
CENT=wt_(5,'center')+.12;POP=ST[8]+.02
Tc=19.0883*60
def trip(t):
    """story time -> trip seconds"""
    if t<CENT:
        q=cl((t-ST[4]+.2)/(CENT-ST[4]+.2));return 6+(Tc-6)*q**1.35
    if t<ST[7]:return Tc+7*(t-CENT)/(ST[7]-CENT)
    q=cl((t-ST[7])/(POP-ST[7]));return Tc+7+(2290.7-Tc-7)*(1-(1-q)**1.35)
N=int(DUR*FPS)+2
scr=np.zeros(N);SPD=np.zeros(N)
for i in range(1,N):
    t=i/FPS;_,v=phys(trip(t));vis=300+3300*(v/9919)
    if CENT<t<ST[7]:vis=130+3000*math.exp(-(t-CENT)*9)
    if t>ST[7]:vis=130+(vis-130)*sm(t,ST[7],ST[7]+.35)
    SPD[i]=vis;scr[i]=scr[i-1]+vis/FPS
ROCK=[(rng.randrange(2),rng.random(),rng.random()*2400,rng.random()*42+16,rng.random()*6,rng.random()) for _ in range(64)]
JAG=[rng.random() for _ in range(40)]
def rockcol(r):
    r=abs(r)/6.371e6
    if r>.985:return LAY[0][1],0
    if r>.546:
        return mix(h('a92c2c'),h('dd5426'),(.985-r)/.44),1
    if r>.192:return mix(h('ff7a18'),h('ffab2e'),(.546-r)/.354),2
    return h('ffe37a'),3
def walls(c,z,off,sp,shift=0,dirn=1,kmpp=2.2):
    lum=1-abs(z)/6.371e6
    g=C.LinearGradient(HX-SW,0,HX+SW,0);e=mix(h('1a1030'),h('b54a10'),lum**1.5);m=mix(h('0d0818'),h('5a1c12'),lum**1.5)
    g.add_color_stop_rgb(0,*e);g.add_color_stop_rgb(.5,*m);g.add_color_stop_rgb(1,*e);c.set_source(g);c.paint()
    c.set_line_cap(1)
    for k in range(26): # streaks
        x=HX-SW+20+(k*97%(2*SW-40));y=((k*331.7)-dirn*off*(1.1+.3*(k%3)))%2300-200;ln=20+sp*.09
        c.set_source_rgba(1,1,1,.05+.16*min(1,sp/3500));c.set_line_width(3+k%3*2);c.move_to(x,y);c.line_to(x,y+ln);c.stroke()
    g=C.LinearGradient(0,0,0,HH);prev=None
    for i in range(0,97):
        y=i*20;col,_=rockcol(cl(z-dirn*(y-HY)*kmpp*1000*(1 if z*dirn>0 or 1 else 1),-6.371e6,6.371e6))
        if prev and max(abs(a-b) for a,b in zip(prev,col))>.08:g.add_color_stop_rgb(max(0,y/HH-.0005),*prev)
        g.add_color_stop_rgb(y/HH,*col);prev=col
    for sd in(0,1):
        c.save();s=-1 if sd==0 else 1;xw=HX+s*SW+shift;xo=HX+s*760+shift
        p=[(xo,-60)];y0=-(off*dirn%90)-90
        n0=int(math.floor(off*dirn/90))
        for k in range(25):
            j=JAG[(n0+k+sd*7)%40];p.append((xw+s*j*34*(1-min(.75,sp/4000)),y0+k*90))
        p.append((xo,HH+60));poly(c,p);c.set_source(g);c.fill_preserve();c.clip()
        for q,u,yy,r,a,b in ROCK:
            if q!=sd:continue
            x=xw+s*(45+u*280);y=(yy-dirn*off)%2400-220;st=1+sp/420
            c.save();c.translate(x,y);c.scale(1,st)
            poly(c,[(r*math.cos(a+k*pi/3)*(1+.25*math.sin(k*5+a)),r*math.sin(a+k*pi/3)*(1+.2*math.cos(k*3+a))) for k in range(6)]);c.restore()
            c.set_source_rgba(*((1,1,1) if b>.55 else (.1,0,.1)),.13 if b>.55 else .2);c.fill()
        c.restore()
        g2=C.LinearGradient(xw,0,xw+s*70,0);g2.add_color_stop_rgba(0,*INK,.55);g2.add_color_stop_rgba(1,*INK,0);c.set_source(g2)
        c.rectangle(min(xw,xw+s*70),0,70,HH);c.fill()
def pill(c,s,x,y,size,bg,fg=(1,1,1),k=1,al=.5):
    if k<=0:return
    c.select_font_face('Anton',0,0);c.set_font_size(size);w=c.text_extents(s)[4]+size*.9;hh=size*1.5
    c.save();c.translate(x,y);c.scale(k,k);r=hh*.28;x0,y0=-w*al,-hh/2;c.new_sub_path()
    for ax,ay,s0 in((x0+w-r,y0+r,-pi/2),(x0+w-r,y0+hh-r,0),(x0+r,y0+hh-r,pi/2),(x0+r,y0+r,pi)):c.arc(ax,ay,r,s0,s0+pi/2)
    c.close_path();fs(c,bg,6);text(c,s,x0+w/2,size*.42,size,fg);c.restore()
def hud(c,t,mph,sec,clock=True):
    text(c,f'{int(mph):,}',HX,370,150,(1,1,1),o=20);text(c,'MILES PER HOUR',HX,430,44,h('ffe37a'),o=12)
    if clock:pill(c,f'{int(sec//60):02d}:{int(sec%60):02d}',HX,505,50,h('241640'))
def minimap(c,z,t):
    x,y,R=145,600,92
    globe(c,x,y,R,t,0,0,12);yy=y-R*z/6.371e6
    c.arc(x,yy,15,0,2*pi);fs(c,h('fff04a'),5)
FL=[(rng.random()*WW,rng.random()*1300,rng.random()*5+3,rng.random()*6) for _ in range(46)]
GY=1180
def surface(c,t,cam,which,hy):
    """which 0 Antarctica/penguins 1 Arctic/bear"""
    c.save();c.translate(0,-cam)
    g=C.LinearGradient(0,0,0,GY);A,B=((h('2b7fe0'),h('bdf0ff')) if which==0 else (h('30207a'),h('ff9f8a')))
    g.add_color_stop_rgb(0,*A);g.add_color_stop_rgb(1,*B);c.set_source(g);c.rectangle(0,-500,WW,GY+520);c.fill()
    ell(c,*((850,470) if which==0 else (905,700)),85,85);c.set_source_rgba(1,.97,.8,.95);c.fill()
    m=h('e6fbff') if which==0 else h('c9b8f0');d=mix(m,A,.28)
    poly(c,[(-20,GY),(120,880),(260,1010),(400,800),(600,GY)]);c.set_source_rgb(*d);c.fill()
    poly(c,[(520,GY),(760,860),(880,980),(1010,820),(1140,GY)]);c.set_source_rgb(*mix(m,A,.18));c.fill()
    # shaft interior
    c.rectangle(HX-SW-45,GY-10,2*SW+90,3000);g=C.LinearGradient(0,GY,0,GY+700);g.add_color_stop_rgb(0,*h('2a4f8a'));g.add_color_stop_rgb(.5,*h('1a1030'));g.add_color_stop_rgb(1,*h('0d0818'));c.set_source(g);c.fill()
    for s in(-1,1):
        X=HX+s*SW
        p=[(HX+s*700,GY-14),(X+s*8,GY-14)]+[(X+s*JAG[k%40]*30,GY+30+k*90) for k in range(28)]+[(HX+s*700,GY+2600)]
        poly(c,p);g=C.LinearGradient(0,GY,0,GY+900)
        for q,k in((0,'f4fdff'),(.09,'f4fdff'),(.092,'9fdcf5'),(.45,'5fa9dc'),(.452,'6d4331'),(1,'6d4331')):g.add_color_stop_rgb(q,*h(k))
        c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    if which==0:
        for x,s,p in((150,1,0),(955,-.86,2)):penguin(c,x,GY-12,abs(s)*1.0,1 if s>0 else -1,t+p,hy)
    else:bear(c,175,GY-12,t,hy)
    for x,y,r,p in FL:
        c.arc((x+30*math.sin(t+p))%WW,(y+t*70)%1300-100,r,0,2*pi);c.set_source_rgba(1,1,1,.85);c.fill()
    c.restore()
def penguin(c,x,y,s,f,t,hy):
    c.save();c.translate(x,y);c.scale(s*f,s);b=abs(math.sin(t*7))*8;c.translate(0,-b)
    for k in(-18,18):ell(c,k,-4+b,20,9);fs(c,h('ffa51f'),5)
    ell(c,0,-85,55,82);fs(c,h('232544'));ell(c,14,-72,34,62);c.set_source_rgb(1,1,1);c.fill()
    c.save();c.translate(-42,-105);c.rotate(.5+.5*math.sin(t*14));ell(c,0,30,13,38);fs(c,h('232544'),6);c.restore()
    ell(c,8,-160,40,38);fs(c,h('232544'));dy=cl((hy-1000)/300,-1,1)*5
    ell(c,20,-164,14,15);c.set_source_rgb(1,1,1);c.fill();ell(c,24,-163+dy,6,7);c.set_source_rgb(*INK);c.fill()
    poly(c,[(42,-158),(72,-148),(42,-140)]);fs(c,h('ffa51f'),5);c.restore()
def bear(c,x,y,t,hy):
    c.save();c.translate(x,y);W_=h('fbf7ee')
    ell(c,-20,-95,115,95);fs(c,W_);ell(c,-90,-18,42,24);fs(c,W_);ell(c,40,-16,44,22);fs(c,W_)
    c.save();c.translate(48,-205+3*math.sin(t*2.4))
    for k in(-44,40):ell(c,k,-48,20,20);fs(c,W_)
    ell(c,0,0,68,60);fs(c,W_);ell(c,30,20,36,27);fs(c,h('fffdf8'),6);ell(c,52,8,13,9);c.set_source_rgb(*INK);c.fill()
    bl=.12 if (t*1.0)%1.7<.12 else 1
    for k in(-12,34):ell(c,k,-15,8,10*bl);c.set_source_rgb(*INK);c.fill()
    ell(c,38,34,8,9);c.set_source_rgb(*h('5a1420'));c.fill();c.restore();c.restore()
HOV=930
def caption(c,t):
    for i,ws in enumerate(W):
        if not(ws[0][1]-.05<=t<(W[i+1][0][1]-.05 if i<len(W)-1 else 99)):continue
        ch=[];cur=[]
        for w in ws:
            cur.append(w)
            if len(' '.join(q[0] for q in cur))>=13 or w[0][-1] in '.,:?':ch.append(cur);cur=[]
        if cur:ch.append(cur)
        for k,q in enumerate(ch):
            if k==len(ch)-1 or t<ch[k+1][0][1]-.02:break
        S_=[w[0].upper().rstrip('.,:') for w in q]
        if S_[-1]=='MISS':S_[-1]='MISS...'
        c.select_font_face('Anton',0,0);sz=112;c.set_font_size(sz);sp=26
        wd=[c.text_extents(s)[4] for s in S_];tot=sum(wd)+sp*(len(wd)-1)
        if tot>930:
            r=930/tot;sz*=r;sp*=r;wd=[a*r for a in wd];tot=930
        pop=.86+.14*back((t-q[0][1]+.05)/.14);c.save();c.translate(HX,1440);c.scale(pop,pop);x=-tot/2
        for s,a,w in zip(S_,wd,q):
            on=w[1]-.03<=t;c.save();text(c,s,x,0,sz,h('fff04a') if on and t<w[2]+.03 else (1,1,1),al=0,o=26);c.restore();x+=a+sp
        c.restore();return
