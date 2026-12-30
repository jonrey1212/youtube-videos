"""Cuts one long recording into chapters without changing the voice. Works in both places:
 here:                python3 split.py TIMING.json CHAPTERS.json OUTDIR                 -> NAME.json per chapter (words, mouth, dur)
 Higgsfield sandbox:  python3 split.py TIMING.json CHAPTERS.json OUTDIR RECORDING.mp3   -> also NAME.wav per chapter, cut at the same times
CHAPTERS.json: {"cuts":[start second of every script paragraph], "chapters":[["1-snail",[1]],["6-elephant",[6,7]], ...]}  (paragraph numbers from 0)"""
import sys,json,os
d=json.load(open(sys.argv[1]));C=json.load(open(sys.argv[2]));O=sys.argv[3];os.makedirs(O,exist_ok=True);c=C['cuts']+[d['dur']]
if len(sys.argv)>4:
    import subprocess,soundfile as sf
    subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[4],'-ac','1','-ar','48000',O+'/all.wav'],check=True);a,sr=sf.read(O+'/all.wav')
for n,p in C['chapters']:
    x,y=c[p[0]],c[p[-1]+1];w=[[s,round(t-x,2)] for s,t in d['words'] if x-.01<=t<y-.01]
    json.dump(dict(words=w,env=d['env'][int(x*30):int(y*30)+1],dur=round(y-x,3),tail=.55),open(f'{O}/{n}.json','w'));print(n,round(y-x,1),w[0][0],w[1][0],'...',w[-1][0])
    if len(sys.argv)>4:sf.write(f'{O}/{n}.wav',a[int(x*sr):int(y*sr)],sr)
