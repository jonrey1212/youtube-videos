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
# music: dry plucked groove; half speed after the friends leave; a warm bloom on the dogs
b=.5;pr=[(130.8,(329.6,392,493.9)),(110,(329.6,392,440)),(87.3,(261.6,349.2,440)),(98,(293.7,349.2,392))]
for k in range(int(I['DUR']/b*2)):
    t=k*b/2+c['t1']
    if t>=c['tR']-.35:break
    sad=c['tP']<=t<c['tB'];morn=t>=c['tB'];r,ch=pr[(k//8)%4]
    if t>=c['tL']:
        if k%4==0:add(m,t,pluck(ch[(k//4)%3]*2,.8,3),.10)
        continue
    if sad:
        if k%8==0:add(m,t,sum(tone(f*.94,1.6,2,(1,.3)) for f in(220,261.6,329.6)),.035)
        continue
    if k%8 in(0,3,6):add(m,t,tone(r,.42,7),.13)
    if k%4==2:add(m,t,sum(pluck(f,.4,9) for f in ch),.055)
    if k%8==0:add(m,t,thud(48,.3,12),.30)
    if k%8==4:add(m,t,noise(.14,700,5000,30),.13 if not morn else .07)
    if k%2==0:add(m,t,noise(.05,6000,14000,90),.045)
# 1 bathroom: clip clip, throw, bin
for t in(.22,.5,.78):add(fx,t,click(),.34);add(fx,t+.05,click(),.22)
add(fx,.95,wh(.45),.16);add(fx,1.53,tone(620,.5,9,(1,.7,.5,.4)),.10);add(fx,1.53,noise(.2,600,4000,20),.30)
# 2 stage: one lonely cricket, then a bad chord
for x in(.05,.35):
    for y in range(4):add(fx,c['tNoth']+x+y*.035,sw(.03,4300,4400),.05)
for x,f in enumerate((82.4,123.5,164.8,207.7,246.9,349.2)):add(fx,c['tG']+.55+x*.022,pluck(f,1.0,2.6),.15);add(fx,c['tG']+1.15+x*.018,pluck(f*1.06,.7,4),.12)
add(fx,c['tG']+.02,sw(.35,2100,2600),.022)
# 3 park: birds, nails out, ruler, soda, texting
for t in(.25,.45,1.3,1.42,2.5,3.7):add(fx,c['t2']+t,sw(.11,2900,3700),.022)
add(fx,c['t2']+.05,sw(.22,500,1300),.10);add(fx,c['tI']+.12,tone(1180,.2,22),.07)
for t in np.arange(c['tS']+.12,c['tX']-.1,.092):add(fx,t,noise(.035,2500,9000,110),.20)
for t in np.arange(c['tX']+.05,c['t3']-.12,.143):add(fx,t,click(),.34)
for t in(.35,.75,1.1):add(fx,c['tX']+t,tone(310,.13,14,(1,.6,.4)),.05)
# 4 subway: rumble, rail joints, nails grow and curl
e_=mask(c['t3'],c['tD']);fx+=e_*bp(ns(I['DUR']+.1)[:n],50,260)*.055
for t in np.arange(c['t3']+.3,c['tD']-.1,.64):add(fx,t,thud(85,.12,30),.24);add(fx,t+.13,thud(80,.12,30),.18)
add(fx,c['t3']+.05,sw(.5,260,1500),.08);add(fx,c['tC']+.55,sw(1.0,900,240),.075)
for k in range(9):add(fx,c['tC']+.55+k*.1,noise(.05,900,2600,60),.10)
# 5 door: rattle, creak
for t in np.arange(c['tD']+.1,c['tDoor']-.3,.17):add(fx,t,thud(140,.1,34),.24);add(fx,t,click(),.13)
cr=q(.8);add(fx,c['tDoor']-.35,np.sign(np.sin(2*np.pi*(95*cr+60*cr**2)))*np.sin(2*np.pi*620*cr)*np.sin(np.pi*cr/.8),.028)
# 6 party: horn, then balloons
hn=q(.55);add(fx,c['t4']+.12,np.tanh(3*np.sin(2*np.pi*(330*hn+5*np.sin(2*np.pi*22*hn)/22)))*np.minimum(1,hn*40)*np.minimum(1,(.55-hn)*12),.045)
add(fx,c['tF']-1.8,sw(.35,400,1400),.08)
for k in range(6):add(fx,c['tP']+k*.085,noise(.1,500,9000,55),.55)
# 7 rain
fx+=mask(c['tJ'],c['tB'])*bp(ns(I['DUR']+.1)[:n],1500,9000)*.030;add(fx,c['tJ']+.05,thud(60,.7,5),.28)
# 8 morning: birds, door, music box
for t in(.3,.48,1.2,1.32,1.44,2.4):add(fx,c['tB']+t,sw(.1,3000,3900),.024)
add(fx,c['tB']+.12,thud(120,.12,30),.2);add(fx,c['tH']+.05,tone(1046,.6,6,(1,.3)),.05);add(fx,c['tL']+.05,tone(784,.9,4,(1,.25)),.045);add(fx,c['tDogs']-1.9,tone(988,.9,4,(1,.25)),.045)
# 9 dogs: sting, barks, scratching, panting
R0=c['tR'];add(fx,R0-.30,wh(.35),.16)
for f in(261.6,329.6,392,523.3):add(m,R0+.02,tone(f,2.3,1.5,(1,.35,.15)),.045)
add(m,R0+.02,thud(48,.5,8),.35)
def bark(f,d=.15):
    x=q(d);p=2*np.pi*np.cumsum(f*(1+.55*np.sin(np.pi*x/d)))/sr;y=sum(np.sin(p*h)/h**.7 for h in range(1,9))+.5*ns(d);return bp(y,300,2600)*np.sin(np.pi*x/d)**.6
for t,f,g_ in((.12,260,.13),(.95,420,.07),(1.13,420,.07),(1.5,210,.08),(1.72,330,.07),(1.95,260,.09)):add(fx,R0+t,bark(f),g_)
for t in np.arange(R0+.05,I['DUR']-.1,.157):add(fx,t,noise(.09,1500,6000,30),.10)
for t in np.arange(R0+.05,I['DUR']-.1,.242):add(fx,t,thud(95,.07,45),.16)
for x in(c['t1'],c['tG'],c['t2'],c['t3'],c['tD'],c['t4'],c['tJ'],c['tB']):add(fx,x-.15,wh(.3),.12)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
