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
room=bp(ns(I['DUR']+.1)[:n],80,400);fx+=room*.012
for t in np.arange(0,c['t1'],.5):add(fx,t,click(),.10)
b=.5;pr=[(110,(261.6,329.6,440)),(87.3,(220,261.6,349.2)),(98,(246.9,293.7,392)),(82.4,(207.7,246.9,329.6))]
for k in range(int(I['DUR']/b*2)):
    t=k*b/2+c['t1'] if True else 0
    if t>=c['t3']-.05:break
    r,ch=pr[(k//16)%4]
    if k%8 in(0,3,6):add(m,t,tone(r,.45,6),.13)
    if k%4==2:add(m,t,sum(tone(f,.35,10,(1,.25)) for f in ch),.028)
    if k%8==0:add(m,t,np.sin(2*np.pi*(48*q(.3)+3.2*(1-np.exp(-q(.3)*38))))*np.exp(-q(.3)*12),.30)
    if k%8==4:add(m,t,bp(ns(.16),700,5000)*np.exp(-q(.16)*28),.16)
    if k%2==0:add(m,t+.0,bp(ns(.05),6000,14000)*np.exp(-q(.05)*90),.05)
for t in np.arange(c['t1']+.25,c['tS']-.1,.185):add(fx,t,bp(ns(.13),1200,4200)*np.sin(np.pi*np.linspace(0,1,int(.13*sr))),.05)
hum=(tt>c['t1'])&(tt<c['tS']);fx+=hum*(np.sin(2*np.pi*60*tt)+.5*np.sin(2*np.pi*120*tt))*.012
for t in(.25,.5,.62,1.4,1.55,2.3):add(fx,c['tS']+t,np.sin(2*np.pi*(2900*q(.12)+2600*q(.12)**2))*np.sin(np.pi*np.linspace(0,1,int(.12*sr))),.022)
for t in np.arange(c['t2']+.3,c['tU']-.1,.62):add(fx,t,bp(ns(.12),150,900)*np.exp(-q(.12)*24),.13)
add(fx,c['tU']+.42,click(),.5);add(fx,c['tU']+.42,tone(880,.5,7,(1,.3)),.04)
d=(tt>=c['t3'])&(tt<c['tC']);ph=np.clip((tt-c['t3'])/(c['tC']-c['t3']),0,1);fx+=d*(np.sin(2*np.pi*55*tt)+.6*np.sin(2*np.pi*58.3*tt)+.35*np.sin(2*np.pi*(220+18*ph)*tt))*(.02+.055*ph);add(fx,c['t3'],np.sin(2*np.pi*(70*q(1.4)-18*q(1.4)**2))*np.exp(-q(1.4)*3),.35)
for k,t in enumerate(np.arange(c['tA'],c['tC']-.1,.8)):
    for o,g in((0,.4),(.16,.28)):add(fx,t+o,np.sin(2*np.pi*(62*q(.2)-60*q(.2)**2))*np.exp(-q(.2)*18),g)
add(fx,c['tC'],click(),.8);add(fx,c['tC']+.02,click(),.4)
for k,f in enumerate((196,185,174.6)):add(fx,c['tC']+.62+k*.22,tone(f,.45,5,(1,.7,.5,.3,.2)),.075)
for x in(c['t1'],c['tS'],c['t2']):add(fx,x-.15,wh(.3),.12)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
