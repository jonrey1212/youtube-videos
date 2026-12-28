"""Hand-drawn stick figure cast. Lines 'boil' (redraw slightly) about 8 times a second.
stick(c,x,y,s,pose='stand',face='happy',t=0,scarf=TEAL,...)  x,y = hips. s=1 is about 330 px tall.
Poses: stand wave walk run fall fly panic shrug point think sit cheer sleep. Or pass a dict of angles.
Faces: happy smile neutral scared shocked smug sad angry sleepy dead dizzy."""
from draw import *
TEAL,RED,YEL,PUR,GRN=h('19c8c0'),h('ff4d5e'),h('ffc928'),h('8e6bff'),h('3fbf6a')
PAPER=h('fffaf0');LINE=h('1b1a26')
def boil(t,seed,k,amp):
    r=random.Random(int(t*8)*7919+seed*104729+k);return (r.random()-.5)*2*amp,(r.random()-.5)*2*amp
def rline(c,P,t,seed=1,w=13,col=LINE,amp=1.8,curve=True):
    Q=[(x+boil(t,seed,k,amp)[0],y+boil(t,seed,k,amp)[1]) for k,(x,y) in enumerate(P)]
    c.set_line_cap(1);c.set_line_join(1);c.set_line_width(w);c.set_source_rgb(*col);c.move_to(*Q[0])
    if curve and len(Q)==3:
        (a,b),(m,n),(d,e)=Q;mx,my=2*m-(a+d)/2,2*n-(b+e)/2;k=.55;mx,my=m+(mx-m)*k,n+(my-n)*k
        c.curve_to(a+(mx-a)*.66,b+(my-b)*.66,d+(mx-d)*.66,e+(my-e)*.66,d,e)
    else:[c.line_to(*q) for q in Q[1:]]
    c.stroke()
def rshape(c,P,t,fill,seed=1,w=9,amp=2,col=LINE):
    """Filled hand-drawn polygon with a boiling outline"""
    poly(c,[(x+boil(t,seed,k,amp)[0],y+boil(t,seed,k,amp)[1]) for k,(x,y) in enumerate(P)]);c.set_line_join(1);fs(c,fill,w)
def rcirc(c,x,y,r,t,fill,seed=1,w=11,col=LINE):
    n=14;P=[]
    for k in range(n):
        d=1+boil(t,seed,k,.018)[0];P.append((x+r*d*math.cos(k*2*pi/n),y+r*d*math.sin(k*2*pi/n)))
    m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);c.move_to(*m(P[-1],P[0]))
    for k in range(n):
        p,e=P[k],m(P[k],P[(k+1)%n]);s=c.get_current_point();c.curve_to(s[0]+2/3*(p[0]-s[0]),s[1]+2/3*(p[1]-s[1]),e[0]+2/3*(p[0]-e[0]),e[1]+2/3*(p[1]-e[1]),*e)
    c.close_path();c.set_source_rgb(*fill);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
