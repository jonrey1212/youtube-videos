#!/bin/bash
# Usage: bash make.sh name-of-video   (run voice.py and check stills first)
set -e
python3 audio.py; F=$(python3 -c "from tl import *;print(round(DUR*30))"); H=$((F/2))
python3 scene.py 0 $H p1.mp4 & A=$!; python3 scene.py $H $F p2.mp4 & B=$!; wait $A; wait $B
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$1.mp4"
ffmpeg -y -loglevel error -i "$1.mp4" -vf "fps=2,scale=180:-1,tile=11x6" -frames:v 1 sheet.jpg
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv "$1.mp4"
