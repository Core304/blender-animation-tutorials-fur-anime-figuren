"""Verstaendlichkeit der fertigen Mischung: jede Zeile aus dem Film ausschneiden und mit Whisper gegenhoeren.
/opt/tts/bin/python ton/endpruefung.py <film.mp4|wav> [plan.json]"""
import sys, json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
q = sys.argv[1]; P = json.load(open(sys.argv[2] if len(sys.argv) > 2 else 'build/st/plan.json'))
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', q, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
import os
W = WhisperModel('/opt/modelle/whisper', device='cpu', compute_type='int8', cpu_threads=2)
T = {z['id']: z['text'] for z in json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/folge1.js').then(m=>console.log(JSON.stringify(m.zeilen)))"]))}
for z in P['zeilen']: z['text'] = T[z['id']]
k = lambda s: re.sub(r'[^a-zäöüß0-9 ]', '', s.lower())
for z in P['zeilen']:
    y = x[max(0, int((z['t0'] - .25) * 16000)):int((z['t0'] + z['dur'] + .35) * 16000)]
    t = ' '.join(s.text.strip() for s in W.transcribe(y, language='de', beam_size=5, initial_prompt='Muruck. Wulff. Herr Kühl. Eitel, Kuzey, Gino, Skat.')[0]); r = difflib.SequenceMatcher(None, k(z['text']), k(t)).ratio(); print(f"{z['id']:4} {r*100:4.0f} %  {t}" + ('' if r > .85 else f"   <- soll: {z['text']}"), flush=True)
