"""python3 sound.py NAME -> NAME_mix.wav. One score per chapter (mood table below) plus effects on the cut points in NAME_info.json."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
N=sys.argv[1];I=json.load(open(N+'_info.json'));c=I['cuts'];sr=48000;D=I['DUR'];n=int(round(D*sr));a,s0=sf.read(N+'.wav');a=resample_poly(a,2,1) if s0==24000 else a;R=np.random.default_rng(int(N[0])+3);tt=np.arange(n)/sr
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
# beat, chords (bass, notes), swing feel, brightness
MOOD={'0':(.46,[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))],1),'1':(.50,[(40,(55,59,64)),(45,(57,60,64)),(43,(55,59,62)),(47,(54,59,63))],1),
'2':(.52,[(38,(57,62,65)),(46,(58,62,65)),(43,(55,58,62)),(45,(57,61,64))],1),'3':(.48,[(43,(55,59,62)),(48,(55,60,64)),(40,(55,59,64)),(50,(57,62,66))],1),
'4':(.44,[(38,(53,57,62)),(41,(53,57,60)),(36,(52,55,60)),(43,(55,58,62))],1),'5':(.56,[(41,(57,60,64)),(48,(55,60,64)),(50,(57,62,65)),(46,(58,62,65))],0),
'6':(.50,[(48,(55,60,64)),(44,(56,60,63)),(41,(56,60,65)),(43,(55,59,62))],1),'7':(.54,[(45,(57,60,64)),(43,(55,59,62)),(41,(57,60,65)),(40,(56,59,64))],0),
'8':(.52,[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))],0),'9':(.40,[(48,(60,64,67)),(41,(60,65,69)),(43,(59,62,67)),(48,(60,64,67))],1)}
b,CH,dr=MOOD[N[0]]
STOP={'1':[(c.get('t3',99),c.get('t3',99)+1.2)],'2':[(c.get('t5',99),c.get('t6',99))],'4':[(c.get('t1',99)+1.0,c.get('fall',99))],'5':[(c.get('thr',99)+.4,c.get('t7',99)+.8)],'6':[(c.get('t1',99),c.get('t2',99))],'7':[(c.get('t9',99),99)],'8':[(c.get('t3',99),c.get('t3c',99)),(c.get('t8',99),c.get('t9',99)),(c.get('tS',99),c.get('tE',99))]}.get(N[0],[])
quiet=lambda t:any(x<=t<y for x,y in STOP)
if N[0]!='9':
    k=0
    while k*b/2<D-.2:
        t=k*b/2;r,ch=CH[(k//16)%4];s=t+(.06*b if k%2 else 0)
        if not quiet(t):
            if k%8 in(0,3,6):add(dry,s,pluck(r,.45,.5,6),.15)
            if k%4==2:
                for x in ch:add(wet,s,pluck(x,.35,.35,9),.022)
            if k%16 in(1,4,7,10,13) :add(wet,s,bell(ch[(k*5//3)%3]+12,1.0),.022)
            if dr:
                if k%8==0:add(dry,t,kick(),.28)
                if k%8==4:add(dry,t,snap(),.15)
                if k%2==1:add(dry,s,hat(),.04)
            elif k%8==0:add(dry,t,kick(),.13)
        if k%16==0 and not quiet(t+.1):add(wet,t,pad((r+12,*ch),min(8*b+.6,D-t),1100 if dr else 1600),.05 if dr else .085)
        k+=1
else:
    L=c['L'];sc=[60,62,64,65,67,69,71,76]
    for j in range(8):
        t=j*L
        for x in range(9):add(fx,t+x*.055,click(),.10+.03*x)
        add(fx,t+.55,kick(),.45);add(fx,t+.55,snap(),.3)
        for x in(0,4,7):add(wet,t+.56,bell(sc[j]+x+12,1.3),.05)
        if j<7:
            for z in range(4):add(dry,t+.55+z*.4,pluck((48,53,55,48)[z],.3),.12)
    for z,x in enumerate((60,64,67,72,76)):add(wet,7*L+.6+z*.09,bell(x+12,1.8),.07)
    for z in range(int((D-7*L-1)/.4)):
        r,ch=CH[(z//4)%4];add(dry,7*L+1+z*.4,pluck(r,.35),.12)
        if z%2:
            for x in ch:add(wet,7*L+1+z*.4,pluck(x,.35,.35,9),.022)
    add(fx,7*L+.6,wh(1.2),.12)
g=lambda k:c[k];K=N[0]
def cutw(*ks):
    for x in ks:add(fx,c[x]-.12,wh(.24),.09)
if K=='0':
    add(fx,0,wh(.8),.15);add(fx,g('no')+.05,slide(180,90,.35,(1,.8,.6,.4)),.16);add(fx,g('t1b')+.05,click(),.4);add(fx,g('t2')+.05,ding(),.05);cutw('t1','t2','t6')
    fx+=wind(150,700,1.3)*.06*env(g('t3'),g('t4'));add(fx,g('t3')+.2,slide(160,70,.7,(1,.7,.5,.3)),.10);add(fx,g('t4'),boom(),.3);add(fx,g('t5'),boom(),.4);add(fx,g('t5')+.8,boom(),.3);add(fx,g('sl')+.0,wh(.6),.16);add(fx,g('sl')+.65,click(),.4);add(fx,D-.75,ding(91),.05)
if K=='1':
    add(fx,.75,boom(),.3)
    for t in np.arange(g('t0'),g('t1'),.24):add(fx,t,bp(ns(.12),1500,6000)*np.exp(-q(.12)*24),.10);add(fx,t,slide(500,800,.10),.05)
    for t in np.arange(g('t1'),g('t1b'),.157):add(fx,t,bp(ns(.08),150,1000)*np.exp(-q(.08)*45),.25)
    fx+=wind(300,1100,.5)*.05*env(g('t1b'),g('t2'))
    for t in np.arange(g('t1b')+.1,g('t2')-.1,.09):add(fx,t,click(),.13)
    add(fx,g('tO')+.05,click(),.6);add(fx,g('tO')+.15,click(),.4);add(fx,g('t3')+.1,slide(700,250,.5),.07);tick(g('tG'),g('t4')-.2,.25);add(fx,g('t4')-.35,boom(),.35);add(fx,g('t6'),sad(),.06);cutw('t0','t2')
if K=='2':
    cutw('t2');add(fx,g('tW')+.1,pop(),.1);fx+=wind(90,420,.25)*.12*env(g('t2'),D);add(fx,g('t2'),boom(),.4)
    for t in R.uniform(g('t3'),g('t4'),46):add(fx,t,bp(ns(.07),3000,9000)*np.exp(-q(.07)*50),.05)
    add(fx,g('t3b')+.4,slide(220,60,1.7,(1,.7,.4)),.14);add(fx,g('t4')-.3,slide(900,200,.85,(1,.2)),.06);add(fx,g('t4')+.5,boom(),.5);add(fx,g('tD'),slide(400,60,.9,(1,.8,.5,.3)),.12);add(fx,g('t5')+.38,boom(),.6);add(fx,g('t5')+.38,bp(ns(.4),200,3000)*np.exp(-q(.4)*10),.3);add(fx,g('t6'),sad(),.055)
    for t in(g('tG')-.2,):add(fx,t,bp(ns(1.1),3500,9000)*np.exp(-q(1.1)*2),.12);add(fx,t+.2,ding(84),.07)
if K=='3':
    fx+=wind(200,900,.3)*.035*(env(0,g('t4'))+env(g('t6'),D));add(fx,g('t2')+.02,click(),.5)
    for j,t in enumerate(np.arange(g('t2b')+.2,g('t2b')+1.1,.11)):add(fx,t,click(),.18)
    add(fx,g('t2b')+1.15,pop(),.16);cutw('t4','t6');fx+=(np.sin(2*np.pi*60*tt)+.5*np.sin(2*np.pi*120*tt))*.02*env(g('t4'),g('t6'));z=(tt>g('al'))*(tt<g('t5'));fx+=z*np.sign(np.sin(2*np.pi*(620+180*(np.sin(2*np.pi*2.2*tt)>0))*tt))*.014;add(fx,g('al'),bp(ns(2.2),1500,8000)*np.exp(-q(2.2)*1.6),.14)
    for t in np.arange(g('t4b')+.2,g('t5')-.1,.07):add(fx,t+R.random()*.04,slide(250+R.random()*300,600+R.random()*500,.05),.045)
    add(fx,g('t5')+.05,ding(79),.06);tick(g('t6'),g('t7')-.2,.2);add(fx,g('t7')-.3,boom(),.3)
    for z_ in range(4):add(fx,g('t9')+.05+.13*z_,ding(79+z_*2),.05)
if K=='4':
    fx+=wind(150,900,.35)*.05*env(0,g('fall'));add(fx,g('t1')+.1,click(),.4);add(fx,g('fall')-.3,slide(1300,260,1.5,(1,.15)),.07);w=env(g('fall'),g('t3'))+env(g('t4'),D);fx+=wind(300,2200,.9)*.075*w;fx+=wind(100,500,.4)*.05*env(g('t3'),g('t4'));add(fx,g('t3')+.1,wh(.7),.15)
    fx+=lp(ns(D+.1)[:n],700)*.13*(env(g('t3b'),g('t3c')-.2,.15)+env(g('t5'),D,.15));add(fx,g('t3b'),boom(),.45)
    for t in np.arange(g('t3c')+.1,g('t3d')-.1,.37):add(fx,t,np.sin(2*np.pi*1200*q(.09))*np.hanning(int(.09*sr)),.05)
    add(fx,g('t3d')+.25,slide(1200,90,.6),.08);add(fx,g('t3d')+.35,bp(ns(.5),120,2500)*np.exp(-q(.5)*9),.45);add(fx,g('t5')+.05,boom(),.6)
    for z,x in enumerate((67,72,76,79)):add(wet,g('t6')+.45+z*.10,bell(x+7,1.6),.07)
if K=='5':
    cutw('t1','t2');add(fx,g('tO')+.05,click(),.6);add(fx,g('tO')+.15,click(),.4);add(fx,g('t1'),boom(),.25)
    for t in R.uniform(g('t2'),g('t4'),9):add(fx,t,lp(ns(.3),500)*np.exp(-q(.3)*14),.22)
    add(fx,g('thr')-.12,wh(.5),.25);add(fx,g('thr'),slide(500,1700,1.4,(1,.1)),.05);add(fx,g('t7')+.1,sad(),.06);tick(g('t8'),g('t9')-.2,.2);add(fx,g('t9')-.2,boom(),.3)
if K=='6':
    fx+=wind(250,1100,.3)*.04;add(fx,g('t1')+.9,click(),.0)
    for t in np.arange(g('t1')+.3,g('t2')-.2,.42):add(fx,t,slide(2600,3000,.07),.018)
    fx+=wind(120,380,1.6)*.09*env(g('t3'),g('t7'));add(fx,g('t4')+.05,pop(),.15);add(fx,g('t4')+.4,slide(150,75,.8,(1,.7,.5,.4)),.10);add(fx,g('t6')+.05,wh(.3),.15);add(fx,g('t6')+.75,kick(),.5);cutw('t2','t7')
    add(fx,g('tFr'),bp(ns(.7),2500,11000)*np.exp(-q(.7)*6),.22)
    for z in range(6):add(fx,g('tFr')+.05*z,ding(90+R.integers(0,8)),.022)
    add(fx,g('t8')+.4,boom(),.35)
    for z in range(11):add(fx,g('tE')+.05*z,pop(),.05)
if K=='7':
    fx+=wind(200,900,.3)*.035*env(0,g('t3'));w=env(g('t3'),D,.3);fx+=(wind(300,2600,.8)*.10+wind(90,400,.5)*.10)*w;add(fx,g('t3')-.2,wh(.9),.4);add(fx,g('hat')-.05,slide(500,1500,.4),.06);add(fx,g('t4')+.05,click(),.6);add(fx,g('tL'),wh(.7),.35);add(fx,g('tL'),slide(300,1800,.8,(1,.2)),.05)
    tick(g('t6')+.2,g('t6b')-.2,.11,.10);add(fx,g('t6b')-.25,ding(76),.06)
    for z,x in enumerate((67,67,69,67,72,71)):add(wet,.3+z*.33+(.0 if z else 0),bell(x+12,.9),.045)
    add(fx,g('t8')+.45,boom(),.35);add(fx,g('t9')+.15,wh(.35),.35);add(fx,g('t9')+.7,sad(),.05)
if K=='8':
    fx+=wind(250,1500,.18)*.07*(.55+.45*np.sin(2*np.pi*.16*tt));add(fx,g('t2')+.05,click(),.6);add(fx,g('t2')+.15,click(),.4);tick(g('t3'),g('t3b')-.05,.25);add(fx,g('t3c')+.05,ding(84),.07);add(fx,g('t3c')+.17,ding(88),.07);cutw('t4','t7')
    for t in(.45,.62,.8):add(fx,g('t5')+t,bp(ns(.10),700,3500)*np.exp(-q(.10)*30),.16)
    for t in np.arange(g('t8')+.2,g('t9'),.6):add(fx,t,np.sin(2*np.pi*4300*q(.16))*(np.sin(2*np.pi*38*q(.16))>0)*np.hanning(int(.16*sr)),.02)
    add(wet,g('t8'),pad((48,55,60,64,71),g('t9')-g('t8')+.6,1900,.7),.13)
    for t in(g('t9')+.1,g('t9')+.55,g('tS')+.35,g('tS')+.75):add(fx,t,slide(1500,950,.26,(1,.6,.5,.3)),.045)
    add(fx,g('tS')-.05,wh(.35),.35);add(fx,g('tE')+.05,ding(79),.05)
ir=R.standard_normal(int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.4);ir=bp(ir,200,6500);ir/=np.sqrt(np.sum(ir**2));ir2=np.roll(ir,311)*R.choice([-1,1],len(ir))
en=np.convolve(np.abs(v),np.ones(6000)/6000,'same');dk=1/(1+5.5*en);out=[v+((wet*.8+fftconvolve(wet,x)[:n]*.4)*1.25+dry)*dk*.85+fx*(.45+.55*dk)*.85 for x in(ir,ir2)]
y=np.stack(out,1)*1.3;k=int(sr*.006)|1;gg=minimum_filter1d(np.minimum(1,.84/np.maximum(1e-9,abs(y).max(1))),k);w=np.hanning(k+2)[1:-1];y*=np.convolve(np.pad(gg,k//2,'edge'),w/w.sum(),'valid')[:,None];f=int(.06*sr);y[-f:]*=np.linspace(1,0,f)[:,None];y[:480]*=np.linspace(0,1,480)[:,None];sf.write(N+'_mix.wav',y,sr);print(N,'dur',round(D,2),'rms',round(20*np.log10(np.sqrt(np.mean(y**2))),1),'voice',round(20*np.log10(1e-9+1.3*np.sqrt(np.mean(v**2))),1),'lim',round(gg.min(),2))
