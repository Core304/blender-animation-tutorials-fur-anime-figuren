"""ton - Klang fuer die Attacke, komplett selbst erzeugt (numpy): Wind, Grollen, Laden, Strahl, Explosion. python ton.py aus.wav"""
import sys
import wave

import numpy as np

SR, FPS, DAUER = 44100, 24, 10.0
N = int(SR * DAUER)
z = np.random.default_rng(7)
t = np.arange(N) / SR


def rausch(n):
    return z.standard_normal(n)


def tief(x, fc):
    """Tiefpass (FFT, weiche Flanke)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 6), len(x))


def band(x, a, b):
    return tief(x, b) - tief(x, a)


def huell(n, an, ab):
    s = np.arange(n) / SR
    return np.minimum(1, s / an) * np.minimum(1, np.maximum(0, (n / SR - s) / ab))


L, Re = np.zeros(N), np.zeros(N)


def dazu(bild, x, laut=1., pan=0.):
    i = int(bild / FPS * SR)
    x = x[:max(0, N - i)] * laut
    L[i:i + len(x)] += x * (1 - max(0, pan))
    Re[i:i + len(x)] += x * (1 + min(0, pan))


def norm(x):
    return x / (np.abs(x).max() + 1e-9)


def boom(d, f0=95, f1=28, rau=1.):
    n = int(d * SR)
    s = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-s * 9)
    k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-s * 3.2 / d * 1.4)
    r = tief(rausch(n), 900) * np.exp(-s * 5 / d) + .5 * band(rausch(n), 1200, 6000) * np.exp(-s * 26)
    return norm(np.tanh(2.2 * (k + rau * norm(r) * .8)))


def zisch(d, a, b, hoch=True):
    n = int(d * SR)
    s = np.linspace(0, 1, n)
    x = rausch(n)
    lo, hi = band(x, a * .6, a * 1.6), band(x, b * .6, b * 1.6)
    m = s if hoch else 1 - s
    return norm((norm(lo) * (1 - m) + norm(hi) * m) * np.sin(np.pi * s ** 1.4) ** 1.3)


def knister(d, dichte):
    n = int(d * SR)
    x = np.zeros(n)
    for p in z.integers(0, max(1, n - 3000), int(d * dichte)):
        l = int(z.integers(200, 2600))
        x[p:p + l] += rausch(l) * np.exp(-np.arange(l) / l * 5) * z.random()
    return norm(x - tief(x, 1800))


def laden(d, f0, f1):
    n = int(d * SR)
    s = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (s / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = 1 + .35 * np.sin(2 * np.pi * (7 + 10 * s / d) * s)
    return norm((np.sin(ph) + .5 * np.sin(2.01 * ph) + .3 * np.sin(3.02 * ph)) * v * (s / d) ** 1.2 * huell(n, .05, .04))


def glanz(d=1.1):
    s = np.arange(int(d * SR)) / SR
    return norm(sum(np.sin(2 * np.pi * f * s) * np.exp(-s * (4 + i)) for i, f in enumerate((2093, 3136, 4186, 6272))))


wind = norm(band(rausch(N), 180, 700)) * (.6 + .4 * np.sin(2 * np.pi * .35 * t))
dazu(0, wind[:int(1.75 * SR)] * huell(int(1.75 * SR), .3, .25), .30)
dazu(0, norm(band(rausch(int(1.7 * SR)), 500, 2600)) * huell(int(1.7 * SR), .4, .4), .07, .3)
dazu(34, zisch(.35, 500, 3000), .30)
dazu(50, glanz(), .26, .2)
dazu(38, boom(.9, 70, 38, .2), .35)                         # Szenenwechsel, tiefer Schlag
dazu(62, tief(rausch(int(2.1 * SR)), 95) / .05 * huell(int(2.1 * SR), .5, .25) * .02, 1.)
for a, d in ((62, .67), (78, 1.42)):
    dazu(a, norm(tief(rausch(int(d * SR)), 130)) * huell(int(d * SR), .2, .1), .35 if a == 62 else .55)
dazu(64, laden(.58, 90, 420), .28)
dazu(66, knister(.5, 40), .20)
dazu(78, boom(1.7, 120, 30), .95)
dazu(78, zisch(1.0, 2600, 300, False), .45)
n = int(1.42 * SR)
dazu(78, norm(band(rausch(n), 250, 1700)) * (.7 + .3 * np.sin(2 * np.pi * 13 * np.arange(n) / SR)) * huell(n, .03, .1), .38)
dazu(80, knister(1.3, 26), .24, -.3)
dazu(112, laden(.93, 180, 1500), .42)
dazu(112, norm(tief(rausch(int(.93 * SR)), 160)) * huell(int(.93 * SR), .1, .05), .42)
dazu(112, knister(.9, 60), .30, .3)
dazu(134, boom(.5, 150, 60, .6), .60)
dazu(143, zisch(.45, 300, 3800), .60)
dazu(154, boom(1.4, 170, 32), 1.)
dazu(154, norm(band(rausch(int(.2 * SR)), 1500, 9000)) * huell(int(.2 * SR), .001, .18), .5)
n = int(1.28 * SR)
s = np.arange(n) / SR
strahl = norm(np.tanh(2 * (norm(band(rausch(n), 120, 1300)) + .6 * np.sin(2 * np.pi * (74 * s + 3 * np.sin(2 * np.pi * 5 * s))) + .35 * np.sign(np.sin(2 * np.pi * 148 * s)) * .5)))
dazu(158, strahl * huell(n, .02, .08), .62, -.15)
dazu(158, knister(1.2, 34), .26, -.4)
dazu(167, boom(.8, 110, 36), .6, -.4)
dazu(188, boom(3.0, 105, 22), 1.15)
dazu(188, norm(tief(rausch(int(2.0 * SR)), 420)) * np.exp(-np.arange(int(2.0 * SR)) / SR * 1.7), .85)
dazu(191, boom(1.6, 80, 25), .6, .4)
dazu(190, knister(1.6, 40) * np.exp(-np.arange(int(1.6 * SR)) / SR * 1.5), .28)
n = N - int(212 / FPS * SR)
dazu(212, wind[-n:] * huell(n, .3, .35), .26)
dazu(212, norm(tief(rausch(n), 110)) * np.exp(-np.arange(n) / SR * 1.8), .35)
dazu(219, glanz(.95), .15)
o = np.stack([L, Re], 1)
o = np.tanh(o * 1.15) * .92
o[-int(.08 * SR):] *= np.linspace(1, 0, int(.08 * SR))[:, None]
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((o * 32767).astype(np.int16).tobytes())
