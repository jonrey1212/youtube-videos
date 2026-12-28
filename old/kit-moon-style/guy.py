"""Shared drawing for the new style: a stick figure with clothes, real lighting and a moving camera."""
import cairocffi as C,math,random,numpy as np
pi=math.pi;W,H=1080,1920
INK=(.085,.075,.15)
def h(x):return tuple(int(x[i:i+2],16)/255 for i in(0,2,4))
cl=lambda x,a=0,b=1:max(a,min(b,x));lerp=lambda a,b,k:a+(b-a)*k
def mixc(a,b,k):return tuple(lerp(p,q,k) for p,q in zip(a,b))
def ease(x,a=0,b=1):x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
def spring(q,f=13,d=6.5):return 0 if q<=0 else 1-math.exp(-d*q)*math.cos(f*q)
def ell(c,x,y,a,b,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(max(a,.01),max(b,.01));c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def fill(c,col,a=1):c.set_source_rgba(*col,a);c.fill()
def fo(c,col,w=8,o=INK):c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*o);c.set_line_width(w);c.set_line_join(1);c.stroke()
def lin(c,y0,y1,*st):
    g=C.LinearGradient(0,y0,0,y1);[g.add_color_stop_rgba(p,*(x if len(x)==4 else (*x,1))) for p,x in st];c.set_source(g)
def glow(c,x,y,r,col,a,add=True):
    c.save()
    if add:c.set_operator(C.OPERATOR_ADD)
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.42);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill();c.restore()
def rr(c,x,y,w,hh,r):
    c.new_sub_path()
    for ax,ay,s in((x+w-r,y+r,-pi/2),(x+w-r,y+hh-r,0),(x+r,y+hh-r,pi/2),(x+r,y+r,pi)):c.arc(ax,ay,r,s,s+pi/2)
    c.close_path()
def smooth(c,P,close=True):
    n=len(P);m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    if close:c.move_to(*m(P[-1],P[0]))
    else:c.move_to(*P[0])
    for k in range(n if close else n-1):
        p=P[k];e=m(P[k],P[(k+1)%n]) if (close or k<n-2) else P[-1];s=c.get_current_point()
        c.curve_to(s[0]+2/3*(p[0]-s[0]),s[1]+2/3*(p[1]-s[1]),e[0]+2/3*(p[0]-e[0]),e[1]+2/3*(p[1]-e[1]),*e)
    if close:c.close_path()
def text(c,s,x,y,z,col=(1,1,1),font='Inter Display Black',al=.5,o=0,oc=INK,a=1):
    c.select_font_face(font,0,0);c.set_font_size(z);e=c.text_extents(s);X=x-e[4]*al
    if o:c.move_to(X,y);c.text_path(s);c.set_line_join(1);c.set_line_width(o);c.set_source_rgba(*oc,a);c.stroke()
    c.move_to(X,y);c.set_source_rgba(*col,a);c.show_text(s);return e[4]
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1;m=min(d,(l1+l2)*.999);x=a[0]+dx/d*m,a[1]+dy/d*m
    k=(l1*l1-l2*l2+m*m)/(2*m);q=math.sqrt(max(0,l1*l1-k*k));return (a[0]+dx/d*k-dy/d*q*bend,a[1]+dy/d*k+dx/d*q*bend),x
SKIN,HOOD,HOODD,SHOE=h('fff6ea'),h('14b8b0'),h('0c8f8e'),h('ff5a5f')
def limb(c,a,b,l1,l2,bend,w=17,sleeve=None):
    j,e=ik(a,b,l1,l2,bend);c.set_line_cap(1);c.set_line_join(1)
    def path():
        c.move_to(*a);c.curve_to(lerp(a[0],j[0],.75),lerp(a[1],j[1],.75),lerp(e[0],j[0],.75),lerp(e[1],j[1],.75),*e)
    path();c.set_line_width(w);c.set_source_rgb(*INK);c.stroke()
    if sleeve:
        m=(lerp(a[0],j[0],.85),lerp(a[1],j[1],.85))
        for ww,cc in((37,INK),(22,sleeve)):c.move_to(*a);c.line_to(*m);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
    return j,e
