"""effekte2d - gezeichnete Anime-Effekte und gemalte Hintergruende (numpy/OpenCV). Bilder: RGB float32 0..1."""
import math
import zlib

import cv2
import numpy as np

FEUER = [(.86, .16, .03), (1., .48, .05), (1., .80, .20), (1., .97, .78)]
BLAU = [(.05, .25, .85), (.15, .62, 1.), (.62, .92, 1.), (1., 1., 1.)]


def R(*s):
    return np.random.default_rng(zlib.crc32(repr(s).encode()))


def flaeche(bild, pts, farbe, a=1.):
    """Gefuelltes Vieleck mit weicher Kante. a = Deckkraft."""
    p = np.asarray(pts, float)
    H, W = bild.shape[:2]
    x0, y0 = np.floor(p.min(0)).astype(int) - 2
    x1, y1 = np.ceil(p.max(0)).astype(int) + 3
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x0 >= x1 or y0 >= y1:
        return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.fillPoly(m, [np.round((p - (x0, y0)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    k = (m.astype(np.float32) / 255 * a)[..., None]
    t = bild[y0:y1, x0:x1]
    t[:] = t * (1 - k) + np.array(farbe, np.float32) * k


def kreis(x, y, rx, ry=None, n=48, rau=0, z=None, w=0):
    ry = rx if ry is None else ry
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = 1 + (rau * (z.random(n) * 2 - 1) if rau else 0)
    c, s = math.cos(w), math.sin(w)
    px, py = rx * r * np.cos(a), ry * r * np.sin(a)
    return np.stack([x + px * c - py * s, y + px * s + py * c], 1)


def verlauf(h, w, stufen):
    y = np.linspace(0, 1, h)
    xs = [s[0] for s in stufen]
    c = np.stack([np.interp(y, xs, [s[1][i] for s in stufen]) for i in range(3)], 1)
    return np.repeat(c[:, None], w, 1).astype(np.float32)


def rauschen(h, w, gr, seed, okt=4):
    r, a = np.zeros((h, w), np.float32), 1.
    for o in range(okt):
        g = max(2, int(gr / 2 ** o))
        n = R('rau', seed, o).random((h // g + 3, w // g + 3)).astype(np.float32)
        r += a * cv2.resize(n, None, fx=g, fy=g, interpolation=cv2.INTER_CUBIC)[:h, :w]
        a *= .5
    return (r - r.min()) / (r.max() - r.min())


def wolke(bild, cx, basis, breite, hoehe, seed, toene, a=1.):
    """Gemalte Haufenwolke: viele Ballen, jeder mit Schatten, Mittelton und Licht (Sonne links oben), flache Unterseite."""
    z = R('wolke', seed)
    B = []
    flach = min(1, 3.2 * hoehe / breite + .25)              # flache Wolken: breite, gedrueckte Ballen statt Perlen
    for _ in range(int(60 + breite / 9)):
        u = z.random() * 2 - 1
        top = hoehe * max(0, 1 - abs(u) ** 1.7) * (.72 + .28 * math.sin(u * 5 + seed))
        v = z.random() ** .7
        r = max((.09 + .17 * z.random()) * hoehe, (.022 + .035 * z.random()) * breite) * (1.15 - .60 * abs(u)) + 4
        B.append((cx + u * breite / 2, basis - v * top, r))
    B.sort(key=lambda b: b[1])
    m = np.zeros_like(bild)
    al = np.zeros(bild.shape[:2] + (1,), np.float32)
    n = len(toene)
    for x, y, r in B:
        f = np.clip((basis - y) / max(1, hoehe), 0, 1)
        q = .92 * flach
        p = kreis(x, y, r, r * q, 30, .045, z)
        flaeche(al, p, (1.,))
        flaeche(m, p, toene[0] if f < .25 else toene[1])
        flaeche(m, kreis(x - r * .14, y - r * .22 * q, r * .86, r * .78 * q, 30, .06, z), toene[1] if f < .25 else toene[2])
        if f > .12 and n > 3:
            flaeche(m, kreis(x - r * .24, y - r * .38 * q, r * .62, r * .46 * q, 24, .09, z), toene[3])
    k = np.ones(bild.shape[:2], np.float32)
    yy = np.arange(bild.shape[0])[:, None]
    k *= np.clip((basis + 10 - yy) / 26, 0, 1)
    al = cv2.GaussianBlur(al[..., 0], (0, 0), 1.) * k
    m = cv2.GaussianBlur(m, (0, 0), 1.1)
    bild[:] = bild * (1 - al[..., None] * a) + m * al[..., None] * a


def zunge(x, y, breite, hoehe, kipp, z, n=9):
    """Eine Flammenzunge mit S-Schwung nach oben."""
    s = (z.random() - .5) * breite * .9
    li, re = [], []
    for i in range(n + 1):
        t = i / n
        w = breite * .5 * (1 - t) ** .8 * (1 + .25 * math.sin(t * 5 + s))
        mx, my = x + kipp * t + s * math.sin(t * math.pi * 1.4), y - hoehe * t
        li.append((mx - w, my)); re.append((mx + w, my))
    return li + re[::-1]


def aura(bild, cx, unten, breite, hoehe, t, farben=FEUER, a=1., seed=0, dichte=1., licht=None):
    """Kraft-Aura: drei ineinander liegende Flammenmaentel aus gezeichneten Zungen, jede Zeichnung neu."""
    L = [(1., .85), (.80, .92), (.60, .96)]
    for e, (k, ak) in enumerate(L):
        z = R('aura', seed, t, e)
        f = farben[e]
        b, h = breite * k, hoehe * k
        P = np.minimum(kreis(cx, unten - h * .46, b * .46, h * .52, 40, .03, z), (1e9, unten))
        flaeche(bild, P, f, a * ak)
        for i in range(int(34 * dichte)):
            w = math.pi * (1.12 * (i + z.random()) / int(34 * dichte) - .06)        # 0 = rechts unten, pi = links unten
            x, y = cx + math.cos(w) * b * .46, unten - h * .46 - math.sin(w) * h * .50
            g = .35 + .65 * math.sin(max(0, min(math.pi, w)))
            flaeche(bild, zunge(x, y + 14, b * (.13 + .10 * z.random()), h * (.16 + .26 * z.random()) * g + 20, math.cos(w) * b * .13, z), f, a * ak)
    return bild


def blitz(bild, a, b, z, breite=5, farben=((.35, .75, 1.), (1., 1., 1.)), aeste=2, zack=.22):
    P = [np.array(a, float), np.array(b, float)]
    s = np.hypot(*(P[1] - P[0])) * zack
    for _ in range(5):
        Q = [P[0]]
        for p, q in zip(P, P[1:]):
            d = q - p
            n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6)
            Q += [(p + q) / 2 + n * (z.random() - .5) * s, q]
        P, s = Q, s * .56
    P = np.array(P)
    for w, f in ((breite, farben[0]), (breite * .42, farben[1])):
        n = len(P)
        for i in range(n - 1):
            k = w * (1 - .75 * i / n) * min(1, .12 + i / n * 7)
            d = P[i + 1] - P[i]
            m = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6) * k
            flaeche(bild, [P[i] - m, P[i + 1] - m * .95, P[i + 1] + m * .95, P[i] + m], f)
    for _ in range(aeste):
        i = int(z.integers(6, len(P) - 6))
        d = (P[-1] - P[0]) * (.18 + .2 * z.random())
        w = (z.random() - .5) * 2.2
        e = P[i] + np.array([d[0] * math.cos(w) - d[1] * math.sin(w), d[0] * math.sin(w) + d[1] * math.cos(w)])
        blitz(bild, P[i], e, z, breite * .55, farben, 0, zack)


def strahlen(bild, cx, cy, z, n=90, innen=260, aussen=1500, farbe=(0, 0, 0), a=1., dicke=.018, ey=.7):
    """Fokuslinien: spitze Keile von aussen auf die Mitte zu."""
    for _ in range(n):
        w = z.random() * 2 * math.pi
        r = innen * (1 + .55 * z.random())
        d = dicke * (.3 + z.random())
        c, s = math.cos(w), math.sin(w)
        flaeche(bild, [(cx + c * r, cy + s * r * ey), (cx + math.cos(w + d) * aussen, cy + math.sin(w + d) * aussen), (cx + math.cos(w - d) * aussen, cy + math.sin(w - d) * aussen)], farbe, a)


def tempo(bild, z, winkel=0, n=60, farbe=(1, 1, 1), a=.8, lang=700, dick=5):
    """Geschwindigkeitsstriche quer durchs Bild."""
    H, W = bild.shape[:2]
    c, s = math.cos(winkel), math.sin(winkel)
    for _ in range(n):
        u, v = (z.random() - .5) * W * 1.6, (z.random() - .5) * H * 1.7
        x, y, l, d = W / 2 + u * c - v * s, H / 2 + u * s + v * c, lang * (.3 + z.random()), dick * (.2 + z.random())
        flaeche(bild, [(x - c * l / 2, y - s * l / 2), (x - s * d, y + c * d), (x + c * l / 2, y + s * l / 2), (x + s * d, y - c * d)], farbe, a)


def kugel(bild, x, y, r, t, farben=FEUER, seed=0, blitze=4):
    """Energiekugel: flackernde Schalen, heller Kern, Zungen und Blitze."""
    z = R('kugel', seed, t)
    for i in range(16):
        w = z.random() * 2 * math.pi
        l = r * (1.25 + .65 * z.random())
        d = .16 + .12 * z.random()
        flaeche(bild, [(x + math.cos(w - d) * r * .9, y + math.sin(w - d) * r * .9), (x + math.cos(w + .25) * l, y + math.sin(w + .25) * l), (x + math.cos(w + d) * r * .9, y + math.sin(w + d) * r * .9)], farben[0])
    for k, f in ((1.06, farben[0]), (.90, farben[1]), (.70, farben[2]), (.46, farben[3])):
        flaeche(bild, kreis(x + (z.random() - .5) * r * .05, y + (z.random() - .5) * r * .05, r * k, None, 40, .045, z), f)
    for _ in range(blitze):
        w = z.random() * 2 * math.pi
        blitz(bild, (x + math.cos(w) * r * .7, y + math.sin(w) * r * .7), (x + math.cos(w + .5) * r * 2.1, y + math.sin(w + .5) * r * 2.1), z, max(2, r * .045))


def leuchten(bild, schwelle=.80, staerke=.55, r=26):
    """Helle Farben strahlen aus (nur wirklich helle, satte Bereiche)."""
    k = cv2.resize(bild, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    h = np.clip((k.max(2) - schwelle) / (1 - schwelle), 0, 1)[..., None] * k
    g = cv2.GaussianBlur(h, (0, 0), r / 4) * .6 + cv2.GaussianBlur(h, (0, 0), r) * .6
    g = cv2.resize(g, (bild.shape[1], bild.shape[0]), interpolation=cv2.INTER_LINEAR)
    return 1 - (1 - np.clip(bild, 0, 1)) * (1 - np.clip(g * staerke, 0, 1))


def kamera(bild, zoom=1., um=(640, 360), weg=(0, 0), dreh=0.):
    H, W = bild.shape[:2]
    M = cv2.getRotationMatrix2D((float(um[0]), float(um[1])), dreh, zoom)
    M[:, 2] += weg
    return cv2.warpAffine(bild, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def felsen(bild, pts, seed, toene=((.36, .27, .27), (.53, .41, .37), (.70, .57, .48)), linie=(.10, .06, .09), n=26):
    """Felsform mit kantigen, gemalten Bruchflaechen und Tuschekontur."""
    p = np.asarray(pts, float)
    m = np.zeros(bild.shape[:2] + (1,), np.float32)
    flaeche(m, p, (1.,))
    t = np.zeros_like(bild) + np.array(toene[1], np.float32)
    z = R('fels', seed)
    (x0, y0), (x1, y1) = p.min(0), p.max(0)
    for i in range(n):
        x, y = x0 + z.random() * (x1 - x0), y0 + z.random() * (y1 - y0)
        b, h = (x1 - x0) * (.05 + .10 * z.random()), (y1 - y0) * (.12 + .25 * z.random())
        k = z.random() * .6 - .3
        f = [toene[0], toene[2], toene[0]][i % 3]
        f = tuple(.55 * c + .45 * d for c, d in zip(f, toene[1]))
        flaeche(t, [(x, y), (x + b * .7, y + h * .10), (x + b * (1.1 + k), y + h * .55), (x + b * (.5 + k), y + h), (x + b * (.1 + k), y + h * .5)], f)
    flaeche(t, np.vstack([p, p[::-1] + (0, max(7, (y1 - y0) * .055))]), toene[2], .9)          # Lichtkante oben
    for i in range(n // 2):                                 # Risse
        x, y = x0 + z.random() * (x1 - x0), y0 + z.random() * (y1 - y0) * .8
        for _ in range(4):
            u, v = x + (z.random() - .5) * 34, y + 10 + 22 * z.random()
            flaeche(t, [(x - 1.6, y), (x + 1.6, y), (u + .6, v), (u - .6, v)], linie, .8)
            x, y = u, v
    r = rauschen(*bild.shape[:2], 60, seed, 4)[..., None]
    t = t * (.90 + .2 * r)
    bild[:] = bild * (1 - m) + t * m
    q = np.vstack([p, p[:1]])
    cv2.polylines(bild, [np.round(q * 16).astype(np.int32)], False, linie, 3, cv2.LINE_AA, 4)


def meer(h, w, t, oben, unten, glanz, seed=1, n=420):
    """Meer von Horizont bis Vordergrund mit gemalten Glanzstrichen, die im Takt wandern."""
    b = verlauf(h, w, [(0, oben), (1, unten)])
    z = R('meer', seed)
    for i in range(n):
        v = z.random() ** 1.8
        y = 2 + v * (h - 4)
        l, d = 14 + 170 * v * (.4 + z.random()), .7 + 4.5 * v
        x = (z.random() * (w + 300) + math.sin(t * 2 * math.pi + i) * (6 + 24 * v)) % (w + 300) - 150
        an = .5 + .5 * math.sin(t * 2 * math.pi + i * 2.4)
        dunkel = i % 3 == 0
        flaeche(b, [(x - l / 2, y), (x - l * .1, y - d * an), (x + l / 2, y), (x + l * .1, y + d * an)], tuple(c * .72 for c in unten) if dunkel else glanz, .55 if dunkel else .75)
    return b
