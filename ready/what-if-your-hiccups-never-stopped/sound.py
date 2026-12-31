"""Sound for "What If Your Hiccups Never Stopped?" python3 sound.py voice -> voice_mix.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;D=I['DUR'];n=int(round(D*sr));a,s0=sf.read(N+'.wav');a=resample_poly(a,2,1) if s0==24000 else a;R=np.random.default_rng(21);tt=np.arange(n)/sr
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
b,CH,dr=.44,CS[1],1
STOP=[(0,c['t1']-.6),(c['t2']-.05,c['t3']),(c['t4'],c['tL']),(c['tS'],c['t7']),(c['tU']-.15,c['tC'])]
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
hic=lambda f=430:np.concatenate([slide(f,f*2.1,.085,(1,.5,.3)),np.zeros(int(.02*sr)),bp(ns(.03),500,3000)*np.exp(-q(.03)*120)*.5])
H=c['hics']
for z,t in enumerate(H):
    if abs(t-g('tK'))<.05:continue  # nothing over the narrator's own hic
    add(fx,t,hic(430+25*(z%3)+(150 if z==len(H)-1 else 0)),.20);add(fx,t+.02,slide(170,420,.16,(1,.4)),.06)
# library
fx+=lp(ns(D+.1)[:n],400)*env(0,g('t1'),.2)*.03
for t in(.1,1.0,1.9):add(fx,t,click(),.18)
add(fx,1.62,bp(ns(.45),2500,9000)*np.sin(np.pi*np.linspace(0,1,int(.45*sr))),.16)
for z in range(7):add(fx,3.05+z*.055,lp(ns(.12),900)*np.exp(-q(.12)*24),.30)
cutw('t1','t3','t5','t6','t8','t9','t10')
fx+=lp(ns(D+.1)[:n],300)*(.6+.4*np.sin(2*np.pi*2.2*tt))*env(g('t1'),g('t3'),.15)*.16
add(fx,g('tH')+.05,bp(ns(.45),500,3000)*np.linspace(0,1,int(.45*sr))**2,.18);add(fx,g('tH')+.6,slide(200,520,.8,(1,.4,.3)),.035)
add(fx,g('tJ'),bp(ns(.12),200,2600)*np.exp(-q(.12)*24),.6);add(fx,g('tJ')+.05,sum(slide(f_,f_*1.05,.5,(1,.7,.5)) for f_ in(311,370,440)),.05);add(fx,g('tJ')+.05,boom(),.25)
add(fx,10.62,lp(ns(.2),1500)*np.exp(-q(.2)*16),.6);add(wet,g('tL')+.3,sad(),.07);steps(g('tL')+.1,g('t5')-.6,.29,.18);add(fx,g('t5')-.45,bp(ns(.25),120,1200)*np.exp(-q(.25)*16),.55)
for z in range(3):add(fx,g('t5')+.45+z*.5,ding(98),.02)
add(fx,g('tS')+.36,bp(ns(.6),250,3500)*np.exp(-q(.6)*6),.45)
for z in range(6):add(fx,g('tS')+.55+z*.07,lp(ns(.08),1200)*np.exp(-q(.08)*40),.25)
add(wet,g('t6'),pad((45,51,57),1.5,900,.1),.16);add(fx,g('t6'),boom(),.18)
for t in np.arange(g('t7')+.1,g('t8')-.1,.4):add(fx,t,slide(150,190,.18,(1,.7,.5)),.03)
tick(g('t7')+1.1,g('tY')+.9,.09,.22);fx+=bp(ns(D+.1)[:n],3500,8000)*(.5+.5*np.sin(2*np.pi*11*tt))*env(g('t6'),g('t8'),.3)*.010
add(fx,g('t8'),bp(ns(.12),2500,9000)*np.exp(-q(.12)*30),.5)
for z,k_ in enumerate((72,76,79)):add(wet,g('t8')+.1+z*.14,bell(k_,1.4),.05)
for z in range(3):add(fx,g('tM')+.12+z*.5,hic(300),.07)
for z,k_ in enumerate((72,79,76,84,79,76)):add(wet,g('t9')+.05+z*.5,bell(k_,1.0),.05)
add(wet,g('tF')+.1,pad((60,64,67,72),1.5,2600,.2),.14)
for z,ks in enumerate(((60,64,67),(65,69,72),(67,71,74))):add(wet,g('t10')+z*1.0,sum(np.sin(2*np.pi*M(k_)*h_*q(1.15))/h_ for k_ in ks for h_ in(1,2,4))*np.minimum(1,q(1.15)*12)*np.minimum(1,(1.15-q(1.15))*8),.022)
fx+=np.sin(2*np.pi*55*tt)*env(g('tU')-.1,g('tK')-.15,.2)*.05
fx+=crowd(g('tC')+.1,D,.06)
for z,k_ in enumerate((72,76,79,84,79,84)):add(wet,g('tC')+.1+z*.14,bell(k_,1.6),.06)
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
