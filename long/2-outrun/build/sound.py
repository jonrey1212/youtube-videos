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
MOOD={'0-intro':(.42,CS[0],1),'1-snail':(.56,CS[1],1),'2-sloth':(.62,CS[2],1),'3-chicken':(.40,CS[0],1)}
b,CH,dr=MOOD.get(K,(max(.38,.54-.012*NUM),CS[NUM%4],1))
STOP={'0-intro':[(c.get('t4b',99),c.get('t5',99)),(c.get('t9',99),c.get('tGo',99))],'1-snail':[(c.get('t3',99),c.get('t4',99)),(c.get('t9',99),99)],'2-sloth':[(c.get('t5',99),c.get('t6',99)),(c.get('t8',99),99)],'3-chicken':[(c.get('tL',99),c.get('t1',99)),(c.get('t6',99),99)]}.get(K,[])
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
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
