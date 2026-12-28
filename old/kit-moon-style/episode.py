"""FINISHED EPISODE AND PATTERN: "What If the Moon Vanished?"
Usage: python3 episode.py NAME voice.wav stills   -> NAME_s.png, a sheet of test frames
       python3 episode.py NAME voice.wav          -> NAME.mp4
For a new topic keep: align, at, talk, caps, audio's helpers, img and the render block. Replace: the shot times, every shot
function (s1..s5), the effects tied to those times, and the list of test times. Shot times come from spoken words through at('word', n):
n picks the 2nd, 3rd... time a word is said, so check that no anchor word appears earlier in the script."""
from guy import *
from tts import words
import soundfile as sf,sys,subprocess,cv2
from scipy.signal import resample_poly,butter,sosfiltfilt,sosfilt
NAME=sys.argv[1];src=sys.argv[2];a,sr=sf.read(src)
WS=words(a,sr)
a=resample_poly(a,48000,sr) if sr!=48000 else a;sr=48000
import difflib,re
SC=open(sys.argv[2].replace('.wav','.txt')).read().split();_n=lambda x:re.sub(r"[^a-z']",'',x.lower())
def align(W):
    # show the script's own words, at the times the recogniser heard them
    A=[_n(x) for x in SC];B=[_n(x[0]) for x in W];o=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
        if i2==i1:continue
        t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
        for k in range(i1,i2):o.append([SC[k],W[j1+k-i1][1] if tag=='equal' else t0+(t1-t0)*(k-i1)/(i2-i1),0])
    for k in range(len(o)):o[k][2]=o[k+1][1] if k+1<len(o) else W[-1][2]
    return o
WS=align(WS)
T_=[w.lower().strip('.,?') for w,_,_ in WS];LEAD=.15
def at(w,n=0,d=0):
    k=[i for i,x in enumerate(T_) if x.startswith(w)];return WS[k[n]][1]+LEAD if len(k)>n else d
VAN=at('vanish')+.28;S2=max(at('first')-.12,VAN+.8);SW=at('switched')+.25;S3=at('tides')-.35;TH=at('third');S4=at('crab')-.42;LK=at('like');S5=at('millions')-.62;WO=at('wobble');S6=[WS[i+1][1] for i,x in enumerate(T_) if x.startswith('wobble')][0]+LEAD-.12
END=round((len(a)/sr+LEAD+.35)*30)/30
assert all(x<y for x,y in zip([0,S2,S3,S4,S5],[S2,S3,S4,S5,S6])),'shots out of order: an anchor word is said earlier than you think'
print(NAME,[round(x,2) for x in(VAN,S2,SW,S3,TH,S4,S5,WO,S6,END)])
env=np.convolve(np.abs(a),np.ones(1600)/1600,'same');env/=np.percentile(env,97)
def talk(t):
    i=int((t-LEAD)*sr);v=env[i] if 0<=i<len(env) else 0;return cl(v*1.05-.08)
SKY=nightsky();blink=lambda t:0 if (t+.4)%2.7<.1 else 1
def pines(c,y,n,seed,col,hh,x0=-200,x1=1300):
    r=random.Random(seed)
    for k in range(n):
        x=lerp(x0,x1,(k+r.random()*.8)/n);H_=hh*(.6+.7*r.random());c.move_to(x,y-H_)
        for q in range(1,6):w=H_*.052*q;yy=y-H_+H_*q/5;c.line_to(x+w*1.25,yy);c.line_to(x+w*.6,yy-3)
        c.line_to(x-3.2*H_*.052,y)
        for q in range(5,0,-1):w=H_*.052*q;yy=y-H_+H_*q/5;c.line_to(x-w*.6,yy-3);c.line_to(x-w*1.25,yy)
        c.close_path();fill(c,col)
def mount(c,y,seed,col,amp,n=9):
    r=random.Random(seed);c.move_to(-300,y+500)
    for k in range(n+1):c.line_to(-300+k*1700/n,y-amp*(.25+.75*r.random())*(1 if k%2 else .35))
    c.line_to(1400,y+500);c.close_path();fill(c,col)
