"""Verstaendlichkeit pruefen, besten Take waehlen, Wortzeiten und Huellkurve schreiben. /opt/tts/bin/python ton/pruefe.py folge1 [id=take ...]
   Schneller: vorher nur anhoeren, in zwei Haelften gleichzeitig: TEIL=0/2 und TEIL=1/2"""
import json, subprocess, sys, os, glob, re, difflib, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfiltfilt
from faster_whisper import WhisperModel
folge, *fest = sys.argv[1:]; fest = dict(f.split('=') for f in fest); Z = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/{folge}.js').then(m=>console.log(JSON.stringify(m.zeilen)))"]))
W = WhisperModel('/opt/modelle/whisper', device='cpu', compute_type='int8', cpu_threads=2 if os.environ.get('TEIL') else 4); D = f'build/ton/{folge}'; cache = f'{D}/gehoert.json'; TEIL = os.environ.get('TEIL'); C = {}
for q in sorted(glob.glob(f'{D}/gehoert*.json')): C.update(json.load(open(q)))
if TEIL: i, n = map(int, TEIL.split('/')); Z = Z[i::n]; cache = f'{D}/gehoert_{i}.json'
ZAHL = {'97': 'siebenundneunzig', '1997': 'siebenundneunzig', '412': 'vierhundertzwölf', '7': 'sieben', '18': 'achtzehn', '20': 'zwanzig', '1': 'eins', '2': 'zwei', '10': 'zehn', '3': 'drei', '6': 'sechs', '0': 'null', 'wulf': 'wulff', 'wolf': 'wulff', 'kühl': 'kühl', 'habs': 'habs'}
nz = lambda w: (lambda q: ZAHL.get(q, q))(re.sub(r"[^\wäöüß]", '', w.lower()))
def lies(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1); x = resample_poly(x, 2, 1) if sr == 24000 else x; return x, 48000
def schneide(x, sr):
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); an = np.where(e > e.max() * .02)[0]; a, b = max(an[0] - int(.03 * sr), 0), min(an[-1] + int(.09 * sr), len(x)); y = x[a:b].copy(); n = 240; y[:n] *= np.linspace(0, 1, n); m = int(.05 * sr); y[-m:] *= np.linspace(1, 0, m); return y
out = {}
RU = json.load(open(f'{D}/ruelps.json')) if os.path.exists(f'{D}/ruelps.json') else {}
for z in Z:
    if z.get('laut'): out[z['id']] = {**RU[z['id']], 'worte': [{'w': z['text'], 'a': 0, 'b': RU[z['id']]['dur']}]}; continue   # Ruelpser: ton/ruelps.py
    alle = []; soll = z['text'].split(); sn = [nz(w) for w in soll]
    for p in sorted(glob.glob(f"{D}/{z['id']}_*.wav")):
        x, sr = lies(p); y = schneide(x, sr); k = os.path.basename(p) + str(os.path.getmtime(p))
        if k not in C:
            s, _ = W.transcribe(resample_poly(y, 1, 3).astype(np.float32), language='de', word_timestamps=True, beam_size=5, initial_prompt='Muruck. Wulff. Herr Kühl. Eitel, Kuzey, Gino, Skat.', condition_on_previous_text=False); C[k] = [[w.word.strip(), w.start, w.end] for q in s for w in q.words]; json.dump(C, open(cache + '.neu', 'w')); os.replace(cache + '.neu', cache)
        ist = C[k]; ih = [nz(w[0]) for w in ist]; g = difflib.SequenceMatcher(None, ' '.join(sn), ' '.join(ih)).ratio(); alle.append((g, len(y) / sr, p, y, ist, ih))
    if not alle: continue
    med = np.median([a[1] for a in alle]); ma = re.compile(r'_(\d+)\.wav$'); b = next((a for a in alle if ma.search(a[2])[1] == fest.get(z['id'])), None) or max(alle, key=lambda a: a[0] - .12 * abs(a[1] / med - 1)); g, d, p, y, ist, ih = b
    # Wortzeiten auf den Text uebertragen
    T = [None] * len(soll)
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, sn, ih, autojunk=False).get_opcodes():
        if op == 'equal':
            for i, j in zip(range(i0, i1), range(j0, j1)): T[i] = ist[j][1:3]
        elif i1 > i0 and j1 > j0:
            a, e = ist[j0][1], ist[j1 - 1][2]; L = np.cumsum([0] + [len(w) + 1 for w in sn[i0:i1]]); L = L / L[-1]
            for q, i in enumerate(range(i0, i1)): T[i] = [a + (e - a) * L[q], a + (e - a) * L[q + 1]]
    for i in range(len(T)):
        if T[i] is None:
            a = T[i - 1][1] if i else 0; n = next((T[q][0] for q in range(i + 1, len(T)) if T[q]), d - .05); r = next((q for q in range(i + 1, len(T)) if T[q]), len(T)); T[i] = [a, a + max((n - a) / (r - i), .05)]
    t = 0; wo = []
    for w, (a, e) in zip(soll, T): a = max(a, t); e = max(e, a + .06); wo.append({'w': w, 'a': round(a, 3), 'b': round(min(e, d), 3)}); t = e
    rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)); y = y * (.11 / rms); y = np.tanh(y * 1.05) / 1.05; sf.write(f"{D}/{z['id']}.wav", y, 48000); h = np.sqrt(np.maximum(sosfiltfilt(butter(2, 11, fs=48000, output='sos'), y ** 2), 0)); h = np.clip(h / np.percentile(h, 93), 0, 1); hu = h[::800]
    out[z['id']] = {'dur': round(len(y) / 48000, 3), 'worte': wo, 'huelle': [round(float(v), 2) for v in hu]}
    print(f"{z['id']:4} {z['wer']:9} {g:.2f} {d:5.2f}s {os.path.basename(p):10} {' '.join(w[0] for w in ist)}", ' '.join(f'{a[0]:.2f}' for a in alle), flush=True)
if TEIL: sys.exit()
json.dump(C, open(cache, 'w')); json.dump(out, open(f'build/zeiten_{folge}.json', 'w')); print('gesamt', round(sum(v['dur'] for v in out.values()), 1))