D=math.radians
def pose_of(p,t):
    # degrees, 0 = straight down, + = toward the viewer's right. la/ra arms (upper,lower), ll/rl legs, lean, bob
    S=math.sin
    if isinstance(p,dict):b=dict(la=(-25,-12),ra=(25,12),ll=(-13,-8),rl=(13,8),lean=0,bob=0);b.update(p);return b
    b=dict(la=(-25,-12),ra=(25,12),ll=(-13,-8),rl=(13,8),lean=1.5*S(t*2),bob=3*S(t*3))
    if p=='wave':b.update(ra=(108,158+26*S(t*13)))
    if p in('walk','run'):
        f,A=(7,30) if p=='walk' else (15,52);q=S(t*f);r=S(t*f+pi/2)
        b.update(ll=(A*q,A*q-22-20*max(0,r)),rl=(-A*q,-A*q-22-20*max(0,-r)),la=(-A*q,-A*q+(35 if p=='walk' else 80)),ra=(A*q,A*q+(35 if p=='walk' else 80)),lean=4 if p=='walk' else 14,bob=-abs(S(t*f))*(8 if p=='walk' else 18))
    if p=='fall':b.update(la=(-108+9*S(t*17),-140+14*S(t*21)),ra=(108+9*S(t*19),140+14*S(t*23)),ll=(-35+8*S(t*15),-60),rl=(35+8*S(t*18),62),lean=5*S(t*6),bob=0)
    if p=='fly':b.update(la=(-118,-168),ra=(118,168),ll=(-8+5*S(t*14),-12),rl=(8+5*S(t*14),12),lean=0,bob=0)
    if p=='panic':b.update(la=(-106+10*S(t*20),-158+18*S(t*20)),ra=(106+10*S(t*22),158+18*S(t*22)),lean=4*S(t*16),bob=-abs(S(t*14))*14)
    if p=='shrug':b.update(la=(-50,-128),ra=(50,128),lean=0)
    if p=='point':b.update(ra=(88,90+3*S(t*5)),la=(-48,20))
    if p=='think':b.update(ra=(48,168),la=(-35,62))
    if p=='sit':b.update(ll=(-78,-4),rl=(78,4),la=(-30,5),ra=(30,-5))
    if p=='cheer':b.update(la=(-116+8*S(t*12),-150),ra=(116-8*S(t*12),150),bob=-abs(S(t*9))*26)
    if p=='sleep':b.update(la=(-12,-6),ra=(12,6),lean=0,bob=0)
    return b
