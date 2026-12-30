# whole-recording word times: recognise in ~22 s pieces cut at quiet spots
import sys,re,json,difflib
from tts import *
a,sr=sf.read(sys.argv[1]);T=open(sys.argv[2]).read();n=lambda x:re.sub("[^a-z']",'',x.lower())
e=np.convolve(np.abs(a),np.ones(int(.12*sr))/int(.12*sr),'same');W=[];p=0
while p<len(a)-1:
    q=min(len(a),p+22*sr)
    if q<len(a):lo=p+14*sr;q=lo+int(np.argmin(e[lo:q]))
    W+=[[w,s+p/sr,t+p/sr] for w,s,t in words(a[p:q],sr)];p=q
S=T.split();A=[n(x) for x in S];B=[n(w[0]) for w in W];sm=difflib.SequenceMatcher(None,A,B,False);print('ratio %.3f'%sm.ratio(),len(A),len(B),'dur',len(a)/sr);o=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal':print(tag,'| script:',' '.join(S[i1:i2]),'| heard:',' '.join(w[0] for w in W[j1:j2]),'@%.1f'%(W[min(j1,len(W)-1)][1]))
    if i2==i1:continue
    t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
    for i in range(i1,i2):o.append([S[i],W[j1+i-i1][1] if tag=='equal' else t0+(t1-t0)*(i-i1)/(i2-i1)])
json.dump(o,open(sys.argv[3],'w'))
