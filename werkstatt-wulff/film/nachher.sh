#!/bin/bash
# film/nachher.sh <pid> <folge> <einstellung...>  -> wartet auf den laufenden Render, wirft die genannten Stuecke weg und rendert alles Fehlende
cd "$(dirname "$0")/.."; P=$1; F=$2; shift 2; while kill -0 "$P" 2>/dev/null; do sleep 3; done
for e in "$@"; do rm -f build/teile/$F/${e}_[0-9]_*; done; exec python3 film/alles.py "$F" 4