def guy(c,x,y,s=1,lh=(-52,-10),rh=(52,-10),lf=(-26,122),rf=(26,122),look=(0,0),tilt=0,lean=0,sq=1,eye=1,wide=0,brow=(0,0),mouth=(0,1,.6),rot=0,flip=False,legs=True,light=None,blush=.5,hair=0,back=None):
    """x,y hips. Hands and feet are targets relative to the hips. look -1..1. eye 0 shut..1 open. wide 0..1 shocked.
    brow (raise px, angle -1 worried..1 angry). mouth (open 0..1, width, curve -1 sad..1 smile)."""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(-s if flip else s,s);c.scale(1/math.sqrt(sq),sq)
    sh=(lean*46,-92);hd=(lean*74+tilt*26,-182)
    if legs:
        for f,hip,b in((lf,(-13,2),1),(rf,(13,2),-1)):
            _,e=limb(c,hip,f,64,66,b);d=-1 if b>0 else 1
            c.move_to(e[0]-d*13,e[1]+11);c.curve_to(e[0]-d*15,e[1]-15,e[0]+d*10,e[1]-15,e[0]+d*17,e[1]-4);c.curve_to(e[0]+d*37,e[1]-2,e[0]+d*38,e[1]+11,e[0]+d*34,e[1]+11);c.close_path();fo(c,SHOE,7)
    limb(c,(sh[0]-27,sh[1]+14),lh,56,56,1,sleeve=HOODD);
    # hoodie
    c.move_to(sh[0]-31,sh[1]);c.curve_to(sh[0]-46,-40,-37,-10,-35,12);c.curve_to(-14,21,14,21,35,12);c.curve_to(37,-10,sh[0]+46,-40,sh[0]+31,sh[1]);c.curve_to(sh[0]+16,sh[1]-17,sh[0]-16,sh[1]-17,sh[0]-31,sh[1]);c.close_path();fo(c,HOOD,8)
    c.move_to(-20,-20);c.curve_to(-8,-30,8,-30,20,-20);c.line_to(24,4);c.line_to(-24,4);c.close_path();c.set_source_rgb(*HOODD);c.fill()
    ell(c,sh[0],sh[1]-2,36,17);fo(c,HOODD,8)
    # head
    c.save();c.translate(*hd);c.rotate(tilt*.32+lean*.1)
    for k,(a,l) in enumerate(((-.42,34),(-.02,44),(.4,32))):
        a+=hair*.5;c.move_to((k-1)*11,-64);c.curve_to((k-1)*14,-64-l*.6,(k-1)*14+l*math.sin(a)*.6,-64-l,(k-1)*14+l*math.sin(a)*1.3,-64-l*.95);c.set_line_width(12);c.set_line_cap(1);c.set_source_rgb(*INK);c.stroke()
    ell(c,0,0,72,68);c.set_source_rgb(*SKIN);c.fill_preserve();g=C.RadialGradient(-20,-26,14,0,0,82);g.add_color_stop_rgba(0,1,1,1,.7);g.add_color_stop_rgba(.55,1,1,1,0);g.add_color_stop_rgba(1,.42,.4,.72,.42);c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    lx,ly=look[0]*20,look[1]*15
    for q in(-1,1):
        ex=q*25*(1-.12*abs(look[0]))+lx;ey=-4+ly;R=15+7*wide
        if blush:ell(c,ex+q*13,ey+27,11,6.5);fill(c,(1,.45,.45),.32*blush)
        if eye<.14:c.move_to(ex-13,ey+2);c.curve_to(ex-6,ey+9,ex+6,ey+9,ex+13,ey+2);c.set_line_width(7);c.set_source_rgb(*INK);c.stroke()
        elif wide>.35:
            ell(c,ex,ey,R,R*1.12*eye);fo(c,(1,1,1),6.5);ell(c,ex+look[0]*5,ey+look[1]*5,7.5,8.5);fill(c,INK);ell(c,ex+look[0]*5+2.5,ey+look[1]*5-3,2.6,2.6);fill(c,(1,1,1))
        else:ell(c,ex,ey,10.5,15*eye);fill(c,INK);ell(c,ex+3.6,ey-5.5*eye,3.8,4*eye);fill(c,(1,1,1));ell(c,ex-3,ey+6*eye,2,2*eye);fill(c,(1,1,1),.8)
        by=ey-27-7*wide-brow[0];c.move_to(ex-q*13,by+brow[1]*6);c.curve_to(ex-q*4,by-4+brow[1]*2,ex+q*6,by-4-brow[1]*2,ex+q*14,by-brow[1]*7+2);c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*INK);c.stroke()
    o,wd,cv=mouth;mx,my=lx*1.05,29+ly*.9;wd*=17
    if o<.08:c.move_to(mx-wd,my-cv*3);c.curve_to(mx-wd*.5,my+cv*10,mx+wd*.5,my+cv*10,mx+wd,my-cv*3);c.set_line_width(7);c.stroke()
    else:
        t_=my-4-cv*3;c.move_to(mx-wd,t_);c.curve_to(mx-wd*.5,t_+cv*5,mx+wd*.5,t_+cv*5,mx+wd,t_);c.curve_to(mx+wd,t_+30*o+cv*4,mx-wd,t_+30*o+cv*4,mx-wd,t_);c.close_path()
        c.set_source_rgb(*h('5c1230'));c.fill_preserve();c.save();c.clip_preserve();ell(c,mx,t_+30*o,wd*.7,12*o+3);fill(c,h('ff7a86'));c.restore()
        c.move_to(mx-wd,t_);c.curve_to(mx-wd*.5,t_+cv*5,mx+wd*.5,t_+cv*5,mx+wd,t_);c.curve_to(mx+wd,t_+30*o+cv*4,mx-wd,t_+30*o+cv*4,mx-wd,t_);c.close_path();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    c.restore()
    _,e=limb(c,(sh[0]+27,sh[1]+14),rh,56,56,-1,sleeve=HOOD)
    _,e0=ik((sh[0]-27,sh[1]+14),lh,56,56,1)
    for q in(e0,e):ell(c,*q,14,13);fo(c,SKIN,7)
    c.restore();return
