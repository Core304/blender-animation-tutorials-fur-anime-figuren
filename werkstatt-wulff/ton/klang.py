"""Alle Geraeusche der Serie, selbst erzeugt (keine Musik). klang(name) -> Mono-Signal, 48 kHz."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; rng = np.random.default_rng(7)
def T(d): return np.arange(int(d * SR)) / SR
def R(d): return rng.standard_normal(int(d * SR))
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def tp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def ab(t, k): return np.exp(-t * k)
def ein(x, a=.004, e=.02): n, m = int(a * SR), int(e * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def klingel(d, f, k, a=None): t = T(d); return sum((a[i] if a else 1 / (i + 1)) * np.sin(2 * np.pi * q * t + i) * ab(t, k * (1 + .35 * i)) for i, q in enumerate(f))
def raum(d=1.6, k=4.2, f=5200): h = tp(R(d) * ab(T(d), k), f); h[:int(.012 * SR)] = 0; return h / np.sqrt((h ** 2).sum())
HALL, KLEIN = raum(2.6, 2.6, 4200), raum(.5, 11, 6000)
def hall(x, h, w): y = fftconvolve(np.concatenate([x, np.zeros(len(h))]), h); y = y[:len(x) + len(h)]; y[:len(x)] += x / max(w, 1e-3) if w else 0; return y * w
def lege(d, *s):
    x = np.zeros(int(d * SR))
    for t, y, v in s: i = int(t * SR); n = min(len(y), len(x) - i); x[i:i + n] += y[:n] * v
    return x
def norm(x, p=.9): return x / (np.abs(x).max() + 1e-9) * p
def tick(f=2500, k=140, d=.06): t = T(d); return np.sin(2 * np.pi * f * t) * ab(t, k) + bp(R(d), 1500, 9000) * ab(t, k * 1.6) * .5
def metall(d, fs, k, stoss=.5): t = T(d); return klingel(d, fs, k) + bp(R(d), 300, 6000) * ab(t, 60) * stoss
K = {}
def k(f): K[f.__name__] = f; return f
@k
def wumm():
    t = T(1.5); f = 38 + 60 * ab(t, 14); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * ab(t, 3.2); return hall(ein(np.tanh(1.8 * x) + .35 * tp(R(1.5), 260) * ab(t, 9) * 2 + .25 * bp(R(1.5), 90, 900) * ab(t, 16)), HALL, .30)
@k
def schnitt(): t = T(.22); return ein(bp(R(.22), 300, 2600) * np.sin(np.pi * np.minimum(t / .22, 1)) ** 2 * .4 + np.sin(2 * np.pi * 70 * t) * ab(t, 18) * .8) * .5
@k
def schwirr(): d = .55; t = T(d); x = R(d); y = sum(bp(x, 250 * 2 ** i, 420 * 2 ** i) * np.exp(-((t - .12 - i * .07) / .07) ** 2) for i in range(5)); return ein(y)
@k
def zisch():
    d = 1.3; t = T(d); knack = tick(1500, 90, .08); z = hp(R(d), 3200) * (ab(t, 5.5) + .12 * ab(t, 1.6)) * np.minimum(t / .006, 1); bl = np.zeros(len(t))
    for _ in range(60): i = rng.integers(int(.25 * SR), int(1.2 * SR)); q = tick(rng.uniform(2500, 6000), 400, .012); n = min(len(q), len(bl) - i); bl[i:i + n] += q[:n] * rng.uniform(.05, .22)
    return ein(lege(d, (0, knack, .9), (.02, z, .55)) + bl, .001) + 0
@k
def schluck():
    s = []
    for i in range(3): t = T(.16); f = 230 + 330 * (t / .16) ** 2; s.append((.02 + i * .24, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .16) ** 2 * .8 + tp(R(.16), 700) * np.sin(np.pi * t / .16) * .3, 1 - i * .15))
    return lege(.85, *s)
@k
def karte(): t = T(.09); return ein(hp(R(.09), 1800) * ab(t, 55) * .8 + np.sin(2 * np.pi * 190 * t) * ab(t, 60), .001)
@k
def piep(): t = T(.11); b = np.sin(2 * np.pi * 2093 * t) * .5; return lege(.36, (0, ein(b), 1), (.17, ein(b), 1))
@k
def knister():
    d = .55; x = np.zeros(int(d * SR))
    for i in range(70): a = rng.integers(0, len(x) - 700); n = rng.integers(60, 600); x[a:a + n] += hp(R(n / SR + .001), 1500)[:n] * rng.uniform(.2, 1) * np.linspace(1, 0, n)
    return ein(x + .5 * np.sign(np.sin(2 * np.pi * 100 * T(d))) * hp(R(d), 2500) * ab(T(d), 5))
@k
def kurzschluss(): d = 1.0; t = T(d); return hall(lege(d, (0, K['knister'](), 1.0), (0, tp(R(d), 900) * ab(t, 16) * 3, 1), (0, np.sin(2 * np.pi * np.cumsum(55 + 80 * ab(t, 20)) / SR) * ab(t, 7), 1.1), (.12, K['knister'](), .6), (.30, K['knister'](), .4)), KLEIN, .35)
@k
def ausfall(): d = 1.5; t = T(d); f = 100 * (1 - t / d) ** 1.4 + 18; p = 2 * np.pi * np.cumsum(f) / SR; return ein(tp(np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p), 700) * (1 - t / d), .002)
@k
def klopfmetall(): return hall(lege(.6, (0, metall(.5, [310, 545, 830, 1240], 16), 1), (.21, metall(.4, [318, 552, 850, 1230], 18), .7)), HALL, .18)
def schritt(h): t = T(.13); return tp(R(.13), 420 + 260 * h) * ab(t, 34) * 2.4 + hp(R(.13), 2600) * ab(t, 90) * .25
@k
def schritte(): return hall(lege(1.0, *[(i * .155 + rng.uniform(0, .01), schritt(i % 2), 1 - .08 * i) for i in range(6)]), HALL, .16)
@k
def mopp(): t = T(.5); return ein(lege(.62, (0, tp(R(.5), 1800) * ab(t, 13) * 1.4, 1), (0, np.sin(2 * np.pi * 95 * t) * ab(t, 30), .8), (.10, bp(R(.5), 700, 4200) * np.sin(np.pi * t / .5) ** 2, .25), (.02, klingel(.3, [410, 980], 30), .3)))
@k
def tuer():
    d = 1.3; t = T(d); f = 380 + 90 * np.sin(2 * np.pi * 1.6 * t) + 60 * t; q = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (np.sin(2 * np.pi * 23 * t) > .3) * np.sin(np.pi * np.minimum(t / .8, 1)); return hall(lege(d, (0, tick(900, 60, .1), .8), (.10, bp(q, 500, 3000) * .22, 1), (.85, tp(R(.3), 380) * ab(T(.3), 20) * 3, .8)), KLEIN, .3)
@k
def flackern():
    x = np.zeros(int(1.4 * SR))
    for a in (0, .11, .26, .34, .58, .73, .95, 1.1): q = tick(3400, 200, .03) + 0; i = int(a * SR); x[i:i + len(q)] += q * .7; b = np.sin(2 * np.pi * 100 * T(.07)) * .25 + hp(R(.07), 4000) * .08; x[i:i + len(b)] += ein(b)
    return x
@k
def klirren(): s = [(i * .043 + rng.uniform(0, .012), klingel(.25, [2650 + rng.uniform(-60, 60), 4120, 6230], 26), .7 * np.exp(-i * .10)) for i in range(18)]; return lege(1.1, *s)
@k
def kichern():
    s = []
    for v, f0 in enumerate((128, 152)):
        for i in range(5): d = .10; t = T(d); f = f0 * (1.25 - .06 * i) * (1 - .8 * t); p = 2 * np.pi * np.cumsum(f) / SR; g = sum(np.sin(n * p) / n ** .7 for n in range(1, 22)); y = bp(g, 480, 900) + .8 * bp(g, 1100, 1700) + .5 * bp(R(d), 900, 3000); s.append((.02 + v * .07 + i * .155, y * np.sin(np.pi * t / d) ** 1.3, (.9 - .13 * i) * (.8 if v else 1)))
    return hall(lege(1.0, *s), KLEIN, .3)
@k
def klack(): return hall(lege(.4, (0, tick(1100, 70, .1), 1), (.004, metall(.3, [180, 420, 1100], 30), .8), (.055, tick(2100, 110, .06), .5)), KLEIN, .35)
@k
def trommelan(): d = 2.6; t = T(d); f = 24 + 26 * np.minimum(t / 1.6, 1); p = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(n * p) / n for n in (1, 2, 3, 5)) * np.minimum(t / 1.2, 1); s = [(q, metall(.5, [96, 210, 355], 9), .8) for q in (.5, 1.25, 1.85, 2.3)]; return ein(hall(tp(x, 500) * .6 + lege(d, *s), HALL, .22), .05, .5)
@k
def trommelaus(): d = 1.5; t = T(d); f = 52 * (1 - t / d) ** .8 + 12; p = 2 * np.pi * np.cumsum(f) / SR; return ein(tp(sum(np.sin(n * p) / n for n in (1, 2, 3, 5)), 500) * (1 - t / d) ** .5 + lege(d, *[(q, metall(.4, [96, 210, 355], 10), .5) for q in (.2, .5, .95)]), .03, .3)
@k
def alarm(): d = 2.7; t = T(d); f = np.where((t * 1.114) % 1 < .5, 415, 330); p = 2 * np.pi * np.cumsum(f) / SR; x = tp(sum(np.sin(n * p) / n for n in (1, 3, 5, 7)), 2300); return ein(hall(x * .5, HALL, .25), .01, 1.5)
@k
def schaum(): d = 2.6; t = T(d); x = bp(R(d), 350, 5200) * (np.minimum(t / .06, 1) * ab(t, 1.5)) + .5 * tp(R(d), 300) * ab(t, 2.5) * 2; return ein(hall(x, HALL, .2) + 0, .01, .8)
@k
def blubb():
    s = []
    for i in range(16): d = rng.uniform(.03, .07); t = T(d); f = rng.uniform(420, 1100) * (1 + 7 * t); s.append((rng.uniform(0, .9), np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d), rng.uniform(.2, .8)))
    return lege(1.1, *s)
@k
def schlag(): d = 1.2; t = T(d); return hall(lege(d, (0, np.sin(2 * np.pi * np.cumsum(48 + 70 * ab(t, 22)) / SR) * ab(t, 7), 1.2), (0, metall(d, [112, 187, 301, 466, 743], 7), .7), (0, tp(R(d), 1400) * ab(t, 30) * 2, 1), (.07, tick(1500, 60, .1), .5), (.16, klingel(.5, [890, 1340], 18), .25)), HALL, .42)
@k
def riegel(): return hall(lege(1.0, (0, metall(.5, [240, 512, 905, 1480], 12), 1), (.30, metall(.6, [150, 322, 610], 8), 1.1), (.31, tick(900, 60, .1), .8)), HALL, .3)
@k
def quietsch(): d = 2.0; t = T(d); f = 420 + 170 * np.sin(np.pi * t / d) + 25 * np.sin(2 * np.pi * 5.3 * t); p = 2 * np.pi * np.cumsum(f) / SR; x = (np.sin(p) + .5 * np.sin(2.01 * p) + .3 * np.sin(3.98 * p)) * (.55 + .45 * np.sin(2 * np.pi * 31 * t)) * np.sin(np.pi * t / d) ** .6; return hall(ein(x) * .5, HALL, .35)
@k
def dampf(): d = 3.0; t = T(d); return ein(hall(hp(bp(R(d), 700, 9000), 900) * np.minimum(t / .1, 1) * ab(t, 1.15), HALL, .2), .02, .8)
@k
def pling(): return hall(lege(1.0, (0, klingel(.9, [1318, 2637, 3950], 7), .8), (.09, klingel(.9, [1760, 3520, 5270], 7), .8)), KLEIN, .15)
@k
def plopp(): t = T(.12); return ein(np.sin(2 * np.pi * np.cumsum(380 + 900 * t / .12) / SR) * np.sin(np.pi * t / .12) ** 1.2)
@k
def klopf(): return hall(lege(.6, (0, metall(.5, [128, 243, 402, 688], 13), 1.1), (0, np.sin(2 * np.pi * 72 * T(.3)) * ab(T(.3), 18), 1)), HALL, .40)
@k
def abschalten(): return K['ausfall']()
@k
def schloss(): s = lambda f: lege(.45, (0, tick(1500, 90, .08), .5), (.05, metall(.3, [f, f * 2.3, f * 4.1], 26), .9), (.055, np.sin(2 * np.pi * 85 * T(.12)) * ab(T(.12), 30), 1.1)); return hall(lege(1.6, (0, s(260), .8), (.16, bp(R(.35), 900, 4200) * np.sin(np.pi * T(.35) / .35) ** 2, .10), (.78, s(205), 1.1)), HALL, .25)
@k
def schluessel(): return lege(1.0, *[(a, klingel(.35, [2210 * q, 3570 * q, 5480 * q], 15), v) for a, q, v in ((0, 1, .8), (.07, 1.12, .5), (.15, .94, .6), (.27, 1.05, .35), (.44, 1.0, .22))])
@k
def tipp(): return lege(.2, (0, tick(1900, 160, .05), .7), (.002, np.sin(2 * np.pi * 240 * T(.06)) * ab(T(.06), 70), 1))
@k
def summen(): d = 2.4; t = T(d); return ein(tp(np.sign(np.sin(2 * np.pi * 50 * t)) * .5 + .3 * np.sin(2 * np.pi * 100 * t), 700) * (1 + .3 * np.sin(2 * np.pi * 7 * t)), .4, .5)
@k
def schlosszu(): return hall(lege(1.4, (0, tick(1500, 90, .08), .6), (.05, metall(.35, [215, 505, 880], 22), 1.0), (.055, np.sin(2 * np.pi * 70 * T(.2)) * ab(T(.2), 20), 1.4)), HALL, .32)
@k
def ruettel():
    s = [(i * .115 + rng.uniform(0, .02), lege(.3, (0, tp(R(.2), 700) * ab(T(.2), 40) * 2.2, 1), (0, metall(.25, [230, 540, 990], 28), .5), (.02, bp(R(.12), 1800, 5200) * ab(T(.12), 45), .25)), rng.uniform(.6, 1)) for i in range(6)]
    return hall(lege(1.1, *s), KLEIN, .3)
@k
def abriss(): return hall(lege(1.9, (0, bp(R(.3), 500, 6500) * ab(T(.3), 26) * 1.6, 1.1), (.0, metall(.6, [190, 410, 960, 1530], 14), .9), (.07, bp(R(.2), 900, 7000) * ab(T(.2), 34), .8), (.75, klingel(.4, [2350, 3880, 5120], 16), .30), (.93, klingel(.3, [2480, 4010], 20), .20), (1.05, klingel(.3, [2420, 3950], 22), .14)), KLEIN, .35)
@k
def uhr(): return lege(1.1, (0, tick(2300, 160, .04), .8), (.5, tick(1750, 160, .04), .7))
# ---------- Folge 4 ----------
@k
def boing(): d = .9; t = T(d); f = 95 + 150 * ab(t, 6) + 38 * np.sin(2 * np.pi * 9.5 * t) * ab(t, 3); p = 2 * np.pi * np.cumsum(f) / SR; return hall(ein(lege(d, (0, (np.sin(p) + .45 * np.sin(2 * p) + .2 * np.sin(3 * p)) * ab(t, 4.2), 1), (0, tp(R(.12), 500) * ab(T(.12), 40) * 2, 1))), KLEIN, .25)
@k
def strahl(): d = 4.6; t = T(d); x = bp(R(d), 500, 7500) * (.8 + .2 * np.sin(2 * np.pi * 13 * t + 3 * np.sin(2 * np.pi * 2.1 * t))) + tp(R(d), 260) * 1.6; return ein(hall(x * np.minimum(t / .05, 1) * np.minimum((d - t) / .5, 1), HALL, .15), .005, .5)
@k
def rollen(): d = 3.6; t = T(d); x = bp(R(d), 180, 1900) * (.6 + .4 * np.sign(np.sin(2 * np.pi * (11 + 5 * np.sin(t * 2)) * t))) + .12 * np.sin(2 * np.pi * np.cumsum(900 + 260 * np.sin(2 * np.pi * 1.7 * t)) / SR) * (np.sin(2 * np.pi * 3.1 * t) > .2); return ein(x * np.minimum((d - t) / .8, 1), .03, .3)
@k
def saus(): d = .7; t = T(d); return ein(sum(bp(R(d), 180 * 2 ** i, 330 * 2 ** i) * np.exp(-((t - .34 + i * .012) / .11) ** 2) * (1.2 - .15 * i) for i in range(5)))
@k
def grummeln():
    d = 2.2; t = T(d); x = np.zeros(len(t))
    for a, l, f0, v in ((0, .7, 62, .8), (.55, .5, 85, .6), (.95, .9, 55, 1.0), (1.6, .5, 95, .7)): u = T(l); f = f0 * (1 + .5 * np.sin(2 * np.pi * 2.3 * u) + .25 * np.sin(2 * np.pi * 9 * u)); q = 2 * np.pi * np.cumsum(f) / SR; y = tp(np.sign(np.sin(q)) * (.6 + .4 * np.sin(2 * np.pi * 21 * u)), 420) * np.sin(np.pi * u / l); i = int(a * SR); n = min(len(y), len(x) - i); x[i:i + n] += y[:n] * v
    return ein(x)
@k
def bersten():
    d = 2.2; t = T(d); s = [(rng.uniform(.03, 1.2), klingel(.3, [rng.uniform(1900, 5200), rng.uniform(5200, 9000)], 22), rng.uniform(.05, .25)) for _ in range(26)]
    return hall(lege(d, (0, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(36 + 90 * ab(t, 16)) / SR) * ab(t, 3.5)), 1.3), (0, tp(R(d), 1800) * ab(t, 9) * 2.4, 1), (.01, metall(1.2, [92, 171, 288, 433, 910], 6), .8), (.05, bp(R(.5), 700, 5000) * ab(T(.5), 12), 1), *s), HALL, .4)
@k
def rutschen(): d = 1.7; t = T(d); f = 760 - 330 * t / d + 45 * np.sin(2 * np.pi * 17 * t); p = 2 * np.pi * np.cumsum(f) / SR; x = (np.sin(p) + .5 * np.sin(2.7 * p) + .3 * np.sin(4.1 * p)) * .4 + bp(R(d), 700, 5200) * .9; return ein(hall(x * (1 - t / d) ** .6 * np.minimum(t / .02, 1), HALL, .25), .005, .3)
@k
def biss(): return lege(.75, (0, bp(R(.09), 900, 5200) * ab(T(.09), 45), 1), (.015, np.sin(2 * np.pi * 190 * T(.07)) * ab(T(.07), 55), .6), *[(.24 + i * .17, tp(bp(R(.08), 250, 1500), 1500) * np.sin(np.pi * T(.08) / .08), .55 - .1 * i) for i in range(3)])
@k
def wusch(): d = 1.6; t = T(d); return ein(hall(bp(R(d), 120, 1500) * np.exp(-((t - .35) / .28) ** 2) * 1.4 + tp(R(d), 200) * np.exp(-((t - .3) / .25) ** 2) * 2, HALL, .2))
# ---------- Folge 5: echte Aufnahmen (ton/echt, CC0) ----------
def echt(n, v=1.0, tief=80):
    import soundfile as sf; x, _ = sf.read(f'ton/echt/{n}.flac'); x = x if x.ndim == 1 else x.mean(1); return ein(hp(np.interp(np.arange(0, len(x), v), np.arange(len(x)), x), tief), .01, .12)
@k
def schnarch(): return hall(lege(6.0, (0, echt(376316), 1), (1.7, echt(432996, .82), .45)), KLEIN, .2)
@k
def schnarch2(): return hall(lege(2.7, (0, echt(432996)[:int(2.6 * SR)], 1), (.55, echt(376316, 1.2)[:int(1.6 * SR)], .4)), KLEIN, .2)
@k
def hahn(): return tp(hall(echt(268018, 1.0, 250), HALL, .25), 5200)
@k
def giess(): return echt(351757)
@k
def gruppe(): return hall(echt(337795), KLEIN, .2)
@k
def schreck(): return hall(lege(1.3, (0, tp(R(.2), 420) * ab(T(.2), 26) * 2, 1), (.05, metall(.4, [205, 470, 890], 18), .8), (.17, metall(.4, [260, 610, 1130], 20), .6), (.21, tp(R(.2), 500) * ab(T(.2), 30) * 2, .8), (.38, klingel(.5, [1850, 3120, 4700], 12), .35), (.5, klingel(.4, [1920, 3300], 15), .2)), KLEIN, .3)
@k
def zug(): d = 1.0; t = T(d); return ein(lege(d, (0, hp(bp(R(d), 1200, 6500), 1500) * np.sin(np.pi * np.minimum(t / .85, 1)) ** 1.5 * .5, 1), *[(rng.uniform(.1, .8), tick(rng.uniform(2500, 5000), 420, .012), rng.uniform(.1, .4)) for _ in range(16)]))
@k
def puste(): d = .9; t = T(d); return ein(bp(R(d), 350, 2600) * np.minimum(t / .06, 1) * ab(t, 4.2), .01, .2)
def lacher(wer): sys_pfad(); import lachen; return hall(lachen.fertig(lachen.lache(wer)), KLEIN, .15)
def sys_pfad():
    import sys, os; p = os.path.dirname(os.path.abspath(__file__)); p in sys.path or sys.path.insert(0, p)
# ---------- Folge 6 ----------
@k
def pfeif():   # Kuzey pfeift durch die Zahnluecke (zwei Toene nach oben, kein Lied)
    d = 1.15; t = T(d); f = np.interp(t, [0, .10, .42, .50, .62, 1.0, 1.15], [1500, 1750, 1800, 1500, 2150, 2700, 2500]) + 14 * np.sin(2 * np.pi * 6 * t); a = np.interp(t, [0, .05, .40, .47, .54, .95, 1.1, 1.15], [0, 1, .9, .1, 1, .9, 0, 0]); return hall(a * (np.sin(2 * np.pi * np.cumsum(f) / SR) + .10 * bp(R(d), 1800, 4200)), HALL, .2)
@k
def glas(): return hall(lege(.7, (0, klingel(.6, [2350, 3870, 5510, 7200], 13), 1), (.045, klingel(.5, [2480, 4010, 5800], 16), .45)), KLEIN, .12)
def _hust(v, s):
    t = T(.34); g = R(.34); x = bp(g, 260 * v, 900 * v) * 1.2 + bp(g, 1100 * v, 2600 * v) * .7 + .5 * tp(np.sign(np.sin(2 * np.pi * 118 * v * t)), 700); return ein(x * (np.exp(-((t - .04) / .035) ** 2) + .55 * np.exp(-np.maximum(t - .06, 0) * 13) * (t > .05)))
@k
def husten(): return hall(lege(1.4, (0, _hust(1, 1), 1), (.32, _hust(1.05, 2), .8), (.50, _hust(1.3, 3), .6), (.78, _hust(.85, 4), .8)), HALL, .15)
@k
def husten2(): return hall(lege(1.1, (0, _hust(1.25, 5), .8), (.26, _hust(1.2, 6), .9), (.55, _hust(.75, 7), .9)), HALL, .15)
@k
def flrollen(): d = 1.7; t = T(d); w = .5 + .5 * np.sin(2 * np.pi * np.cumsum(np.interp(t, [0, d], [9, 3.5])) / SR); return ein((bp(R(d), 700, 2600) * .5 * w ** 2 + bp(R(d), 180, 500) * .8 * w + .10 * np.sin(2 * np.pi * 1870 * t) * w ** 3) * np.interp(t, [0, .1, 1.3, d], [0, 1, .5, 0]), .02, .1)
@k
def stampf(): return hall(lege(3.4, *[(i * .257, np.sin(2 * np.pi * np.cumsum(58 + 60 * np.exp(-T(.22) * 40)) / SR) * ab(T(.22), 17), 1 - .15 * (i % 2)) for i in range(12)]), HALL, .3)
@k
def kau(): return lege(1.1, *[(.05 + i * .30, ein(bp(R(.13), 500, 4200) * ab(T(.13), 26) * (R(.13) > .2)), 1 - .15 * i) for i in range(3)])
@k
def rollo(): d = 1.25; t = T(d); return ein(hall(bp(R(d), 250, 2400) * (.35 + .65 * (np.sin(2 * np.pi * 21 * t) > .3)) * np.interp(t, [0, .06, 1.1, d], [0, 1, 1, 0]), KLEIN, .15))
@k
def dong(): t = T(1.6); return hall(sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * q) for f, a, q in ((392, 1, 3.2), (396, .6, 3.4), (1046, .5, 5), (1720, .25, 8), (2890, .12, 14))) + .8 * lege(1.6, (0, np.sin(2 * np.pi * 150 * T(.08)) * ab(T(.08), 50), 1)), KLEIN, .15)
@k
def automatan(): d = 1.2; t = T(d); return lege(d + .4, (0, .30 * np.sin(2 * np.pi * np.cumsum(60 + 70 * np.minimum(t / .8, 1)) / SR) * np.minimum(t / .4, 1), 1), (.25, piep(), .5), (.55, piep(), .5))
@k
def wind(): d = 1.5; t = T(d); return ein(bp(R(d), 1300, 2100) * np.sin(np.pi * t / d) ** 1.5 + .25 * np.sin(2 * np.pi * np.cumsum(1500 + 350 * np.sin(np.pi * t / d)) / SR) * np.sin(np.pi * t / d) ** 2)
@k
def schuss(): t = T(.30); return hall(ein(np.sin(2 * np.pi * np.cumsum(620 * np.exp(-t * 14) + 90) / SR) * ab(t, 13) + .55 * bp(R(.30), 500, 3500) * ab(t, 30)), KLEIN, .18)
@k
def rumpel(): d = 5.0; t = T(d); w = .55 + .45 * np.sign(np.sin(2 * np.pi * (9 + 2 * np.sin(t * 3)) * t)); return ein((tp(R(d), 170) * 2.2 * w + metall(d, [97, 173, 311, 540], .3) * .25 * w + bp(R(d), 700, 2200) * .16 * w) * np.minimum(1, t * 6), .03, .3)
@k
def pfanne(): return hall(lege(.6, (0, metall(.55, [612, 987, 1730, 2650], 15), 1.0), (0, np.sin(2 * np.pi * 180 * T(.09)) * ab(T(.09), 40), .8)), KLEIN, .15)
@k
def schluckauf(): t = T(.42); f = np.interp(t, [0, .12, .20, .42], [90, 140, 420, 160]); return ein(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.interp(t, [0, .03, .12, .18, .26, .42], [0, 1, .5, 1, .4, 0]) * .8 + .3 * bp(R(.42), 300, 1200) * (t > .14) * ab(np.maximum(t - .14, 0), 16))
@k
def gummi(): d = .8; t = T(d); return ein((np.sign(np.sin(2 * np.pi * np.cumsum(210 + 130 * t / d + 30 * np.sin(2 * np.pi * 9 * t)) / SR)) * .3 + bp(R(d), 600, 1800) * .4) * np.sin(np.pi * t / d) ** .6)
@k
def druck(): d = .85; t = T(d); return ein(bp(R(d), 1500, 6000) * (np.sin(2 * np.pi * 34 * t) > 0) * np.interp(t, [0, .03, .75, d], [0, 1, 1, 0]))
@k
def schleif(): d = 1.0; t = T(d); return ein(bp(R(d), 200, 1500) * np.sin(np.pi * t / d) ** .7 * (1 + .3 * np.sin(2 * np.pi * 17 * t)))
@k
def zieh(): d = 1.1; t = T(d); r = .5 + .5 * np.sin(2 * np.pi * (9 * t + 1.2 * np.sin(2 * np.pi * 1.7 * t))); return ein(bp(R(d), 350, 2600) * np.sin(np.pi * t / d) ** .8 * (.25 + r ** 3) + tp(R(d), 300) * np.sin(np.pi * t / d) * .9, .05, .1)   # Bart rutscht durch Haende
@k
def drift():   # Rollen quietschen in der Kurve
    d = 1.5; t = T(d); f = 1150 + 260 * np.sin(np.pi * t / d) + 38 * np.sin(2 * np.pi * 23 * t) + 20 * np.sin(2 * np.pi * 7 * t); p = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(2.2 * (np.sin(p) + .6 * np.sin(1.503 * p + 1))) * .4 + bp(R(d), 700, 3200) * .5; return hall(ein(x * np.sin(np.pi * np.minimum(t / d * 1.1, 1)) ** .5, .03, .2), HALL, .25)
@k
def kreisel():   # etwas Schweres kreist durch die Luft
    d = 9.0; t = T(d); h = (.5 + .5 * np.sin(2 * np.pi * t / 1.55)) ** 2.2; return ein(tp(R(d), 420) * (.4 + 1.6 * h) + bp(R(d), 400, 1500) * h * .55 + .25 * np.sin(2 * np.pi * np.cumsum(62 + 14 * h) / SR) * (.4 + h), .3, .5)
@k
def schwall():   # Schaum bricht los
    d = 3.2; t = T(d); bl = np.zeros(len(t))
    for _ in range(260): i = rng.integers(int(.1 * SR), int(2.9 * SR)); n = int(rng.uniform(.012, .05) * SR); u = np.arange(n) / SR; q = np.sin(2 * np.pi * (rng.uniform(350, 1500) + 4000 * u) * u) * np.sin(np.pi * np.arange(n) / n); m = min(n, len(bl) - i); bl[i:i + m] += q[:m] * rng.uniform(.03, .16)
    return hall(ein(tp(R(d), 700) * 3 * ab(t, 1.6) * np.minimum(t / .08, 1) + hp(R(d), 2600) * .35 * ab(t, 1.1) + np.sin(2 * np.pi * np.cumsum(34 + 70 * ab(t, 7)) / SR) * ab(t, 2.6) + bl, .01, .4), HALL, .25)
@k
def tropf(): d = .5; t = T(.10); f = 620 + 1500 * (t / .1) ** 2; return hall(lege(d, (0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .1) ** .7 * ab(t, 14), 1)), HALL, .35)
def bett(name, d):
    """Raumton unter der Szene"""
    x = tp(R(d), 220) * .5 + bp(R(d), 200, 1400) * .05; t = T(d)
    if name == 'halle': x = tp(R(d), 160) * 1.1 + bp(R(d), 90, 700) * .10 + .035 * np.sin(2 * np.pi * 50 * t) + .02 * np.sin(2 * np.pi * 100 * t + 1)
    elif name == 'kantine': x = x * .8 + .030 * np.sin(2 * np.pi * 50 * t) * (1 + .15 * np.sin(2 * np.pi * .13 * t)) + .016 * np.sin(2 * np.pi * 150 * t) + bp(R(d), 300, 900) * .02
    else: x += .05 * np.sin(2 * np.pi * 100 * t) * (1 + .2 * np.sin(2 * np.pi * .3 * t)) + .02 * np.sin(2 * np.pi * 200 * t)
    return x * .10
def klang(n): return norm(np.asarray(lacher(n[5:]) if n.startswith('lach:') else K[n](), float))