CR=[(random.Random(k).uniform(0,6.28),random.Random(k+50).uniform(.1,.85),random.Random(k+90).uniform(.05,.2)) for k in range(17)]
def moon(c,x,y,r,k=1,face=None):
    if k<=.01:return
    glow(c,x,y,r*3.6,(.62,.68,1),.42*k);glow(c,x,y,r*1.7,(1,.95,.8),.5*k)
    c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,r,r);c.set_source_rgb(*h('fff4d2'));c.fill_preserve();c.clip()
    for a_,d,q in CR:
        X,Y=r*d*math.cos(a_),r*d*math.sin(a_);R=r*q;ell(c,X,Y,R,R*.92);fill(c,h('e3cf9f'));ell(c,X+R*.13,Y+R*.15,R*.84,R*.76);fill(c,h('efdfb4'))
    g=C.RadialGradient(-r*.35,-r*.4,r*.3,0,0,r*1.12);g.add_color_stop_rgba(0,1,1,1,.35);g.add_color_stop_rgba(.6,1,.95,.8,0);g.add_color_stop_rgba(1,.45,.36,.62,.55);c.set_source(g);c.paint();c.restore()
def moon2(c,x,y,r):
    global glow
    g=glow;glow=lambda *a,**k:None
    moon(c,x,y,r);glow=g;ell(c,x,y,r,r);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def boat(c,x,y,s,rot=0,front=True):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if front:
        c.move_to(-235,-40);c.curve_to(-130,-12,130,-12,240,-52);c.curve_to(205,40,150,62,110,64);c.line_to(-125,64);c.curve_to(-185,58,-215,20,-235,-40);c.close_path();c.set_source_rgb(*h('b5583a'));c.fill_preserve();c.save();c.clip_preserve()
        for q in(6,30,52):c.move_to(-240,q-28);c.curve_to(-130,q,130,q,240,q-38);c.set_line_width(5);c.set_source_rgba(*h('6e2c26'),.75);c.stroke()
        c.rectangle(-250,34,500,60);fill(c,h('4a1a2c'),.35);c.restore()
        c.move_to(-235,-40);c.curve_to(-130,-12,130,-12,240,-52);c.curve_to(205,40,150,62,110,64);c.line_to(-125,64);c.curve_to(-185,58,-215,20,-235,-40);c.close_path();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
        c.move_to(-240,-42);c.curve_to(-130,-12,130,-12,246,-55);c.set_line_width(24);c.set_line_cap(1);c.stroke();c.move_to(-238,-42);c.curve_to(-130,-12,130,-12,243,-55);c.set_line_width(11);c.set_source_rgb(*h('e58a5a'));c.stroke()
    c.restore()
def lantern(c,x,y,s,on):
    if on:glow(c,x,y,430*s,(1,.62,.25),.62*on);glow(c,x,y,130*s,(1,.85,.5),.7*on)
    c.save();c.translate(x,y);c.scale(s,s);c.arc(0,-34,15,pi,2*pi);c.set_line_width(6);c.set_source_rgb(*INK);c.stroke();rr(c,-20,-30,40,54,9);fo(c,mixc(h('4a4a68'),h('ffd86b'),on),7);rr(c,-25,-36,50,11,4);fo(c,h('ff5a5f'),6);rr(c,-25,20,50,11,4);fo(c,h('ff5a5f'),6);c.restore()
def sea(c,y,t,A,B,amp=9,lw=0,k=.012,sp=2.2):
    c.move_to(-300,HH2);[c.line_to(x,y+amp*math.sin(x*k+t*sp)+amp*.5*math.sin(x*k*2.3-t*sp*1.4)) for x in range(-300,1400,24)];c.line_to(1400,HH2);c.close_path();lin(c,y,y+800,(0,A),(1,B));c.fill()
HH2=2500
def lake(c,t,L,close=0):
    """L: moonlight 1..0"""
    c.save();c.translate(-190,-250+0*t);c.set_source_surface(SKY);c.paint_with_alpha(lerp(1,.42,L));c.restore()
    if L>0:lin(c,0,1150,(0,(*h('1b2a78'),.75*L)),(1,(*h('7f86ea'),.95*L)));c.rectangle(-300,-300,1700,1500);c.fill()
    mount(c,1080,3,mixc(h('121636'),h('5a63c4'),L),330);mount(c,1110,8,mixc(h('0d1029'),h('3d459c'),L),230,11);lin(c,900,1120,(0,(*h('8f98ff'),0)),(1,(*h('8f98ff'),.30*L+.05)));c.rectangle(-300,900,1700,220);c.fill()
    pines(c,1125,34,4,mixc(h('080a1c'),h('20275e'),L),130)
    sea(c,1115,t,mixc(h('10183c'),h('4b57bd'),L),mixc(h('060817'),h('111a52'),L),3)
    if L>.02:
        for k in range(30):
            y=1128+k*k*.95;w=(40+k*7)*(.55+.45*math.sin(t*3.1+k*1.7));c.set_line_width(4+k*.35);c.set_line_cap(1);c.set_source_rgba(1,.96,.82,(.75-.016*k)*L);x=720+10*math.sin(t*2+k);c.move_to(x-w,y);c.line_to(x+w,y);c.stroke()
    for k in range(26):
        y=1150+(k*61)%760;x=(k*233+t*18*(1+k%3))%1600-250;c.set_line_width(3);c.set_source_rgba(.75,.82,1,.10+.14*L);c.move_to(x,y);c.line_to(x+50+k%5*18,y);c.stroke()
