"""python3 voice.py   records every line in script.py, one file per line: VOICE_0.wav ..."""
from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,sys,os
from scipy.signal import butter,sosfiltfilt
M=os.path.expanduser('~/kokoro');SPEED=1.0
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
def clean(a,sr):
    """Remove rumble, even out the loudness, stop peaks softly. No distortion, no clipping."""
    a=sosfiltfilt(butter(2,65,'high',fs=sr,output='sos'),a.astype(float))
    lv=np.sqrt(np.convolve(a**2,np.ones(int(.12*sr))/int(.12*sr),'same'))+1e-6;ref=np.percentile(lv,80)
    g=np.clip((ref/np.maximum(lv,ref*.35))**.25,.8,1.3);g=np.convolve(g,np.ones(int(.05*sr))/int(.05*sr),'same');a=a*g
    a=a/np.sqrt(np.mean(a[lv>ref*.2]**2))*.13;p=abs(a).max();return a*min(1,.89/p)
def say(text,voice,speed=SPEED):
    a,sr=k.create(text,voice=voice,speed=speed,lang='en-us');return clean(a,sr),sr
if __name__=='__main__':
    from script import S,VOICE
    for v in (sys.argv[1:] or [VOICE]):
        D=[]
        for i,s in enumerate(S):a,sr=say(s,v);sf.write(f'{v}_{i}.wav',a,sr);D.append(round(len(a)/sr,2))
        print(v,D,round(sum(D),2),sr)
