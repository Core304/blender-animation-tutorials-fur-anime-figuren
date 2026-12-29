#!/bin/bash
# film/fertig.sh folge1 <ziel.mp4> [kbit/s Bild] [bis_sekunde]   Stuecke zusammensetzen, Ton auf -14 LUFS, H.264 + AAC
set -e; cd "$(dirname "$0")/.."; F=$1; Z=$2; K=${3:-2900}; B=${4:-9999}; D=build/teile/$F; mkdir -p out
L=$D/schnitt.txt; : > $L; while read -r z; do f=$(echo "$z" | sed "s/file '\(.*\)'/\1/"); [ -f "$D/$f" ] || { [ "$B" != 9999 ] && break; echo "fehlt: $f"; exit 1; }; echo "$z" >> $L; done < $D/liste.txt
A="acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1.6,loudnorm=I=-14:TP=-3:LRA=9,aresample=192000,alimiter=limit=0.63:attack=2:release=60:level=false,aresample=48000"
X="-t $B -c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -r 30 -b:v ${K}k -maxrate $((K*2))k -bufsize $((K*4))k -threads 4"
ffmpeg -v error -y -f concat -safe 0 -i $L $X -pass 1 -passlogfile build/2pass -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i $L -i build/ton/$F.wav -map 0:v -map 1:a -af "$A" $X -pass 2 -passlogfile build/2pass -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart "$Z"
ls -la "$Z"; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 "$Z"
