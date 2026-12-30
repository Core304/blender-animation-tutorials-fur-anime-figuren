"""Muesers Sprache: alle Ruelpser einer Folge. python3 ton/ruelps.py folge4  -> build/ton/<folge>/<id>.wav und ruelps.json (Dauer, Huelle)
   Vorlagen: ton/ruelps/*.flac (CC0). Alles etwas tiefer, damit es zu seinem Bauch passt."""
import json, sys, numpy as np, soundfile as sf; from scipy.signal import resample_poly, butter, sosfilt, sosfiltfilt
sys.path.insert(0, 'ton'); from klang import hall, HALL, KLEIN, T, ab
SR = 48000; folge = sys.argv[1] if len(sys.argv) > 1 else 'folge4'
def f(x, a, art): return sosfilt(butter(2, a, art, fs=SR, output='sos'), x)
def lade(n, tief=.86, von=None, bis=None):   # tief < 1: tiefer und laenger
    x, sr = sf.read(f'ton/ruelps/{n}.flac'); x = x[int((von or 0) * sr):int(bis * sr) if bis else None]; x = resample_poly(x, SR, sr) if sr != SR else x
    x = np.interp(np.arange(0, len(x), tief), np.arange(len(x)), x); x = f(x, 60, 'high'); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); a = np.where(e > e.max() * .06)[0]; x = x[max(a[0] - 700, 0):a[-1] + 2400]
    n = 160; x[:n] *= np.linspace(0, 1, n); m = 2200; x[-m:] *= np.linspace(1, 0, m); return x / np.abs(x).max()
def dick(x, d=1.5): y = np.tanh(x * d) / np.tanh(d); return y + .5 * f(y, 170, 'low')                  # Bauch dazu
def reihe(*t):  # aneinander, mit kurzer Ueberblendung
    o = t[0]
    for y in t[1:]: n = int(.05 * SR); o = np.concatenate([o[:-n], o[-n:] * np.linspace(1, 0, n) + y[:n] * np.linspace(0, 1, n), y[n:]])
    return o
def sprich(wort, traeger, form=.88, streck=1.35):   # Wort mit Ruelps statt Stimme: Klangfarbe vom Wort, Grundton vom Ruelpser
    N, H = 1536, 256; w = np.hanning(N); n = int(len(wort) * streck); tr = np.tile(traeger, n // len(traeger) + 2)[:n + N]; o = np.zeros(n + 2 * N); fr = np.arange(N // 2 + 1)
    glatt = lambda M, k: np.exp(np.convolve(np.log(M + 1e-5), np.hanning(k) / np.hanning(k).sum(), 'same'))
    for i in range(0, n, H):
        j = int(i / streck); a = wort[j:j + N]; a = np.pad(a, (0, N - len(a))); A = np.abs(np.fft.rfft(a * w)); E = np.interp(fr / form, fr, glatt(A, 25)); C = np.fft.rfft(tr[i:i + N] * w); C = C / glatt(np.abs(C), 25); o[i:i + N] += np.fft.irfft(C * E) * w
    return o[:n + 1200] / np.abs(o).max()
def alle():
    lang = lade('391296'); R = {}
    if folge == 'folge6': return {'m1': dick(lade('277044')), 'm2': dick(reihe(lade('346022', .80), lang))}
    if folge == 'folge7': mb = reihe(lade('346022', .72), lade('345731', .70)); t = np.arange(len(mb)) / SR; return {'br': dick(lade('346022', .88)), 'bo': hall(f(dick(mb * (1 + .25 * np.sin(2 * np.pi * 47 * t)), 2.3), 2600, 'low'), HALL, .55)[:len(mb) + int(.8 * SR)]}   # aus Maschine 7
    if folge == 'folge5': return {'m1': dick(lade('346022')), 'm2': lade('245742', .95), 'm3': dick(reihe(lang, lade('416969', .92)))}
    R['m1'] = dick(lade('346022')); R['m2'] = dick(lade('221516')); R['m3'] = dick(reihe(lang, lade('416969', .92))); R['m4'] = lade('245742', .95); R['m5'] = dick(lade('232451'))
    mw, sr = sf.read('ton/ruelps/muruck.flac'); R['m6'] = dick(sprich(mw / np.abs(mw).max(), lade('346022', .9, .2, 1.4), .88, 1.9), 2.2)
    R['m7'] = lade('245749', .95); R['m8'] = dick(lade('232456'))
    g = lade('321581', .84); n = int(5.0 * SR); cs = np.concatenate([[0], np.cumsum(np.abs(g))]); i = int((cs[n:] - cs[:-n]).argmax()); g = g[i:i + n]; g[-9000:] *= np.linspace(1, 0, 9000); l2 = reihe(lade('346022', .78), lade('391296', .74)); l2 = np.pad(l2, (0, max(0, n - len(l2))))[:n]; t = np.arange(n) / SR
    s = np.sqrt(np.convolve(g ** 2 + l2 ** 2, np.ones(1200) / 1200, 'same')); bass = np.sin(2 * np.pi * np.cumsum(42 + 10 * np.sin(2 * np.pi * 7 * t)) / SR) * s
    R['m9'] = hall(dick(g * .9 + l2 * .75, 2.4) + 1.1 * bass, HALL, .22) * 1
    R['m10'] = lade('245742', .82); R['m11'] = dick(lade('182871')); R['m12'] = dick(lade('277044')); R['m13'] = dick(lade('389463'))
    ma = reihe(lade('345731', .62), lade('346022', .60)); t = np.arange(len(ma)) / SR; R['m14'] = hall(f(dick(ma * (1 + .3 * np.sin(2 * np.pi * 61 * t)), 2.2), 1500, 'low'), HALL, .75)[:len(ma) + int(1.0 * SR)]   # aus der Trommel
    return R
if __name__ == '__main__':
    out = {}
    for k, y in alle().items():
        y = np.asarray(y, float); rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)); y = np.tanh(y * ({'m9': .24, 'm4': .10, 'm7': .10, 'm10': .10, 'm14': .16, 'bo': .22, 'br': .24, **({'m2': .20} if folge == 'folge6' else {})}.get(k, .15) / rms) * 1.05) / 1.05; m = min(3000, len(y) // 4); y[-m:] *= np.linspace(1, 0, m); sf.write(f'build/ton/{folge}/{k}.wav', y, SR)
        h = np.sqrt(np.maximum(sosfiltfilt(butter(2, 11, fs=SR, output='sos'), y ** 2), 0)); h = np.clip(h / np.percentile(h, 93), 0, 1)[::800]; out[k] = dict(dur=round(min(len(y) / SR, (np.where(h > .10)[0][-1] + 4) / 60), 3), huelle=[round(float(v), 2) for v in h]); print(k, out[k]['dur'], 'Spitze', round(float(np.abs(y).max()), 2))
    json.dump(out, open(f'build/ton/{folge}/ruelps.json', 'w'))
