"""Joins chapters and scoreboard pieces -> long.mp4 (HEVC, under 95 MB) and prints chapter times."""
import subprocess as sp,json
import soundfile as sf,numpy as np
C=['0-intro','1-mercury','2-venus','3-mars','4-jupiter','5-saturn','6-uranus','7-neptune','8-earth'];L=2.4;S=lambda c:sp.run(c,shell=True,check=True)
S("printf 'file 9-board_0.mp4\\nfile 9-board_1.mp4\\n' > jb.txt && ffmpeg -y -loglevel error -f concat -i jb.txt -c copy bv.mp4")
D={n:json.load(open(n+'_info.json'))['DUR'] for n in C+['9-board']};parts=[];au=[];t=0;marks=[]
bA,sr=sf.read('9-board_mix.wav')
def board(i):
    a=i*L;b=(i+1)*L if i<7 else D['9-board'];return a,b
seq=[('0-intro',None)]
for i,n in enumerate(C[1:]):seq+=[(n,None),('B',i)]
inp='';fl='';k=0
for n,i in seq:
    if n!='B':
        marks.append((t,n));S(f"printf 'file {n}_0.mp4\\nfile {n}_1.mp4\\n' > j_{n}.txt");inp+=f" -f concat -i j_{n}.txt";fl+=f"[{k}:v]setpts=PTS-STARTPTS[v{k}];";x,_=sf.read(n+'_mix.wav');N=round(D[n]*24)*2000;x=x[:N];x=np.pad(x,((0,N-len(x)),(0,0)));au.append(x);t+=N/sr
    else:
        a,b=board(i);inp+=" -i bv.mp4";fa,fb=round(a*24),round(b*24);fl+=f"[{k}:v]trim=start_frame={fa}:end_frame={fb},setpts=PTS-STARTPTS[v{k}];";x=bA[fa*2000:fb*2000];N=(fb-fa)*2000;x=np.pad(x,((0,N-len(x)),(0,0))).copy();x[-1200:]*=np.linspace(1,0,1200)[:,None];au.append(x);t+=N/sr
    k+=1
sf.write('long.wav',np.concatenate(au),sr);print('length',t);fl+=''.join(f'[v{i}]' for i in range(k))+f"concat=n={k}:v=1,hqdn3d=1.2:1.0:3:3[v]"
br=int(88*8*1000/t-200);print('video kbps',br)
S(f"ffmpeg -y -loglevel error{inp} -i long.wav -filter_complex '{fl}' -map '[v]' -map {k}:a -c:v libx265 -preset fast -b:v {br}k -maxrate {br*3}k -bufsize {br*6}k -x265-params log-level=error -tag:v hvc1 -pix_fmt yuv420p -r 24 -c:a aac -b:a 192k -movflags +faststart long.mp4")
for a,n in marks:print(f'{int(a//60)}:{int(a%60):02d} {n[2:].title()}')
