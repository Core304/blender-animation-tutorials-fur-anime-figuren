# F=7 film/uebersicht.sh [ab_bild]  ein Bild bei 65 % jeder fertigen Einstellung (build/ub/u1.jpg …): so faellt auf, wer aus dem Bild schaut
cd "$(dirname "$0")/.."; mkdir -p build/ub; rm -f build/ub/*.jpg
ls build/teile/folge${F:-7}/*.mp4 | grep -v teil.mp4 | xargs -n1 basename | awk -F'[_.]' -v ab=${1:-0} '$3>=ab{printf "%05d %s %d %d\n",$3,$1,$3,$4}' | sort | while read s n a b; do echo "$s $n $a $b"; done > build/ub/liste
xargs -P 3 -L 1 sh -c '[ -s build/ub/$0.png ] && exit 0; f=$(ls build/teile/folge${F:-7}/$1_*_$2_$3.mp4); n=$(( ($3-$2)*65/100 )); ffmpeg -nostdin -v error -threads 1 -y -ss $(awk "BEGIN{print $n/30}") -i $f -frames:v 1 -vf "scale=150:-1,drawtext=text=$1:x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@.7" build/ub/$0.png' < build/ub/liste
cat build/ub/*.png | ffmpeg -v error -y -f image2pipe -c:v png -i - -vf "tile=13x7:padding=2" build/ub/u%d.jpg; wc -l < build/ub/liste; ls build/ub/*.jpg
