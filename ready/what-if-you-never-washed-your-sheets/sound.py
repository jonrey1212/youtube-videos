"""Sound for "What If You Never Washed Your Sheets?" python3 sound.py voice -> voice_mix.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;D=I['DUR'];n=int(round(D*sr));a,s0=sf.read(N+'.wav');a=resample_poly(a,2,1) if s0==24000 else a;R=np.random.default_rng(23);tt=np.arange(n)/sr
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
K=N;NUM=1;g=lambda k:c[k]
# running beat. beat length, chords (bass, notes), drums. It gets faster with every race.
CS=[[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))],[(48,(55,60,64)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62))],[(43,(55,59,62)),(40,(55,59,64)),(48,(55,60,64)),(50,(57,62,66))],[(38,(57,62,65)),(46,(58,62,65)),(41,(57,60,65)),(45,(57,61,64))]]
MOOD={}
b,CH,dr=.42,CS[2],1
STOP=[(c['tSo']-.05,c['tD']),(c['tI']-.05,c['t4']),(c['tE'],c['t5']),(c['tX']-.35,D)]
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
scrub=lambda d,g_=1:bp(ns(d),1800,7500)*(.5+.5*np.sign(np.sin(2*np.pi*8.5*q(d))))*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**.3*g_
clank=lambda:(bell(79,.5)*.5+bell(83.4,.4)*.4)*np.exp(-q(.5)[:int(.5*sr)]*6)[:int(.5*sr)] if 0 else np.exp(-q(.5)*9)*sum(np.sin(2*np.pi*f*q(.5)) for f in(620,1370,2110))/3
# laundromat: drums rumble, door shuts on the disappointed washer
fx+=lp(ns(D+.1)[:n],240)*(.6+.4*np.sin(2*np.pi*2.1*tt))*env(0,g('t1'),.1)*.16
add(fx,g('tN'),slide(520,380,.22,(1,.4)),.05);add(fx,g('tSh')+.14,clank(),.30);add(fx,g('tSh')+.14,lp(ns(.14),700)*np.exp(-q(.14)*22),.5);add(wet,g('tSh')+.35,sad()[:int(.5*sr)],.05)
cutw('t1','t2','tD','t3','t4','tE','t5','tG')
# perfume advert
for z,k_ in enumerate((72,76,79,83,86,91)):add(wet,g('t1')+.1+z*.09,bell(k_,1.6),.04)
add(wet,g('t1')+.05,pad((48,60,64,67,71),g('t2')-g('t1'),2000,.2),.07);add(fx,g('tSm')+.05,hiss(.35),.05);add(fx,g('tF')+.05,pop(),.10)
# attic
fx+=wind(250,900,.3)*env(g('t2'),g('tSo'),.25)*.07
for z in range(5):add(wet,g('t2')+.4+z*.42,bell((84,88,91,86,93)[z],1.1),.018)
snore=lambda d=.8:bp(ns(d),120,700)*(.5+.5*np.sin(2*np.pi*27*q(d)))*np.sin(np.pi*q(d)/d)**1.3
add(fx,g('t2')+1.1,snore(.8),.20);add(wet,g('tAl')+.05,bell(79,1.2),.045)
# under the blanket: eyes pop open
add(wet,g('tSo'),pad((33,39,45),g('tD')-g('tSo'),650,.15),.17)
for z in range(13):add(fx,g('tSo')+.35+z*.085,pluck(70+(z*5)%13,.10,.2,24),.055)
add(fx,g('tEa')+.02,slide(260,520,.22,(1,.5,.3)),.045);crunch(g('tEa')+.25,.16)
# mites: little chatter, glass squeak
for z in range(12):add(fx,g('tD')+.15+z*.19+.05*R.random(),slide(900+500*R.random(),1500+600*R.random(),.07),.032)
add(fx,g('tTo')+.02,slide(200,90,.5,(1,.5,.3)),.06);add(fx,g('tTo')+.55,slide(1500,2200,.20),.022)
# buffet bell
add(wet,g('tB')+.08,bell(96,1.2),.07);add(wet,g('tB')+.24,bell(96,1.2),.05);crowd_=crowd(g('tB'),g('t3'),.045);fx+=crowd_
for z in range(5):add(fx,g('tBu')+.1+z*.16,clank(),.07)
# line-up
add(fx,g('t3')+.05,click(),.5);fx+=np.sin(2*np.pi*120*tt)*env(g('t3'),g('t4'),.1)*.012;add(fx,g('tPi')+.9,pop(),.10);add(wet,g('tI')+.05,pad((38,44,50),1.4,800,.08),.16);add(fx,g('tI')+.03,boom(),.15)
# rooftop: fire crackle and wind
fx+=wind(300,1200,.25)*env(g('t4'),g('tE'),.25)*.06
for z in range(26):add(fx,g('t4')+.1+R.random()*(g('tE')-g('t4')-.2),bp(ns(.03),1500,7000)*np.exp(-q(.03)*130),.16)
add(wet,g('tW')+.05,bell(67,1.3),.035)
# coming home: door, then it breathes
add(fx,g('tE')+.05,slide(310,210,.5,(1,.7,.5,.3)),.03);add(fx,g('tE')+.5,lp(ns(.12),600)*np.exp(-q(.12)*24),.35)
for z in range(2):add(fx,g('tE')+.55+z*.95,lp(ns(.85),520)*np.sin(np.pi*np.linspace(0,1,int(.85*sr)))**1.5,.42)
add(wet,g('tE')+.95,pad((36,42,48),1.1,600,.1),.13)
# suiting up
for z in range(3):add(fx,g('t5')+.1+z*.22,bp(ns(.10),1500,7000)*np.exp(-q(.10)*30),.18)
add(fx,g('tH')+.05,clank(),.24);add(fx,g('tH')+.30,clank(),.18);horn(g('tH')+.05,(48,55,60),.8,.022)
# pull
add(fx,g('tG')+.25,bp(ns(.3),500,3500)*np.sin(np.pi*np.linspace(0,1,int(.3*sr))),.12);add(fx,g('tPu'),slide(150,330,.75,(1,.6,.4,.3)),.07)
# the sheet stands up, pulls, tucks him in
add(fx,g('tX')+.02,boom(),.30);add(wet,g('tX')+.02,pad((31,37,43),1.5,800,.05),.22);add(fx,g('tX')+.05,bp(ns(.45),300,2600)*np.sin(np.pi*np.linspace(0,1,int(.45*sr))),.22)
add(fx,g('tY')+.02,slide(300,1250,.55,(1,.4,.2)),.07);add(fx,g('tY')+.05,wh(.5),.25);add(fx,g('tZ')-.02,lp(ns(.2),420)*np.exp(-q(.2)*16),.8)
for z in range(3):add(fx,g('tZ')+.24+z*.483,lp(ns(.07),800)*np.exp(-q(.07)*40),.38)
for z,k_ in enumerate((79,76,72)):add(wet,g('tZ')+.2+z*.33,bell(k_,1.2),.045)
add(fx,g('tL'),click(),1.0);add(fx,g('tL')+.01,lp(ns(.05),1500)*np.exp(-q(.05)*60),.3)
for z in(.36,.46):add(fx,g('tL')+z,pop()[:int(.05*sr)],.07)
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
