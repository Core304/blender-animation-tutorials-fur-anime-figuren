"""angriff_film - 10-Sekunden-Anime-Attacke mit einer Figur aus Bildebenen (ebenen.py) und gezeichneten Effekten.

python angriff_film.py held.npz AUSGABEORDNER VON BIS [SCHRITT]    -> f0000.png ...   (240 Bilder, 24 je Sekunde)
Figur und Effekte wechseln auf Zweiern (12 Zeichnungen je Sekunde), Kamera und Blitze laufen auf Einern.
"""
import math
import sys

import cv2
import numpy as np

from ebenen import randlicht, setze, toene, welle
from effekte2d import *

W, H = 1280, 720
SZENEN = [('stand', 0, 38), ('blick', 38, 62), ('kraft', 62, 112), ('faust', 112, 134), ('ruf', 134, 144), ('schlag', 144, 158), ('strahl', 158, 188), ('knall', 188, 214), ('ende', 214, 240)]
D = {}
CACHE = {}


def lade(p):
    d = np.load(p)
    D.update({k: d[k] for k in d.files})


def merke(k, f):
    if k not in CACHE:
        CACHE[k] = f()
    return CACHE[k].copy()


def ez(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def raus(t, k=3):
    return 1 - (1 - min(1, max(0, t))) ** k


def ruettel(f, s):
    z = R('ruettel', f)
    return ((z.random() - .5) * 2 * s, (z.random() - .5) * 2 * s)


def held(bild, mass, fuss, t, feuer=False, licht=None, seite=(-1, -.35), arm=0, ton=None, wind=1., winkel=0, breite=8):
    """Ganze Figur. fuss = Bildpunkt der Fuesse (Ebene 470, 1625). arm = Drehung des Unterarms in Grad."""
    r = D['feuer' if feuer else 'rumpf']
    A = D['arm']
    if licht:
        A, r = randlicht(A, licht, seite, breite), randlicht(r, licht, seite, breite)
    if ton:
        A, r = toene(A, *ton), toene(r, *ton)
    if arm:
        M = cv2.getRotationMatrix2D((188., 646.), -arm, 1)
        A = cv2.warpAffine(A, M, (A.shape[1], A.shape[0]))
    r = welle(r, D['G'], t, 11 * wind, 7 * wind, 60)
    a1 = setze(bild, A, mass, (470, 1625), fuss, winkel)
    a2 = setze(bild, r, mass, (470, 1625), fuss, winkel)
    return np.maximum(a1, a2)


def punkt(mass, fuss, p, winkel=0, arm=0):
    """Punkt der Figur (Ebenenkoordinaten) -> Bildpunkt."""
    x, y = p
    if arm:
        a = math.radians(arm)
        dx, dy = x - 188, y - 646
        x, y = 188 + dx * math.cos(a) - dy * math.sin(a), 646 + dx * math.sin(a) + dy * math.cos(a)
    a = math.radians(winkel)
    dx, dy = (x - 470) * mass, (y - 1625) * mass
    return fuss[0] + dx * math.cos(a) + dy * math.sin(a), fuss[1] - dx * math.sin(a) + dy * math.cos(a)


# ---------------------------------------------------------------- Hintergruende

TAG = [(.55, .68, .86), (.74, .84, .95), (.93, .96, .99), (1., 1., .98)]


def himmel_tag():
    b = verlauf(H, W, [(0, (.10, .36, .78)), (.45, (.30, .62, .93)), (.72, (.70, .88, .97)), (1, (.86, .95, .98))])
    for i, (x, y, w, h) in enumerate(((1010, 150, 420, 70), (120, 110, 380, 60))):
        wolke(b, x, y, w, h, 40 + i, TAG, .75)
    wolke(b, 300, 470, 760, 300, 3, TAG)
    wolke(b, 1080, 475, 620, 210, 5, TAG)
    wolke(b, 700, 478, 520, 90, 8, TAG)
    return b


def insel(b, x, y, s=1., ton=1.):
    T = [tuple(c * ton for c in q) for q in ((.33, .27, .36), (.47, .40, .46), (.66, .58, .56))]
    felsen(b, [(x - 120 * s, y), (x - 104 * s, y - 60 * s), (x - 78 * s, y - 74 * s), (x - 62 * s, y - 160 * s), (x - 30 * s, y - 214 * s), (x + 6 * s, y - 196 * s), (x + 26 * s, y - 120 * s), (x + 58 * s, y - 108 * s), (x + 84 * s, y - 40 * s), (x + 124 * s, y)], 7, T, n=30)
    for i in range(9):
        flaeche(b, kreis(x - 118 * s + i * 30 * s, y, 24 * s, 5 * s), (.92, .97, 1.), .9)


def sturm():
    b = verlauf(H, W, [(0, (.10, .05, .19)), (.5, (.30, .10, .28)), (1, (.62, .22, .22))])
    T = [(.10, .05, .17), (.17, .08, .24), (.27, .12, .31), (.42, .19, .38)]
    for i, (x, y, w, h) in enumerate(((640, 60, 1500, 130), (120, 210, 760, 190), (1190, 230, 760, 210), (330, 400, 620, 150), (980, 430, 660, 150), (90, 600, 560, 170), (1200, 620, 600, 180))):
        wolke(b, x, y, w, h, 80 + i, T, .92)
    return b


def boden(b, y0):
    felsen(b, [(-40, y0 + 26), (150, y0 + 6), (330, y0 + 16), (520, y0 - 4), (760, y0 + 2), (960, y0 + 14), (1130, y0 + 2), (1330, y0 + 22), (1330, 800), (-40, 800)], 12, ((.20, .13, .19), (.31, .21, .25), (.50, .34, .32)), n=46)


# ---------------------------------------------------------------- Einstellungen (u = Bildnummer in der Szene, n = Laenge)

def stand(u, n, f):
    t2 = (f // 2) / 16
    def bg():
        b = himmel_tag()
        return b
    b = merke('tag', bg)
    b[470:] = meer(250, W, t2 / 2, (.42, .74, .90), (.05, .30, .60), (.90, .98, 1.))
    b[466:474] = b[466:474] * .4 + np.array((.80, .93, .98), np.float32) * .6
    insel(b, 262, 486, .62)
    b = kamera(b, 1.02 + .03 * ez(u / n), (640, 420), (-10 * u / n, 0))
    v = np.zeros_like(b)
    felsen(b, [(560, 760), (590, 700), (570, 668), (640, 640), (730, 648), (820, 630), (960, 640), (1090, 622), (1320, 640), (1320, 760)], 21, n=34)
    held(b, .365, (900, 655), t2, licht=(1., .97, .86), wind=1.25, breite=5)
    for i in range(150):                                    # Gras in Bueschen, im Wind
        z = R('gras', i)
        x = 600 + 720 * z.random()
        x += 26 * math.sin(x / 23)
        h = (10 + 26 * z.random()) * (.55 + .45 * math.sin(x / 41 + 1))
        s = math.sin(t2 * 6.28 + x / 60) * 5 + 9
        y0 = 655 + 12 * z.random()
        flaeche(b, [(x - 3.5, y0), (x + 3.5, y0), (x + s, y0 - h)], [(.13, .30, .22), (.22, .44, .25), (.42, .62, .30)][i % 3])
    for i in range(16):
        z = R('blatt', i)
        x = (z.random() * 1500 + u * (13 + 9 * z.random())) % 1500 - 100
        y = 120 + 520 * z.random() + 22 * math.sin(u * .2 + i)
        w = u * .35 + i
        flaeche(b, [(x - 8 * math.cos(w), y - 4 * math.sin(w)), (x, y - 4), (x + 8 * math.cos(w), y + 4 * math.sin(w)), (x, y + 3)], (.98, .93, .75), .9)
    return kamera(b, 1 + .16 * ez(u / n), (900, 330), (0, 0))


def blick(u, n, f):
    t2 = (f // 2) / 16
    b = merke('blick', lambda: cv2.GaussianBlur(cv2.resize(himmel_tag()[150:520, 500:1158], (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 9))
    b = kamera(b, 1.15, (640, 360), (-1.6 * u, 0))
    K = welle(D['kopf'], cv2.resize(D['G'][0:300, 262:602], None, fx=4, fy=4), t2, 26, 16, 240)
    s = .86 + .10 * ez(u / n)
    setze(b, K, s, (700, 560), (650 + u * .5, 372), 0)
    if u >= 12:                                             # Glut im Auge
        k = raus((u - 12) / 5) * (1 - .3 * max(0, (u - 17) / 8))
        x, y = 650 + u * .5 + (638 / 3.2 * 4 - 700) * s, 372 + (390 / 3.2 * 4 - 560) * s
        for w, l in ((0, 210), (math.pi / 2, 90), (math.pi, 210), (-math.pi / 2, 90)):
            l *= k
            flaeche(b, [(x + math.cos(w + 1.57) * 5, y + math.sin(w + 1.57) * 5), (x + math.cos(w) * l, y + math.sin(w) * l), (x + math.cos(w - 1.57) * 5, y + math.sin(w - 1.57) * 5)], (1, .93, .62))
        flaeche(b, kreis(x, y, 17 * k), (1, .85, .35)); flaeche(b, kreis(x, y, 9 * k), (1, 1, .95))
    b[:44] = 0; b[-44:] = 0
    return b


def kraft(u, n, f):
    t2 = f // 2
    an = 16                                                 # hier zuendet die Aura
    b = merke('sturm', sturm)
    b = kamera(b, 1.12, (640, 330), (0, 0), u * .25)
    k = raus((u - an) / 6) if u >= an else 0
    mass, fuss = .405, (640, 694)
    if u >= an:
        z = R('licht', t2)
        strahlen(b, 640, 420, z, 34, 240, 1300, (1, .62, .25), .35, .05, 1)
        r = (u - an) * 62                                   # Druckwelle
        if r < 1500:
            for d, c in ((26, (1, .55, .15)), (9, (1, .95, .7))):
                P = np.vstack([kreis(640, 640, r + d, (r + d) * .20), kreis(640, 640, max(1, r - d), max(1, r - d) * .20)[::-1]])
                flaeche(b, P, c, max(0, 1 - r / 1500))
        puls = 1 + .05 * math.sin(t2 * 2.4)
        aura(b, 640, 742, 560 * k * puls, 760 * k * puls, t2, seed=1)
    boden(b, 652)
    for i in range(26):                                     # Steine steigen auf
        z = R('stein', i)
        st = 4 + z.random() * 26
        if u > st:
            q = u - st
            x, y = 640 + (z.random() - .5) * 1150, 676 + 30 * z.random() - q * (3.5 + 8 * z.random()) * (1 + .5 * k)
            r = 5 + 17 * z.random() ** 2
            w = q * .1 * (z.random() - .5) * 4 + i
            P = kreis(x, y, r, r * .8, 7, .25, z, w)
            flaeche(b, P + (0, 0), (.09, .05, .09)); flaeche(b, (P - (x, y)) * .82 + (x, y), (.36, .23, .25)); flaeche(b, (P - (x, y)) * .5 + (x - r * .15, y - r * .2), (1, .62, .3) if k else (.52, .36, .36))
    if k:
        held(b, mass, fuss, t2 / 6, True, (1, .86, .42), (-.6, .9), wind=2.6, breite=10)
        z = R('vorn', t2)                                   # Zungen vor der Figur
        for i in range(12):
            s = z.choice((-1, 1))
            x = 640 + s * (150 + 150 * z.random())
            y = 730 - 40 * z.random()
            q = zunge(x, y, 46, 150 + 190 * z.random(), -s * 20, z)
            flaeche(b, q, FEUER[1], .85); c = np.mean(q, 0); flaeche(b, (np.array(q) - c) * (.5, .7) + c + (0, 22), FEUER[2], .95)
        for i in range(5):
            w = z.random() * 1.7 - .5 + (math.pi - .7 if i % 2 else 0)      # nur seitlich, nie ueber das Gesicht
            a = (640 + math.cos(w) * 190, 420 + math.sin(w) * 230)
            blitz(b, a, (640 + math.cos(w + .7) * 330, 400 + math.sin(w + .7) * 330), z, 5)
    else:
        held(b, mass, fuss, t2 / 10, False, (.95, .45, .42), (-1, .1), wind=1 + u * .06, breite=7, ton=((.78, .62, .82), .55))
        z = R('knist', t2)
        if u > 5:
            for i in range(3):
                x, y = 640 + (z.random() - .5) * 330, 180 + z.random() * 470
                blitz(b, (x, y), (x + (z.random() - .5) * 190, y + (z.random() - .5) * 190), z, 4)
    for i in range(46):                                     # Glut
        z = R('glut', i)
        q = (u * (6 + 10 * z.random()) + z.random() * 900) % 900
        x, y = z.random() * W + 26 * math.sin(q / 60 + i), 780 - q
        if k:
            flaeche(b, kreis(x, y, 2 + 3 * z.random(), None, 8), (1, .82, .35))
    if u in (an, an + 1):
        b = b * .1 + .9 if u == an else 1 - b
    b = leuchten(b, .82, .45 * k)
    sh = ruettel(f, 2 + 9 * k * max(.35, 1 - (u - an) / 26) if u >= an else u * .22)
    zo = 1.50 - .12 * ez(u / an) if u < an else 1.34 - .29 * raus((u - an) / 12) + .02 * ez((u - an) / (n - an))
    return kamera(b, zo, (640, 110), sh)


def faust(u, n, f):
    t2 = f // 2
    z = R('faust', t2)
    b = verlauf(H, W, [(0, (.10, .03, .12)), (.5, (.42, .08, .10)), (1, (.10, .03, .12))])
    tempo(b, z, -.5, 46, (.95, .36, .12), .55, 900, 7)
    tempo(b, z, -.5, 22, (1, .80, .40), .6, 600, 3)
    q = ez(u / n)
    x, y = 610, 400
    r = 96 + 150 * raus(u / n, 2)
    sh = ruettel(f, 2 + 8 * q)
    # Glut hinter der Faust
    kugel(b, x + sh[0], y + sh[1], r * 1.25, t2, seed=3, blitze=5)
    A = randlicht(D['faustg'], (1, .92, .55), (-.8, -.7), 13)
    setze(b, A, .92 + .10 * q, (262, 1010), (x + sh[0] * 1.6, y + sh[1] * 1.6), 26)
    for i in range(24):                                     # Energie wird eingesogen
        w = z.random() * 6.28
        d = 260 + 460 * z.random()
        l = 60 + 90 * z.random()
        c, s = math.cos(w), math.sin(w)
        flaeche(b, [(x + c * d, y + s * d), (x + c * (d + l) - s * 5, y + s * (d + l) + c * 5), (x + c * (d + l) + s * 5, y + s * (d + l) - c * 5)], (1, .9, .55))
    for i in range(4 + u // 5):
        w = z.random() * 6.28
        blitz(b, (x + math.cos(w) * 70, y + math.sin(w) * 70), (x + math.cos(w + .8) * (250 + 12 * u), y + math.sin(w + .8) * (220 + 10 * u)), z, 7)
    b = leuchten(b, .8, .55)
    if u > n - 4:
        b = b + (1 - b) * (u - n + 4) / 4 * .8
    return kamera(b, 1.04 + .08 * q, (x, y), ruettel(f, 3))


def ruf(u, n, f):
    t2 = f // 2
    z = R('ruf', t2)
    b = np.zeros((H, W, 3), np.float32) + np.array((.30, .04, .12), np.float32)
    strahlen(b, 640, 350, z, 90, 330, 1500, (.62, .09, .10), 1, .035)
    strahlen(b, 640, 350, z, 60, 420, 1500, (1, .72, .16), 1, .018)
    strahlen(b, 640, 350, z, 60, 380, 1500, (.10, .01, .05), 1, .022)
    K = welle(D['kopff'], cv2.resize(D['G'][0:300, 262:602], None, fx=4, fy=4), t2 / 4, 40, 26, 200)
    setze(b, K, .92 + .035 * u, (700, 540), (640, 380), -9)
    strahlen(b, 640, 350, z, 26, 560, 1500, (.10, .02, .04), 1, .02)
    return kamera(leuchten(b, .93, .22), 1, (640, 360), ruettel(f, 9))


def schlag(u, n, f):
    t2 = f // 2
    z = R('schlag', t2)
    if u >= 10:                                             # Einschlagbilder: hart Schwarz-Weiss
        k = [((1, 1, 1), (0, 0, 0)), ((0, 0, 0), (1, 1, 1)), ((.85, .10, .06), (1, 1, 1)), ((1, 1, 1), (1, .72, .2))][u - 10]
        b = np.zeros((H, W, 3), np.float32) + np.array(k[0], np.float32)
        strahlen(b, 640, 370, R('imp', u), 120, 150, 1500, k[1], 1, .05, 1)
        flaeche(b, kreis(640, 370, 120 + 26 * u, None, 26, .35, R('imp2', u)), k[1])
        flaeche(b, kreis(640, 370, 60 + 16 * u, None, 22, .35, R('imp3', u)), k[0])
        return b
    b = verlauf(H, W, [(0, (.16, .04, .14)), (.5, (.80, .22, .06)), (1, (.16, .04, .14))])
    strahlen(b, 640, 360, z, 130, 120, 1500, (1, .70, .15), .9, .03, 1)
    strahlen(b, 640, 360, z, 70, 200, 1500, (.12, .02, .06), 1, .02, 1)
    q = (u / 9) ** 1.7
    x, y = 520 + 110 * q, 350 + 20 * q                      # der Arm ragt immer aus dem rechten Bildrand
    m = 1.04 + .95 * q
    kugel(b, x, y, 190 + 270 * q, t2, seed=5, blitze=6)
    A = randlicht(D['faustg'], (1, .95, .62), (-.8, -.5), 13)
    setze(b, A, m, (262, 1010), (x, y), -74 + 20 * q)
    b = leuchten(b, .85, .4)
    return kamera(b, 1, (640, 360), ruettel(f, 4 + 14 * q))


def weit(t2, dunkel=.0):
    b = merke('weit', lambda: _weit())
    b[430:] = meer(290, W, t2 / 16, (.95, .62, .42), (.16, .18, .42), (1, .86, .55), 2)
    b[427:433] = (1, .85, .6)
    return b


ABEND = [(.52, .30, .46), (.80, .46, .46), (.98, .70, .50), (1., .90, .68)]


def _weit():
    b = verlauf(H, W, [(0, (.16, .16, .44)), (.30, (.52, .28, .52)), (.50, (.98, .55, .36)), (.62, (1, .82, .52)), (1, (1, .9, .6))])
    wolke(b, 980, 432, 700, 230, 11, ABEND)
    wolke(b, 420, 436, 620, 130, 12, ABEND)
    wolke(b, 180, 150, 460, 60, 14, ABEND, .8)
    wolke(b, 860, 110, 520, 60, 15, ABEND, .7)
    return b


KLIPPE = [(960, 740), (930, 640), (952, 560), (920, 500), (948, 470), (1010, 462), (1090, 470), (1180, 456), (1320, 462), (1320, 740)]


def strahl(u, n, f):
    t2 = f // 2
    z = R('strahl', t2)
    b = weit(t2)
    insel(b, 190, 470, .95, .85)
    mass, fuss, arm = .205, (1110, 476), 46
    fx, fy = punkt(mass, fuss, (150, 905), 0, arm)
    zx, zy = 188, 372                                       # Ziel: Felsinsel
    k = min(1, u / 9)
    ex, ey = fx + (zx - fx) * k, fy + (zy - fy) * k
    w = math.atan2(zy - fy, zx - fx)
    c, s = math.cos(w), math.sin(w)
    L = math.hypot(ex - fx, ey - fy)
    # Gischt unter dem Strahl
    if u > 2:
        for i in range(int(26 * k)):
            q = z.random()
            x = fx + (ex - fx) * (.10 + .9 * q)
            y = 496 + 30 * z.random()
            h = 24 + 74 * z.random() ** 1.5
            flaeche(b, zunge(x, y, 15 + 13 * z.random(), h, 14 * (z.random() - .3), z), (.86, .66, .70)); flaeche(b, zunge(x - 2, y, 9 + 8 * z.random(), h * .8, 8 * (z.random() - .3), z), (1, .95, .90))
            flaeche(b, kreis(x, y, 26 + 20 * z.random(), 5, 20), (1, .95, .90), .9)
            for _ in range(3):
                flaeche(b, kreis(x + 40 * (z.random() - .5), y - h * (.6 + .7 * z.random()), 1.5 + 2.5 * z.random(), None, 8), (1, .97, .92))
    felsen(b, KLIPPE, 31, ((.24, .15, .24), (.40, .26, .33), (.86, .50, .36)), n=30)
    aura(b, 1112, 480, 190, 320, t2, seed=9, a=.95)
    held(b, mass, fuss, t2 / 5, True, (1, .92, .6), (-1, .2), wind=2.6, arm=arm, breite=16)
    # Strahl: vier Lagen mit wellender Kante, dazu Ringe
    dick = (46 if u > 1 else 20) * (1 + .10 * math.sin(t2 * 2.7)) * (1 - .55 * max(0, (u - n + 5) / 5))
    N = 34
    for br, fa in ((1.55, FEUER[0]), (1.12, FEUER[1]), (.76, FEUER[2]), (.44, (1, 1, .96))):
        o, un = [], []
        for i in range(N + 1):
            q = i / N
            r = dick * br * (.40 + .75 * min(1, q * 2.4)) * (1 + .20 * math.sin(q * 26 - t2 * 2.6 + br * 5) + .14 * (z.random() - .5))
            if q > .93 and k < 1:
                r *= math.sqrt(max(0, 1 - ((q - .93) / .07) ** 2))
            x, y = fx + c * L * q, fy + s * L * q
            o.append((x - s * r, y + c * r)); un.append((x + s * r, y - c * r))
        flaeche(b, o + un[::-1], fa)
    for i in range(3):
        q = ((t2 * .13 + i / 3) % 1) * k
        x, y, r = fx + c * L * q, fy + s * L * q, dick * (1.7 + .9 * q)
        P = np.vstack([kreis(x, y, r * .34, r * 1.25, 40, 0, None, w), kreis(x, y, r * .25, r * 1.10, 40, 0, None, w)[::-1]])
        flaeche(b, P, (1, .95, .75), .95)
    for i in range(18):                                     # Striche im Strahl
        q, l = z.random() * k, 40 + 130 * z.random()
        o = (z.random() - .5) * dick * 2.6
        x, y = fx + c * L * q - s * o, fy + s * L * q + c * o
        flaeche(b, [(x, y), (x + c * l / 2 - s * 3, y + s * l / 2 + c * 3), (x + c * l, y + s * l), (x + c * l / 2 + s * 3, y + s * l / 2 - c * 3)], (.55, .10, .04) if i % 2 else (1, 1, 1), .9)
    for i in range(4):
        q = z.random() * k
        x, y = fx + c * L * q, fy + s * L * q
        blitz(b, (x, y), (x + (z.random() - .5) * 260, y + (z.random() - .5) * 240), z, 5)
    kugel(b, fx, fy, 42 + 6 * math.sin(t2 * 3), t2, seed=7, blitze=3)
    if k < 1:
        kugel(b, ex, ey, dick * 1.25, t2, seed=6, blitze=2)
    else:                                                   # Einschlag waechst
        r = 34 + 8 * (u - 9)
        for i in range(12):
            a = z.random() * 6.28
            flaeche(b, [(zx + math.cos(a - .12) * r * .6, zy + math.sin(a - .12) * r * .6), (zx + math.cos(a) * r * (1.6 + z.random()), zy + math.sin(a) * r * (1.6 + z.random())), (zx + math.cos(a + .12) * r * .6, zy + math.sin(a + .12) * r * .6)], (1, .93, .6))
        kugel(b, zx, zy, r, t2, seed=8, blitze=4)
    b = leuchten(b, .84, .5)
    if u > n - 3:
        b = b + (1 - b) * (u - n + 3) / 3
    zo = 1.55 - .53 * ez(u / 11)
    return kamera(b, zo, (1110, 330), ruettel(f, 7))


def knall(u, n, f):
    t2 = f // 2
    z = R('knall', t2)
    b = weit(t2)
    cx, cy = 560, 470
    r = 60 + 430 * raus(u / 15, 2.4)
    b = b * (1 - .35) + np.array((1, .45, .15), np.float32) * .35
    strahlen(b, cx, cy - 60, R('s', t2 // 2), 46, r * .8, 1700, (1, .86, .45), .55, .05, 1)
    for d, col in ((30, (1, .72, .35)), (10, (1, 1, .9))):  # Ringwelle auf dem Wasser
        q = 90 + u * 58
        P = np.vstack([kreis(cx, cy + 14, q + d, (q + d) * .16), kreis(cx, cy + 14, q - d, (q - d) * .16)[::-1]])
        flaeche(b, P, col, max(0, 1 - u / 24))
    # Rauchkranz: gezeichnete Ballen, von aussen dunkel nach innen gluehend
    for lage, (rr, T) in enumerate(((1.10, ((.20, .08, .12), (.42, .14, .13), (.85, .33, .10))), (.86, ((.62, .16, .05), (.95, .40, .06), (1, .72, .20))), (.58, ((1, .60, .12), (1, .85, .35), (1, .98, .80))))):
        zz = R('ballen', lage)
        for i in range(30):
            a = -math.pi * (.02 + .96 * (i + zz.random() * .8) / 30)
            v = (.55 + .45 * zz.random()) if i % 2 else .95
            x, y = cx + math.cos(a) * r * rr * v, cy + math.sin(a) * r * rr * v * .92
            g = r * (.17 + .13 * zz.random()) * (1 + .05 * math.sin(t2 + i))
            z3 = R('rb', lage, i, t2)
            flaeche(b, kreis(x, y, g, g * .95, 26, .06, z3), (.12, .04, .07) if lage == 0 else T[0])
            flaeche(b, kreis(x - g * .04, y - g * .05, g * .93, g * .88, 26, .06, z3), T[0])
            flaeche(b, kreis(x + (cx - x) * .10, y - g * .16, g * .76, g * .70, 24, .08, z3), T[1])
            flaeche(b, kreis(x + (cx - x) * .16, y - g * .28, g * .48, g * .42, 20, .10, z3), T[2])
        flaeche(b, kreis(cx, cy - r * .12, r * rr * .72, r * rr * .70, 40, .04, z), T[1] if lage else T[1])
    if u < 14:
        kk = 1 - u / 14
        flaeche(b, kreis(cx, cy - r * .2, r * .62 * kk, None, 40, .05, z), (1, 1, .95))
    b[cy + 30:] = b[cy + 30:] * .45 + meer(H - cy - 30, W, t2 / 8, (1, .58, .22), (.22, .10, .24), (1, .90, .5), 5) * .55
    for i in range(40):                                     # Truemmer mit Rauchspur
        q = R('tr', i)
        a = -math.pi * (.06 + .88 * q.random())
        v = 22 + 36 * q.random()
        x, y = cx + math.cos(a) * v * u, cy + math.sin(a) * v * u + .75 * u * u
        x2, y2 = cx + math.cos(a) * v * (u - 2.5), cy + math.sin(a) * v * (u - 2.5) + .75 * (u - 2.5) ** 2
        g = 5 + 17 * q.random() ** 2
        flaeche(b, [(x2, y2), (x - g * .6, y), (x + g * .6, y)], (1, .62, .2), .8)
        flaeche(b, kreis(x, y, g, None, 7, .3, q, u * .3), (.13, .05, .09))
        flaeche(b, kreis(x - g * .15, y - g * .2, g * .6, None, 6, .3, q, u * .3), (.62, .25, .15))
    for i in range(5):
        a = -z.random() * math.pi
        blitz(b, (cx + math.cos(a) * r * .5, cy + math.sin(a) * r * .5), (cx + math.cos(a) * r * 1.5, cy + math.sin(a) * r * 1.4), z, 7)
    b = leuchten(b, .85, .5)
    if u < 3:
        b = b + (1 - b) * (1 - u / 3)
    return kamera(b, 1.22 - .16 * raus(u / n), (560, 420), ruettel(f, 16 * (1 - u / n) + 3))


def ende(u, n, f):
    t2 = f // 2
    def bg():
        b = _weit()
        b[430:] = meer(290, W, 0, (.95, .62, .42), (.16, .18, .42), (1, .86, .55), 2)
        R3 = [(.28, .15, .24), (.48, .24, .28), (.78, .42, .34), (1., .72, .45)]
        for i, (x, y, w, h) in enumerate(((250, 440, 330, 150), (262, 330, 190, 190), (262, 200, 470, 170), (190, 150, 260, 120), (370, 160, 260, 110))):
            wolke(b, x, y, w, h, 60 + i, R3)
        return cv2.GaussianBlur(b, (0, 0), 1.6)
    b = merke('ende', bg)
    b = kamera(b, 1.08 + .02 * ez(u / n), (640, 400), (-8 + 14 * u / n, 0))
    held(b, .66, (905 - 6 * u / n, 1190), t2 / 8, False, (1, .74, .38), (-1, .05), wind=1.5, breite=9, ton=((1., .86, .84), .55))
    for i in range(50):
        z = R('funke', i)
        q = (u * (5 + 9 * z.random()) + z.random() * 1400) % 1400
        x, y = q - 60, 740 * z.random() - q * .12 + 60 + 14 * math.sin(u * .22 + i)
        g = 1.6 + 4 * z.random() ** 2
        flaeche(b, kreis(x, y, g * 1.5, g, 8, 0, None, .4), (1, .72, .28) if i % 3 else (1, .95, .7))
    b = leuchten(b, .86, .35)
    if u < 4:
        b = b + (1 - b) * (1 - u / 4)
    return kamera(b, 1 + .07 * ez(u / n), (860, 230), ruettel(f, max(0, 4 - u * .6)))


def bildnr(f):
    for name, a, e in SZENEN:
        if a <= f < e:
            b = globals()[name](f - a, e - a, f)
            z = R('korn', f)
            b = np.clip(b, 0, 1) + (z.random((H, W, 1), dtype=np.float32) - .5) * .022
            return np.clip(b, 0, 1)


if __name__ == '__main__':
    lade(sys.argv[1])
    v, e, s = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1
    for f in (map(int, sys.argv[6].split(',')) if len(sys.argv) > 6 else range(v, e, s)):
        cv2.imwrite(f'{sys.argv[2]}/f{f:04d}.png', (bildnr(f)[..., ::-1] * 255 + .5).astype(np.uint8))
