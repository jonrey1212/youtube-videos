"""python3 voice.py   records every line in script.py, one file per line: VOICE_0.wav ...
A line in S can be plain text, or (text, speed) to set its pace by hand (0.90 slow and heavy, 1.06 quick)."""
from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,sys,os,hashlib
from scipy.signal import butter,sosfiltfilt,sosfilt
M=os.path.expanduser('~/kokoro')
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
_bp=lambda a,lo,hi,sr:sosfiltfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),a)
def clean(a,sr):
    """Remove rumble, even out loudness, warm the tone, add a trace of room. No distortion, no clipping."""
    a=sosfiltfilt(butter(2,65,'high',fs=sr,output='sos'),a.astype(float))
    lv=np.sqrt(np.convolve(a**2,np.ones(int(.12*sr))/int(.12*sr),'same'))+1e-6;ref=np.percentile(lv,80)
    g=np.clip((ref/np.maximum(lv,ref*.35))**.18,.85,1.2);g=np.convolve(g,np.ones(int(.05*sr))/int(.05*sr),'same');a=a*g
    a=a+.22*_bp(a,110,260,sr)-.16*_bp(a,3200,5200,sr)+.10*_bp(a,8000,11000,sr)     # chest, less edge, a little air
    a=np.concatenate([a,np.zeros(int(.12*sr))]);w=a.copy()
    for ms,q in((11,.055),(19,-.042),(31,.034),(47,-.024),(68,.016)):                # small soft room
        d=int(ms*sr/1000);w[d:]+=q*sosfilt(butter(1,3500,'low',fs=sr,output='sos'),a)[:-d]
    lv=np.concatenate([lv,np.full(int(.12*sr),1e-6)]);w=w/np.sqrt(np.mean(w[lv>ref*.2]**2))*.13;p=abs(w).max();return w*min(1,.89/p)
def pace(text,i,n):
    """People never read two lines at the same speed"""
    v=int(hashlib.md5(text.encode()).hexdigest(),16)%7/100-.03
    return round(min(1.05,max(.92,.99+v-(.03 if text.rstrip().endswith('?') else 0)-(.04 if i==n-1 else 0)+(.02 if len(text)>75 else 0))),3)
def breath(sr,seed=0,d=.30):
    """A quiet breath in, for the gap before a longer line"""
    R=np.random.default_rng(seed);n=int(d*sr);x=R.standard_normal(n);q=np.arange(n)/n
    y=_bp(x,500,1500,sr)*.8+_bp(x,1700,3200,sr)*.55+_bp(x,5000,8000,sr)*.18
    e=np.minimum(1,q/.55)**1.6*np.minimum(1,(1-q)/.22)**1.2;y=y*e;return y/np.sqrt(np.mean(y**2))*.0065
def say(text,voice,speed=1.0):
    a,sr=k.create(text,voice=voice,speed=speed,lang='en-us');return clean(a,sr),sr
if __name__=='__main__':
    from script import S,VOICE
    for v in (sys.argv[1:] or [VOICE]):
        D=[]
        for i,s in enumerate(S):
            s,sp=s if isinstance(s,tuple) else (s,pace(s,i,len(S)))
            a,sr=say(s,v,sp);sf.write(f'{v}_{i}.wav',a,sr);D.append(round(len(a)/sr,2))
        print(v,D,round(sum(D),2),sr)
