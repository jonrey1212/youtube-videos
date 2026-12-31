"""Sound for "Can You Outrun Every Animal on Earth?" python3 sound.py NAME -> NAME_mix.wav. To add a chapter: a MOOD line (optional, default by number), STOP times, and an effects block under its full name.
 One score per chapter (mood table below) plus effects on the cut points in NAME_info.json."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;D=I['DUR'];n=int(round(D*sr));a,s0=sf.read(N+'.wav');a=resample_poly(a,2,1) if s0==24000 else a;R=np.random.default_rng(int(N.split("-")[0])+3);tt=np.arange(n)/sr
so=lambda o,f,b:butter(o,f,b,fs=sr,output='sos');bp=lambda y,l,h:sosfilt(so(2,[l,h],'band'),y);lp=lambda y,h:sosfilt(so(2,h,'low'),y)
v=np.zeros(n);a=sosfiltfilt(so(2,70,'high'),a);a=a*(.15/np.sqrt(np.mean(a[abs(a)>.02]**2)) if (abs(a)>.02).any() else 0);i=int(.12*sr);m_=min(len(a),n-i);v[i:i+m_]=a[:m_]
fx=np.zeros(n);dry=np.zeros(n);wet=np.zeros(n)
def add(b,t,y,g=1):
    i=int(t*sr)
    if i<0:y=y[-i:];i=0
    j=min(n,i+len(y))
    if i<j:b[i:j]+=y[:j-i]*g
q=lambda d:np.arange(int(d*sr))/sr;ns=lambda d:R.standard_normal(int(d*sr));M=lambda k:440*2**((k-69)/12)
def pluck(k,d=.5,br=.45,dk=7):
    f=M(k);t=q(d);return sum(br**x*np.sin(2*np.pi*f*(x+1)*t) for x in range(5))*np.exp(-t*dk)*np.minimum(1,t*400)
def bell(k,d=1.4):
    f=M(k);t=q(d);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*5)*np.sin(2*np.pi*f*3.01*t)))*np.exp(-t*3.2)*np.minimum(1,t*500)
def pad(ks,d,cut=1500,at=.5):
    t=q(d);y=np.zeros(len(t))
    for k in ks:
        for dt in(-.06,.06):
            p=2*np.pi*M(k+dt)*t+R.random()*6;y+=sum(np.sin(p*h)/h for h in range(1,7))
    return lp(y,cut)*np.clip(t/at,0,1)*np.clip((d-t)/.5,0,1)/len(ks)/2
kick=lambda:np.sin(2*np.pi*(48*q(.3)+3.4*(1-np.exp(-q(.3)*38))))*np.exp(-q(.3)*11)
snap=lambda:bp(ns(.14),900,6500)*np.exp(-q(.14)*34);hat=lambda:bp(ns(.05),7000,15000)*np.exp(-q(.05)*90);click=lambda:bp(ns(.03),1800,8000)*np.exp(-q(.03)*150)
wh=lambda d:bp(ns(d),350,3200)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**2
boom=lambda:np.sin(2*np.pi*(36*q(1.6)+6*(1-np.exp(-q(1.6)*10))))*np.exp(-q(1.6)*2.6)+lp(ns(1.6),260)*np.exp(-q(1.6)*5)*.6
def slide(f0,f1,d,h=(1,.3)):t=q(d);f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/sr;return sum(g*np.sin(p*(x+1)) for x,g in enumerate(h))*np.sin(np.pi*np.linspace(0,1,len(t)))**.4
pop=lambda:slide(300,900,.09)
ding=lambda k=88:bell(k,1.2)
sad=lambda:np.concatenate([pluck(k,.24,.7,5) for k in(55,54,53)]+[pluck(52,.8,.7,3)])
def tick(t0,t1,st=1.0,g=.10):
    for j,t in enumerate(np.arange(t0,t1,st)):add(fx,t,click(),g*(1+.5*(j%2)))
env=lambda x,y,f=.08:np.clip((tt-x)/f,0,1)*np.clip((y-tt)/f,0,1)
wind=lambda l,h,r=.4:bp(ns(D+.1)[:n],l,h)*(.6+.4*np.sin(2*np.pi*r*tt)*np.sin(2*np.pi*r*.37*tt))
K=N;NUM=int(N.split('-')[0]);g=lambda k:c[k]
# running beat. beat length, chords (bass, notes), drums. It gets faster with every race.
CS=[[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))],[(48,(55,60,64)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62))],[(43,(55,59,62)),(40,(55,59,64)),(48,(55,60,64)),(50,(57,62,66))],[(38,(57,62,65)),(46,(58,62,65)),(41,(57,60,65)),(45,(57,61,64))]]
MOOD={'0-intro':(.42,CS[0],1),'1-snail':(.56,CS[1],1),'2-sloth':(.62,CS[2],1),'3-chicken':(.40,CS[0],1),'4-mamba':(.44,CS[3],1),'5-trex':(.43,CS[0],1),'6-elephant':(.46,CS[1],1),'7-hippo':(.42,CS[2],1),'8-cat':(.50,CS[1],1),'9-bear':(.48,CS[3],1),'10-ostrich':(.38,CS[2],1),'11-cheetah':(.36,CS[0],1),'12-pronghorn':(.42,CS[3],1),'13-turn':(.50,CS[0],1),'14-antelope':(.44,CS[1],1),'15-hunters':(.46,CS[2],1),'16-answer':(.44,CS[0],1),'17-last':(.52,CS[1],1)}
b,CH,dr=MOOD.get(K,(max(.38,.54-.012*NUM),CS[NUM%4],1))
STOP={'0-intro':[(c.get('t4b',99),c.get('t5',99)),(c.get('t9',99),c.get('tGo',99))],'1-snail':[(c.get('t3',99),c.get('t4',99)),(c.get('t9',99),99)],'2-sloth':[(c.get('t5',99),c.get('t6',99)),(c.get('t8',99),99)],'3-chicken':[(c.get('tL',99),c.get('t1',99)),(c.get('t6',99),99)],'4-mamba':[(c.get('t3',99),c.get('t4',99)),(c.get('tS',99),c.get('t8',99)),(c.get('tP',99),99)],'5-trex':[(c.get('t1',99),c.get('t3',99)),(c.get('tB',99),c.get('t6',99)),(c.get('tH',99),99)],'6-elephant':[(c.get('t3',99),c.get('t4',99)),(c.get('t9',99),c.get('t10',99)),(c.get('tT',99),99)],'7-hippo':[(c.get('t10',99),c.get('t11',99)),(c.get('t12',99),99)],'8-cat':[(c.get('t8',99),c.get('t9',99)),(c.get('t13',99),c.get('t15',99)),(c.get('t16',99),99)],'9-bear':[(c.get('t10',99),c.get('t11',99)),(c.get('tSt',99),c.get('t12',99)),(c.get('t13',99),c.get('t14',99)),(c.get('t16',99),c.get('t16',99)+.9)],'10-ostrich':[(c.get('t5',99),c.get('t6',99)),(c.get('t11',99),c.get('t12',99))],'11-cheetah':[(c.get('t1',99),c.get('t2',99)),(c.get('tG',99),c.get('t6',99)),(c.get('tH',99)+.45,c.get('t9',99)),(c.get('t13',99),99)],'12-pronghorn':[(c.get('t7',99),c.get('t9',99)),(c.get('t10',99),c.get('t11',99)),(c.get('t14',99),99)],'13-turn':[(c.get('t2',99),c.get('t5',99)),(c.get('t9',99),99)],'14-antelope':[(c.get('t6',99),c.get('t8',99)),(c.get('t11',99),c.get('t13',99)),(c.get('t18',99),99)],'15-hunters':[(0,c.get('b2',99)),(c.get('d1',99),c.get('f1',99)),(c.get('g2',99),c.get('h1',99))],'16-answer':[(c.get('t1',99),c.get('t3',99)),(c.get('t6',99),99)],'17-last':[(0,c.get('t3',99)),(c.get('t5',99),c.get('t6',99)),(c.get('t7',99),99)]}.get(K,[])
quiet=lambda t:any(x<=t<y for x,y in STOP)
k=0
while k*b/2<D-.2:
    t=k*b/2;r,ch=CH[(k//16)%4];s=t+(.06*b if k%2 else 0)
    if not quiet(t):
        if k%8 in(0,3,6):add(dry,s,pluck(r,.45,.5,6),.15)
        if k%4==2:
            for x in ch:add(wet,s,pluck(x,.35,.35,9),.022)
        if k%16 in(1,4,7,10,13):add(wet,s,bell(ch[(k*5//3)%3]+12,1.0),.020)
        if dr:
            if k%8==0:add(dry,t,kick(),.28)
            if k%8==4:add(dry,t,snap(),.15)
            if k%2==1:add(dry,s,hat(),.04)
    if k%16==0 and not quiet(t+.1):add(wet,t,pad((r+12,*ch),min(8*b+.6,D-t),1100),.05)
    k+=1
def cutw(*ks):
    for x in ks:add(fx,c[x]-.12,wh(.24),.09)
crowd=lambda x,y,g_:bp(ns(D+.1)[:n],350,2600)*(.75+.25*np.sin(2*np.pi*2.3*tt)*np.sin(2*np.pi*3.1*tt))*env(x,y,.25)*g_
def steps(t0,t1,st=.165,g=.20):
    for t in np.arange(t0,t1,st):add(fx,t,bp(ns(.07),140,1100)*np.exp(-q(.07)*50),g)
def horn(t,ks=(60,64,67),d=.5,g=.03):
    for x in ks:add(wet,t,sum(np.sin(2*np.pi*M(x)*h*q(d))/h for h in range(1,7))*np.minimum(1,q(d)*30)*np.minimum(1,(d-q(d))*12),g)
def bark(f,d=.15):
    x=q(d);p=2*np.pi*np.cumsum(f*(1+.55*np.sin(np.pi*x/d)))/sr;return bp(sum(np.sin(p*h)/h**.7 for h in range(1,9))+.5*ns(d),300,2600)*np.sin(np.pi*x/d)**.6
def roar(d=1.1):
    x=q(d);p=2*np.pi*np.cumsum(95-35*x/d+9*np.sin(2*np.pi*23*x))/sr;return lp(np.tanh(2.2*sum(np.sin(p*h)/h for h in range(1,12)))+1.2*bp(ns(d),120,1500),2400)*np.minimum(1,x*9)*np.minimum(1,(d-x)*4)
ribbit=lambda f:slide(f,f*1.5,.07)
if K=='0-intro':
    fx+=crowd(0,g('t1'),.030)+crowd(g('t2'),g('t3'),.085)+crowd(g('t5'),D,.030);horn(.02,(57,60,64,69),.35);horn(.42,(60,64,67,72),.7);cutw('t0','t1','t4','t6','t7','t8')
    for x in(g('t1')+1.55,g('t1')+2.75):
        for z in range(5):add(fx,x+z*.09,bp(ns(.05),1800,6000)*np.exp(-q(.05)*50),.13)
    horn(g('t2')+.05,(60,64,67,72),.6,.035);add(fx,g('t3')+.05,slide(500,330,.4),.07)
    for z in range(3):add(fx,g('t3b')-.75+z*.38,boom(),.35)
    add(fx,g('t3b')+.12,roar(),.20);steps(g('t3b')+.3,g('t4'),.17)
    add(fx,g('t4')+.55,slide(420,300,.25,(1,.5)),.05);add(fx,g('tStr')+.12,bp(ns(.09),900,7000)*np.exp(-q(.09)*40),.55);add(fx,g('tStr')+.17,click(),.7)
    steps(g('t5')+.1,g('t6'),.165,.26);fx+=wind(500,2500,1.1)*.03*env(g('t5'),g('t6'))
    for z in range(7):add(fx,g('t5')+.27*(z+1),click(),.3)
    add(fx,g('t5')+2.0,ding(84),.05);add(wet,g('t6'),pad((57,60,64,69,72),g('t7')-g('t6'),2200,.3),.10);add(fx,g('t7')+.35,sad(),.05)
    add(fx,g('t8')+.45,wh(.8),.20)
    for z,x in enumerate((69,72,76,81)):add(wet,g('t8')+1.0+z*.08,bell(x+12,1.6),.05)
    add(fx,g('t9')+.02,lp(ns(.9),300)*np.linspace(0,1,int(.9*sr)),.10);add(fx,g('tGo'),bp(ns(.35),200,7000)*np.exp(-q(.35)*18),.95);steps(g('tGo')+.05,D-.1,.155,.26);add(fx,g('tGo')+.25,bark(270),.08);add(fx,g('tGo')+.42,bark(300),.08);fx+=crowd(g('tGo'),D,.08)
if K=='1-snail':
    for t in(.1,.25,1.6,3.0,3.14,5.2,8.8,13.6,14.2):
        if t<g('t6'):add(fx,t,slide(2900,3700,.11),.020)
    add(fx,.35,ding(79),.05);cutw('t1','t4','t7','t10')
    for t in np.arange(g('t1')+.3,g('t2')-.2,.62):add(fx,t,slide(230,330,.16),.09);add(fx,t+.05,bp(ns(.12),250,1300)*np.exp(-q(.12)*20),.07)
    horn(g('t2')+.35,(60,64,67,72),.45,.035);steps(g('t2'),g('t3')-.1,.15,.24)
    for t in np.arange(g('t3')+.15,g('t4')-.2,.5):add(fx,t,click(),.30)
    for x in(0,.05,.10):add(fx,g('t3')+1.35+x,slide(4200,4350,.045),.03)
    add(fx,g('tCof')+.32,bp(ns(.38),1700,5200)*np.linspace(0,1,int(.38*sr))**2,.12);horn(g('tC')+.1,(67,),.18,.05);horn(g('tC')+.34,(67,),.18,.05);horn(g('tC')+.6,(72,),.5,.05);add(fx,g('tC')+.9,bark(280),.07)
    fx+=crowd(g('t6'),g('t8'),.05);horn(g('t6')+.05,(55,59,62,67),.45);cutw('t6')
    for t in np.arange(g('t6')+.5,g('t7')-.1,.41):add(fx,t,bp(ns(.05),900,5000)*np.exp(-q(.05)*60),.11)
    add(fx,g('t7')+.75,ding(86),.05);tick(g('t8')+.05,g('tTwo')+.1,.125,.24);add(fx,g('tTwo')+.16,bell(91,1.5),.16);add(fx,g('tTwo')+.16,bell(96,1.5),.08)
    for z,(x,d) in enumerate(((60,0),(64,.55),(67,1.1),(72,1.65),(71,2.75),(67,3.3))):add(wet,g('t9')+.25+d,bell(x+12,1.8),.06)
    add(wet,g('t9'),pad((48,55,60,64),min(5.4,D-g('t9')),1500,.6),.13);add(fx,g('tW')+.02,ding(84),.08);add(fx,g('tW')+.14,ding(91),.06);horn(g('tL')+.55,(60,64,67,72),.9,.03)
if K=='2-sloth':
    fx+=bp(ns(D+.1)[:n],3500,8000)*(.5+.5*np.sin(2*np.pi*11*tt))*.010
    for t in(.2,.36,3.1,8.9,9.02,11.9,18.6,22.0,22.12):add(fx,t,slide(1900,2700,.13,(1,.4)),.022)
    add(fx,.35,ding(79),.05);cutw('t2','t4','t7')
    yw=slide(260,150,1.0,(1,.6,.4,.2));add(fx,g('tB')+.55,yw,.07)
    add(fx,g('tA')+.05,pop(),.12);add(fx,g('tA')+.17,pop(),.10);add(fx,g('tA')+.3,pop(),.12)
    fx+=bp(ns(D+.1)[:n],2500,9000)*env(g('t3')+.2,g('t4')-.1,.15)*.035
    for t in np.arange(g('t4')+.2,g('t5')-.2,.71):add(fx,t,bp(ns(.18),400,2200)*np.exp(-q(.18)*16),.16)
    add(fx,g('tH')+.95,sad()[:int(.5*sr)],.04)
    add(fx,g('t5')+.1,slide(2600,1500,.75,(1,.5,.3)),.05);fx+=np.sin(2*np.pi*55*tt)*env(g('t5'),g('t6'),.3)*.07;add(fx,g('t5')+.05,boom(),.35)
    for z,t in enumerate(np.arange(g('t6')+.1,g('t7')-.2,.19)):add(fx,t,slide((210,290,170)[z%3],(260,230,240)[z%3],.13,(1,.7,.5,.3)),.045)
    steps(g('t7')+.05,g('tN')-.1,.24,.16);add(fx,g('tN')+.1,ding(84),.07);add(fx,g('tN')+.22,ding(91),.05)
    for t in np.arange(g('t8')+.1,D-.2,.5):add(fx,t,click(),.22)
    add(wet,g('t8')+1.05,bell(72,1.4),.05)
def cluck(f=520,d=.10):return slide(f,f*1.35,d,(1,.7,.45,.3))
if K=='3-chicken':
    add(fx,.35,ding(79),.05)
    for t in(.9,1.05,1.2):add(fx,t,cluck(),.05)
    for z in range(6):add(fx,g('tC')+.1+z*.13,slide(330-z*8,250,.09,(1,.6,.4,.2)),.05)
    add(fx,g('tL'),boom(),.30);add(fx,g('tL')+.12,cluck(300,.3),.07)
    steps(g('t1')+.05,g('t2'),.095,.13);add(fx,g('t1')+1.85,ding(84),.06);cutw('t1','t2','t3')
    steps(g('t2'),g('t3')-.1,.29,.15);steps(g('t2')+.1,g('t3')-.1,.10,.10);add(fx,g('t2')+1.1,slide(700,300,.4),.05)
    steps(g('t3'),g('t4'),.21,.22);steps(g('t3'),g('t5'),.095,.10);fx+=wind(500,2600,1.1)*.035*env(g('t3'),g('t5'))
    add(fx,g('tD')+.1,cluck(600),.07);add(fx,g('tD')+.25,cluck(640),.07);add(fx,g('tD')+.8,slide(500,260,.45,(1,.5)),.05)
    add(fx,g('t4')+.1,slide(240,900,1.3,(1,.4)),.05);steps(g('t4'),g('tP'),.125,.22);steps(g('tP'),g('t5'),.115,.26);add(fx,g('tP')+.1,wh(.4),.25)
    horn(g('t5')+.1,(60,64,67,72),.6,.035);add(fx,g('t5')+.14,ding(91),.05)
    # western stare-down
    fx+=wind(250,1100,.5)*.075*env(g('t6'),D,.3);add(fx,g('t6'),boom(),.30)
    for z,(k_,d) in enumerate(((76,0),(81,.16),(76,.32),(81,.48),(76,.64))):add(wet,g('t6')+.15+d,slide(M(k_),M(k_)*1.01,.17 if z<4 else .7,(1,.12)),.05)
    for z,(k_,d) in enumerate(((72,0),(74,.28),(69,.56))):add(wet,g('t7')+.1+d,slide(M(k_),M(k_)*1.005,.3 if z<2 else .8,(1,.12)),.05)
    add(dry,g('t7'),pluck(40,1.6,.6,2),.22);add(fx,g('t7')+1.28,click(),.5)
def hiss(d=.6):return bp(ns(d),3500,11000)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**.7
def birds(ts,f=2600):
    for t in ts:add(fx,t,slide(f,f*1.35,.12,(1,.4)),.02)
def trumpet(d=.9):
    x=q(d);f=420+260*np.minimum(1,x*6)+40*np.sin(2*np.pi*17*x);p=2*np.pi*np.cumsum(f)/sr;return lp(np.tanh(1.6*sum(np.sin(p*h)/h**.8 for h in range(1,10))),5200)*np.minimum(1,x*25)*np.minimum(1,(d-x)*5)
def meow(f=520,d=.55):
    x=q(d)/d;p=2*np.pi*np.cumsum(f*(1+.55*np.sin(np.pi*x**.7)))/sr;return bp(sum(np.sin(p*h)/h**.8 for h in range(1,10)),450,3600)*np.sin(np.pi*x)**.5
def snort(d=.35):return lp(ns(d),900)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**.6*(1+.6*np.sin(2*np.pi*38*q(d)))
def purr(x,y,a=.05):return lp(ns(D+.1)[:n],320)*(.5+.5*np.sin(2*np.pi*25*tt))*(.6+.4*np.sin(2*np.pi*.6*tt))*env(x,y,.3)*a*6
def crunch(t,a=.5):
    for z in range(5):add(fx,t+z*.035,bp(ns(.06),900,6500)*np.exp(-q(.06)*45),a*(1-.12*z))
def typing(x,y,st=.055):
    for t in np.arange(x,y,st):add(fx,t+R.random()*.02,click(),.35)
def cheer(x,d=1.0,a=.07):
    global fx
    fx=fx+crowd(x,min(D,x+d),a)
if K=='4-mamba':
    birds((.2,.9,10.2,13.4,14.9));add(fx,.35,ding(79),.05);add(fx,g('tB')+.15,hiss(.9),.10);add(wet,g('tB')+.1,pad((38,45,50,56),1.2,900,.1),.16);cutw('t1','t4','t8')
    add(fx,g('t1')+1.3,hiss(.8),.14);pass
    for t in np.arange(g('t2')+.05,g('t3')-.05,.13):add(fx,t+R.random()*.08,bp(ns(.03),900,6000)*np.exp(-q(.03)*120),.12*R.random())
    fx+=lp(ns(D+.1)[:n],500)*env(g('t2'),g('t3'),.2)*.05;add(fx,g('t2')+.5,pop(),.12)
    steps(g('t3'),g('t4'),.10,.30);add(fx,g('t3')+.35,slide(700,260,.5,(1,.6,.3)),.05);fx+=crowd(g('t3'),g('t4'),.05)
    fx+=wind(1500,6000,1.3)*.03*env(g('t4'),g('t6'));add(fx,g('t4')+1.6,ding(84),.06);steps(g('t5'),g('t6'),.15,.22);add(fx,g('tK')+.1,hiss(.6),.13)
    add(fx,g('t6')+.12,ding(91),.07);add(fx,g('t6')+.24,ding(96),.05)
    fx+=np.sin(2*np.pi*49*tt)*env(g('t7'),g('t8'),.5)*.05;add(fx,g('t7'),bp(ns(.5),200,900)*np.exp(-q(.5)*7),.12)
    for k_ in('tO','tW'):add(fx,g(k_)+.35,boom(),.16);add(fx,g(k_)+.35,slide(300,180,.25,(1,.7,.5)),.08)
    add(fx,g('tS')+.05,bp(ns(.08),500,2500)*np.exp(-q(.08)*40),.25);add(fx,g('tS')+.45,bp(ns(.08),500,2500)*np.exp(-q(.08)*40),.25);add(fx,g('tS')+1.05,hiss(.7),.20);add(fx,g('tS')+1.05,boom(),.35)
    horn(g('t8')+.08,(60,64,67),.35,.03);add(fx,g('t8')+.10,ding(91),.05);steps(g('t9'),D-.1,.165,.24);fx+=lp(ns(D+.1)[:n],700)*(.5+.5*np.sin(2*np.pi*.3*tt))*env(g('t9'),D,.3)*.07
    add(wet,g('t9'),pad((45,57,60,64),D-g('t9'),1400,.4),.10);add(fx,g('tP')+.35,ding(84),.05)
if K=='5-trex':
    add(fx,.35,ding(79),.05)
    for z in range(4):add(fx,g('tT')+.05+z*.26,boom(),.22+.03*z)
    fx+=lp(ns(D+.1)[:n],180)*env(0,g('t3'),.4)*.10
    add(fx,g('t1'),snort(.5),.12);add(fx,g('t2')+.25,roar(1.5),.19);add(fx,g('t2')+.25,boom(),.35);fx+=wind(400,3000,2)*.06*env(g('t2')+.3,g('t3'))
    fx+=lp(sum(np.sign(np.sin(2*np.pi*(70+9*np.sin(2*np.pi*.7*tt))*h*tt)) for h in(1,1.5)),700)*env(g('t3'),g('t4'),.1)*.018;add(fx,g('t3')+.5,roar(.8),.10);horn(g('t3')+1.3,(62,66),.25,.03)
    for z in range(5):add(fx,g('t3')+.3+z*.43,bp(ns(.05),2500,9000)*np.exp(-q(.05)*60),.14)
    cutw('t4','t6','t7','t9','tMl','tw')
    for t in np.arange(g('t4')+.1,g('tPr')-.1,.17):add(fx,t,np.sin(2*np.pi*R.choice([1200,1500,1800])*q(.04))*np.exp(-q(.04)*60),.03)
    for z in range(3):add(fx,g('tPr')+.32+z*.26,slide(520,500,.17,(1,.6,.5,.3)),.09)
    add(fx,g('t5')+.4,slide(90,240,g('tB')-.6-g('t5'),(1,.5,.4)),.06)
    for z in range(4):add(fx,g('tB')-.3+z*.22,bp(ns(.12),200,900)*np.exp(-q(.12)*20),.22)
    crunch(g('tSn')+.03,.7);add(fx,g('tSn')+.05,boom(),.6);add(fx,g('tSn')+.28,bp(ns(.5),300,4000)*np.exp(-q(.5)*8),.35)
    for a_,b_,st in(('t6','tV',.45),('tV','t7',.24),('t7','t8',.24)):
        for t in np.arange(g(a_)+.05,g(b_)-.05,st):add(fx,t,boom()[:int(.5*sr)],.12)
    add(fx,g('t7')+1.2,ding(84),.06);add(fx,g('t8')+.1,slide(400,900,.3),.05);add(fx,g('tI')+.35,wh(.5),.25);add(fx,g('tI')+.95,bp(ns(.3),250,2500)*np.exp(-q(.3)*14),.45);add(fx,g('tI')+1.25,ding(88),.04)
    steps(g('t9'),g('tMl'),.155,.22)
    for t in np.arange(g('t9')+.1,g('tMl')-.1,.24):add(fx,t,boom()[:int(.4*sr)],.13)
    for z,k_ in enumerate((72,76,79,76,74,77,81,79,72,76)):add(wet,g('tMl')+.05+z*.3,bell(k_,.8),.05)
    for t in np.arange(g('tMl')+.1,g('tw')-.1,.21):add(fx,t,bp(ns(.06),500,2600)*np.exp(-q(.06)*50),.20)
    add(fx,g('tS')+.1,ding(96),.07);add(fx,g('tS')+.2,ding(91),.07);fx+=crowd(g('tMl'),g('tw'),.02)
    horn(g('tw')+.08,(60,64,67,72),.7,.035);add(fx,g('tN')+.3,ding(88),.05);add(fx,g('tH')+.5,snort(.5),.22);add(fx,g('tH')+1.0,slide(300,190,.18,(1,.6)),.10)
if K=='6-elephant':
    horn(.05,(60,64,67,72),.4,.03);add(fx,.4,ding(91),.05);add(fx,g('t1')+.3,ding(88),.04)
    fx+=sum(np.sin(2*np.pi*M(k_)*tt) for k_ in(72,76,79))*env(g('t2'),g('t3'),.3)*.020;add(fx,g('t2')+.1,bell(84,1.8),.08);steps(g('t3'),g('t4')-.4,.26,.24);add(fx,g('t4')-.35,bp(ns(.25),150,1500)*np.exp(-q(.25)*18),.45)
    add(fx,g('t4')+.35,ding(79),.05);birds((g('t4')+.6,g('t4')+.8,12.2,22.4))
    for z in range(4):add(fx,g('tE')-.05+z*.3,boom(),.20)
    add(fx,g('tE')-.1+1.0,trumpet(.7)[:int(.55*sr)],.05);cutw('t5','t6','t7','t8','t10','t11')
    add(fx,g('tC')+.15,slide(180,330,.5,(1,.5,.4)),.08);add(fx,g('tC')+.55,bp(ns(.3),200,1500)*np.exp(-q(.3)*14),.4)
    for z in range(3):add(fx,g('tC')+.7+z*.22,slide(260,200,.12,(1,.6,.4)),.06/(z+1))
    for a_,b_,st in(('t6','t7',.285),('t8','tO',.285),('tO','t9',.5),('t10','t11',.34)):
        for t in np.arange(g(a_)+.08,g(b_)-.05,st):add(fx,t,boom()[:int(.5*sr)],.13)
    add(fx,g('t6')+1.5,ding(84),.06)
    for z,t in enumerate(np.arange(g('t7')+.1,g('t8')-.2,.16)):add(fx,t,slide((210,330)[z%2],(270,280)[z%2],.12,(1,.7,.5,.3)),.045)
    add(fx,g('tA')+.1,slide(150,140,.4,(1,.9,.8,.6)),.06)
    for z in range(2):add(fx,g('t9')+.35+z*.75,slide(170,420,.35,(1,.5)),.10)
    add(fx,g('tAg')+.05,trumpet(1.1),.13);steps(g('t10'),g('t11'),.155,.2);add(fx,g('t11')+.55,slide(300,900,.7),.04);add(fx,g('tH')+.15,slide(300,960,.6),.04);add(fx,g('tH')+.75,ding(84),.04)
    fx+=np.sin(2*np.pi*46*tt)*env(g('t13'),g('t14'),.6)*.06;add(fx,g('t13')+.1,boom(),.35);add(fx,g('tT')+.02,boom(),.28)
    for z in(0,.18):add(fx,g('tT2')-.05+z,slide(2200,3400,.14,(1,.6,.4)),.06)
    add(fx,g('t14')-.12,trumpet(.5),.10);add(fx,g('t14')+.02,wh(.5),.30);add(wet,g('t14')+.5,sad(),.08)
    for z in range(4):add(fx,g('t14')+.7+z*.62,slide(240,200,.22,(1,.7,.5)),.03)
if K=='7-hippo':
    birds((.2,.35,5.4,6.1));add(fx,.35,ding(79),.05)
    for z,t in enumerate((.6,2.9,5.3,5.9,6.6,8.0)):add(fx,t,ribbit(260+30*(z%3)),.05)
    add(fx,g('tH')+.35,lp(roar(.8),900),.22);cutw('t2','t5','t6');add(fx,g('t2')+.1,ding(91),.07);add(fx,g('t2')+.22,ding(96),.05)
    fx+=lp(ns(D+.1)[:n],650)*(.55+.45*np.sin(2*np.pi*.5*tt))*env(g('t3'),g('t4'),.2)*.10
    for z in range(5):add(fx,g('t3')+.4+z*.33,slide(300+40*(z%3),620,.09),.06)
    add(fx,g('t3')+1.3,snort(.4),.10);add(fx,g('t4')+.5,ding(84),.04)
    for t in np.arange(g('t5')+.05,g('t6')-.05,.19):add(fx,t,boom()[:int(.4*sr)],.13)
    steps(g('t5'),g('t6'),.155,.2);fx+=wind(500,2600,1.1)*.03*env(g('t5'),g('t6'));add(fx,g('t5')+1.7,wh(.5),.2)
    for t in np.arange(g('t6')+.05,g('t8')-.05,.042):add(fx,t,click(),.06)
    for z in range(6):add(fx,g('t6')+.5+z*.52,bp(ns(.05),2500,9000)*np.exp(-q(.05)*60),.11)
    add(fx,g('t8')+.1,slide(600,240,.6,(1,.5)),.05);add(fx,g('t9'),click(),.8);add(fx,g('t9')+.04,slide(420,90,.35,(1,.6,.4)),.08)
    for z in range(4):add(fx,g('t9')+.5+z*.15,ding(76+z*3),.05)
    add(fx,g('tF')+.02,ding(96),.08);add(fx,g('tF')+.02,boom(),.22)
    for z,ks in enumerate(((60,64,67,72),(65,69,72,77))):add(wet,g('t10')+z*.68,pad(ks,1.0,3500,.12),.22)
    for z in range(8):add(wet,g('t10')+.05+z*.085,pluck((72,76,79,84,88,91,96,100)[z],1.2,.3,3),.05)
    add(fx,g('t11')+.05,wh(1.7),.30);add(fx,g('t11')+.1,slide(500,1100,.8,(1,.3)),.03);add(fx,g('t12')-.12,boom(),.32);add(fx,g('t12')-.1,bp(ns(.4),150,1400)*np.exp(-q(.4)*10),.4)
    add(wet,g('t12')+.45,sad(),.09);add(fx,g('t12')+1.45,snort(.5),.08);add(fx,g('t12')+2.0,click(),.6)
if K=='8-cat':
    add(fx,.35,ding(79),.05);add(fx,g('tH')+.35,meow(470,.6),.09);fx+=purr(g('t2'),g('t3'),.05);add(fx,g('t1')+.02,boom(),.16);add(fx,g('t1')+1.2,meow(360,.8),.06);cutw('t2','t4','t6','t7','t9','t11')
    add(fx,g('t2')+.1,ding(88),.05);add(fx,g('t3')+.1,bp(ns(.25),1500,7000)*np.exp(-q(.25)*10),.20);add(fx,g('t3')+.75,bp(ns(.05),1500,7000)*np.exp(-q(.05)*50),.5);add(fx,g('t3')+.82,bell(100,1.0),.08)
    for t in np.arange(g('t4'),g('t6')-.05,.143):add(fx,t,bp(ns(.05),200,1500)*np.exp(-q(.05)*70),.20)
    fx+=wind(600,3800,1.4)*.045*env(g('t4'),g('t6'));add(fx,g('tN')+.4,ding(84),.07);add(fx,g('t5')+.8,wh(.5),.3);steps(g('tR'),g('t6'),.12,.2);add(fx,g('tR')+1.2,wh(.6),.35);add(fx,g('tR')+1.5,sad()[:int(.5*sr)],.03)
    fx+=crowd(g('t6'),g('t7'),.09)+crowd(g('t9'),g('t10'),.06);horn(g('t6')+.08,(60,64,67,72),.7,.035);horn(g('t9')+.05,(60,65,69,72),.6,.03)
    typing(g('t7')+.1,g('tK')-.1,.13);add(fx,g('tK')+.02,bp(ns(.15),150,1500)*np.exp(-q(.15)*25),.4);typing(g('tK')+.05,g('t9')-.1,.05);fx+=purr(g('tK'),g('t9'),.06)
    add(fx,g('t10')+.3,meow(300,1.2),.07);birds((g('t11')+.3,g('t11')+.5,g('t12')+.9,g('t14')+.5,g('t15')+.9),2900)
    add(fx,g('t12')+.4,slide(700,900,.10),.05);add(fx,g('t13')+.15,slide(900,700,.10),.05);add(fx,g('t13')+.7,slide(500,480,.06),.04);add(fx,g('t14')+.25,bp(ns(.2),150,900)*np.exp(-q(.2)*18),.4);fx+=purr(g('t14')+.3,D,.05)
    horn(g('tT')+.02,(60,64),.3,.03);horn(g('tT')+.36,(55,59),.5,.03);add(wet,g('t16')+.9,sad(),.07)
def squawk(f=700,d=.35):
    x=q(d)/d;p=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*x))+60*np.sin(2*np.pi*31*q(d)))/sr;return bp(sum(np.sin(p*h)/h**.6 for h in range(1,8)),500,4200)*np.sin(np.pi*x)**.5
def hooves(x,y,st,a=.12):
    for t in np.arange(x,y,st):add(fx,t,boom()[:int(.4*sr)],a);add(fx,t+.03,bp(ns(.05),200,1400)*np.exp(-q(.05)*60),a)
if K=='9-bear':
    birds((.2,.4,27.0,31.6),2300);add(fx,.35,ding(79),.05);fx+=wind(300,1500,.4)*.018
    add(fx,g('tB')+.1,wh(.5),.25);add(fx,g('tB')+.35,boom(),.25);add(fx,g('tB')+.72,roar(.9),.13);hooves(g('t1')+.05,g('t2'),.224);fx+=wind(500,2600,1.1)*.03*env(g('t1'),g('t2'));cutw('t1','t2','t6','t7','t9','t11');add(fx,g('t1')+2.0,ding(84),.05)
    fx+=wind(700,5000,1.6)*.06*env(g('t3'),g('t5'),.15);steps(g('t3'),g('t4'),.14,.16);add(fx,g('t4')+.1,bp(ns(1.2),2500,9000)*np.sin(np.pi*np.linspace(0,1,int(1.2*sr))),.16);horn(g('t4')+.25,(67,71,74),.35,.03)
    add(fx,g('tO')+.05,pop(),.12);add(fx,g('tO')+.9,boom(),.24);add(fx,g('tO')+.9,ding(64),.06)
    hooves(g('t6')+.05,g('t7'),.24);steps(g('t6'),g('t7'),.12,.18);add(fx,g('t7')+.15,bp(ns(.3),700,3500)*np.exp(-q(.3)*9),.2);add(fx,g('t7')+.6,slide(260,180,.3,(1,.6)),.05)
    fx+=lp(ns(D+.1)[:n],900)*(.55+.45*np.sin(2*np.pi*1.9*tt))*env(g('t8'),g('t9'),.1)*.12;add(fx,g('t8')+.05,bp(ns(.5),300,4000)*np.exp(-q(.5)*7),.3)
    for z,t in enumerate(np.arange(g('t9')+.2,g('t10')-.3,.2)):add(fx,t,slide((170,190,150)[z%3],(200,170,180)[z%3],.13,(1,.7,.5,.3)),.03)
    add(fx,g('t10')+.05,boom(),.35);add(fx,g('t10')+.05,sum(slide(f_,f_*.98,.35,(1,.6,.5)) for f_ in(150,226,300)),.05)
    fx+=np.sin(2*np.pi*52*tt)*env(g('tSt'),g('t12'),.4)*.06
    for t in np.arange(g('tSt')+.1,g('t12')-.1,.5):add(fx,t,kick(),.16)
    add(fx,g('tSt')+.7,snort(.6),.10);add(fx,g('t12')+.12,pop(),.09);add(fx,g('t12')+1.25,pop(),.09)
    for t in np.arange(g('t13')+.2,g('t14')-.1,.63):add(fx,t,bp(ns(.16),1200,6000)*np.exp(-q(.16)*20),.14)
    add(fx,g('tC')-.08,pop(),.10)
    for z,k_ in enumerate((76,79,83,88)):add(wet,g('tC')+.35+z*.09,bell(k_,1.2),.05)
    for t in np.arange(g('t15')+.15,g('t16')+.8,.45):add(fx,t,boom()[:int(.4*sr)],.09)
    add(fx,g('t16')+.15,lp(ns(.7),1400)*np.sin(np.pi*np.linspace(0,1,int(.7*sr)))**2,.10);horn(g('t16')+.95,(60,64,67,72),.6,.032);add(fx,g('t16')+1.0,ding(91),.05)
if K=='10-ostrich':
    add(fx,.35,ding(79),.05);steps(g('tO')-.2,g('tO')+.65,.09,.24);add(fx,g('tO')+.75,squawk(),.05);cutw('t1','t3','t4','t5','t6','t7','t10')
    fx+=crowd(g('t1'),g('t3'),.04);horn(g('t1')+.08,(60,64,67,72),.6,.03);add(fx,g('t2')+.2,sad()[:int(.7*sr)],.03)
    steps(g('t3'),g('t4'),.092,.26);fx+=wind(500,3200,1.4)*.05*env(g('t3'),g('t4'));add(fx,g('t3')+1.0,bp(ns(.05),2500,9000)*np.exp(-q(.05)*50),.35);add(fx,g('t3')+1.05,slide(900,880,.4,(1,.5)),.04)
    add(fx,g('t4')+.25,wh(1.0),.35);add(fx,g('tT')+.28,boom(),.26);add(fx,g('tT')+.4,ding(88),.06)
    for z,k_ in enumerate((79,76,72)):add(wet,g('t5')+.05+z*.16,bell(k_,1.0),.06)
    for z in range(5):add(fx,g('t5')+.2+z*.12,bp(ns(.07),800,4000)*np.exp(-q(.07)*40),.10)
    add(fx,g('t5')+.65,squawk(620,.4),.07)
    fx+=lp(sum(np.sign(np.sin(2*np.pi*(95+20*np.clip((tt-g('t6'))/2,0,1))*h*tt)) for h in(1,1.5,2)),1200)*env(g('t6'),g('t7'),.1)*.012;steps(g('t6'),g('t7'),.087,.26);add(fx,g('t6')+1.0,wh(.6),.35)
    add(fx,g('t7')+.45,pop(),.11);add(fx,g('t7')+.75,pop(),.11)
    for z in range(3):add(fx,g('t8')+.2+z*.42,slide(170,420,.26,(1,.5)),.08)
    for z in range(3):add(fx,g('t9')+.15+z*.4,slide(620,760,.06),.05)
    add(fx,g('t9')+1.75,slide(300,900,.07),.11);add(fx,g('t9')+1.95,sad()[:int(.5*sr)],.03)
    steps(g('t10'),g('t11'),.092,.22);steps(g('t10'),g('t11'),.13,.14);fx+=wind(500,3000,1.2)*.04*env(g('t10'),g('t11'));add(fx,g('t11')+.15,squawk(760,.3),.06);steps(g('t11'),g('t12'),.092,.2);add(fx,g('t11')+1.1,slide(520,260,.4,(1,.5)),.06)
    steps(g('t12'),D-.1,.092,.24);fx+=wind(600,3600,1.4)*.05*env(g('t12'),D,.2)
    for z,k_ in enumerate((72,76,79,84,88)):add(wet,g('t12')+.6+z*.1,bell(k_,1.4),.045)
    horn(g('t12')+.62,(60,64,67),.7,.025)
def engine(x,y,f0,f1,a):
    k=np.clip((tt-x)/max(.1,y-x),0,1);p=2*np.pi*np.cumsum(f0+(f1-f0)*k)/sr;return lp(np.tanh(2*sum(np.sin(p*h)/h for h in(1,1.5,2,3,4))),1500)*env(x,y,.08)*a
if K=='11-cheetah':
    add(fx,.35,ding(79),.05);fx+=crowd(0,g('t1'),.03);add(wet,g('tC')+.05,pad((38,45,50,57),1.1,1400,.1),.16);cutw('t2','t3','t6','t8','t9','t11')
    for z,k_ in enumerate((38,38,41,38)):add(dry,g('t1')+.1+z*.42,pluck(k_,.6,.6,5),.16)
    add(fx,g('t1')+.85,ding(96),.05)
    for a_,b_,st in(('t2','t3',.088),('t8','tH',.095)):
        for t in np.arange(g(a_),g(b_),st):add(fx,t,bp(ns(.05),180,1500)*np.exp(-q(.05)*60),.24)
    fx+=engine(g('t2'),g('t3'),70,190,.035)+wind(600,4000,1.5)*.05*env(g('t2'),g('t3'));add(fx,g('tM')+.1,ding(88),.06)
    fx+=engine(g('t4'),g('tP'),45,60,.03)+purr(g('tP'),g('t5'),.07);add(fx,g('t3')+1.3,ding(91),.05)
    for z in range(4):add(fx,g('t5')+(g('tG')-g('t5')-.12)*z/4+.45*(z>=0)*0+.45,slide(520,520,.10,(1,.4)) if z<3 else slide(1040,1040,.3,(1,.4)),.06) if g('t5')+(g('tG')-g('t5')-.12)*z/4+.45<g('tG') else None
    add(fx,g('tG')-.06,bp(ns(.35),200,7000)*np.exp(-q(.35)*18),.7);add(fx,g('tG')-.02,slide(900,140,.55,(1,.5,.3)),.10);add(fx,g('tG'),wh(.5),.45)
    fx+=crowd(g('tF'),g('t6'),.06);horn(g('tF')+.05,(60,64,67,72),.5,.03);add(fx,g('tL')+.18,lp(ns(.25),700)*np.exp(-q(.25)*14),.7)
    for t in list(np.arange(g('tL')+.5,g('t8')-.2,.36))+list(np.arange(g('tH')+.6,g('t9')-.1,.36)):add(fx,t,bp(ns(.13),900,3200)*np.sin(np.pi*np.linspace(0,1,int(.13*sr))),.05)
    tick(g('t8')+.05,g('tH')+.4,.16,.24);add(fx,g('tH')+.45,slide(420,90,.6,(1,.6,.4)),.08)
    horn(g('t9')+.1,(65,69,72),.4,.025);add(fx,g('t10')+.2,slide(700,160,1.7,(1,.3)),.03)
    for z in range(4):add(fx,g('tN')+.15+z*.3,slide(980,960,.09,(1,.4)),.045)
    steps(g('t11'),g('t12'),.13,.2)
    for x_ in('t11','t12','t14'):add(fx,g(x_)+(.6 if x_!='t14' else .55),lp(ns(1.6),420)*np.exp(-q(1.6)*2.4),.35)
    fx+=wind(250,1100,.5)*.05*env(g('t11'),D,.4);add(fx,g('t12')+.1,slide(330,200,.5,(1,.5)),.05);add(wet,g('t13'),pad((41,48,53,56),D-g('t13'),1100,.5),.20);add(fx,g('t14')+.75,boom(),.24)
if K=='12-pronghorn':
    add(fx,.35,ding(79),.05);fx+=wind(300,1600,.4)*.02*env(0,g('t3'));birds((3.0,3.2,19.0,19.3),2400);steps(g('tP')-.3,g('tP')+.3,.085,.24);cutw('t2','t3','t4','t6','t9','t12')
    for z,(k_,d) in enumerate(((64,0),(67,.2),(69,.4),(67,.75),(64,.95))):add(dry,g('t2')+.1+d,pluck(k_,.7,.6,4),.10)
    add(wet,g('t3')+.05,bell(76,1.2),.05);add(fx,g('tS')+.02,pop(),.13)
    for z,k_ in enumerate((67,71,74,79)):add(wet,g('tS')+.1+z*.13,sum(np.sin(2*np.pi*M(k_)*h*q(.5))/h for h in(1,2,3))*np.exp(-q(.5)*5),.03)
    for a_,b_,st in(('t4','t6',.15),('t11','t12',.15)):hooves(g(a_)+.03,g(b_),st,.07)
    fx+=wind(500,3000,1.2)*.045*env(g('t4'),g('t6'));add(fx,g('t4')+2.2,ding(84),.06);add(fx,g('t5')+.3,slide(420,170,1.0,(1,.6,.4)),.05);add(fx,g('tM')+.15,ding(88),.05)
    for t in np.arange(g('t6')+.2,g('t7')-.2,.31):add(fx,t,bp(ns(.13),900,3200)*np.sin(np.pi*np.linspace(0,1,int(.13*sr))),.06)
    add(fx,g('tC')+.1,sad(),.05)
    for z,(k_,d) in enumerate(((45,0),(48,.5),(51,1.0),(50,1.5),(45,2.5),(48,3.0),(52,3.5))):add(dry,g('t7')+.1+d,pluck(k_,.6,.5,5),.16)
    add(wet,g('t8'),pad((45,51,57,60),g('t9')-g('t8'),1100,.4),.14);add(fx,g('t8')+.3,slide(300,700,1.1),.025);add(fx,g('tR')+.02,boom(),.34);add(fx,g('tR')+.05,wh(.4),.2)
    fx+=wind(400,2000,.7)*.08*env(g('t9'),g('t10'));add(fx,g('t9')+.3,trumpet(.8),.05);hooves(g('tCa')+.05,g('t10'),.15,.08)
    add(wet,g('t10'),pad((40,47,52),g('t11')-g('t10'),900,.2),.16)
    for z in range(4):add(fx,g('t10')+.55+z*.11,bp(ns(.05),1400,3800)*np.exp(-q(.05)*70),.22)
    add(wet,g('tG')-.1,slide(420,640,1.6,(1,.2)),.045);add(wet,g('tG')+1.6,slide(600,380,1.5,(1,.2)),.035);fx+=wind(500,1500,.6)*.05*env(g('tG'),g('t12'),.4)
    fx+=crowd(g('t12'),g('t14'),.035)
    for z,t in enumerate(np.arange(g('t12')+.3,g('t14')-.3,.17)):add(fx,t,slide((210,320)[z%2],(260,270)[z%2],.12,(1,.7,.5,.3)),.03)
    for k_ in(.12,.42,.9,1.35,1.9):add(fx,g('t14')+k_,bp(ns(.06),2500,9000)*np.exp(-q(.06)*50),.28)
    add(fx,g('tN')+.05,slide(900,880,.35,(1,.3)),.03);add(fx,D-.75,snort(.4),.10)
if K=='13-turn':
    fx+=wind(200,900,.3)*.02*env(0,g('tSn'))
    for z,x in enumerate(('tSn','tSl','tCh','tMa','tRx')):add(fx,g(x)+.02,pop(),.12);add(wet,g(x)+.04,bell((72,74,76,79,84)[z],.9),.04)
    add(fx,g('tCh')+.25,cluck(560),.05);add(fx,g('tMa')+.3,hiss(.5),.03);add(fx,g('tRx')+.05,boom(),.22);add(fx,g('tKn')+.02,snap(),.25)
    for k_ in(.62,.86):add(fx,g('tKn')+k_,bp(ns(.07),2500,9000)*np.exp(-q(.07)*45),.28)
    cutw('t2','t3','t5','t8','t9');fx+=crowd(g('t2'),g('t3'),.05)
    for z in range(3):add(wet,g('t2')+.06+z*.22,bell(86,.9),.06)
    add(fx,g('tCo')+.05,boom(),.25);add(dry,g('t3')+.2,sad(),.05);birds((g('t3')+.8,g('t3')+1.0,g('t4')+.9,g('t4')+1.1),2300)
    add(wet,g('t4'),pad((45,52,57,60),g('t5')-g('t4'),1000,.6),.12)
    for x,d in(('t5',.3),('t6',.3),('t7',.45)):add(fx,g(x)+d,bp(ns(.12),150,1600)*np.exp(-q(.12)*30),.5);add(fx,g(x)+d,ding(76),.03)
    fx+=wind(500,2600,1.4)*.03*env(g('t8'),g('t9'))
    for x,d in((.35,.6),(1.0,.7),(1.7,.8),(1.9,.6)):add(fx,g('t8')+x,wh(d),.16)
    hooves(g('t8')+.1,g('t9')-.3,.13,.06)
    add(wet,g('t9'),pad((45,52,57),D-g('t9'),800,.3),.13);add(fx,g('tW')+.02,slide(500,180,.4,(1,.5,.3)),.05);add(fx,g('tW')+.36,bp(ns(.1),200,2000)*np.exp(-q(.1)*35),.3)
    for z,k_ in enumerate((69,72,76,81)):add(wet,g('tW')+.45+z*.11,bell(k_,1.4),.045)
if K=='14-antelope':
    fx+=wind(250,1200,.35)*.025*env(0,g('t6'));add(fx,g('t0')+.3,wh(.4),.12);cutw('t3','t4','t5','t6','t8','t10','t11','t13','t14','t15','t16','t17')
    for a_,b_ in(('tJ','tHo'),('t5','t6'),('t8','t10'),('j1','t14'),('j2','t16'),('t17','t18')):steps(g(a_)+.05,g(b_)-.05,.314,.15)
    add(fx,g('tHo')+.02,bp(ns(1.05),3000,9000)*np.exp(-q(1.05)*.8)*(.6+.4*R.random(int(1.05*sr))),.05)
    for x in('tOff','r1','r2'):hooves(g(x)+.02,g(x)+1.0,.12,.12);add(fx,g(x),wh(.7),.22)
    add(fx,g('tGn')+.1,ding(88),.05)
    fx+=lp(ns(D+.1)[:n],240)*.10*env(g('t6'),g('t8'));tick(g('t6')+.2,g('tGa'),.5,.05)
    for x in('tPa',):add(fx,g(x)-.05,bp(ns(.09),150,1500)*np.exp(-q(.09)*40),.5)
    for z,t in enumerate(np.arange(g('tPa')+.1,g('tHd')-.1,.2)):add(fx,t,bp(ns(.12),900,3200)*np.sin(np.pi*np.linspace(0,1,int(.12*sr))),.07)
    add(fx,g('tGa'),bp(ns(.09),150,1500)*np.exp(-q(.09)*40),.5)
    for t in np.arange(g('tSm'),g('t7')+.9,.36):add(fx,t,slide(620,620,.17,(1,.6,.4,.3)),.045)
    for t in np.arange(g('tSm'),g('tSt'),.11):add(fx,t+.04*R.random(),bp(ns(.04),3000,11000)*np.exp(-q(.04)*90),.12)
    add(fx,g('tSt')+.03,slide(420,60,.9,(1,.6,.4,.3)),.06);add(fx,g('t8')+.2,ding(84),.05)
    for t in np.arange(g('t10')+.1,g('t11')-.1,.09):add(fx,t+.05*R.random(),slide(700+900*R.random(),1500+900*R.random(),.05),.022 if t<g('tAl') else .034)
    add(wet,g('t11'),pad((48,55,60,64),g('t13')-g('t11'),1600,.5),.11)
    for z,k_ in enumerate((72,76,79,84)):add(wet,g('tPr')+.02+z*.10,bell(k_,1.6),.06)
    cheer(g('tPr'),1.8,.10);horn(g('tPr')+.02,(60,64,67,72),.9,.035)
    for z,x in enumerate(('t15','tTw','tTh')):add(wet,g(x)+.05,bell(60,1.4),.10);add(fx,g(x),wh(.7),.10);tick(g(x),g(x)+.9,.09,.06)
    add(fx,g('tLb')+.02,slide(500,520,.25,(1,.4)),.04);add(fx,g('tTr')+.02,boom(),.28)
    add(wet,g('t18'),pad((33,34,45),D-g('t18'),700,.2),.24);fx+=wind(300,900,.5)*.06*env(g('t18'),D,.2)
    steps(g('t18')+.1,D-.2,.314,.32)
    for z in range(5):add(wet,g('tNr')+.05+z*.22,sum(np.sin(2*np.pi*M(k_)*q(.12)) for k_ in(88,89))*np.exp(-q(.12)*18),.05+.01*z)
    add(fx,g('tHm')+.03,boom(),.42);add(wet,g('tHm')+.03,pad((57,58,63,69),1.6,3800,.02),.20)
if K=='15-hunters':
    fx+=lp(ns(D+.1)[:n],500)*(.6+.4*np.sin(2*np.pi*9*tt)*np.sin(2*np.pi*5.3*tt))*.05*env(0,g('b1'));crk_=np.arange(.2,g('b1')-.2,.23)
    for t in crk_:add(fx,t+.2*R.random(),click(),.14)
    for t in np.arange(g('a2'),g('aU')+.4,.42):add(dry,t,kick(),.22);add(dry,t+.21,lp(ns(.1),700)*np.exp(-q(.1)*40),.12)
    add(wet,.2,pad((38,45,50),g('a3')-.2,700,.8),.13);add(fx,g('aU')+.55,lp(ns(.3),300)*np.exp(-q(.3)*12),.5)
    for x in('a3','a4','a5','a6'):add(dry,g(x)+.02,kick(),.34);add(wet,g(x)+.04,bell({'a3':57,'a4':60,'a5':64,'a6':69}[x],1.6),.06)
    for x in('a3','a4'):add(fx,g(x)+.42,bp(ns(.22),600,3000)*np.exp(-q(.22)*12),.16)
    cutw('b1','b2','b3','b4','b5','d1','e1','f1','f3','g1','g2','h1');birds((g('b1')+.4,g('b1')+.6,g('b3')+.3),2500)
    for t in(g('b2')+.7,g('bW')+.5):
        x=q(.5);p=2*np.pi*np.cumsum(430+18*np.sin(2*np.pi*9*x))/sr;add(fx,t,bp(sum(np.sin(p*h)/h**.7 for h in range(1,9)),400,3000)*np.sin(np.pi*x/.5)**.4,.05)
    fx+=crowd(g('b3'),g('b4'),.03);add(fx,g('bR')+.02,pop(),.13);add(fx,g('b4')+.4,snort(.4),.12)
    hooves(g('b5')+.05,g('bV'),.13,.10);steps(g('b5'),g('bV'),.18,.10);fx+=bp(ns(D+.1)[:n],500,5000)*(.6+.4*np.sin(2*np.pi*2.2*tt))*.07*env(g('bV'),g('d1'),.1)
    fx+=bp(ns(D+.1)[:n],1800,9000)*.018*env(g('d1'),g('e1'),.2);add(wet,g('d1'),pad((45,52,55,60),g('e1')-g('d1'),900,.4),.10)
    for z,t in enumerate(np.arange(g('dA')-.4,g('e1')-.2,.16)):add(fx,t,slide((190,250)[z%2],(230,200)[z%2],.12,(1,.7,.5,.3)),.03)
    for j in range(24):add(wet,g('e1')+.1+(g('e2')+.4-g('e1'))*(j+.6)/25,bell(72+j%12,.4),.03)
    add(fx,g('e2')+.6,sad(),.06);steps(g('f1'),g('f2'),.175,.14);add(fx,g('f2')+.55,snap(),.3);cheer(g('f2')+.4,2.4,.12)
    for z,k_ in enumerate((67,72,76,79)):add(wet,g('f2')+.55+z*.09,bell(k_,1.5),.055)
    hooves(g('f3')+.1,g('g1')-.2,.22,.09);add(fx,g('fM')-.98,pop(),.12);cheer(g('g1'),1.6,.09);add(fx,g('g1')+.5,ding(91),.05)
    add(fx,g('g2')+.3,snort(.4),.12);crunch(g('gC')+.25,.5);crunch(g('gC')+.6,.4)
    for x,d in(('h1',.1),('hA',0),('h2',.1)):add(fx,g(x)+d,wh(.24),.2);add(fx,g(x)+d+.2,bp(ns(.1),150,1800)*np.exp(-q(.1)*34),.5)
    add(fx,D-.8,snort(.45),.13)
if K=='16-answer':
    fx+=crowd(0,g('t1'),.045);add(fx,g('t1')+.02,slide(200,150,.55,(1,.8,.6,.5,.4)),.07);add(fx,g('t1')+.02,boom(),.25)
    add(fx,g('t2')+.02,wh(.3),.2);add(fx,g('t2')+.22,bp(ns(.1),150,1800)*np.exp(-q(.1)*34),.4);add(fx,g('t3')-1.0,pop(),.13);add(dry,g('t3')-.85,sad(),.05);cutw('t3','t4','t5')
    steps(g('t3')+.05,D-.2,.314,.17);fx+=wind(250,1300,.35)*.03*env(g('t3'),D,.3)
    add(wet,g('tR'),bell(76,1.4),.04);add(fx,g('t5')+.5,snort(.4),.08);add(fx,g('t5')+1.4,meow(420,.5),.03);add(fx,g('t5')+2.1,cluck(480),.03)
    add(fx,g('t6')+.10,wh(.35),.14);add(fx,g('t6')+.45,bark(520),.16)
    for z in range(5):add(fx,g('t6')+.75+z*.12,bp(ns(.08),900,3200)*np.sin(np.pi*np.linspace(0,1,int(.08*sr))),.05)
if K=='17-last':
    fx+=lp(ns(D+.1)[:n],300)*.05*env(0,g('t3'));add(fx,.15,bp(ns(.12),120,1200)*np.exp(-q(.12)*24),.6);add(wet,.2,pad((33,45),g('t2')-.2,700,.6),.13)
    for t in np.arange(g('tW'),g('t2')-.1,.21):add(fx,t,lp(ns(.08),600)*np.exp(-q(.08)*45),.35)
    add(fx,g('t2')+.02,bp(ns(.1),150,1800)*np.exp(-q(.1)*34),.5);add(fx,g('t2')+.3,bark(500),.18)
    for z,k_ in enumerate((60,64,67,72)):add(wet,g('t2')+.35+z*.08,bell(k_,1.5),.05)
    fx+=wind(400,2600,.45)*.06*env(g('t3'),g('t4'),.25);fx+=wind(400,2600,.45)*.075*env(g('t5'),g('t7'),.25)
    jing=lambda x,y,st=.13,a=.03:[add(fx,t,sum(np.sin(2*np.pi*f*q(.12)) for f in(4200,5300,6700))*np.exp(-q(.12)*40),a) for t in np.arange(x,y,st)]
    jing(g('t3')+.1,g('tB'));jing(g('t4')+.6,g('t5')-.3,.16,.018);jing(g('t5')+.2,g('t6')-.2,.12,.02);hooves(g('t3')+.05,g('tB'),.12,.06);hooves(g('t5')+.1,g('t6'),.11,.05)
    cutw('tB','t4','t5','t6','t7','t9');add(fx,g('tB')+.1,ding(88),.05);add(fx,g('t5')-.35,ding(91),.05)
    for z,x in enumerate(('m1','m2','m3')):add(wet,g(x)+.03,bell(76+z*4,1.6),.09);add(fx,g(x)+.02,bp(ns(.05),2500,9000)*np.exp(-q(.05)*70),.22)
    # the quiet end: soft guitar, crickets
    fx+=np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.8*tt)>.2)*.0045*env(g('t7'),g('t9'))
    fx+=np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.8*tt)>.2)*.0045*env(g('s1'),D)
    steps(g('t7')+.05,g('t9'),.314,.11);steps(g('s1')+.05,g('s2')+.2,.36,.11);steps(g('s2')+.3,g('s3'),.55,.10);add(fx,g('s3')+.12,lp(ns(.12),900)*np.exp(-q(.12)*24),.4);add(fx,g('s4')+.02,lp(ns(.12),700)*np.exp(-q(.12)*24),.4)
    G=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))];t=g('t7');k=0
    while t<D-1.2:
        r_,ch_=G[(k//8)%4]
        if not(g('s3')<=t<g('s4')+.5):
            add(dry,t,pluck((r_,ch_[0],ch_[1],ch_[2],r_+12,ch_[2],ch_[1],ch_[0])[k%8],1.1,.4,3.2),.10 if k%8 else .15)
            if k%8==0:add(wet,t,pad((r_+12,*ch_),2.6,1000,.6),.055)
        t+=.29;k+=1
    for i in range(4):add(fx,g('t9')+.15+i*.42,wh(.2),.13);add(fx,g('t9')+.33+i*.42,bp(ns(.08),200,2000)*np.exp(-q(.08)*45),.4)
    add(wet,g('tL')+.05,bell(72,1.4),.06);add(wet,g('tL')+.22,bell(69,1.8),.06);add(fx,g('t13')+1.35,bark(470,.13),.07)
    for z,k_ in enumerate((60,64,67,72,76)):add(dry,D-1.55+z*.07,pluck(k_,1.4,.4,2.2),.11)
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
