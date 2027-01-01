#!/bin/bash
# Runs in the Higgsfield sandbox after finish_long.sh. Vertical clip of one chapter: bash clip.sh long/N-name CHAPTER 'UPLOAD_URL'
# Takes the silent tall picture from long/N-name/clips/CHAPTER_silent.mp4 and the chapter sound that finish_long.sh left behind (CHAPTER_mix.wav).
set -e
R=https://raw.githubusercontent.com/jonrey1212/youtube-videos/uploads; cd ~/yt/long_$(basename "$1"); n=$2; mkdir -p c_$n
curl -fsS -o c_$n/silent.mp4 "$R/$1/clips/${n}_silent.mp4?x=$RANDOM"
ffmpeg -y -v error -i c_$n/silent.mp4 -i ${n}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart c_$n/final.mp4
python3 - c_$n/silent.mp4 ${n}_mix.wav <<'P'
import subprocess as s,sys
d=[float(s.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f])) for f in sys.argv[1:]];print("picture, sound:",d)
if abs(d[0]-d[1])>.25:sys.exit("LENGTHS DO NOT MATCH")
P
python3 - $n <<'P'
import json,sys
c=json.load(open('chapters.json'));t=json.load(open('timing.json'));k=[x for x in c['chapters'] if x[0]==sys.argv[1]][0][1];a=c['cuts'][k[0]];b=c['cuts'][k[-1]+1] if k[-1]+1<len(c['cuts']) else 1e9
open(f'c_{sys.argv[1]}/script.txt','w').write(' '.join(w for w,x in t['words'] if a-.05<=x<b-.05))
P
python3 ../listen.py c_$n/final.mp4 c_$n/script.txt c_$n/heard.json
ffmpeg -y -v error -i c_$n/final.mp4 -vf "fps=1/3,scale=180:-1,tile=8x2" -frames:v 1 c_$n/sheet.jpg
[ -n "$3" ] && curl -fsS -o /dev/null -w "upload %{http_code}\n" -X PUT -H 'Content-Type: video/mp4' -H 'If-None-Match: *' --upload-file c_$n/final.mp4 "$3"
echo FINISHED
