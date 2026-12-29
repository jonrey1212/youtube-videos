"""python3 sound.py voice -> voice_mix.wav. Score: lonely piano and a heartbeat, one second of silence before "Fuck that", then drums and strings that build to the sunrise."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;n=int(I['DUR']*sr);a,s0=sf.read(N+'.wav');a=a.mean(1) if a.ndim>1 else a;a=resample_poly(a,sr,s0);R=np.random.default_rng(4);tt=np.arange(n)/sr
bp=lambda y,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),y);lp=lambda y,h:sosfilt(butter(2,h,'low',fs=sr,output='sos'),y)
v=np.zeros(n);a=sosfiltfilt(butter(2,70,'high',fs=sr,output='sos'),a);a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.15;i=int(.12*sr);m_=min(len(a),n-i);v[i:i+m_]=a[:m_]
fx=np.zeros(n);dry=np.zeros(n);wet=np.zeros(n)
def add(b,t,y,g=1):
    i=int(t*sr);
    if i<0:y=y[-i:];i=0
    j=min(n,i+len(y))
    if i<j:b[i:j]+=y[:j-i]*g
q=lambda d:np.arange(int(d*sr))/sr;ns=lambda d:R.standard_normal(int(d*sr));M=lambda k:440*2**((k-69)/12)
def piano(k,d=3.2,br=1.):
    f=M(k);t=q(d);y=sum((br**x)*.62**x*np.sin(2*np.pi*f*(x+1)*np.sqrt(1+.0004*(x+1)**2)*t+x)*np.exp(-t*(1.0+.55*x+f/900)) for x in range(8));y*=np.minimum(1,t*350);y+=bp(ns(d),300,1500)*np.exp(-t*90)*.10;return y*np.minimum(1,(d-t)*8)
def strings(ks,d,at=.8,rel=.8,cut=1800):
    t=q(d);y=np.zeros(len(t))
    for k in ks:
        for dt in(-.07,.0,.06):
            f=M(k+dt);p=2*np.pi*f*t+.5*np.sin(2*np.pi*5.1*t+k)*.35+R.random()*6;y+=sum(np.sin(p*h)/h for h in range(1,9) if f*h<9000)
    return lp(y,cut)*np.clip(t/at,0,1)**1.3*np.clip((d-t)/rel,0,1)/len(ks)/3
kick=lambda:np.sin(2*np.pi*(46*q(.42)+4.2*(1-np.exp(-q(.42)*34))))*np.exp(-q(.42)*8.5);
tom=lambda f=70:np.sin(2*np.pi*(f*q(.6)+3.5*(1-np.exp(-q(.6)*22))))*np.exp(-q(.6)*6.5)+bp(ns(.6),200,1800)*np.exp(-q(.6)*26)*.25
clap=lambda:sum(np.r_[np.zeros(int(o*sr)),bp(ns(.3),900,6500)*np.exp(-q(.3)*24)][:int(.3*sr)] for o in(0,.011,.023))*.6
hat=lambda:bp(ns(.05),7000,15000)*np.exp(-q(.05)*85)
boom=lambda:np.sin(2*np.pi*(34*q(2.2)+7*(1-np.exp(-q(2.2)*9))))*np.exp(-q(2.2)*2.0)+lp(ns(2.2),240)*np.exp(-q(2.2)*4)*.7
wh=lambda d:bp(ns(d),350,3500)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**2
def rise(d):x=np.linspace(0,1,int(d*sr));return bp(ns(d),900,9000)*x**3
# ---- part one: the piano alone (A minor), a slow heartbeat underneath
F0=c['tF']-.95;CH=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))];bar=2.7;mel=[(76,72),(77,72),(76,67),(74,71)]
k=0;t=.05
while t<F0-.6:
    b,ch=CH[k%4];d=min(3.6,F0-t+.05);add(wet,t,piano(b,d),.10)
    for i_,x in enumerate(ch):add(wet,t+.02+i_*.34,piano(x,min(3,max(.3,F0-t-.4))),.052)
    for i_,x in enumerate(mel[k%4]):
        if t+1.35+.67*i_<F0-.3:add(wet,t+1.35+.67*i_,piano(x,2.4),.045)
    if t>c['t2']-1:add(wet,t,strings([b+12,ch[1]],min(bar+.6,F0-t),1.0,.5,900),.045)
    t+=bar;k+=1
for t in np.arange(c['t3'],F0-.5,.86 ):
    for o,g in((0,.34),(.19,.22)):add(fx,t+o,np.sin(2*np.pi*(58*q(.24)-50*q(.24)**2))*np.exp(-q(.24)*16),g)
cut=int(F0*sr);wet[cut:]=0;f=int(.12*sr);wet[cut-f:cut]*=np.linspace(1,0,f)
# ---- part two: silence, then it goes. 96 bpm locked to the word "start"
add(fx,c['tF']-.02,boom(),.62);add(fx,c['tJ']-.25,rise(max(.3,c['t4']-c['tJ']+.25)),.10);add(fx,c['t4'],boom(),.32)
B=.625;G0=c['t5'];end=I['DUR']
for j,(b,ch) in enumerate(((41,(53,57,60)),(43,(55,59,62)))):   # storm: held strings and slow drums
    w=(c['t5']-c['t4'])/2;add(wet,c['t4']+j*w,strings([b,b+12,*ch],w+.5,.5,.5,1500),.10)
for j,t in enumerate(np.arange(c['t4'],c['t5']-.15,B)):add(fx,t,tom(62 if j%2 else 52),.20+.03*j)
add(fx,c['t5']-1.1,rise(1.1),.13);add(fx,c['t5'],boom(),.42)
UP=[(45,(57,60,64,69)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67))]
low=(c['t6'],c['tE']);t=G0;k=0
while t<end:
    b,ch=UP[(k//8)%4] if t<c['tE'] else [(41,(57,60,65,72)),(43,(59,62,67,74)),(48,(60,64,67,76)),(48,(60,64,67,76))][min(3,int((t-c['tE'])/(B*2)))]
    dark=low[0]<=t<low[1]-.02;g=1.25 if t>=c['tE'] else .7+.3*min(1,(t-G0)/5)
    last=t>c['tW']+1.3
    if dark:
        if k%8==0:add(wet,t,piano(b,3),.10)
        if k%2==0:add(wet,t,piano(ch[(k//2)%4]+12,2.2),.045)
        if k%4==0:
            for o,gg in((0,.30),(.19,.2)):add(fx,t+o,np.sin(2*np.pi*(58*q(.24)-50*q(.24)**2))*np.exp(-q(.24)*16),gg)
    elif not last:
        if k%4==0:add(dry,t,kick(),.34*g)
        if k%8==6:add(dry,t,kick(),.22*g)
        if k%8==4:add(dry,t,clap(),.085*g);add(wet,t,clap(),.03*g)
        add(dry,t,hat(),(.030 if k%2 else .045)*g)
        add(dry,t,np.sign(np.sin(2*np.pi*M(b)*q(.15)))*np.exp(-q(.15)*9)*.0+lp(np.sin(2*np.pi*M(b)*q(.15))+.4*np.sin(4*np.pi*M(b)*q(.15)),700)*np.exp(-q(.15)*7),.13*g)
        add(wet,t,piano(ch[k%4]+12,1.2,1.1),.034*g)
    if k%8==0 and not dark and t<c['tE']-.1:
        d=min(B*2+.0,low[0]-t if t<low[0] else 9);d=max(.4,min(B*4*.5+.5,d+.2));add(wet,t,strings([b,b+12,*ch],d,.12,.35,2600),.10*g)
    t+=B/4;k+=1
for j,t in enumerate(np.arange(c['tE'],end,B*2)):   # sunrise: wide major strings, high line on top
    b,ch=[(41,(53,57,60,65,72)),(43,(55,59,62,67,74)),(48,(55,60,64,72,76)),(48,(60,64,67,76,79))][min(3,j)];d=min(B*2+.6,end-t) if j<2 else end-t
    if j>2:break
    add(wet,t,strings([b,b+12,*ch],d,.10,.7,3600),.17);add(wet,t,piano(ch[-1],3),.07)
add(fx,c['tE']-1.0,rise(1.0),.12);add(fx,c['tE'],boom(),.45);add(fx,c['tW'],boom(),.40)
# ---- sounds in the scenes
rn=bp(ns(I['DUR']+.1)[:n],900,7000);env=lambda x,y,f_=.05:np.clip((tt-x)/f_+.0,0,1)*np.clip((y-tt)/f_,0,1)
fx+=rn*(.016*env(-1,c['t1'])+.028*env(c["t4"],c['t5'],.1)*np.where(tt>c['tHe'],np.clip(1-(tt-c['tHe'])*.9,.15,1),1)+.013*env(c['t6'],c['tE'])+.004*env(c['tNo']-6,c['tF']))
fx+=np.sin(2*np.pi*60*tt)*.010*env(c['t1'],c['t2'])
th=lambda:bp(ns(.05),1500,7000)*np.exp(-q(.05)*110)
for t in np.arange(c['t1']+.12,c['t2']-.1,1/2.6):add(fx,t,th(),.10)
for o in(0,.12):add(fx,c['t2']+.40+o*1.8,bp(ns(.09),200,1600)*np.exp(-q(.09)*45),.28)
for j in range(26):add(fx,c['t2b']+.2+j*.075+.02*R.random(),bp(ns(.05),1800,8000)*np.exp(-q(.05)*70),.05+.002*j)
fx+=bp(ns(I['DUR']+.1)[:n],150,700)*(.5+.5*np.sin(2*np.pi*.35*tt))*.030*env(c['t3'],c['tF']-.95,.3)
add(fx,c['tNo']+.1,wh(.5),.07);add(fx,c['tBr'],lp(ns(1.6),500)*np.exp(-q(1.6)*2.6)*(1+.6*np.sin(2*np.pi*9*q(1.6))),.5);add(fx,c['tBr'],bp(ns(.12),2000,9000)*np.exp(-q(.12)*40),.25)
for j,t in enumerate(np.arange(c['tR'],c['tG'],np.pi/15.5)):add(fx,t,bp(ns(.10),120,900)*np.exp(-q(.10)*40),.30)
for t in np.sort(R.random(11))*(c['tB']-c['tG']-.15)+c['tG']+.05:add(fx,t,bp(ns(.03),1500,6000)*np.exp(-q(.03)*130),.28)
def pluck(f,d,dt=0):
    L=int(sr/f);b=R.uniform(-1,1,L);y=np.zeros(int(d*sr))
    for i in range(0,len(y),L):y[i:i+L]=b[:len(y[i:i+L])];b=.996*(.5*b+.5*np.roll(b,1))
    return y
sour=sum(pluck(f,1.0) for f in(196,207.6,277,293))*np.exp(-q(1.0)*2.2);add(fx,c['tB']+.55,sour[:int(1.0*sr)],.075)
for t in np.arange(c['tA'],c['t6']-.1,2*np.pi/13):
    y=np.zeros(int(1.1*sr))
    for i_,f in enumerate((130.8,196,261.6,329.6,392)):p=pluck(f,1.0);s_=int(i_*.011*sr);y[s_:s_+len(p)]+=p[:len(y)-s_]
    add(fx,t,y*np.exp(-q(1.1)*2),.055)
for t in(1.0,2.6):add(fx,c['tC']+.55,bp(ns(.12),300,1200)*np.exp(-q(.12)*25),.05)   # one cough-sized thump in an empty room
car=(tt>=c['tE'])*np.clip(1-(tt-c['tW']-.4)/2,.0,1);fx+=lp(ns(I['DUR']+.1)[:n],320)*.10*car+bp(ns(I['DUR']+.1)[:n],500,2500)*.012*car
add(fx,c['tP']-.42,wh(.9),.16)
for x in('t1','t2','tG','tB'):add(fx,c[x]-.13,wh(.26),.09)
add(fx,c['t6']-.02,boom(),.22)
# ---- room and mix
ir=R.standard_normal(int(2.6*sr))*np.exp(-np.arange(int(2.6*sr))/sr*2.5);ir=bp(ir,180,6000);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
rv=[fftconvolve(wet,x)[:n]*.42 for x in(ir,ir2)];gate=np.ones(n);x0=int((F0+.35)*sr);x1=int(c['tF']*sr);gate[int(F0*sr):x0]=np.linspace(1,.0,x0-int(F0*sr));gate[x0:x1]=0
vr=fftconvolve(v*(tt>c['t5']),ir)[:n]*.05;en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5*en);out=[]
for r_ in rv:out.append(v+vr+((wet*.8+r_)*gate*1.15+dry)*(.35+.65*dk)*.95+fx*(.45+.55*dk)*.8)
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,.86/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];g=np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid');y=y*g[:,None];f=int(.5*sr);y[-f:]*=np.linspace(1,0,f)[:,None]**1.5;sf.write(N+'_mix.wav',y,sr)
for a_,b_ in(('t1','t2'),('t3','tF'),('tF','t4'),('t4','t5'),('t5','t6'),('t6','tE'),('tE','tW')):
    A,B_=int(c[a_]*sr),int(c[b_]*sr);print(a_,b_,'rms dB mix %.1f voice %.1f limiter min %.2f'%(20*np.log10(np.sqrt(np.mean(y[A:B_]**2))),20*np.log10(1.3*np.sqrt(np.mean(v[A:B_]**2))),g[A:B_].min()))
