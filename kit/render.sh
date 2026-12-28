#!/bin/bash
# bash render.sh VIDEO-NAME   About 7 to 10 minutes, so start it in the background: nohup bash render.sh NAME > r.log 2>&1 &   then check r.log
python3 film.py voice part 0 2 & python3 film.py voice part 1 2 & wait
python3 sound.py voice && printf "file voice_0.mp4\nfile voice_1.mp4\n" > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -i voice_mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$1.mp4"
ffmpeg -y -loglevel error -i "$1.mp4" -vf "fps=1.6,scale=230:-1,tile=11x5" -frames:v 1 sheet.jpg && echo DONE
