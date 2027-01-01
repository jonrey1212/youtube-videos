#!/bin/bash
# Runs in the Higgsfield sandbox. Joins the silent picture from the repository with the narration and the score.
# bash finish.sh FOLDER AUDIO_URL 'UPLOAD_URL'   FOLDER is below the branch root and holds silent.mp4, voice_info.json, sound.py
set -e
R=https://raw.githubusercontent.com/jonrey1212/youtube-videos/uploads
W=~/yt/fin_$(basename "$1"); rm -rf "$W"; mkdir -p "$W"; cd "$W"
for f in silent.mp4 voice_info.json sound.py; do curl -fsS -o $f "$R/$1/$f?x=$RANDOM"; done
curl -fsS -o voice_src "$2"; ffmpeg -y -v error -i voice_src -ac 1 -ar 48000 voice.wav
python3 sound.py voice
ffmpeg -y -v error -i silent.mp4 -i voice_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart final.mp4
python3 - <<'P'
import subprocess as s,sys
d=[float(s.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f])) for f in ("silent.mp4","voice_mix.wav","voice.wav")];print("picture, sound, voice:",d)
if abs(d[0]-d[1])>.25 or d[2]>d[0]:sys.exit("LENGTHS DO NOT MATCH: wrong sound.py or voice_info.json")
P
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,duration -of csv final.mp4; ffmpeg -hide_banner -i final.mp4 -af volumedetect -vn -f null - 2>&1 | grep -E "mean_|max_"
[ -n "$3" ] && curl -fsS -o /dev/null -w "upload %{http_code}\n" -X PUT -H 'Content-Type: video/mp4' -H 'If-None-Match: *' --upload-file final.mp4 "$3"
echo FINISHED