def rod(c,x,y,s,tip,t,up=0):
    c.move_to(x,y);c.curve_to(x+90*s,y-120*s,x+190*s,y-190*s,tip[0],tip[1]);c.set_line_width(9*s);c.set_line_cap(1);c.set_source_rgb(*INK);c.stroke();c.move_to(x,y);c.curve_to(x+90*s,y-120*s,x+190*s,y-190*s,tip[0],tip[1]);c.set_line_width(4*s);c.set_source_rgb(*h('d9a066'));c.stroke()
    c.move_to(*tip);c.curve_to(tip[0]+6,tip[1]+90,tip[0]+8,1500,tip[0]+10,1590);c.set_line_width(2.5);c.set_source_rgba(1,1,1,.55);c.stroke();ell(c,tip[0]+10,1590+5*math.sin(t*3),11,13);fo(c,h('ff5a5f'),5)
def s1(c,t,back=False):
    L=1-ease(t,VAN,VAN+.16) if not back else 0;q=t-VAN
    z=1.06+.10*ease(t,0,VAN) if not back else 1.35+.12*ease(t,S6,END);f=(560,1000) if not back else (500,1270)
    sk=18*math.exp(-q*7)*math.sin(q*60) if q>0 and not back else 0
    cam(c,z,f[0]+sk,f[1],0,0,0,t);lake(c,t,L)
    if not back:
        moon(c,720,560,190,1 if q<0 else max(0,1-q*9))
        if 0<q<.45:
            for k in range(12):
                a_=k*pi/6;r0=60+q*620;r1=r0+90*(1-q/.45);c.set_line_width(12*(1-q/.45)+1);c.set_line_cap(1);c.set_source_rgba(1,.96,.8,1-q/.45);c.move_to(720+r0*math.cos(a_),560+r0*math.sin(a_));c.line_to(720+r1*math.cos(a_),560+r1*math.sin(a_));c.stroke()
    bob=6*math.sin(t*1.9);rt=.018*math.sin(t*1.6);x,y=430,1440+bob;on=cl((t-VAN-.35)*5) if not back else 1
    lantern(c,x+205,y-52,1.05,on if not back else 1)
    if not back:
        u=spring(q-.03) if q>0 else 0;tk=talk(t);j=-46*math.exp(-q*5)*abs(math.sin(q*11)) if q>0 else 0
        guy(c,x-20,y-46+j,1.55,lh=(lerp(28,-70,u),lerp(-58,-150,u)),rh=(lerp(58,78,u),lerp(-62,-148,u)),legs=False,look=(lerp(.15*math.sin(t*1.4),.75,u),lerp(-.05,-1,u)),tilt=lerp(.10*math.sin(t*2.1),.25,u),wide=u,eye=blink(t) if q<0 else 1,brow=(lerp(3+5*tk,9,u),lerp(0,-1,u)),mouth=(tk*.9,1,.7) if q<0 else (.85,.6,-.2),hair=u*.8,sq=1-.12*math.exp(-q*6)*math.sin(q*22) if q>0 else 1+.012*math.sin(t*3),rot=rt)
        if q<.04:rod(c,x+72,y-150,1.1,(x+400,y-430),t)
    else:
        q=t-S6;p=math.sin(t*7);tk=talk(t)*.9;last=ease(t,END-.5,END-.2)
        guy(c,x-20,y-46,1.55,lh=(-34,-46),rh=(28+9*p,-92+4*p),legs=False,look=(.18*(1-last)+.0,.45*(1-ease(q,.4,.7))),tilt=-.35+.06*math.sin(t*3),eye=blink(t+1) if q>.4 else .5,brow=(3,-.3),mouth=(tk*.9,1,1),blush=1,rot=rt)
        glow(c,x-50,y-120,330,(1,.93,.7),.16);moon2(c,x-52,y-116,62);_=[ell(c,X,Y,23,21) or fo(c,SKIN,9) for X,Y in((x-98,y-96),(x+18+13*p,y-172+5*p))]
        ell(c,x-66,y-122,5,8);fill(c,INK);ell(c,x-40,y-122,5,8);fill(c,INK);c.move_to(x-64,y-106);c.curve_to(x-58,y-97,x-48,y-97,x-42,y-106);c.set_line_width(5);c.set_source_rgb(*INK);c.stroke()
    boat(c,x,y,1.45,rt);sea(c,y+78,t,(*mixc(h('0c1230'),h('2c378f'),L),.93),(*mixc(h('050714'),h('0c1340'),L),1),7,sp=2.6)
    if back or on>.1:glow(c,x+150,y+170,330,(1,.6,.25),.22*on)
