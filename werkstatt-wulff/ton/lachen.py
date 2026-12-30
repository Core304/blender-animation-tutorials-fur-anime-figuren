"""Echtes Lachen einer Folge. python3 ton/lachen.py folge5 -> build/ton/<folge>/<id>.wav, Eintraege in ruelps.json (Dauer, Huelle)
   Vorlagen: ton/echt/*.flac (CC0). Jede Figur hat ihr eigenes Lachen: Nummer, Tempo (<1 tiefer)."""
import json, os, subprocess, sys, numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt, sosfiltfilt, stft, istft
SR = 48000; WER = {'mueser': ('119459', .80), 'jona': ('380100', .93), 'gino': ('203719', .92), 'sebastian': ('190627', .88), 'erhan': ('190627', .78), 'kuzey': ('267159', .95), 'lars': ('148915', .90), 'eitel': ('421723', .90), 'wulff': ('421723', 1.12)}
f = lambda x, a, art: sosfilt(butter(2, a, art, fs=SR, output='sos'), x)
def ruhig(x):   # Rauschen der Aufnahme leise machen
    F, t, S = stft(x, SR, nperseg=2048, noverlap=1536); A = np.abs(S); r = np.percentile(A, 12, axis=1, keepdims=True) * 1.8; g = np.clip(1 - (r / (A + 1e-9)) ** 2, .06, 1); g = np.apply_along_axis(lambda q: np.convolve(q, np.ones(3) / 3, 'same'), 1, g); return istft(S * g, SR, nperseg=2048, noverlap=1536)[1]
def lache(wer, von=0, bis=None, tempo=None):
    n, v = WER[wer]; v = tempo or v; x, _ = sf.read(f'ton/echt/{n}.flac'); x = f(ruhig(x), 90, 'high')[int(von * SR):int(bis * SR) if bis else None]; x = np.interp(np.arange(0, len(x), v), np.arange(len(x)), x); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); a = np.where(e > e.max() * .06)[0]; x = x[max(a[0] - 600, 0):a[-1] + 1800]; x[:200] *= np.linspace(0, 1, 200); x[-1600:] *= np.linspace(1, 0, 1600)
    if wer == 'mueser': x = x + .45 * f(x, 230, 'low')
    return x / np.abs(x).max()
def fertig(y, z=.15): rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)); return np.tanh(y * (z / rms) * 1.05) / 1.05
def huelle(y): h = np.sqrt(np.maximum(sosfiltfilt(butter(2, 14, fs=SR, output='sos'), y ** 2), 0)); return np.clip(h / np.percentile(h, 93), 0, 1)[::800]
if __name__ == '__main__':
    folge = sys.argv[1]; m = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/{folge}.js').then(m=>console.log(JSON.stringify([m.zeilen,m.lachen||{{}}])))"])); D = f'build/ton/{folge}'; p = f'{D}/ruelps.json'; out = json.load(open(p)) if os.path.exists(p) else {}
    for z in m[0]:
        if not z.get('lacht'): continue
        y = fertig(lache(z['wer'], *m[1].get(z['id'], []))); sf.write(f"{D}/{z['id']}.wav", y, SR); h = huelle(y); out[z['id']] = dict(dur=round(len(y) / SR, 3), huelle=[round(float(v), 2) for v in h]); print(z['id'], z['wer'], out[z['id']]['dur'], 'Spitze', round(float(np.abs(y).max()), 2))
    json.dump(out, open(p, 'w'))
