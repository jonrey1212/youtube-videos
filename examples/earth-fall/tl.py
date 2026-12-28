import soundfile as sf,numpy as np
V='am_fenrir'
S=["You fall into a hole through the Earth.","How long until you come out the other side?",
"First problem: the Earth spins, so you slam into the wall.","Unless you dig it pole to pole.",
"Now take out the air and the heat, and you just keep getting faster.",
"Nineteen minutes in, you hit the center at twenty-two thousand miles an hour.","And gravity there? Zero.",
"But you can't stop. You shoot up the other side, slowing the whole way.",
"Thirty-eight minutes. You pop out, and hang there, perfectly still.",
"So grab the edge. Because if you miss..."]
gap=[.12,.12,.3,.2,.35,.35,.35,.4,.35,.45]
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
