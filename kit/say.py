"""python3 say.py ../voices/NAME.wav : uses a finished recording of the narrator the user chose (its words must be in script.txt). It is only timed, never changed.
python3 say.py : fallback, only when voices/ is empty. Reads script.txt in one take -> voice.wav + voice.json (word times and mouth movement). Same approved speaker and pace. On 28 December 2026 the user asked for it clearer (it had a robotic muffle), so the pitch stretching is gone and clear.py cleans it: do not add effects."""
from tts import *;from clear import clear;import difflib,re,json,sys,parselmouth as pm
SID=5;T=' '.join(open('script.txt').read().split());S=T.split();n=lambda x:re.sub(r"[^a-z']",'',x.lower())
def spread(a,sr):
    q=pm.Sound(a.astype(float),sr).to_pitch(None,70,320);f=q.selected_array['frequency'];f=f[f>0];return float(np.std(12*np.log2(f/np.median(f))))
R=sys.argv[1] if len(sys.argv)>1 else None;s=None if R else supert();best=None
for i in range(0 if R else 8):
    a,sr=gen(s,T,sid=SID,num_steps=32,speed=1.02,silence_scale=.55,extra={'lang':'en'});a=a.astype(float);W=words(a,sr);r=difflib.SequenceMatcher(None,[n(x) for x in S],[n(w[0]) for w in W]).ratio();p=spread(a,sr);sc=r*10+min(p,5.5)*.35;print(f'take {i}: match {r:.2f} pitch spread {p:.1f} {len(a)/sr:.1f}s')
    if best is None or sc>best[0]:best=(sc,a,sr,W)
if R:
    a,sr=sf.read(R);a=a.mean(1) if a.ndim>1 else a
else:_,a,sr,W=best;a=clear(a,sr)
sf.write('voice.wav',a,sr);W=words(a,sr);A=[n(x) for x in S];B=[n(w[0]) for w in W];o=[]
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
    if i2==i1:continue
    t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
    for i in range(i1,i2):o.append([S[i],W[j1+i-i1][1] if tag=='equal' else t0+(t1-t0)*(i-i1)/(i2-i1)])
e=np.convolve(np.abs(a),np.ones(int(sr*.035))/int(sr*.035),'same');e/=np.percentile(e,97);env=[round(float(min(1,max(0,e[min(len(e)-1,int(i*sr/30))]*1.05-.08))),2) for i in range(int(len(a)/sr*30)+1)]
json.dump(dict(words=o,env=env,dur=len(a)/sr),open('voice.json','w'));print('heard:',' '.join(w[0] for w in W))
