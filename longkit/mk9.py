import subprocess,json,soundfile as sf,numpy as np
open('9-board.txt','w').write("So. Where would you put your chair?")
subprocess.run(['python3','mkvoice.py','9-board'],capture_output=True)
a,sr=sf.read('9-board.wav');d=json.load(open('9-board.json'));T0=17.9
b=np.concatenate([np.zeros(int(T0*sr)),a]);sf.write('9-board.wav',b,sr);d['words']=[[" ",0]]+[[w,t+T0] for w,t in d['words']];d['dur']=len(b)/sr;d['tail']=2.6;json.dump(d,open('9-board.json','w'));print(d)