def s2(c,t):
    q=t-S2;p=ease(q,0,1.5);off=t>SW;k=t-SW;lit=.55 if not off else 0
    pu=ease(t,LK-.08,LK+.3);cam(c,lerp(1.25,1.02,p)+.17*pu,540+25*pu,lerp(1180,960,p)+65*pu+(14*math.exp(-k*9)*math.sin(k*70) if off else 0),0,0,0,t)
    c.save();c.translate(540,860);c.rotate(-.05+.012*t);c.scale(1.28,1.28);c.translate(-750,-1010);c.set_source_surface(SKY);c.paint();c.restore()
    if not off:lin(c,0,1900,(0,(*h('2a3aa0'),.62*(1-p*.85))),(1,(*h('6f7ce8'),.75*(1-p*.6))));c.rectangle(-300,-300,1700,2500);c.fill()
    r=random.Random(9)
    for i in range(26):
        x,y=r.random()*1080,r.random()*1200;b=(.3+.7*abs(math.sin(t*2.3+i*1.9)))*(p if not off else 1);glow(c,x,y,26,(.85,.9,1),.9*b);ell(c,x,y,2.6,2.6);fill(c,(1,1,1),b)
    if q>.9:
        s=spring(q-.9,12,7);c.save();c.translate(600,560);c.scale(s,s);c.rotate(.04)
        rr(c,-118+12,-180+16,236,360,34);fill(c,(0,0,0),.35);rr(c,-118,-180,236,360,34);lin(c,-180,180,(0,h('fffdf5')),(1,h('cfcfe6')));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        rr(c,-56,-96,112,192,20);fo(c,h('b9b9d6'),8);u=ease(k,0,.10) if off else 0;rr(c,-46,lerp(-88,2,u),92,86,14);fo(c,mixc(h('8df0a0'),h('ff7a7a'),u),7);text(c,'ON',0,-118,38,mixc(h('26314f'),h('a5a5c4'),u));text(c,'OFF',0,148,38,mixc(h('a5a5c4'),h('d8323f'),u))
        for yy in(-156,162):ell(c,0,yy,8,8);fo(c,h('d7d7ea'),4)
        c.restore()
        if off and k<.35:
            for i in range(9):a_=i*2*pi/9;r0=230+k*380;c.set_line_width(9*(1-k/.35)+1);c.set_source_rgba(1,1,1,1-k/.35);c.move_to(600+r0*math.cos(a_),560+r0*1.2*math.sin(a_));c.line_to(600+(r0+60)*math.cos(a_),560+(r0+60)*1.2*math.sin(a_));c.stroke()
    lantern(c,860,1640,1.6,.9);u=spring(k-.05) if off else 0
    guy(c,430,1850,2.25,lh=(-70,-20),rh=(lerp(62,96,u),lerp(-30,-92,u)),legs=False,look=(lerp(.2,.45,p),lerp(-.2,-1,p)),tilt=lerp(0,.3,p)-.12*u,wide=lerp(.0,.75,ease(q,.3,.7))*(1-.0*u),eye=1,brow=(8,-.4),mouth=(lerp(.15,.62,p),.62,.1),hair=.35)
    glow(c,620,1680,460,(1,.6,.25),.26);vignette(c,.55)
