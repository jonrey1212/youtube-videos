"""Sound for "What If You Farted in a Spacesuit?" python3 sound.py voice -> voice_mix.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;D=I['DUR'];n=int(round(D*sr));a,s0=sf.read(N+'.wav');a=resample_poly(a,2,1) if s0==24000 else a;R=np.random.default_rng(24);tt=np.arange(n)/sr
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
b,CH,dr=.40,CS[1],1
STOP=[(0,.45),(c['t1'],c['t2']),(c['tB'],c['t6']),(c['t9'],D)]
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
def toot_(d=.55,f0=150,f1=82,w=17):
    x=q(d);f=f0*(f1/f0)**(x/d)*(1+.10*np.sin(2*np.pi*w*x)+.05*np.sin(2*np.pi*2.7*w*x));p=2*np.pi*np.cumsum(f)/sr;y=np.tanh(3*np.sin(p)+1.5*np.sin(2*p+.6)+.5*ns(d)*np.sin(p));return lp(y,1500)*np.minimum(1,x*60)*np.minimum(1,(d-x)*14)*(.7+.3*np.sin(2*np.pi*w*1.3*x))
radio_=lambda d,a=1:bp(ns(d),900,3600)*a
# outside the station: one toot
add(wet,.05,pad((45,57,64,69),2.4,900,.3),.07);add(dry,g('tF')+.38,toot_(.30,170,120,23),.05);add(dry,g('tS')+.62,toot_(.45),.15);add(fx,g('tF')+.05,pop(),.07)
cutw('t2','t3','t4','t5','tFi','tB','t6','t7','t8','t10')
# silence of space, aliens listen
add(wet,g('t1')+.05,pad((40,47,52),g('tY')-g('t1'),500,.3),.10);add(fx,g('tH')+.15,slide(700,1100,.14),.035);add(fx,g('tH')+.45,slide(1000,760,.14),.03)
# you can
add(fx,g('tY')+.02,boom(),.14);add(dry,g('tY')+.50,toot_(.34,190,130,25),.09)
for z in range(3):add(fx,g('tY')+.06+z*.07,pop(),.11)
# meter
tick(g('t2')+.2,g('t3'),.5,.22);add(wet,g('tN')+.55,sad(),.05);add(fx,g('t2')+.1,clank(),.10)
# beach: waves, fan, harp
fx+=bp(ns(D+.1)[:n],300,2400)*(.55+.45*np.sin(2*np.pi*.42*tt))*env(g('t3'),g('t4'),.2)*.05+np.sin(2*np.pi*118*tt)*(1+.4*np.sin(2*np.pi*13*tt))*env(g('t3'),g('t4'),.2)*.012
for z in range(8):add(wet,g('tP')+z*.07,bell((72,76,79,83,84,88,91,95)[z],1.5),.030)
birds([g('t3')+.5,g('t3')+.72,g('tP')+1.3],2300)
# revolving door: swoosh each time he comes round
for z in range(3):
    t_=g('t4')+.55+z*1.35
    if t_<g('t5')-.3:add(fx,t_-.3,wh(.55),.12);add(fx,t_+.05,pluck(79,.2,.4,12),.08);add(fx,t_+.15,pluck(84,.25,.4,12),.08)
add(wet,g('tSa')+.9,sad()[:int(.6*sr)],.045)
# pipe ride
add(fx,g('t5')+.1,slide(300,900,.9,(1,.3)),.035);add(fx,g('tD')+.05,slide(950,230,1.2,(1,.3)),.045)
for z in range(6):add(fx,g('tD')+.1+z*.2,pop(),.05)
# wash
fx+=bp(ns(D+.1)[:n],1200,7000)*(.6+.4*np.sin(2*np.pi*9*tt))*env(g('tFi'),g('tB'),.06)*.07
for z in range(6):add(fx,g('tFi')+.08+z*.11,slide(700+120*z,1500+90*z,.07),.05)
add(fx,g('tB')+.55,pop(),.14);add(wet,g('tB')+.62,bell(84,.9),.045);add(wet,g('tB')+.74,bell(88,.9),.045)
# club: bass through the wall, rope
for z in np.arange(g('t6')+.1,g('t7')-.15,.42):add(dry,z,kick(),.20)
add(fx,g('tC')+.03,lp(ns(.16),600)*np.exp(-q(.16)*20),.55);add(fx,g('tC')+.12,slide(500,300,.18,(1,.5,.3)),.045)
# platform: whistle, and he fades
add(wet,g('t7')+.15,slide(740,760,.55,(1,.7,.4)),.035);add(wet,g('t7')+.15,slide(932,950,.55,(1,.6,.3)),.028)
for z,k_ in enumerate((79,76,72,67,64)):add(wet,g('t7')+.7+z*.27,bell(k_,1.4),.040-.005*z)
for z in range(5):add(fx,g('t7')+.3+z*.38,bp(ns(.16),250,1400)*np.sin(np.pi*np.linspace(0,1,int(.16*sr))),.10-.015*z)
# he got away with it, then the radio
add(wet,g('t8')+.05,pad((48,60,64,67,71),g('t9')-g('t8'),1500,.3),.08);add(fx,g('tK')+.05,click(),1.1);add(fx,g('tK')+.07,radio_(.28)*np.exp(-q(.28)*6),.20);add(wet,g('tK')+.12,pad((36,42,48),.9,600,.05),.13)
fx+=radio_(D+.1)[:n]*env(g('tK')+.3,g('tR'),.06)*.012
# mission control: room tone, then replay and laughter
for z in range(7):add(fx,g('t10')+.2+z*.47,slide(1900,1900,.05),.012)
add(wet,g('tO')+.15,pad((33,39,45),1.2,500,.05),.12)
add(fx,g('tR')-.12,click(),1.0);add(fx,g('tR')-.10,lp(ns(.06),1200)*np.exp(-q(.06)*50),.35);add(dry,g('tR')+.02,bp(toot_(.55),300,3200),.34)
for z in range(16):add(fx,g('tR')+.40+z*.045+.02*R.random(),slide(260+260*R.random(),220+200*R.random(),.09,(1,.6,.4,.2)),.040)
cheer(g('tR')+.4,.9,.05)
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
