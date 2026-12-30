"""python3 sound.py voice -> voice_mix.wav. The helpers and the voice, ducking and limiter lines stay. Everything between them is timed to this
episode's cuts: rewrite the music mood and every effect for a new topic."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;n=int(I['DUR']*sr);a,s0=sf.read(N+'.wav');a=resample_poly(a,sr,s0);R=np.random.default_rng(4);tt=np.arange(n)/sr
bp=lambda y,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),y);v=np.zeros(n);a=sosfiltfilt(butter(2,70,'high',fs=sr,output='sos'),a);a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.15;i=int(.12*sr);v[i:i+len(a)]=a[:n-i];fx=np.zeros(n);m=np.zeros(n)
def add(b,t,y,g=1):
    i=int(t*sr);j=min(n,i+len(y))
    if 0<=i<j:b[i:j]+=y[:j-i]*g
q=lambda d:np.arange(int(d*sr))/sr;tone=lambda f,d,k,h=(1,.4,.15,.06):sum(g*np.sin(2*np.pi*f*(x+1)*q(d)) for x,g in enumerate(h))*np.exp(-q(d)*k)*np.minimum(1,q(d)*200);ns=lambda d:R.standard_normal(int(d*sr))
wh=lambda d:bp(ns(d),350,3000)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**2
click=lambda:bp(ns(.03),1800,8000)*np.exp(-q(.03)*160)
room=bp(ns(I['DUR']+.1)[:n],80,400);fx+=room*.010
sw=lambda d,f0,f1:np.sin(2*np.pi*(f0*q(d)+(f1-f0)*q(d)**2/(2*d)))*np.sin(np.pi*np.linspace(0,1,int(d*sr)))
noise=lambda d,l,h,k:bp(ns(d),l,h)*np.exp(-q(d)*k);thud=lambda f,d,k:np.sin(2*np.pi*(f*q(d)+f*.5*(1-np.exp(-q(d)*30))/30))*np.exp(-q(d)*k)
def pluck(f,d=.9,k=4):
    N_=int(sr/f);b=R.uniform(-1,1,N_);y=np.zeros(int(d*sr))
    for x in range(0,len(y),N_):
        m_=min(N_,len(y)-x);y[x:x+m_]=b[:m_];b=.5*(b+np.roll(b,1))
    return y*np.exp(-q(d)*k)*.5
def mask(a,b):return (tt>=a)&(tt<b)
# music: tiny music-box march over a big slow bass, stops when the ground shakes
b=.5;pr=[(98,(392,493.9,587.3)),(82.4,(392,493.9,659.3)),(65.4,(392,523.3,659.3)),(73.4,(370,440,587.3))]
for k in range(int(I['DUR']/b*2)):
    t=k*b/2+c['t1']
    if t>=c['tG']-.1:break
    r,ch=pr[(k//8)%4]
    if k%8 in(0,3,6):add(m,t,tone(r,.42,6),.15)
    if k%2==1:add(m,t,tone(ch[(k//2)%3]*2,.3,11,(1,.35,.1)),.020)
    if k%4==2:add(m,t,sum(pluck(f,.3,11) for f in ch),.045)
    if k%8==0:add(m,t,thud(48,.3,12),.30)
    if k%8==4:add(m,t,noise(.14,700,5000,30),.11)
    if k%2==0:add(m,t,noise(.05,6000,14000,90),.04)
bub=lambda f=300,d=.09:np.sin(2*np.pi*(f*q(d)+f*4*q(d)**2))*np.sin(np.pi*q(d)/d)
# 1 shrink
add(fx,.42,sw(.55,420,2100),.10);add(fx,.95,bub(900,.06),.18);add(fx,1.1,tone(1568,.4,9,(1,.3)),.05)
# 2 wobble, fall
for t in(.1,.45,.8):add(fx,c['t1']+t,sw(.16,520,700),.05)
add(fx,c['tF']+.02,sw(1.5,1900,500),.07);add(fx,c['tF']+.05,wh(1.5),.22)
# 3 float, tiny landing, hero
add(fx,c['tW']+.1,sw(.8,700,520),.04);add(fx,c['tW']+.95,sw(.8,560,640),.04);add(fx,c['tL'],bub(520,.06),.25);add(fx,c['tL'],noise(.08,900,4000,50),.18)
for f in(392,493.9,587.3,784):add(fx,c['tHero']-.05,tone(f,1.0,3.2,(1,.6,.45,.3,.2)),.030)
for f in(392,587.3):add(fx,c['tHero']-.25,tone(f,.18,9,(1,.6,.45,.3)),.035)
for t in np.arange(c['tH']+.1,c['t5']-.2,.23):add(fx,t,noise(.1,200,1200,26),.08)
# 4 thirsty, drop, sploop
fx+=mask(c['t5'],c['tD'])*bp(ns(I['DUR']+.1)[:n],3000,7000)*(.5+.5*np.sin(2*np.pi*9*tt))*.012
for t in(.35,.95,1.6):add(fx,c['t5']+t,noise(.3,250,1400,8)*np.minimum(1,q(.3)*12),.12)
for k,f in enumerate((784,988,1175,1568)):add(fx,c['tD']+.42+k*.07,tone(f,.7,5,(1,.3)),.04)
add(fx,c['tTouch']+.05,bub(700,.07),.22);add(fx,c['tN']-.04,bub(170,.24),.6);add(fx,c['tN'],noise(.2,300,3000,16),.25)
for t in np.arange(c['tN']+.3,c['tA'],.16):add(fx,t,bub(260+240*R.random(),.09),.10)
for t in(.35,.95,1.55):add(fx,c['tA']+t,sw(.3,240,520),.08);add(fx,c['tA']+t+.3,bub(330,.09),.16)
add(fx,c['tWe']-.02,thud(60,.35,9),.55);add(fx,c['tWe']+.02,sw(.3,500,1100),.07)
# 5 free
for t in np.arange(c['t6']+.1,c['tFr']-.15,.21):add(fx,t,bub(240+200*R.random(),.1),.14)
add(fx,c['tFr']-.02,bub(420,.12),.45)
for k,f in enumerate((523,659,784,1046)):add(fx,c['tFr']+k*.075,tone(f,.5,6,(1,.4,.2)),.045)
add(fx,c['tE']+.25,tone(1976,.8,5,(1,.4)),.035)
# 6 the ground
for k,t in enumerate((c['tGr']-.05,c['tGr']+.55,c['tGr']+1.1)):add(fx,t,thud(38,.6,5),.55+.15*k);add(fx,t,noise(.25,50,240,9),.45)
u=np.clip((tt-c['tGr'])/(c['tM']-c['tGr']),0,1);fx+=mask(c['tGr'],c['tM'])*bp(ns(I['DUR']+.1)[:n],35,160)*.16*u
add(fx,c['tM']+.25,thud(34,.9,3.6),1.0);add(fx,c['tM']+.25,noise(.35,60,500,8),.6)
# 7 vacuum: motor spins up
x=np.clip(tt-c['tV']+.12,0,None);f=np.minimum(1,x/.55);ph=2*np.pi*np.cumsum(70+150*f)/sr;mo=(np.sin(ph)+.6*np.sin(2*ph)+.45*np.sin(3*ph)+.3*np.sin(5*ph));fx+=(tt>c['tV']-.12)*(mo*.030+bp(ns(I['DUR']+.1)[:n],500,6000)*.085)*np.minimum(1,x/.4)
for t in np.arange(c['tVac']+.55,I['DUR']-.1,.13):add(fx,t,noise(.05,1500,5000,60),.22)
for x_ in(c['t1'],c['t5'],c['tB'],c['t6']):add(fx,x_-.15,wh(.3),.12)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
