import json,re,difflib
from tts import *
a,sr=sf.read('rec48.wav');o=json.load(open('../lv/rec.json'));H=[i for i,(w,t) in enumerate(o) if re.match(r'^\d-',w)]+[len(o)];nm=lambda x:re.sub("[^a-z']",'',x.lower())
k=int(.03*sr);e=np.sqrt(np.convolve(a**2,np.ones(k)/k,'same'));q=e<.006
for j in range(9):
    name=o[H[j]][0];t0=o[H[j]+1][1];last=o[H[j+1]-1][1]
    s=int((t0+.08)*sr)
    while not q[s]:s-=48          # back to the silence before "What"
    s-=int(.05*sr);z=int((last+.12)*sr);run=0
    while z<len(a) and run<.28*sr:  # forward to the first real silence after the last word
        run=run+48 if q[z] else 0;z+=48
    z=min(len(a),z-int(.10*sr));y=a[s:z].copy();f=int(.012*sr);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);sf.write(name+'.wav',y,sr)
    W=words(y,sr);SS=open(name+'.txt').read().split();A=[nm(x) for x in SS];B=[nm(w[0]) for w in W];out=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
        if i2==i1:
            print('  EXTRA',[w[0] for w in W[j1:j2]]);continue
        a0=W[j1][1] if j1<len(W) else W[-1][2];a1=W[j2][1] if j2<len(W) else W[-1][2]+.2
        for i in range(i1,i2):out.append([SS[i],W[j1+i-i1][1] if tag=='equal' else a0+(a1-a0)*(i-i1)/(i2-i1)])
    json.dump(dict(words=out,dur=len(y)/sr,tail=.55),open(name+'.json','w'));print(name,round(len(y)/sr,1),'|',' '.join(w[0] for w in W[:5]),'...',' '.join(w[0] for w in W[-5:]))
