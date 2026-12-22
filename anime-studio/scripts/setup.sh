#!/usr/bin/env bash
# Blender ohne Oberflaeche einrichten (Linux-Container). Danach: "$VENV/bin/python" figur3d.py --out ./ausgabe
# bpy 5.3.1 braucht Python 3.13.
set -euo pipefail
VENV="${1:-$HOME/blender-venv}"
if ! ldconfig -p | grep -q libEGL.so.1 || [ ! -e /usr/share/vulkan/icd.d/lvp_icd.json ]; then
  # EEVEE braucht Vulkan/EGL; Mesa liefert beides in Software, also ohne Grafikkarte
  apt-get update -qq
  apt-get install -y -qq libegl1 libgl1 libgl1-mesa-dri mesa-vulkan-drivers ffmpeg
fi
[ -x "$VENV/bin/python" ] || python3.13 -m venv "$VENV"
"$VENV/bin/pip" install -q "bpy==5.3.1"
"$VENV/bin/python" -c "import bpy; print('Blender', bpy.app.version_string, 'bereit')"
