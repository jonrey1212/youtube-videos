"""Runs in the Higgsfield sandbox. python3 listen.py AUDIO SCRIPT OUT.json
Recognises the recording, compares it with the script, writes word times + mouth movement (30 per second, one digit each).
The recording itself is never changed."""
import sys,re,json,difflib,subprocess,numpy as np
from faster_whisper import WhisperModel
A,Sf,O=sys.argv[1:4];sr=16000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
n=lambda x:re.sub("[^a-z0-9']",'',x.lower().replace('’',"'"))
m=WhisperModel('small.en',device='cpu',compute_type='int8')
W=[(w.word.strip(),w.start,w.end) for s in m.transcribe(a,word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0] for w in s.words]
S=open(Sf).read().split();X=[n(x) for x in S];Y=[n(w[0]) for w in W];o=[];bad=[]
sm=difflib.SequenceMatcher(None,X,Y,False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal':bad.append([' '.join(S[i1:i2]),' '.join(w[0] for w in W[j1:j2]),round(W[min(j1,len(W)-1)][1],1)])
    if i1==i2:continue
    t0=W[j1][1] if j1<len(W) else W[-1][2];t1=W[j2][1] if j2<len(W) else W[-1][2]+.2
    for i in range(i1,i2):o.append([S[i],round(W[j1+i-i1][1] if tag=='equal' else t0+(t1-t0)*(i-i1)/(i2-i1),2)])
e=np.convolve(np.abs(a),np.ones(int(sr*.035))/int(sr*.035),'same');e/=np.percentile(e,97);D=len(a)/sr
env=''.join(str(int(round(9*min(1,max(0,e[min(len(e)-1,int(i*sr/30))]*1.05-.08))))) for i in range(int(D*30)+1))
json.dump(dict(dur=round(D,3),match=round(sm.ratio(),3),bad=bad,words=o,env=env),open(O,'w'));print(O,round(D,1),'match',round(sm.ratio(),3),bad)
