#!/bin/bash
# Runs in the Higgsfield sandbox. bash finish_long.sh long/N-name RECORDING_URL 'UPLOAD_URL' ['only these chapters']
# Repository folder long/N-name/build/ holds: order.txt (one piece per line, in order), and per piece NAME.mp4 (silent, 1920x1080, 24 fps, all with the
# same encoder settings) and NAME_info.json; plus sound.py. Pieces without speech (scoreboards) are listed in order.txt too and get a silent NAME.wav.
set -e
R=https://raw.githubusercontent.com/jonrey1212/youtube-videos/uploads; X="?x=$RANDOM"
W=~/yt/long_$(basename "$1"); mkdir -p "$W"; cd "$W"
curl -fsS -o rec "$2"; curl -fsS -o split.py "$R/hf/split.py$X"; for f in timing.json chapters.json; do curl -fsS -o $f "$R/$1/$f$X"; done
python3 split.py timing.json chapters.json . rec
for f in order.txt sound.py; do curl -fsS -o $f "$R/$1/build/$f$X"; done
rm -f list.txt; L="${4:-$(cat order.txt)}"
for n in $L; do
  curl -fsS -o $n.mp4 "$R/$1/build/$n.mp4$X"; curl -fsS -o ${n}_info.json "$R/$1/build/${n}_info.json$X"
  D=$(python3 -c "import json;print(json.load(open('${n}_info.json'))['DUR'])"); [ -f $n.wav ] || ffmpeg -y -v error -f lavfi -i anullsrc=r=48000:cl=mono -t $D $n.wav
  python3 sound.py $n; echo "file $n.mp4" >> list.txt
done
python3 - $L <<'P'
import sys,subprocess as s,numpy as np,soundfile as sf
o=[];t=0
for n in sys.argv[1:]:
    f=int(s.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',n+'.mp4']).decode().strip().strip(','))
    x,sr=sf.read(n+'_mix.wav');N=f*sr//24
    if abs(len(x)-N)>.25*sr:sys.exit(f'{n}: picture {f/24:.2f}s but sound {len(x)/sr:.2f}s')
    x=x[:N];x=np.pad(x,((0,N-len(x)),(0,0)));o.append(x);print(f'{int(t//60)}:{int(t%60):02d} {n}');t+=N/sr
sf.write('long.wav',np.concatenate(o),sr);print('length',t)
P
ffmpeg -y -v error -f concat -i list.txt -i long.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration,size -of csv final.mp4
[ -n "$3" ] && curl -fsS -o /dev/null -w "upload %{http_code}\n" -X PUT -H 'Content-Type: video/mp4' -H 'If-None-Match: *' --upload-file final.mp4 "$3"
echo FINISHED