def s3(c,t):
    q=t-S3;d=ease(t,TH-.55,TH+.12);hit=t-TH-.12;sk=30*math.exp(-hit*6)*math.sin(hit*52) if hit>0 else 0
    cam(c,1.04+.05*ease(q,0,2),540,985+sk,0,0,0,t);c.save();c.translate(-210,-330);c.set_source_surface(SKY);c.paint();c.restore();lin(c,500,1300,(0,(*h('2a2f7a'),0)),(1,(*h('4a55b8'),.75)));c.rectangle(-300,400,1700,1000);c.fill()
    lv=lerp(905,1310,d);sea(c,lv-34,t,mixc(h('1c2a72'),h('27357f'),.5),h('0a1138'),9,sp=1.7)
    c.move_to(-300,1330);[c.line_to(x,1405-70*math.exp(-((x-420)/500)**2)+12*math.sin(x*.012)) for x in range(-300,1420,30)];c.line_to(1400,2500);c.line_to(-300,2500);c.close_path();lin(c,1320,1900,(0,h('8a7bb0')),(1,h('3a2f66')));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    for i in range(14):x=(i*151)%1250-80;y=1450+(i*67)%420;ell(c,x,y,20+i%4*8,8);fill(c,h('57498c'),.7)
    X=880;rr(c,X-44,640,88,850,16);fo(c,h('fff6ea'),9)
    for i in range(7):yy=740+i*100;c.rectangle(X-40,yy,46 if i%2 else 62,9);fill(c,h('ff5a5f'))
    for v,yy in(('3',760),('2',960),('1',1160)):text(c,v,X+19,yy+18,44,INK)
    y=min(lv-6,1300);land=hit>0;rt=(.03*math.sin(t*2.4) if not land else -.16*spring(hit,16,7));tk=0;x=400
    fallv=1 if 0<d<1 else 0;lantern(c,x+205,y-62,1.05,.9)
    j=-90*math.sin(min(hit,.4)/.4*pi) if 0<hit<.4 else 0
    guy(c,x-20,y-46+j,1.5,lh=(-78,lerp(-20,-140,ease(d,0,.3))),rh=(80,lerp(-26,-140,ease(d,0,.3))) if not hit>.7 else (100,-70),legs=False,look=(.6,.8) if not land else (.9,-.3),wide=ease(d,0,.25)*(1-.6*ease(hit,.7,.9)),brow=(6,-1 if hit<.7 else .3),mouth=(.8*ease(d,0,.2),.7,-.4) if hit<.7 else (0,.8,-.8),hair=(.8 if fallv else 0),rot=rt,tilt=.2*math.sin(t*3),sq=1-.2*math.exp(-max(hit-.4,0)*7)*math.cos(max(hit-.4,0)*20) if hit>.4 else 1)
    boat(c,x,y,1.45,rt)
    if hit>0 and hit<.7:
        for i in range(12):a_=-pi*(i+.5)/12;r0=250+hit*300;ell(c,x+r0*math.cos(a_),y+90+r0*.35*math.sin(a_)-hit*60,30*(1-hit/.7)+4,24*(1-hit/.7)+3);fill(c,h('b3a4d8'),.8*(1-hit/.7))
    if not land:sea(c,lv+60,t,(*h('24337f'),.88),(*h('0a1138'),.97),9,sp=2.4);c.move_to(-300,1330)
    else:sea(c,lv+190,t,(*h('24337f'),.55),(*h('0a1138'),.8),6,sp=2.4) if False else None
    if t>TH-.05:
        s=spring(t-TH+.05,12,7);c.save();c.translate(400,560);c.scale(s,s);c.rotate(-.05);text(c,'1/3',0,70,300,h('ffd84d'),o=34);text(c,'THE TIDE',0,150,72,(1,1,1),o=20);c.restore()
    vignette(c,.45)
def crab(c,x,y,s,t,sd,face='cry',walk=0,col='ff5a4d',up=0):
    c.save();c.translate(x,y-abs(math.sin(t*9+sd))*12*walk);c.scale(s,s);c.rotate(.05*math.sin(t*9+sd)*walk);A=h(col);D_=mixc(A,h('5c1230'),.35);c.set_line_cap(1)
    for q in(-1,1):
        for k in range(3):
            f=math.sin(t*15+k*2+q+sd)*16*walk;P=[(q*62,18+k*6),(q*(104+k*8),-6+k*15-f*.4),(q*(118+k*7)+f,62+k*4)]
            for w,cc in((21,INK),(10,D_)):c.move_to(*P[0]);c.line_to(*P[1]);c.line_to(*P[2]);c.set_line_join(1);c.set_line_width(w);c.set_source_rgb(*cc);c.stroke()
        L=-60-70*up+8*math.sin(t*7+q+sd);X=q*118
        for w,cc in((25,INK),(12,D_)):c.move_to(q*66,-8);c.curve_to(q*100,0,X,-10,X,L+20);c.set_line_width(w);c.set_source_rgb(*cc);c.stroke()
        c.save();c.translate(X,L);c.rotate(q*.25);op=.35+.15*math.sin(t*8+sd);c.new_sub_path();c.arc(0,-14,37,-pi/2+op,-pi/2-op+2*pi);c.line_to(0,-10);c.close_path();fo(c,A,8);c.restore()
        for w,cc in((17,INK),(7,A)):c.move_to(q*26,-46);c.line_to(q*30,-82);c.set_line_width(w);c.set_source_rgb(*cc);c.stroke()
    ell(c,0,0,90,60);c.set_source_rgb(*A);c.fill_preserve();g=C.RadialGradient(-26,-30,6,0,0,96);g.add_color_stop_rgba(0,1,.95,.8,.55);g.add_color_stop_rgba(.5,1,.8,.7,0);g.add_color_stop_rgba(1,.3,.05,.3,.45);c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    for q in(-1,1):
        ell(c,q*31,-94,24,26);fo(c,(1,1,1),7);ell(c,q*31+(4 if face!='cry' else 0),-90,9,11);fill(c,INK);ell(c,q*31+6,-96,3.4,3.4);fill(c,(1,1,1))
        c.move_to(q*31-q*20,-128);c.line_to(q*31+q*18,-118 if face=='cry' else -134);c.set_line_width(8);c.set_source_rgb(*INK);c.stroke()
        if face=='cry':
            for k in range(3):
                f=(t*1.6+k/3+.2*q)%1;ell(c,q*(44+30*f),-72+110*f,8,12*(1-.3*f));fo(c,h('8fdcff'),4)
    if face=='cry':ell(c,0,16,22,17+4*math.sin(t*20));fo(c,h('5c1230'),7);ell(c,0,25,12,7);fill(c,h('ff7a86'))
    else:c.move_to(-20,24);c.curve_to(-8,10,8,10,20,24);c.set_line_width(8);c.set_source_rgb(*INK);c.stroke()
    c.restore()