def stick(c,x,y,s=1,pose='stand',face='happy',t=0,scarf=TEAL,look=(0,0),rot=0,wind=0,seed=1,hat=None,flip=False,head=PAPER,mouth=None):
    b=pose_of(pose,t);c.save();c.translate(x,y+b['bob']*s);c.rotate(rot);c.scale(-s if flip else s,s);c.rotate(D(b['lean']))
    pt=lambda x,y,a,l:(x+l*math.sin(D(a)),y+l*math.cos(D(a)))
    def limb(o,a,l1,l2,k,foot=0):
        j=pt(*o,a[0],l1);e=pt(*j,a[1],l2)
        for w,col in((23,PAPER),(13,LINE)):   # pale edge keeps the line readable on dark scenes
            rline(c,[o,j,e],t,seed*10+k,w,col)
            if foot:rline(c,[e,(e[0]+foot*20,e[1]+1)],t,seed*10+k+5,w,col)
        if not foot:
            c.arc(e[0],e[1],9,0,2*pi);c.set_source_rgb(*LINE);c.fill()
    limb((-3,0),b['ll'],62,64,1,-1);limb((3,0),b['rl'],62,64,2,1)
    for w,col in((23,PAPER),(13,LINE)):rline(c,[(0,0),(2,-52),(0,-104)],t,seed*10+3,w,col)
    limb((0,-88),b['la'],58,56,4);limb((0,-88),b['ra'],58,56,6)
    # scarf
    if scarf:
        L=60+70*abs(wind)
        P=[(-6,-98)]+[(-6+(-1 if wind>=0 else 1)*q*(16+L*abs(wind)),-98+q*(1-min(1,abs(wind)))*62+(6+12*abs(wind))*math.sin(t*(4+12*abs(wind))-q*5)*q) for q in(.25,.5,.75,1)]
        for w,col in((29,LINE),(17,scarf)):rline(c,P,t,seed,w,col,1,False)
        for w,col in((31,LINE),(19,scarf)):rline(c,[(-19,-101),(19,-101)],t,seed+1,w,col,1,False)
    # head
    H=-160;rcirc(c,0,H,54,t,head,seed)
    lx,ly=look[0]*13,look[1]*11;bl=(t+seed*.7)%2.9<.11
    def eye(dx,r=7.5,sy=1.25):
        if bl and face not in('dead','dizzy','sleepy'):rline(c,[(dx+lx-8,H-6+ly),(dx+lx+8,H-6+ly)],t,seed,6,LINE,.5)
        else:ell(c,dx+lx,H-6+ly,r,r*sy);c.set_source_rgb(*LINE);c.fill();c.arc(dx+lx+2.4,H-9.5+ly,r*.33,0,2*pi);c.set_source_rgb(1,1,1);c.fill()
    def big(dx):
        ell(c,dx+lx*.6,H-8+ly*.6,16,18);fs(c,(1,1,1),6);ell(c,dx+lx,H-8+ly,5.5,6.5);c.set_source_rgb(*LINE);c.fill()
    def brow(a):
        for q in(-1,1):rline(c,[(q*30+lx,H-34+ly-a*4*(1)),(q*11+lx,H-34+ly+a*7)],t,seed+q,6,LINE,.6)
    def arc(w_,up,y0=20):
        rline(c,[(lx-w_,H+y0+ly),(lx,H+y0+ly+up),(lx+w_,H+y0+ly)],t,seed+9,6.5,LINE,.6)
    def ohh(rx,ry,y0=24):ell(c,lx*.8,H+y0+ly,rx,ry);c.set_source_rgb(*h('6a1626'));c.fill_preserve();c.set_source_rgb(*LINE);c.set_line_width(5.5);c.stroke()
    if face=='happy':
        [eye(q) for q in(-19,19)];c.new_sub_path();c.arc(lx,H+14+ly,19,0,pi);c.close_path();c.set_source_rgb(*h('6a1626'));c.fill_preserve();c.set_source_rgb(*LINE);c.set_line_width(5.5);c.stroke()
    elif face=='smile':[eye(q) for q in(-19,19)];arc(17,13)
    elif face=='neutral':[eye(q) for q in(-19,19)];arc(13,0,24)
    elif face=='scared':[big(q) for q in(-20,20)];brow(-1);rline(c,[(lx-19,H+26+ly),(lx-9,H+20+ly),(lx,H+27+ly),(lx+9,H+20+ly),(lx+19,H+26+ly)],t,seed,6.5,LINE,1,False)
    elif face=='shocked':[big(q) for q in(-20,20)];ohh(10,14+2*math.sin(t*22),27)
    elif face=='smug':
        for q in(-19,19):rline(c,[(q-11+lx,H-11+ly),(q+11+lx,H-11+ly)],t,seed+q,6,LINE,.5);ell(c,q+lx+3,H-5+ly,5.5,5);c.set_source_rgb(*LINE);c.fill()
        rline(c,[(lx-8,H+23+ly),(lx+7,H+24+ly),(lx+19,H+14+ly)],t,seed,6.5,LINE,.6)
    elif face=='sad':[eye(q) for q in(-19,19)];brow(-1);arc(15,-12,29)
    elif face=='angry':[eye(q) for q in(-19,19)];brow(1);arc(15,-8,27)
    elif face=='sleepy':
        for q in(-19,19):rline(c,[(q-10+lx,H-6+ly),(q+lx,H+ly),(q+10+lx,H-6+ly)],t,seed+q,6,LINE,.5)
        ohh(6,6+3*math.sin(t*3),24)
    elif face in('dead','dizzy'):
        for q in(-19,19):
            for k in(-1,1):rline(c,[(q-9,H-6-9*k),(q+9,H-6+9*k)],t,seed+q+k,6,LINE,.5)
        arc(14,-8 if face=='dead' else 8,26)
    if hat=='cap':
        c.new_sub_path();c.arc(0,H-18,48,pi,2*pi);c.close_path();fs(c,RED,9);rline(c,[(0,H-18),(76,H-16)],t,seed,15,LINE,1);rline(c,[(4,H-18),(74,H-16)],t,seed,7,RED,1)
    if hat=='hair':
        for k in range(7):rline(c,[((k-3)*13,H-46+abs(k-3)*5),((k-3)*17,H-78+abs(k-3)*8)],t,seed+k,9,LINE,1.5)
    if hat=='bun':rcirc(c,0,H-66,20,t,LINE,seed+3)
    if hat=='helmet':
        c.arc(0,H,72,0,2*pi);c.set_source_rgba(.75,.93,1,.16);c.fill_preserve();c.set_source_rgb(*LINE);c.set_line_width(8);c.stroke();c.arc(-6,H-4,56,3.6,4.4);c.set_source_rgba(1,1,1,.9);c.set_line_width(8);c.stroke()
    c.restore()
