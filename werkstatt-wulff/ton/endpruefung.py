"""Verstaendlichkeit der fertigen Mischung: jede Zeile aus dem Film ausschneiden und mit Whisper gegenhoeren.
/opt/tts/bin/python ton/endpruefung.py <folge> <film.mp4|wav>      schneller in zwei Haelften: TEIL=0/2 und TEIL=1/2"""
import sys, json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
folge, q = sys.argv[1:3]; P = json.load(open(f'build/plan_{folge}.json'))
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', q, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
import os
W = WhisperModel('/opt/modelle/whisper', device='cpu', compute_type='int8', cpu_threads=2)
T = {z['id']: z['text'] for z in json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/{folge}.js').then(m=>console.log(JSON.stringify(m.zeilen)))"]))}
for z in P['zeilen']: z['text'] = T[z['id']]
i, n = map(int, os.environ.get('TEIL', '0/1').split('/')); P['zeilen'] = P['zeilen'][i::n]
k = lambda s: re.sub(r'[^a-zäöüß0-9 ]', '', s.lower())
for z in P['zeilen']:
    y = x[max(0, int((z['t0'] - .25) * 16000)):int((z['t0'] + z['dur'] + .35) * 16000)]
    t = ' '.join(s.text.strip() for s in W.transcribe(y, language='de', beam_size=5, initial_prompt='Muruck. Wulff. Herr Kühl. Eitel, Kuzey, Gino, Skat.')[0]); r = difflib.SequenceMatcher(None, k(z['text']), k(t)).ratio(); print(f"{z['id']:4} {r*100:4.0f} %  {t}" + ('' if r > .85 else f"   <- soll: {z['text']}"), flush=True)