def cam(c,zoom=1,fx=540,fy=960,ox=0,oy=0,rot=0,t=0,hand=1):
    """Camera looking at fx,fy. A tiny drift keeps it alive"""
    c.translate(540+ox,960+oy);c.rotate(rot+.0035*hand*math.sin(t*.9));c.scale(zoom,zoom);c.translate(-fx+5*hand*math.sin(t*1.3),-fy+5*hand*math.sin(t*1.7+1))
def vignette(c,a=.5):
    g=C.RadialGradient(540,900,620,540,960,1300);g.add_color_stop_rgba(0,.02,.0,.08,0);g.add_color_stop_rgba(1,.02,.0,.08,a);c.set_source(g);c.paint()
def surf(a):
    """uint8 RGB numpy picture to a cairo surface"""
    hh,w=a.shape[:2];b=np.full((hh,w,4),255,np.uint8);b[...,0],b[...,1],b[...,2]=a[...,2],a[...,1],a[...,0];buf=bytearray(b.tobytes());return C.ImageSurface.create_for_data(buf,C.FORMAT_RGB24,w,hh)
def nightsky(w=1500,hh=2300,seed=5):
    import cv2
    R=np.random.default_rng(seed);y,x=np.mgrid[0:hh,0:w].astype(np.float32);n=np.zeros((hh,w),np.float32)
    for k,a in((5,1),(11,.6),(24,.4),(60,.25),(140,.15)):n+=a*cv2.resize(R.random((int(k*hh/w)+2,k+2)).astype(np.float32),(w,hh),interpolation=cv2.INTER_CUBIC)
    n=(n-n.min())/(n.max()-n.min());d=(x-w*.5)*.80+(y-hh*.42)*.52+190*(n-.5);band=np.exp(-(d/215)**2);core=np.exp(-(d/95)**2)
    dust=np.clip((n-.50)*4,0,1)*np.exp(-(d/120)**2);base=np.stack([10+16*y/hh,12+22*y/hh,34+52*y/hh],-1)
    v=(band*(.35+.65*n))[...,None]*np.array([92,84,150])+(core*n)[...,None]*np.array([130,96,110]);im=base+v*(1-.78*dust[...,None])
    for cnt,br,sz in((9000,120,0),(1500,215,1)):
        px=R.integers(2,w-2,cnt);py=R.integers(2,hh-2,cnt);keep=R.random(cnt)<.25+.75*band[py,px];tint=R.choice(np.array([[1,1,1],[.8,.88,1],[1,.9,.78]]),cnt)
        for X,Y,T in zip(px[keep],py[keep],tint[keep]):
            q=br*(.4+.6*R.random());im[Y,X]+=q*T
            if sz:im[Y-1:Y+2,X]+=q*.45*T;im[Y,X-1:X+2]+=q*.45*T
    return surf(np.clip(im,0,255).astype(np.uint8))
