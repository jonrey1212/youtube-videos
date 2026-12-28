from draw import *
from stick import *
def hero(c,x,y,s=1,rot=0,t=0,wind=1,fear=1,reach=0,look=(0,0),up=1):
    """This episode was first drawn with another character; this maps it to the stick figure."""
    pose='fall' if wind>.3 else 'panic' if fear>.7 else 'shrug' if fear>.5 else 'stand'
    stick(c,x,y+18*s,s*1.05,pose,'shocked' if fear>.7 else 'scared' if fear>.45 else 'happy',t,rot=rot,look=look,wind=wind*.9 if wind>.3 else 0)
def grad(c,A,B,y0=0,y1=HH):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgb(0,*A);g.add_color_stop_rgb(1,*B);c.set_source(g);c.rectangle(0,y0,WW,y1-y0);c.fill()
def blob(c,x,y,r,seed,n=11,sq=1):
    q=random.Random(seed);P=[(x+r*(.7+.5*q.random())*math.cos(k*2*pi/n),y+sq*r*(.7+.5*q.random())*math.sin(k*2*pi/n)) for k in range(n)]
    m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);c.move_to(*m(P[-1],P[0]))
    for k in range(n):
        p,e=P[k],m(P[k],P[(k+1)%n]);s=c.get_current_point();c.curve_to(s[0]+2/3*(p[0]-s[0]),s[1]+2/3*(p[1]-s[1]),e[0]+2/3*(p[0]-e[0]),e[1]+2/3*(p[1]-e[1]),*e)
    c.close_path()
GX,GYY,GR=540,1010,370
STOP=wt_(0,'stops')+.12
W0=2.6
def polar(c,ang):
    g=C.RadialGradient(GX,GYY,GR*.95,GX,GYY,GR*1.3);g.add_color_stop_rgba(0,.35,.75,1,.6);g.add_color_stop_rgba(1,.35,.75,1,0);c.set_source(g);c.arc(GX,GYY,GR*1.3,0,2*pi);c.fill()
    ell(c,GX,GYY,GR,GR);fs(c,h('1f8fe0'),10)
    c.save();c.arc(GX,GYY,GR-5,0,2*pi);c.clip();c.translate(GX,GYY);c.rotate(ang)
    for a,d,r,s in((.2,.86,130,3),(1.7,.8,120,8),(2.5,.98,95,5),(3.7,.8,150,12),(5.2,.92,125,21)):
        blob(c,GR*d*math.cos(a),GR*d*math.sin(a),r,s);fs(c,h('3fbf6a'),6)
    blob(c,8,5,118,30);fs(c,h('f4fdff'),6);c.restore()
def spinarrows(c,ang,a):
    if a<=0:return
    for o in(0,pi):
        r=GR+75;a0=ang+o;a1=a0+.9;c.set_line_cap(1);c.set_line_width(18);c.set_source_rgba(*h('fff04a'),a);c.arc(GX,GYY,r,a0,a1);c.stroke()
        c.save();c.translate(GX+r*math.cos(a1),GYY+r*math.sin(a1));c.rotate(a1+pi/2);poly(c,[(40,0),(-14,-32),(-14,32)]);c.fill();c.restore()
STAND=GYY-GR-118
END0=ST[8]-.05
def globe_scene(c,t):
    space(c,t if t<5 else t-DUR)
    if t<5:
        q=max(0,t-STOP);ang=W0*min(t,STOP);sh=26*math.exp(-q*7)*math.sin(q*70) if q>0 else 0
        c.save();c.translate(sh,sh*.4);polar(c,ang);spinarrows(c,ang-2.2,1 if q==0 else cl(1-q*6))
        if q>0:pill(c,'STOP',GX,GYY,120,h('ff3d6e'),k=back(q*7)*cl(1.0))
        v=1100*q+900*q*q;hero(c,HX+v,STAND-120*q,1.2,1.5*min(q*3,1)+q*2,t,cl(q*4),1 if q>0 else .15,look=(1 if q>0 else 0,0),up=-1);c.restore()
    else:
        ang=W0*(t-DUR);polar(c,ang);spinarrows(c,ang-2.2,1);hero(c,HX,STAND,1.2,0,t,0,.15)
