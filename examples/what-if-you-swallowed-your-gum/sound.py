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
# music: bouncy toy bass, panics, plods, then a factory march and a beach strum
b=.5;pr=[(130.8,(329.6,392,523.3)),(116.5,(293.7,349.2,466.2)),(110,(261.6,329.6,440)),(98,(246.9,293.7,392))]
for k in range(int(I['DUR']/b*2)):
    t=k*b/2+c['t1']
    if t>=c['t9']-.35:break
    r,ch=pr[(k//8)%4];quiet=c['tW']<=t<c['t5'] or c['tF']<=t<c['t8']
    if quiet:
        if k%8==0:add(m,t,sum(tone(f*.5,1.5,2,(1,.3)) for f in ch),.03)
        continue
    if k%8 in(0,3,6):add(m,t,tone(r,.38,8),.14)
    if k%8 in(2,5):add(m,t,pluck(ch[k//2%3]*2,.4,8),.07)
    if k%4==2:add(m,t,sum(pluck(f,.3,11) for f in ch),.045)
    if k%8==0:add(m,t,thud(48,.3,12),.30)
    if k%8==4:add(m,t,noise(.14,700,5000,30),.12)
    if k%2==0:add(m,t,noise(.05,6000,14000,90),.04)
bed=lambda a_,b_,l,h,g:mask(a_,b_)*bp(ns(I['DUR']+.1)[:n],l,h)*g
bub=lambda f=300,d=.09:np.sin(2*np.pi*(f*q(d)+f*4*q(d)**2))*np.sin(np.pi*q(d)/d)
# 1 bubble squeak, gulp
add(fx,.05,sw(.52,380,900),.05);add(fx,.62,noise(.06,900,9000,70),.35);add(fx,.95,bub(140,.16),.5);add(fx,1.12,thud(75,.16,20),.35)
# 2 tent: crickets, a spooky slide, "seven"
for x in np.arange(c['t1']+.1,c['t2']-.2,.62):
    for y in range(3):add(fx,x+y*.05,sw(.035,4200,4300),.022)
add(fx,c['tS7']+.12,sum(tone(f,1.2,3,(1,.5,.3)) for f in(155.6,185,220)),.045);add(fx,c['tS7']+.12,thud(46,.6,6),.45)
# 3 elevator: hum, alarm, button mashing
fx+=mask(c['t2'],c['t3'])*(np.sin(2*np.pi*58*tt)+.4*np.sin(2*np.pi*116*tt))*.016;add(fx,c['t2']+.08,tone(880,.5,6,(1,.3)),.06)
for x in np.arange(c['tP']+.02,c['t3']-.2,.35):add(fx,x,tone(740,.15,6,(1,.6,.5,.3)),.055);add(fx,x+.17,tone(587,.15,6,(1,.6,.5,.3)),.055)
for x in np.arange(c['tP'],c['t3']-.1,.075):add(fx,x,click(),.24)
# 4 calendar: seven strokes
for i_ in range(7):add(fx,c['tC']+i_*.2,sw(.08,1100,1900),.06);add(fx,c['tC']+i_*.2,noise(.1,1800,7000,24),.24)
add(fx,c['tC']+1.5,tone(196,.4,6,(1,.6,.4)),.06)
# 5 street, brother's boots, truck door
fx+=bed(c['t4'],c['t5'],150,1200,.012)
for t in(.2,.33,1.9):add(fx,c['t4']+t,sw(.1,2900,3700),.02)
for x in np.arange(c['tG']+.1,c['tW']-.1,.35):add(fx,x,thud(80,.1,30),.24);add(fx,x+.02,noise(.05,300,1500,50),.10)
add(fx,c['tW']+.12,noise(.5,120,900,8),.30);add(fx,c['tW']+.12,thud(58,.4,8),.5)
# 6 factory: conveyor, stamp, shrug, whistle
fx+=bed(c['t5'],c['t7'],90,500,.03)
for x in np.arange(c['t5']+.05,c['t7']-.1,.25):add(fx,x,noise(.06,500,2200,60),.13)
add(fx,c['t5']+.05,wh(.4),.14)
for x in(0,.17):add(fx,c['tCant']+x,tone(147,.15,5,(1,.8,.7,.5)),.075)
add(fx,c['tShrug']-.08,sw(.3,320,640),.09)
for k,f in enumerate((523,659,784,659,784,1046)):add(fx,c['t6']+.2+k*.17,tone(f,.16,9,(1,.12)),.045)
add(fx,c['tTwo']+.05,tone(1318,.6,6,(1,.4)),.07)
# 7 empty apartment: room echo, dialing
add(fx,c['t7']+.02,thud(90,.2,16),.2);add(fx,c['t7']+.22,thud(90,.16,18),.10);add(fx,c['tF']+.75,tone(207,.5,5,(1,.6,.4,.2)),.06)
for k,f in enumerate((697,770,852)):add(fx,c['t8']+.05+k*.12,(np.sin(2*np.pi*f*q(.08))+np.sin(2*np.pi*1336*q(.08))),.035)
add(fx,c['t8']+.62,(np.sin(2*np.pi*440*q(.38))+np.sin(2*np.pi*480*q(.38))),.03)
# 8 beach: waves, lazy strum, a sip
fx+=(tt>=c['t9'])*bp(ns(I['DUR']+.1)[:n],300,3500)*(.6+.4*np.sin(2*np.pi*.45*tt))*.034
for a_,ch in((0,(196,246.9,293.7,392)),(.62,(261.6,329.6,392,523.3)),(1.24,(196,246.9,293.7,392)),(1.7,(261.6,329.6,392,523.3))):
    for k,f in enumerate(ch):add(m,c['t9']+.04+a_+k*.022,pluck(f,.9,3),.13)
add(fx,c['tCouch']+.62,bp(ns(.4),1500,5000)*np.linspace(0,1,int(.4*sr))**2,.07);add(fx,c['tCouch']+.05,thud(52,.4,8),.4)
for x in(c['t2'],c['t3'],c['t4'],c['t7'],c['t9']):add(fx,x-.15,wh(.3),.13)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
