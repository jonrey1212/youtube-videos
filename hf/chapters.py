"""Runs in the Higgsfield sandbox. python3 chapters.py RECORDING SCRIPT WHOLE.json OUTDIR
Cuts one long recording into its chapters (one per script paragraph) at the quietest spot between them. The voice is not changed.
Writes k.wav and k.json (times counted from the start of that chapter) for k = 0, 1, 2 ..."""
import sys,json,subprocess,os,numpy as np,soundfile as sf
R,S,J,O=sys.argv[1:5];os.makedirs(O,exist_ok=True);d=json.load(open(J));w=d['words'];sr=48000
subprocess.run(['ffmpeg','-y','-v','error','-i',R,'-ac','1','-ar',str(sr),O+'/all.wav'],check=True);a,_=sf.read(O+'/all.wav')
L=[len(p.split()) for p in open(S).read().split('\n\n') if p.strip()];assert sum(L)==len(w),(sum(L),len(w))
k=int(.05*sr);e=np.convolve(np.abs(a),np.ones(k)/k,'same');st=np.cumsum([0]+L);cut=[0.0]
for i in st[1:-1]:
    x,y=w[i-1][1]+.15,w[i][1];s=e[int(x*sr):int(y*sr)];q=np.flatnonzero(s<=s.min()+.002);cut.append(x+q[len(q)//2]/sr)
cut.append(len(a)/sr)
for c in range(len(L)):
    x,y=cut[c],cut[c+1];sf.write(f'{O}/{c}.wav',a[int(x*sr):int(y*sr)],sr)
    json.dump(dict(dur=round(y-x,3),words=[[p,round(t-x,2)] for p,t in w[st[c]:st[c+1]]],env=d['env'][int(x*30):int(y*30)+1]),open(f'{O}/{c}.json','w'));print(c,round(y-x,1),' '.join(p for p,_ in w[st[c]:st[c]+4]))