def palm(c,x,y,s,lean):
    c.save();c.translate(x,y);c.scale(s,s);tx=150*lean
    for w,col in((40,INK),(27,h('9a6a3c'))):
        c.move_to(0,0);c.curve_to(0,-120,tx*.4,-230,tx,-300);c.set_line_width(w);c.set_line_cap(1);c.set_source_rgb(*col);c.stroke()
    for a in(-2.7,-2.1,-1.2,-.5,.1):
        c.save();c.translate(tx,-300);c.rotate(a*(1-lean*.75));c.move_to(0,0);c.curve_to(50,-46,120,-40,165,14);c.curve_to(110,0,55,6,0,0);fs(c,h('2fae5c'),7);c.restore()
    c.restore()
def car(c,x,y,s,r,col='e0304e'):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    c.move_to(-130,20);c.line_to(-125,-30);c.line_to(-75,-38);c.line_to(-40,-90);c.line_to(50,-90);c.line_to(90,-38);c.line_to(135,-26);c.line_to(135,20);c.close_path();fs(c,h(col),8)
    poly(c,[(-56,-40),(-30,-78),(2,-78),(2,-40)]);fs(c,h('bdf0ff'),5);poly(c,[(14,-40),(14,-78),(44,-78),(70,-40)]);fs(c,h('bdf0ff'),5)
    for k in(-72,78):ell(c,k,22,31,31);fs(c,h('2b2438'),7);ell(c,k,22,12,12);c.set_source_rgb(.8,.8,.85);c.fill()
    c.restore()
