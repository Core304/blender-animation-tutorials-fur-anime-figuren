#!/bin/bash
# film/streifen.sh folge1 <name> <einstellung...>  -> build/v/<name>.jpg: je Stueck 10 Bilder zur Pruefung
cd "$(dirname "$0")/.."; F=$1; N=$2; shift 2; rm -f build/v/zz_*.jpg; i=100
for e in "$@"; do for f in build/teile/$F/${e}_[0-9]_*[0-9].mp4; do [ -f "$f" ] || continue; n=$(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $f); s=$(((n+9)/10)); ffmpeg -v error -y -i $f -vf "select='not(mod(n,$s))',scale=190:-1,tile=10x1" -frames:v 1 build/v/zz_$i.jpg; i=$((i+1)); done; done
L=(build/v/zz_*.jpg); ffmpeg -v error -y $(printf -- '-i %s ' "${L[@]}") -filter_complex "vstack=inputs=${#L[@]}" -q:v 3 build/v/$N.jpg; echo ${#L[@]} Stuecke