def s4(c,t):
    q=t-S4;cam(c,lerp(1.16,1.0,ease(q,0,.6))+.05*q*.4,540,1000,0,0,0,t);lin(c,-200,1100,(0,h('141a4a')),(1,h('6a5fc0')));c.rectangle(-300,-300,1700,1500);c.fill()
    c.save();c.translate(-210,-420);c.set_source_surface(SKY);c.paint_with_alpha(.5);c.restore();sea(c,985,t,h('3a48a8'),h('1a2468'),5);lin(c,1060,1950,(0,h('c9a8c8')),(1,h('6a4a90')));c.move_to(-300,1090);[c.line_to(x,1085+16*math.sin(x*.009)) for x in range(-300,1420,30)];c.line_to(1400,2500);c.line_to(-300,2500);c.close_path();c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    for i in range(20):x=(i*197)%1300-100;y=1150+(i*83)%700;ell(c,x,y,16+i%5*7,7);fill(c,h('8a68a8'),.55)
    ell(c,165,1215,110,17);fill(c,(.1,.03,.2),.35);crab(c,165,1155,.8,t,2,'sad',0,'ff8a4d')
    x=1230-(q)*150;ell(c,x,1330,150,24);fill(c,(.1,.03,.2),.35)
    c.save();c.translate(x+175,1262-abs(math.sin(t*9))*8);c.rotate(.08*math.sin(t*9));rr(c,-62,-46,124,96,14);fo(c,h('a8663c'),9);c.rectangle(-36,-46,14,96);fill(c,h('ffd84d'));c.rectangle(22,-46,14,96);fill(c,h('ffd84d'));c.arc(0,-48,22,pi,2*pi);c.set_line_width(11);c.set_source_rgb(*INK);c.stroke();c.restore();crab(c,x,1245,1.0,t,5,'sad',1,'ff6f91')
    ell(c,520,1585,280,38);fill(c,(.1,.03,.2),.4);s=spring(q-.02,11,6);crab(c,520,1440,2.15*max(s,.01),t,1,'cry',.25,up=.8+.2*math.sin(t*10));vignette(c,.45)
