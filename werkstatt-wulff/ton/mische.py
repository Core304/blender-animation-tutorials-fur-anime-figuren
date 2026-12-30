"""Tonspur: Stimmen, Geraeusche, Raumton. python3 ton/mische.py folge1 build/plan_folge1.json build/ton/folge1.wav"""
import json, sys, numpy as np, soundfile as sf; from scipy.signal import fftconvolve, butter, sosfilt
sys.path.insert(0, 'ton'); import klang as K
folge, plan, ziel = sys.argv[1:]; P = json.load(open(plan)); SR = 48000; N = int((P['dauer'] + .5) * SR); st = np.zeros((N, 2)); ge = np.zeros((N, 2)); E = P['einst']
def rein(B, y, t, v=1, pan=0):
    i = int(max(t, 0) * SR); n = min(len(y), N - i)
    if n > 0: B[i:i + n, 0] += y[:n] * v * np.cos((pan + 1) * np.pi / 4) * 1.414; B[i:i + n, 1] += y[:n] * v * np.sin((pan + 1) * np.pi / 4) * 1.414
def telefon(y): # Stimme aus dem Handy: schmales Band, leicht uebersteuert, gleich laut
    r = np.sqrt((y ** 2).mean()); q = sosfilt(butter(3, [360, 3300], 'band', fs=SR, output='sos'), y); q = np.tanh(q / (np.abs(q).max() + 1e-9) * 2.2); return q * r / np.sqrt((q ** 2).mean()) * .95
setz = lambda t: next((e[4] for e in E if e[1] <= t < e[2]), '')
for z in P['zeilen']:
    y, _ = sf.read(f"build/ton/{folge}/{z['id']}.wav"); y = sosfilt(butter(2, 70, 'high', fs=SR, output='sos'), y); y = telefon(y) if z.get('tel') else y; y = K.hall(K.tp(y, 2600), K.HALL, .30) * .62 if z.get('fern') else y; h, w = (K.HALL, .055) if setz(z['t0'] + .1) == 'halle' else (K.KLEIN, .07); n = K.hall(y, h, w); n[:len(y)] += 0; rein(st, n, z['t0'])
L = {'zieh': .34, 'drift': .30, 'kreisel': .40, 'schwall': .85, 'tropf': .40, 'pfeif': .20, 'glas': .22, 'husten': .24, 'husten2': .22, 'flrollen': .28, 'stampf': .7, 'kau': .30, 'rollo': .22, 'dong': .40, 'automatan': .30, 'wind': .20, 'schuss': .34, 'rumpel': .34, 'pfanne': .30, 'schluckauf': .40, 'gummi': .22, 'druck': .16, 'schleif': .30, 'zug': .16, 'puste': .20, 'schluck': .34, 'schnarch': .34, 'schnarch2': .34, 'hahn': .30, 'giess': .26, 'gruppe': .24, 'schreck': .5, 'lach:mueser': .30, 'lach:jona': .28, 'lach:gino': .28, 'lach:kuzey': .28, 'lach:sebastian': .28, 'wumm': .75, 'schlag': .8, 'klack': .6, 'alarm': .16, 'schaum': .5, 'dampf': .32, 'kichern': .16, 'schritte': .4, 'karte': .22, 'piep': .12, 'pling': .30, 'plopp': .3, 'zisch': .42, 'schnitt': .30, 'schwirr': .35, 'mopp': .35, 'tuer': .38, 'flackern': .30, 'klirren': .22, 'knister': .35, 'kurzschluss': .6, 'ausfall': .4, 'trommelan': .35, 'trommelaus': .35, 'quietsch': .22, 'riegel': .6, 'klopf': .75, 'schluck': .35, 'klopfmetall': .3, 'blubb': .28, 'schloss': .7, 'schluessel': .30, 'tipp': .4, 'summen': .15, 'ruettel': .5, 'abriss': .6, 'schlosszu': .85, 'uhr': .12, 'boing': .75, 'strahl': .42, 'rollen': .30, 'saus': .55, 'grummeln': .55, 'bersten': .95, 'rutschen': .42, 'biss': .45, 'wusch': .6}
for t in P['toene']:
    nm = t['n'].rstrip('|')   # 'strahl|': endet mit der Einstellung
    if nm in ('halle', 'raum'): continue
    y = K.klang(nm)
    if nm != t['n']: e = next(e for e in E if e[1] <= t['t'] + .06 < e[2]); m = int((e[2] + .1 - t['t']) * SR); y = y[:m].copy(); f = min(len(y), int(.18 * SR)); y[-f:] *= np.linspace(1, 0, f)
    rein(ge, y, t['t'], t['v'] * L.get(nm, .4), t.get('pan', 0))
i = 0
while i < len(E): # Raumton je Schauplatz am Stueck
    j = i
    while j + 1 < len(E) and E[j + 1][4] == E[i][4]: j += 1
    if E[i][4]: d = E[j][2] - E[i][1]; b = np.stack([K.ein(K.bett(E[i][4], d), .08, .10) for _ in 'LR'], 1); a = int(E[i][1] * SR); n = min(len(b), N - a); ge[a:a + n] += b[:n] * (1.0 if E[i][4] == 'halle' else .55)
    i = j + 1
sp = np.convolve(np.abs(st).max(1), np.ones(4800) / 4800, 'same'); ge *= (1 - .45 * np.clip(sp / .05, 0, 1))[:, None]; x = st * 1.0 + ge
aus = [e for e in E if e[0] in ('s8', 'ende', 'nz')]
if aus: a = int((aus[0][2] - .42) * SR); m = np.ones(N); m[a:a + int(1.2 * SR)] = np.linspace(1, .0, int(1.2 * SR)) ** 2; m[a + int(1.2 * SR):] = 0; x = x * m[:, None] + 0
x = np.tanh(x * 1.0); sf.write(ziel, x.astype(np.float32), SR); print('Dauer', round(N / SR, 1), 'Spitze', round(float(np.abs(x).max()), 2))
