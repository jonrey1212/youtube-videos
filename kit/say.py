"""python3 say.py : reads script.txt in one take -> voice.wav + voice.json (word times and mouth movement). The voice was approved by the user: change nothing."""
from tts import *;import difflib,re,json,parselmouth as pm;from parselmouth.praat import call
SID=5;LIFT=1.35;T=' '.join(open('script.txt').read().split());S=T.split();n=lambda x:re.sub(r"[^a-z']",'',x.lower())
def spread(a,sr):
    q=pm.Sound(a.astype(float),sr).to_pitch(None,70,320);f=q.selected_array['frequency'];f=f[f>0];return float(np.std(12*np.log2(f/np.median(f))))
s=supert();best=None
for i in range(8):
    a,sr=gen(s,T,sid=SID,num_steps=20,speed=1.02,silence_scale=.55,extra={'lang':'en'});a=a.astype(float);W=words(a,sr);r=difflib.SequenceMatcher(None,[n(x) for x in S],[n(w[0]) for w in W]).ratio();p=spread(a,sr);sc=r*10+min(p,4.6)*.35;print(f'take {i}: match {r:.2f} pitch spread {p:.1f} {len(a)/sr:.1f}s')
    if best is None or sc>best[0]:best=(sc,a,sr,W)
_,a,sr,W=best;x=pm.Sound(a,sr);m=call(x,'To Manipulation',.01,70,320);t=call(m,'Extract pitch tier');med=call(x.to_pitch(None,70,320),'Get quantile',0,0,.5,'Hertz');call(t,'Formula',f'{med} * (self/{med})^{LIFT}');call([t,m],'Replace pitch tier');a=call(m,'Get resynthesis (overlap-add)').values[0]
sf.write('voice.wav',a,sr);W=words(a,sr);A=[n(x) for x in S];B=[n(w[0]) for w in W];o=[]
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
    if i2==i1:continue
    t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
    for i in range(i1,i2):o.append([S[i],W[j1+i-i1][1] if tag=='equal' else t0+(t1-t0)*(i-i1)/(i2-i1)])
e=np.convolve(np.abs(a),np.ones(int(sr*.035))/int(sr*.035),'same');e/=np.percentile(e,97);env=[round(float(min(1,max(0,e[min(len(e)-1,int(i*sr/30))]*1.05-.08))),2) for i in range(int(len(a)/sr*30)+1)]
json.dump(dict(words=o,env=env,dur=len(a)/sr),open('voice.json','w'));print('heard:',' '.join(w[0] for w in W))
