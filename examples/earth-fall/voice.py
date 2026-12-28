from kokoro_onnx import Kokoro
import soundfile as sf,sys,json
k=Kokoro('/home/claude/dl/kokoro-v1.0.int8.onnx','/home/claude/dl/voices-v1.0.bin')
S=["You fall into a hole through the Earth.","How long until you come out the other side?",
"First problem: the Earth spins, so you slam into the wall.","Unless you dig it pole to pole.",
"Now take out the air and the heat, and you just keep getting faster.",
"Nineteen minutes in, you hit the center at twenty-two thousand miles an hour.","And gravity there? Zero.",
"But you can't stop. You shoot up the other side, slowing the whole way.",
"Thirty-eight minutes. You pop out, and hang there, perfectly still.",
"So grab the edge. Because if you miss..."]
for v in sys.argv[1:]:
    D=[]
    for i,s in enumerate(S):
        a,sr=k.create(s,voice=v,speed=1.12,lang='en-us');sf.write(f'{v}_{i}.wav',a,sr);D.append(round(len(a)/sr,2))
    print(v,D,sum(D),sr)
