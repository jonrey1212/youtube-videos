import sys,re,json,difflib,io,os
from kv import *
SID=14
FIX={'T. rex':'T rex'}
def sents(t):return re.findall(r'[^.?!]+[.?!]+',' '.join(t.split()))
s=koko();nm=lambda x:re.sub("[^a-z']",'',x.lower())
def make(name):
    T=' '.join(open(name+'.txt').read().split());S=sents(T);out=[];sr=24000
    for i,x in enumerate(S):
        x=x.strip();n=len(x.split());best=None
        for sp in ((1.06,1.02,1.1) if n>3 else (.94,.9,.98)):
            r=s.generate(re.sub(r'\b(19|20)(\d\d)\b',lambda m:{'19':'nineteen ','20':'twenty '}[m[1]]+{'82':'eighty two','65':'sixty five','95':'ninety five','18':'eighteen'}[m[2]],x),sid=SID,speed=sp);a=np.array(r.samples,dtype=float);k=np.where(abs(a)>.01)[0]
            if not len(k):continue
            a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.07*sr)];w=words(a,sr);m=difflib.SequenceMatcher(None,[nm(q) for q in x.split()],[nm(q[0]) for q in w]).ratio()
            if best is None or m>best[0]+.02:best=(m,a)
            if m>.97:break
        a=best[1];f=int(.008*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.12
        nx=S[i+1].split() if i+1<len(S) else [];gap=.20 if n<=3 or len(nx)<=3 else .27
        if i==0:gap=.34
        if i==len(S)-2:gap=.52
        out+=[a,np.zeros(int(gap*sr))]
    a=clear(np.concatenate(out),sr);sf.write(name+'.wav',a,sr);W=words(a,sr);SS=T.split();A=[nm(x) for x in SS];B=[nm(w[0]) for w in W];o=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
        if i2==i1:continue
        t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
        for i in range(i1,i2):o.append([SS[i],W[j1+i-i1][1] if tag=='equal' else t0+(t1-t0)*(i-i1)/(i2-i1)])
    json.dump(dict(words=o,dur=len(a)/sr,tail=.55),open(name+'.json','w'))
    print(name,'%.1f'%(len(a)/sr),'HEARD',' '.join(w[0] for w in W),flush=True)
for n in sys.argv[1:]:make(n)
