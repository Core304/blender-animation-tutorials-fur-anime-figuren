#!/bin/bash
# FOLGE=folge2 film/blatt.sh <name> <breite> einst[:anteil]...  wie bogen.sh, aber nur ein Prozess (wenn nebenbei gesprochen wird)
cd "$(dirname "$0")/.."; n=$1; w=$2; shift 2; timeout 100 node film/stills.cjs build/st $w "$@" 2>&1 | grep -v "GL Driver" | cut -c1-600
python3 - "$n" "$w" "$@" <<'P'
import sys; from PIL import Image
n,w,*a=sys.argv[1:]; w=int(w); h=round(w*16/9); c=min(8,len(a)); W=Image.new('RGB',(c*w,((len(a)-1)//c+1)*h))
for i,q in enumerate(a):
    try: W.paste(Image.open(f"build/st/{q.replace(':','_')}.jpg"),((i%c)*w,(i//c)*h))
    except Exception as e: print(q,e)
W.save(f'build/st/{n}.jpg',quality=88)
P