def s5(c,t):
    q=t-S5;am=.10+.36*ease(t,WO-.75,WO+.15);w=am*math.sin((t-S5)*lerp(3.0,6.4,ease(t,WO-.8,WO+.2)));cam(c,1.0+.05*q*.5,540,980,0,0,-w*.12,t)
    c.save();c.translate(540,960);c.rotate(.02*t);c.scale(1.3,1.3);c.translate(-750,-1150);c.set_source_surface(SKY);c.paint_with_alpha(.85);c.restore()
    X,Y,R=540,1080,330;glow(c,X,Y,R*1.75,(.3,.62,1),.62);c.save();c.translate(X,Y);c.rotate(w)
    c.move_to(0,-R-150);c.line_to(0,R+120);c.set_line_width(26);c.set_source_rgb(*INK);c.set_line_cap(1);c.stroke();c.move_to(0,-R-150);c.line_to(0,R+120);c.set_line_width(12);c.set_source_rgb(*h('ffd84d'));c.stroke()
    ell(c,0,0,R,R);c.set_source_rgb(*h('2f8df0'));c.fill_preserve();c.save();c.clip()
    for sd,(x0,y0,r0) in enumerate(((-150,-90,150),(150,40,170),(-60,190,110),(420,-130,150),(620,60,170),(900,-60,150))):
        x=(x0-t*95+700)%1100-500;rg=random.Random(sd);r0*=.70;P=[(x+r0*(.65+.55*rg.random())*math.cos(k*2*pi/11),y0+r0*(.55+.5*rg.random())*math.sin(k*2*pi/11)) for k in range(11)];smooth(c,P);c.set_source_rgb(*h('4fc777'));c.fill_preserve();c.set_source_rgba(*h('1c6f63'),.8);c.set_line_width(7);c.stroke()
    for y0 in(-R,R):ell(c,0,y0,190,62);fill(c,(1,1,1),.95)
    for k in range(6):x=(k*230-t*150)%1200-600;y=-190+k*78;rr(c,x,y,150+k%3*40,24,12);fill(c,(1,1,1),.5)
    g=C.RadialGradient(-120,-140,60,0,0,R*1.08);g.add_color_stop_rgba(0,1,1,1,.35);g.add_color_stop_rgba(.5,1,1,1,0);g.add_color_stop_rgba(1,.02,.03,.25,.72);c.set_source(g);c.paint();c.restore();ell(c,0,0,R,R);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    f=cl(am*2.4);fl=math.sin(t*12)
    guy(c,-64,-R-74,1.12,lh=(66,-108),rh=(66,-46),lf=(-50-60*f,96-70*f+22*fl*f),rf=(8-55*f,100-46*f-22*fl*f),look=(-.3-w*1.2,.5),tilt=-w*1.5,wide=.25+.75*f,brow=(5,-1),mouth=(.25+.6*f,.8,-.4),hair=-w*3,rot=-.10-.45*f+.12*fl*f)
    c.restore()
    yr=int(100e6*ease(q,0,END-1 if False else S6-S5-.3)/1e6);text(c,f'+{max(1,yr)} MILLION YEARS',540,330,84,(1,1,1),o=22);vignette(c,.5)
CH=[];cur=[]
for i,(w,s,e) in enumerate(WS):
    cur.append((w,s+LEAD,(WS[i+1][1]+LEAD if i+1<len(WS) else e+LEAD+.3)))
    if len(cur)>=3 or w[-1] in '.,?' or sum(len(x[0]) for x in cur)>=13:CH.append(cur);cur=[]
if cur:CH.append(cur)
def caps(c,t):
    for k,q in enumerate(CH):
        e=CH[k+1][0][1] if k+1<len(CH) else END
        if q[0][1]-.05<=t<min(e-.05,q[-1][2]+.35):
            S_=[w[0].strip('.,').upper() for w in q];c.select_font_face('Inter Display Black',0,0);z=92;c.set_font_size(z);wd=[c.text_extents(s)[4] for s in S_];sp=24;tot=sum(wd)+sp*(len(wd)-1);r=min(1,940/tot);p=.9+.1*spring(t-q[0][1]+.05,16,11)
            c.save();c.translate(540,1560 if not S2-.01<=t<S3-.01 else 1735);c.scale(p*r,p*r);x=-tot/2
            for s,d,w in zip(S_,wd,q):
                on=w[1]-.04<=t<w[2]-.04;c.move_to(x,7);c.text_path(s);c.set_line_join(1);c.set_source_rgba(.05,.03,.12,.5);c.set_line_width(26);c.stroke();text(c,s,x,0,z,h('ffd84d') if on else (1,1,1),al=0,o=20);x+=d+sp
            c.restore();return
CUTS=[S2,S3,S4,S5,S6]
def frame(c,t):
    c.save()
    (s1 if t<S2 else s2 if t<S3 else s3 if t<S4 else s4 if t<S5 else s5)(c,t) if t<S6 else s1(c,t,True)
    c.restore()
    if t<S2 or t>=S6:vignette(c,.42)
    caps(c,t)
