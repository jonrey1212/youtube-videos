from tl import *
from scene import STOP,END0
from scipy.signal import butter,sosfilt
sr=48000;n=int(DUR*sr);T=np.arange(n)/sr;R=np.random.default_rng(1)
from scipy.signal import resample_poly
vo=np.zeros(n)
for s,a in zip(ST,A):
    a=resample_poly(a,2,1);i=int(s*sr);vo[i:i+len(a)]+=a[:n-i]
# voice.py already cleans and levels the voice: never distort it here
from script import BREATHS,gap
if BREATHS:
    from voice import breath
    for q,(s0,g) in enumerate(zip(ST,gap)):
        if q and g>=.3:
            b=resample_poly(breath(24000,q,min(.32,g-.02)),2,1);i=int((s0-.01)*sr)-len(b);vo[i:i+len(b)]+=b
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
sfx=np.zeros(n);mus=np.zeros(n)
def add(b,t,x,g=1):
    i=int(t*sr);j=min(n,i+len(x))
    if j>i>=0:b[i:j]+=x[:j-i]*g
ns=R.standard_normal(n)
A1,A2=ST[1]-.05,ST[4]-.05
e=np.clip((T-STOP)*3,0,1)*np.clip((A2-T)*8,0,1);g=.55+.45*np.clip((T-ST[3]+.1)*4,0,1)
sfx+=(bp(ns,220,900)*.24+bp(ns,900,4000)*.17*g)*e*g
wv=np.exp(-((T-wt_(2,'ocean')-.35)/.45)**2);sfx+=bp(R.standard_normal(n),60,700)*.6*wv
w2=np.clip((T-ST[5])/1.2,0,1)*np.clip((ST[6]-T)*5,0,1);sfx+=bp(R.standard_normal(n),80,900)*.32*w2*(1+.4*np.sin(T*5))
def whoosh(d=.35,up=1):
    t=np.arange(int(d*sr))/sr;x=R.standard_normal(len(t));e=np.sin(np.pi*t/d)**2;return bp(x,500,3500)*e
def boom(f0=110,d=.9):
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(38*t+(f0-38)*(1-np.exp(-t*14))/14))*np.exp(-t*4.5)
def pop(f=620):
    t=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*32)
def bell(f,d=1.6):
    t=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.5+k*1.6))/k for k in(1,2.01,3.02))
for i in(3,4,6,7,8):add(sfx,ST[i]-.22,whoosh(),.3)
add(sfx,STOP,boom(190,.9),.9);add(sfx,STOP,bp(R.standard_normal(9000),300,5000)*np.exp(-np.arange(9000)/1500),.5)
for w in('cars','houses'):add(sfx,wt_(2,w)-.1,whoosh(.3),.4);add(sfx,wt_(2,w)+.05,boom(140,.4),.5)
for k in range(8):add(sfx,ST[3]+.7+k*.2,boom(120,.5),.4)
for t,fq in((ST[4]+.6,640),(ST[6]+1.02,560),(ST[7]+.02,700)):add(sfx,t,pop(fq),.35)
for k in range(12):add(sfx,ST[7]+k*(END0-ST[7])/12,pop(1100),.12)
add(sfx,ST[4]+.1,bell(1046),.08);add(sfx,wt_(7,'dark')-.5,bell(330,2.2),.14);add(sfx,DUR-.4,whoosh(.38),.2)
# music: 120 bpm A minor pulse
beat=.5;ch=[(55,(220,261.6,329.6)),(43.65,(174.6,220,261.6)),(65.4,(196,261.6,329.6)),(49,(196,246.9,293.7))]
def kick():
    t=np.arange(int(.28*sr))/sr;return np.sin(2*np.pi*(48*t+110*(1-np.exp(-t*35))/35))*np.exp(-t*13)
def pl(f,d,b):
    t=np.arange(int(d*sr))/sr;x=sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*b*k) for k in range(1,6));return x*np.exp(-t*7)*np.minimum(1,t*300)
for k in range(int(DUR/beat*2)):
    t=k*beat/2
    if STOP-.02<t<ST[1]-.05 or ST[4]-.05<t<ST[5]-.1:continue
    root,tr=ch[int(t//2)%4];lift=1 if t<ST[1] else 1.25
    add(mus,t,pl(root*2,.24,6),.2*lift);add(mus,t,pl(tr[k%3]*(2 if k%4==3 else 1)*(1 if t<ST[1] else 2),.25,9),.085*lift)
    if k%2==0 and t>.2:add(mus,t,kick(),.36)
    if ST[1]<t<ST[7] and k%2:add(mus,t,bp(R.standard_normal(2400),6000,14000)*np.exp(-np.arange(2400)/500),.12)
def pad(t0,t1,fs,g):
    m=(T>=t0)&(T<t1);t=T[m]-t0;D=t1-t0;e=np.clip(t/.5,0,1)*np.clip((D-t)/.4,0,1)
    mus[m]+=g*e*sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.7*t+i)) for i,f in enumerate(fs))
pad(ST[4],ST[5],(220,329.6,493.9,659.3),.05);pad(ST[7],END0,(174.6,261.6,392,523.3),.03)
env=np.convolve(abs(vo),np.ones(4800)/4800,'same');duck=1/(1+7*env)
mix=vo+sfx*.45*(.55+.45*duck)+mus*.6*duck
mix*=.89/max(.89,abs(mix).max())
f=int(.008*sr);mix[:f]*=np.linspace(0,1,f);mix[-f:]*=np.linspace(1,0,f)
sf.write('mix.wav',np.stack([mix,mix],1),sr)
r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);print('voice',r(vo),'sfx+mus',r(sfx*.45*duck+mus*.6*duck))