def house(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.rectangle(-100,-60,200,150);fs(c,h('ffd98a'),8)
    poly(c,[(-130,-55),(0,-160),(130,-55)]);fs(c,h('c23b2a'),8);c.rectangle(-22,15,44,75);fs(c,h('7a4a2c'),6)
    for k in(-70,38):c.rectangle(k,-32,34,34);fs(c,h('bdf0ff'),5)
    c.restore()
def streaks(c,t,n,sp,y0=0,y1=1300,a=.5):
    c.set_line_cap(1)
    for k in range(n):
        y=y0+(k*173.3)%(y1-y0);L=120+(k*67)%240;x=((k*419+t*sp*(1+.3*(k%3)))%(WW+700))-500
        c.set_source_rgba(1,1,1,a*(.4+.6*((k*7)%5)/5));c.set_line_width(4+k%3*3);c.move_to(x,y);c.line_to(x+L,y);c.stroke()
def land(c,t,sp=2900):
    grad(c,h('2b8fe8'),h('c9f3ff'),0,1200);ell(c,860,330,80,80);c.set_source_rgb(1,.96,.7);c.fill()
    for k in range(4):
        x=(k*420-t*sp*.12)%1700-300;blob(c,x,1190,190,k+40,sq=.9);c.set_source_rgb(*h('8fd0c0'));c.fill()
    grad(c,h('ffe0a0'),h('d99a55'),1180,HH);c.rectangle(-10,1180,WW+20,12);c.set_source_rgb(*INK);c.fill()
    for k in range(9):
        x=(k*260-t*sp)%2340-300;c.set_line_width(12);c.set_line_cap(1);c.set_source_rgba(.6,.36,.15,.5);c.move_to(x,1260+(k*83)%520);c.line_to(x+170,1260+(k*83)%520);c.stroke()
    for k in range(3):palm(c,(k*760-t*sp)%2280-400,1196,1.25,.55)
def wave(c,x,t,top=430):
    p=[(x-1500,HH+50),(x-1500,top)]+[(x-420+k*42,top+10*math.sin(k+t*9)) for k in range(6)]
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
    c.curve_to(x-60,top-40,x+110,top+90,x+90,top+250);c.curve_to(x+20,top+130,x-120,top+190,x-110,top+430);c.curve_to(x-100,top+760,x+20,1150,x+190,1300);c.line_to(x+190,HH+50);c.close_path()
    g=C.LinearGradient(0,top,0,HH);g.add_color_stop_rgb(0,*h('5fd0f5'));g.add_color_stop_rgb(.5,*h('1f8fe0'));g.add_color_stop_rgb(1,*h('12519a'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke()
    for k in range(7):ell(c,x-330+k*68,top+14*math.sin(k*2+t*8)+(k**2)*3,48,36);c.set_source_rgb(.96,.99,1);c.fill()
    for k in range(5):
        c.set_line_width(12);c.set_source_rgba(1,1,1,.3);c.move_to(x-900,top+230+k*170);c.curve_to(x-600,top+180+k*170,x-400,top+290+k*170,x-190,top+230+k*170);c.stroke()
JAN=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
SKY=[(rng.randrange(0,1),k*150-40,110+(k%2)*22,300+(k*137)%330,k) for k in range(8)]
def polebg(c,t):
    grad(c,h('2b7fe0'),h('d6f6ff'),0,1200)
    for p,m in(([(-20,1190),(170,840),(330,1010),(480,790),(700,1190)],.22),([(500,1190),(770,850),(900,980),(1020,830),(1160,1190)],.1)):
        poly(c,p);c.set_source_rgb(*mix(h('e6fbff'),h('2b7fe0'),m));c.fill()
    grad(c,h('ffffff'),h('a9e2f7'),1175,HH);c.rectangle(-10,1175,WW+20,9);c.set_source_rgb(*INK);c.fill()
def frame(c,t):
    if t<ST[1]-.05 or t>=END0:globe_scene(c,t)
    elif t<ST[3]-.05:
        q=t-ST[1];land(c,q);streaks(c,t,16,-4200,120,1100,.45)
        x=HX+(-700*(1-back(q*2.6)) if q<.5 else 0);sway=30*math.sin(t*5)
        A,B,O=wt_(2,'cars'),wt_(2,'houses'),wt_(2,'ocean')
        if t>O-.15:wave(c,-260+640*sm(t,O-.15,O+.55),t)
        if t>A:u=t-A;car(c,-200+min(1,back(u*2.4))*(420 if t<O else 420),1080+20*math.sin(t*7),1.25,u*4)
        if t>B:u=t-B;house(c,-250+min(1.05,back(u*2.2))*1110,1010+24*math.sin(t*6),1.05,-.4+u*2.3)
        hero(c,x,800+sway,1.4,1.45+.1*math.sin(t*8),t,1,1,look=(0,-1),up=-1)
        if t<ST[2]-.05:
            n=1037*sm(q,0,.8);text(c,f'{int(n):,}',HX,370,150,o=20);text(c,'MILES PER HOUR, HEADING EAST',HX,430,44,h('fff04a'),o=12)
    elif t<ST[4]-.05:
        q=t-ST[3];grad(c,h('5a3a8a'),h('ffb27a'),0,HH);j=8*math.sin(t*83);c.save();c.translate(j,j*.6)
        for z,x,w,H,k in SKY:
            le=.10*sm(q,0,.5)+.55*sm(q,.55+k*.16,1.5+k*.16);c.save();c.translate(x+w/2,1210);c.rotate(le);c.rectangle(-w/2,-H,w,H+30);fs(c,mix(h('46507e'),h('6f7fb5'),(k%3)/2),8)
            for a in range(int(H//62)):
                for b in range(3):c.rectangle(-w/2+16+b*(w-32)/3,-H+20+a*62,w/5,30);c.set_source_rgba(1,.9,.5,.85 if (a*3+b+k)%4 else .15);c.fill()
            c.restore()
        c.rectangle(-60,1205,WW+120,800);fs(c,h('3b2f4a'),9)
        for k in range(16):
            u=(k*.137+t*1.9*(1+.2*(k%3)))%1;x=-150+u*1500;y=620+(k*97)%560;c.save();c.translate(x,y);c.rotate(t*9+k);r=16+k%4*9;poly(c,[(-r,-r),(r,-r*.6),(r*.7,r),(-r*.6,r*.8)]);fs(c,h('8a93bd'),5);c.restore()
        streaks(c,t,34,4300,250,1200,.75);c.restore()
        F=wt_(3,'faster');g=back((t-ST[3]-.2)*4);p=sm(t,F-.55,F+.35)
        if g>0:
            for y,s,v,co in((300,'SOUND',767,'19c8c0'),(410,'THIS WIND',1037,'ff3d6e')):
                L=(v/1037)*560*p+4;text(c,s,330,y+22,52,al=1,o=14);c.rectangle(355,y-32,L,64);fs(c,h(co),7)
                if p>.5:text(c,f'{v:,} MPH',375,y+19,46,al=0)
    elif t<ST[6]-.05:
        q=t-ST[4];polebg(c,t);r=sm(t,wt_(5,'oceans')-.1,wt_(5,'bury')+.55) if t>ST[5] else 0
        wy=1330-900*r;fl=max(0,1190-wy)*.0;lift=max(0,1150-wy)
        pan=t>ST[5]-.05
        by=1165
        for x,s,f,p in((170,1.15,1,0),(925,1.0,-1,2)):
            yy=min(by,wy+60+12*math.sin(t*4+p)) if pan else by
            c.save();c.translate(x,yy);c.rotate(.25*math.sin(t*4+p) if yy<by else 0);penguin(c,0,0,s,f,t+p if not pan or yy<by else p,1100);c.restore()
        hy=min(1010,wy-10+14*math.sin(t*4)) if pan else 1010
        hero(c,HX,hy,1.4,.14*math.sin(t*5)*r,t,.45*r,.1+.9*r,look=(0,0) if not pan else (-1+r,.4))
        if pan:
            y0=wy;c.move_to(-20,HH+20);c.line_to(-20,y0)
            for k in range(29):c.line_to(-20+k*40,y0+16*math.sin(k*.8+t*6))
            c.line_to(WW+20,HH+20);c.close_path();g=C.LinearGradient(0,y0,0,HH);g.add_color_stop_rgba(0,*h('3fb4f0'),.72);g.add_color_stop_rgba(1,*h('0f3f80'),.94);c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
        else:
            k=back((q-.5)*4) if q>.5 else 0
            if k>0:pill(c,'0 MPH',HX,360,130,h('241640'),h('fff04a'),k=k);text(c,'HOW FAST THE POLE MOVES',HX,505,46,o=12)
    elif t<ST[7]-.05:
        q=t-ST[6];space(c,t);R=400;X,Y=540,810
        g=C.RadialGradient(X,Y,R*.95,X,Y,R*1.28);g.add_color_stop_rgba(0,.35,.75,1,.6);g.add_color_stop_rgba(1,.35,.75,1,0);c.set_source(g);c.arc(X,Y,R*1.28,0,2*pi);c.fill()
        ell(c,X,Y,R,R);fs(c,h('1f8fe0'),10);c.save();c.arc(X,Y,R-5,0,2*pi);c.clip()
        k=sm(q,.15,1.35);hb=190*k
        if k<1:
            for x,y,r,s in((330,700,130,3),(700,640,110,8),(480,960,120,12),(760,930,90,21)):blob(c,x,y,r*(1-k*.3),s);c.set_source_rgba(*h('3fbf6a'),1-k);c.fill()
        if hb>4:
            c.move_to(X-R-20,Y-hb)
            for i in range(22):c.line_to(X-R-20+i*42,Y-hb+26*math.sin(i*1.7)*k+34*math.cos(pi*(i-10.5)/21)*-k*.6)
            for i in range(21,-1,-1):c.line_to(X-R-20+i*42,Y+hb+24*math.sin(i*2.1+1)*k)
            c.close_path();fs(c,h('d9a45a'),9)
            for x,y,r,s in((330,790,80,4),(560,850,105,9),(760,780,70,15)):blob(c,x,y,r*k,s,sq=.6);c.set_source_rgb(*h('5fb35f'));c.fill()
        c.restore();ell(c,X,Y,R,R);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        for s,yy in((1,Y-R+70),(-1,Y+R-70)):
            if k<1:
                for x in(-110,0,110):
                    c.save();c.translate(X+x,yy+s*(95-60*((q*2)%1)));c.scale(1,s);poly(c,[(0,-34),(34,6),(13,6),(13,42),(-13,42),(-13,6),(-34,6)]);fs(c,(1,1,1),6);c.restore()
        e=back((q-1.0)*4) if q>1 else 0
        if e:pill(c,'OCEAN',X,Y-300,52,h('12519a'),k=e);pill(c,'OCEAN',X,Y+300,52,h('12519a'),k=e);pill(c,'ONE CONTINENT',X,Y+5,66,h('ff3d6e'),k=e)
    else:
        a=ST[7]-.05;D=wt_(7,'dark')-.55;q=t-a;pr=(t-a)/(END0-a);n=sm(t,D-.25,D+.2)
        m=cl((t-a)/(D-a))*5.99 if t<D else 6+cl((t-D)/(END0-D))*5.99
        grad(c,mix(h('ff8a3a'),h('05060f'),n),mix(h('ffe08a'),h('1b2450'),n),0,1200)
        if n>.05:
            for x,y,r,p in STARS:
                if y<1150:c.set_source_rgba(1,1,1,n*(.5+.4*math.sin(t*3+p)));c.arc(x,y,r,0,2*pi);c.fill()
        sx=180+cl((t-a)/(D+.2-a))*860;sy=800-140*math.sin(pi*cl((t-a)/(D+.2-a)))+n*700
        for k in range(12):
            c.save();c.translate(sx,sy);c.rotate(k*pi/6+t*.7);poly(c,[(125,-16),(180,0),(125,16)]);c.set_source_rgba(1,.93,.45,1-n);c.fill();c.restore()
        if n<1:ell(c,sx,sy,105,105);c.set_source_rgba(1,.95,.55,1-n);c.fill()
        grad(c,mix(h('e0a050'),h('4a6a9a'),n),mix(h('a8642a'),h('1d2c55'),n),1190,HH);c.rectangle(-10,1185,WW+20,10);c.set_source_rgb(*INK);c.fill()
        for k in range(9):
            x=60+k*125;c.move_to(x,1215+(k*61)%120);c.rel_line_to(38,55);c.rel_line_to(-24,48);c.rel_line_to(44,60);c.set_line_width(7);c.set_source_rgba(*INK,.45);c.stroke()
        hero(c,HX+(5*math.sin(t*60) if n>.6 else 0),1020,1.4,0,t*(1 if n<.5 else 0),0,.35+.5*n,look=(cl((sx-HX)/300,-1,1)*(1-n),-1*(1-n)))
        if n>.6:
            for k in range(14):
                c.arc((k*83+30*math.sin(t+k))%WW,(k*151+t*140)%1180,5,0,2*pi);c.set_source_rgba(1,1,1,.8*n);c.fill()
        pill(c,JAN[int(m)],HX,340,120,h('241640'),h('fff04a'),k=1);text(c,'STILL THE SAME DAY',HX,480,50,o=12)
    caption(c,t)
def render(a,b,out):
    import subprocess,os
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','16','-pix_fmt','yuv420p','tmp_'+out],stdin=subprocess.PIPE)
    for n in range(a,b):
        s=C.ImageSurface(C.FORMAT_RGB24,WW,HH);frame(C.Context(s),n/FPS);p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0;os.rename('tmp_'+out,out)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3:]];w=6;r=-(-len(ts)//w);S=Image.new('RGB',(360*w,640*r))
        for k,t in enumerate(ts):
            s=C.ImageSurface(C.FORMAT_RGB24,WW,HH);frame(C.Context(s),t);S.paste(Image.frombuffer('RGBA',(WW,HH),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB').resize((360,640)),(k%w*360,k//w*640))
        S.save(sys.argv[2],quality=88)
    else:render(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
