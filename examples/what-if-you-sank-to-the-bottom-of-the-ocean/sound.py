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
room=bp(ns(I['DUR']+.1)[:n],80,400);uw=(tt>=c['t1']);fx+=room*np.where(uw,.02,.006)
lp=lambda y,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),y);sw=lambda d,a,b,p=1:np.sin(2*np.pi*np.cumsum(a+(b-a)*np.linspace(0,1,int(d*sr))**p)/sr)
bub=lambda f=500,d=.09:sw(d,f,f*2.1)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**.7
# 1 surface: waves and the leak
sea=bp(ns(I['DUR']+.1)[:n],300,2600)*(.55+.45*np.sin(2*np.pi*.33*tt))*(~uw);fx+=sea*.035;fx+=bp(ns(I['DUR']+.1)[:n],900,5200)*(~uw)*np.clip(tt/2,.3,1)*.035
for t in(.25,1.0,1.75):add(fx,t,sw(.32,150,95)*np.sin(np.pi*np.linspace(0,1,int(.32*sr)))**2,.07)
# under: splash, then bubbles
add(fx,c['t1']-.10,bp(ns(.9),250,5000)*np.exp(-q(.9)*5)*np.minimum(1,q(.9)*30),.32);add(fx,c['t1'],np.sin(2*np.pi*(85*q(1)-30*q(1)**2))*np.exp(-q(1)*4),.35)
for t in np.arange(c['t1']+.2,c['tP'],.43):
    for k in range(int(R.integers(1,4))):add(fx,t+.075*k+R.uniform(0,.15),bub(R.uniform(330,820)),.035)
# underwater music: slow, warm and muffled
b=.60;pr=[(110,(220,261.6,329.6)),(87.3,(174.6,220,261.6)),(98,(196,246.9,293.7)),(82.4,(164.8,207.7,246.9))];k=0
while True:
    t=.05+k*b/2
    if t>=c['tL']-.05:break
    r,ch=pr[(k//16)%4];quiet=.35 if c['tK']<=t<c['t3'] else 1
    if k%8 in(0,3,6):add(m,t,tone(r,.55,5),.13)
    if k%4==2:add(m,t,sum(tone(f*2,.6,6,(1,.18)) for f in ch),.020*quiet)
    if k%8==0:add(m,t,np.sin(2*np.pi*(48*q(.3)+3.2*(1-np.exp(-q(.3)*38))))*np.exp(-q(.3)*12),.30*quiet)
    if k%8==4:add(m,t,bp(ns(.16),600,3200)*np.exp(-q(.16)*28),.13*quiet)
    if k%2==0:add(m,t,bp(ns(.05),4500,10000)*np.exp(-q(.05)*90),.03*quiet)
    k+=1
# flashlight on, then it dies
add(fx,c['tFl']+.05,click(),.7);add(fx,c['tFl']+.05,tone(1320,.4,9,(1,.2)),.035)
for t in np.arange(c['tK']-.7,c['tK'],.103):add(fx,t,click(),.28);add(fx,t,bp(ns(.05),2000,6000)*np.exp(-q(.05)*60),.05)
add(fx,c['tK']-.03,sw(.45,420,70)*np.exp(-q(.45)*5),.10)
for t in np.arange(c['tK']+.12,c['T0']-.1,.21):add(fx,t,bp(ns(.06),500,1800)*np.exp(-q(.06)*70),.22)
# the light blinks, he blinks back
for t in np.arange(c['T0'],c['tFr']-.35,.92):add(fx,t,tone(784,.7,5,(1,.0,.25)),.05);add(fx,t+.11,tone(1175,.6,6,(1,.1)),.035)
for t in(c['tBk']-.42,c['tBk']-.02):add(fx,t,sw(.06,900,1500)*np.sin(np.pi*np.linspace(0,1,int(.06*sr))),.09)
d=(tt>=c['tN'])&(tt<c['tFr']);fx+=d*(np.sin(2*np.pi*49*tt)+.6*np.sin(2*np.pi*52*tt))*np.clip((tt-c['tN'])/.9,0,1)*.075
g_=lp(ns(.95),420)*2.4*np.exp(-q(.95)*3.2)+(np.sign(np.sin(2*np.pi*np.cumsum(78-22*q(.95)+6*np.sin(2*np.pi*27*q(.95)))/sr))*np.exp(-q(.95)*3.6))*.35
add(fx,c['tFr'],lp(g_,1400),.34);add(fx,c['tFr'],sum(tone(f,.8,4.5,(1,.6,.4,.2)) for f in(116.5,164.8,174.6)),.05);add(fx,c['tFr']+.02,click(),.5)
# the deepest fish
for t in np.arange(c['t3']+.3,c['tW'],.62):add(fx,t,bp(ns(.3),200,900)*np.sin(np.pi*np.linspace(0,1,int(.3*sr)))**2,.09)
for k,(a,e) in enumerate(((620,470),(560,390))):add(fx,c['tWo']+k*.24,sw(.2,a,e)*np.sin(np.pi*np.linspace(0,1,int(.2*sr))),.06)
# falling, landing
L_=c['land']-c['t4'];add(fx,c['t4'],sw(L_,760,240)*np.minimum(1,q(L_)*12)*np.minimum(1,(L_-q(L_))*12+.02),.035)
add(fx,c['land'],np.sin(2*np.pi*(72*q(.6)-40*q(.6)**2))*np.exp(-q(.6)*7),.55);add(fx,c['land'],bp(ns(.9),150,1500)*np.exp(-q(.9)*4),.14)
# proud moment, then silence and the bag
for k,f in enumerate((261.6,329.6,392,523.3)):add(fx,c['tP']+.05+k*.09,tone(f,1.3,2.6,(1,.35,.12)),.045)
add(fx,c['tL']+.05,sw(.5,330,150)*np.exp(-q(.5)*4),.06)
for t in np.r_[c['tE']+np.array([0,.05,.09,.16,.21,.30,.34,.45,.60,.66]),c['tBag']+np.array([.62,.68,.80,.86])]:add(fx,t,bp(ns(.05),2500,11000)*np.exp(-q(.05)*R.uniform(50,110)),R.uniform(.12,.26))
add(fx,c['tE'],click(),.5)
for k,f in enumerate((196,146.8)):add(fx,c['tBag']+.44+k*.26,tone(f,.55,5,(1,.6,.4,.2)),.085)
for x in(c['t2'],c['t3'],c['t4']):add(fx,x-.15,lp(wh(.35),1400),.22)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
