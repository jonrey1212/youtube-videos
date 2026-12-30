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
# music: sneaky low pizzicato, thins out as we go deeper
b=.5;pr=[(110,(261.6,329.6,440)),(103.8,(261.6,311.1,415.3)),(98,(246.9,293.7,392)),(82.4,(207.7,246.9,329.6))]
for k in range(int(I['DUR']/b*2)):
    t=k*b/2+c['t1']
    if t>=c['tH']-.3:break
    r,ch=pr[(k//8)%4];ins=t>=c['t4']
    if k%8 in(0,3,6):add(m,t,pluck(r,.5,6) if not ins else tone(r/1,.4,7),.20 if not ins else .12)
    if k%4==2:add(m,t,sum(pluck(f,.35,10) for f in ch),.05)
    if k%8==0:add(m,t,thud(48,.3,12),.30)
    if k%8==4 and not c['t5']<=t<c['tN']:add(m,t,noise(.14,700,5000,30),.11)
    if k%2==0:add(m,t,noise(.05,6000,14000,90),.035)
bed=lambda a_,b_,l,h,g:mask(a_,b_)*bp(ns(I['DUR']+.1)[:n],l,h)*g
def blub(f=300,d=.09):return np.sin(2*np.pi*(f*q(d)+f*4*q(d)**2))*np.sin(np.pi*q(d)/d)
def squish(d=.28):
    x=q(d);y=np.zeros(len(x))
    for k in range(9):
        z=blub(180+R.random()*420,.05);i=int(R.random()*(d-.06)*sr);y[i:i+len(z)]+=z
    return y*.5+noise(d,250,1600,9)*.5
# 1 sea, seagulls, the whale comes up
fx+=bed(0,c['t1'],300,2500,.028)
for t in(.1,.32):add(fx,t,sw(.18,1500,1050),.03)
add(fx,.35,wh(.9),.40);add(fx,.4,sw(1.1,60,105),.30);add(fx,1.75,thud(55,.5,6),.6);add(fx,1.75,noise(.4,300,5000,9),.30)
# 2 stuck
fx+=bed(c['t1'],c['t2'],80,500,.03)
for t in np.arange(c['t1']+.1,c['t2']-.1,.21):add(fx,t,blub(260+80*R.random()),.10)
add(fx,c['t1']+.85,sw(.5,170,110),.16)
# 3 lecture: pointer taps, chalk
for t in(.3,.62):add(fx,c['t2']+t,tone(900,.08,50),.12);add(fx,c['t2']+t,click(),.25)
add(fx,c['tFi']+.72,tone(1180,.3,14),.06)
# 4 sperm whale: clicks and a very low moan
fx+=bed(c['t3'],c['t4'],60,420,.035);add(fx,c['t3']+.1,sw(1.7,95,58),.26)
for t in np.arange(c['tSo']+.05,c['tG']-.3,.19):add(fx,t,click(),.22)
add(fx,c['tG']-.12,wh(.55),.30);add(fx,c['tG']+.38,thud(46,.6,5),.7);add(fx,c['tG']+.38,squish(.3),.25)
# 5 throat: heartbeat, drips, squish
for t in np.arange(c['t4']+.15,c['t5']-.2,.86):add(fx,t,thud(52,.22,15),.40);add(fx,t+.2,thud(48,.2,17),.28)
for t in np.arange(c['t4']+.4,c['t5']-.2,.47):add(fx,t,blub(900+300*R.random(),.05),.05)
add(fx,c['tDark']-.05,click(),.6)
for x in(-.03,.42,.86):add(fx,c['tSq']+x,squish(),.22)
# 6 stomach: fall, splash, bubbling, gurgle, sign
add(fx,c['t5']+.02,sw(.4,1300,380),.10);add(fx,c['t5']+.42,noise(.45,300,6000,8),.42);add(fx,c['t5']+.42,thud(70,.3,12),.4)
fx+=bed(c['t5'],c['t6'],70,350,.025)
for t in np.arange(c['t5']+.9,c['t6']-.1,.27):add(fx,t,blub(200+220*R.random(),.1),.07)
add(fx,c['tN']+.5,tone(1318,.4,9,(1,.3)),.05);add(fx,c['tT']+.05,wh(.25),.14);add(fx,c['tT']+.24,tone(520,.25,16,(1,.6,.5)),.10)
gl=q(.9);add(fx,c['tFour']+.35,np.sin(2*np.pi*(85*gl+6*np.sin(2*np.pi*5*gl)))*np.sin(np.pi*gl/.9)*(.6+.4*np.sin(2*np.pi*13*gl)),.16)
# 7 the squid: steps, record-player warmth, a sip
fx+=bed(c['t6'],c['tH'],900,4000,.006)
for t in np.arange(c['t6']+.1,c['t6']+.9,.2):add(fx,t,thud(110,.08,40),.2)
add(fx,c['tMeet']+.05,tone(784,.35,9,(1,.3)),.05);add(fx,c['tM']+.5,squish(.2),.05);add(fx,c['tM']+1.15,bp(ns(.35),1800,5000)*np.linspace(0,1,int(.35*sr))**2,.05)
add(fx,c['tP']+.02,sw(.22,300,900),.12)
# 9 the exit: everything drops, one rumble, one trombone
add(fx,c['tH']-.22,wh(.3),.18);x=tt-c['tH'];fx+=(x>=0)*np.sin(2*np.pi*46*tt)*(.5+.5*np.sin(2*np.pi*4.2/2/np.pi*tt*np.pi))*.07
add(fx,c['tH']+.02,thud(44,.8,4),.5)
for k,f in enumerate((196,185,174.6)):add(fx,c['tHad']+.52+k*.2,tone(f,.42,5,(1,.7,.5,.3,.2)),.075)
rp=q(.5);add(fx,c['tHad']+1.02,np.tanh(4*np.sin(2*np.pi*(70*rp+18*rp**2)))*(.5+.5*np.sign(np.sin(2*np.pi*31*rp)))*np.exp(-rp*5),.05)
for x in(c['t2'],c['t3'],c['t6']):add(fx,x-.15,wh(.3),.12)
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+6*en);y=v+m*dk*.8+fx*(.45+.55*dk)*.85;y*=1.35;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');f=int(.05*sr);y[-f:]*=np.linspace(1,0,f);sf.write(N+'_mix.wav',np.stack([y,y],1),sr)
