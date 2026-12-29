# join.sh NAME : picture halves + sound -> NAME.mp4
n=$1; printf "file ${n}_0.mp4\nfile ${n}_1.mp4\n" > j_$n.txt; ffmpeg -y -loglevel error -f concat -i j_$n.txt -i ${n}_mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -r 24 -c:a aac -b:a 256k -ar 48000 $n.mp4
