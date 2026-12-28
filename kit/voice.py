from kokoro_onnx import Kokoro
import soundfile as sf,sys,json,os
M=os.path.expanduser('~/kokoro')
k=Kokoro(M+'/kokoro-v1.0.int8.onnx',M+'/voices-v1.0.bin')
from script import S
for v in sys.argv[1:]:
    D=[]
    for i,s in enumerate(S):
        a,sr=k.create(s,voice=v,speed=1.12,lang='en-us');sf.write(f'{v}_{i}.wav',a,sr);D.append(round(len(a)/sr,2))
    print(v,D,sum(D),sr)
