# bash clips.sh NAME ... : tall clips without sound -> NAME_silent.mp4 and NAME_tsheet.jpg
for n in "$@"; do python3 film.py $n part 0 2 tall & python3 film.py $n part 1 2 tall & wait
printf "file ${n}t_0.mp4\nfile ${n}t_1.mp4\n" > j_$n.txt; ffmpeg -y -loglevel error -f concat -i j_$n.txt -an -c:v libx264 -preset medium -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 24 -movflags +faststart ${n}_silent.mp4
ffmpeg -y -loglevel error -i ${n}_silent.mp4 -vf "fps=0.8,scale=200:-1,tile=10x4" -frames:v 1 ${n}_tsheet.jpg; echo "$n RENDERED $(date +%T)"; done; echo ALLDONE
