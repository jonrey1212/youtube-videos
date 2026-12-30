#!/bin/bash
# bash render.sh NAME ... : both picture halves of each chapter, joined without sound -> NAME.mp4 (h264, 1920x1080, 24 fps, about 10 Mbit/s: keep these settings, the chapters are joined without re-encoding)
for n in "$@"; do python3 film.py $n part 0 2 & python3 film.py $n part 1 2 & wait
printf "file ${n}_0.mp4\nfile ${n}_1.mp4\n" > j_$n.txt; ffmpeg -y -loglevel error -f concat -i j_$n.txt -an -c:v libx264 -preset medium -crf 20 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -r 24 -g 48 -video_track_timescale 12288 -movflags +faststart $n.mp4
ffmpeg -y -loglevel error -i $n.mp4 -vf "fps=1,scale=400:-1,tile=6x8" -frames:v 1 ${n}_sheet.jpg; echo "$n RENDERED"; done; echo ALLDONE