def audio():
    n=int(END*sr);v=np.zeros(n);x=sosfiltfilt(butter(2,65,'high',fs=sr,output='sos'),a);i=int(LEAD*sr);x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;v[i:i+len(x)]=x[:n-i];tt=np.arange(n)/sr;R=np.random.default_rng(2);ns=R.standard_normal(n);bp=lambda y,l,hh:sosfilt(butter(2,[l,hh],'band',fs=sr,output='sos'),y)
    m=np.zeros(n);fx=np.zeros(n)
    def add(b,t0,y,g=1):
        i=int(t0*sr);j=min(n,i+len(y))
        if 0<=i<j:b[i:j]+=y[:j-i]*g
    def tone(f,d,dec,hm=(1,.35,.12)):
        q=np.arange(int(d*sr))/sr;return sum(g*np.sin(2*np.pi*f*(k+1)*q) for k,g in enumerate(hm))*np.exp(-q*dec)*np.minimum(1,q*250)
    prog=[(146.8,(293.7,370,440)),(123.5,(246.9,293.7,370)),(98,(196,246.9,293.7)),(110,(220,277.2,329.6))];b=.27
    for k in range(int(END/b)):
        t0=k*b
        if VAN-.02<t0<S2+.02:continue
        r,ch=prog[int(k//8)%4];add(m,t0,tone(ch[(0,2,1,2,0,1,2,1)[k%8]]*2,.5,8),.050)
        if k%4==0:add(m,t0,tone(r/1,.7,5,(1,.5,.2)),.13)
        if t0>S3 and k%2==1:add(m,t0,bp(R.standard_normal(2600),5000,12000)*np.exp(-np.arange(2600)/450),.05)
        if t0>S3 and k%4==2:add(m,t0,bp(R.standard_normal(6000),900,4500)*np.exp(-np.arange(6000)/900),.09)
    fx+=bp(ns,200,900)*.018*(1+.5*np.sin(tt*1.7))
    q=np.arange(int(.5*sr))/sr;add(fx,VAN-.02,np.sin(2*np.pi*(900*q-850*q*q))*np.exp(-q*9),.22);add(fx,VAN+.05,np.sin(2*np.pi*(120*q-70*q*q))*np.exp(-q*8),.45)
    ck=bp(R.standard_normal(1500),1500,7000)*np.exp(-np.arange(1500)/160);add(fx,SW,ck,.6);add(fx,SW+.05,ck,.35)
    def wh(d):y=R.standard_normal(int(d*sr));u=np.arange(len(y))/len(y);return bp(y,400,3500)*np.sin(np.pi*u)**2
    for s in CUTS:add(fx,s-.16,wh(.32),.13)
    add(fx,TH-.5,wh(.6),.22);add(fx,TH+.12,np.sin(2*np.pi*(95*q-50*q*q))*np.exp(-q*9),.6);add(fx,TH+.12,bp(R.standard_normal(9000),200,2500)*np.exp(-np.arange(9000)/1800),.25)
    q=np.arange(int(1.2*sr))/sr;add(fx,WO-.7,np.sin(2*np.pi*(260*q+14*np.sin(2*np.pi*3.1*q)))*np.sin(np.pi*q/1.2),.06)
    for k,f in enumerate((587,740,880)):add(fx,S6+.15+k*.09,tone(f,1.2,4),.05)
    en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.5+.5*dk)*.8;y*=.89/max(.89,abs(y).max());f=int(.02*sr);y[-f:]*=np.linspace(1,0,f);sf.write(NAME+'_mix.wav',np.stack([y,y],1),sr)
def img(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);frame(C.Context(s),t);return s
if __name__=='__main__':
    if len(sys.argv)>3:
        from PIL import Image
        ts=[.8,VAN+.12,VAN+.4,S2+.5,SW-.1,SW+.35,S3+.4,TH,TH+.45,S4+.3,S4+1.6,S5+.4,WO,S6+.6];S=Image.new('RGB',(7*360,2*640))
        for k,t in enumerate(ts):S.paste(Image.frombuffer('RGBA',(W,H),bytes(img(t).get_data()),'raw','BGRA',0,1).convert('RGB').resize((360,640),1),(k%7*360,k//7*640))
        S.save(NAME+'_s.png')
    else:
        import os;audio();n=int(END*30);pid=os.fork();lo,hi,o=(0,n//2,'a') if pid==0 else (n//2,n,'b')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','16','-pix_fmt','yuv420p',f'{NAME}_{o}.mp4'],stdin=subprocess.PIPE)
        for k in range(lo,hi):p.stdin.write(bytes(img(k/30).get_data()))
        p.stdin.close();p.wait()
        if pid==0:os._exit(0)
        os.waitpid(pid,0);open(NAME+'.txt','w').write(f'file {NAME}_a.mp4\nfile {NAME}_b.mp4\n');subprocess.run(f'ffmpeg -y -loglevel error -f concat -i {NAME}.txt -i {NAME}_mix.wav -map 0:v -map 1:a -c:v copy -af volume=3.2dB,alimiter=limit=0.89:level=false -c:a aac -b:a 256k -movflags +faststart {NAME}.mp4',shell=True)
