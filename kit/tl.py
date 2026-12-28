import soundfile as sf,numpy as np
V='am_fenrir'
from script import S,gap
t=0;ST=[];EN=[];W=[];A=[]
for i,s in enumerate(S):
    a,sr=sf.read(f'{V}_{i}.wav');e=np.where(abs(a)>.02)[0];a=a[max(0,e[0]-300):e[-1]+1500]
    t+=gap[i];ST.append(t);d=len(a)/sr;A.append(a);ws=s.split()
    wt=[len(w)+1.5+(4 if w[-1] in '.:,?' and k<len(ws)-1 else 0) for k,w in enumerate(ws)]
    c=np.cumsum([0]+wt)/sum(wt)*(d-.06)
    W.append([(w,t+c[k],t+c[k+1]) for k,w in enumerate(ws)]);t+=d;EN.append(t)
DUR=round((t+.12)*30)/30
def wt_(i,word):
    return next(a for w,a,b in W[i] if w.lower().startswith(word))
if __name__=='__main__':
    print([round(x,2) for x in ST],DUR)
