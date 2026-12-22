"""folie - reines 2D-Zeichenbrett: Flaechen, Schattenformen und Tuschestriche. Kein 3D, kein Blender.

Pfade sind Punktlisten. (x, y) = weicher Punkt, (x, y, 1) = Ecke. zack() baut Zackenformen aus Ecken mit Bauch.
Jede Form: Grundton, darin geschnittene Schatten- und Lichtformen, aussen ein Pinselstrich mit wechselndem Druck.
"""
import math

import cv2
import numpy as np


def rgb(h):
    return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)


def glatt(pts, zu=True, n=9):
    """Catmull-Rom durch alle Punkte, an Ecken gebrochen. Gibt [(x, y, ist_ecke)]."""
    P = [(p[0], p[1], len(p) > 2 and bool(p[2])) for p in pts]
    N = len(P)
    r = []
    for i in range(N if zu else N - 1):
        b, c = P[i], P[(i + 1) % N]
        a = b if b[2] or (not zu and i == 0) else P[i - 1]
        d = c if c[2] or (not zu and i == N - 2) else P[(i + 2) % N]
        for k in range(n):
            t = k / n
            f = lambda j: .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3)
            r.append((f(0), f(1), k == 0 and b[2]))
    if not zu:
        r.append(P[-1])
    return r


def zack(pts, n=10):
    """Nur Ecken: (x, y, bauch) - bauch woelbt die Kante zum naechsten Punkt (Anteil der Laenge, + = links der Laufrichtung)."""
    r = []
    for i, p in enumerate(pts):
        q, b = pts[(i + 1) % len(pts)], p[2] if len(p) > 2 else 0
        dx, dy = q[0] - p[0], q[1] - p[1]
        mx, my = p[0] + dx * .5 + dy * b, p[1] + dy * .5 - dx * b
        for k in range(n):
            t = k / n
            r.append(((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mx + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * my + t * t * q[1], k == 0))
    return r


class Folie:
    TUSCHE = '#1B1018'

    def __init__(self, w, h, ausschnitt=None, ss=2):
        """ausschnitt = (x, y, breite) in Zeichenkoordinaten: vergroessert ohne Qualitaetsverlust."""
        self.w, self.h, self.ss = w, h, ss
        x, y, b = ausschnitt or (0, 0, w)
        self.k = w * ss / b
        self.M = np.array([[self.k, 0, -x * self.k], [0, self.k, -y * self.k], [0, 0, 1]], float)
        self.stapel, self.wind = [], None                  # wind(x, y) -> (x, y): verbiegt Punkte, z.B. Stoff im Wind
        self.a = np.zeros((h * ss, w * ss), np.float32)
        self.c = np.zeros((h * ss, w * ss, 3), np.float32)

    # Verschieben, Drehen, Skalieren ganzer Teile (Legetrick-Animation)
    def rein(self, um=(0, 0), dreh=0, weg=(0, 0), s=(1, 1)):
        self.stapel.append(self.M)
        c, n = math.cos(math.radians(dreh)), math.sin(math.radians(dreh))
        A = np.array([[c * s[0], -n * s[1], um[0] + weg[0]], [n * s[0], c * s[1], um[1] + weg[1]], [0, 0, 1]])
        self.M = self.M @ A @ np.array([[1, 0, -um[0]], [0, 1, -um[1]], [0, 0, 1]], float)
        return self

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.M = self.stapel.pop()

    def _px(self, pts):
        w = self.wind or (lambda x, y: (x, y))
        q = np.array([(*w(p[0], p[1]), 1) for p in pts], float) @ self.M.T
        return q[:, :2]

    def maske(self, pts):
        m = np.zeros(self.a.shape, np.uint8)
        cv2.fillPoly(m, [np.round(self._px(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        return m.astype(np.float32) / 255

    def auftragen(self, m, farbe):
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        if not len(ys):
            return
        s = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
        t = m[s]
        self.c[s] = self.c[s] * (1 - t[..., None]) + rgb(farbe) * t[..., None]
        self.a[s] = self.a[s] * (1 - t) + t

    def pinsel(self, pts, breite):
        """Strichmaske mit eigener Breite je Punkt (Zeichenkoordinaten)."""
        m = np.zeros(self.a.shape, np.uint8)
        q, b = self._px(pts), np.asarray(breite) * self.k * .5
        for i in range(len(q)):
            cv2.circle(m, tuple(int(v) for v in np.round(q[i] * 16)), max(1, int(b[i] * 16)), 255, -1, cv2.LINE_AA, 4)
            if i:
                d = q[i] - q[i - 1]
                l = math.hypot(*d) or 1
                n = np.array([-d[1], d[0]]) / l
                v = np.array([q[i - 1] + n * b[i - 1], q[i] + n * b[i], q[i] - n * b[i], q[i - 1] - n * b[i - 1]])
                cv2.fillPoly(m, [np.round(v * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        return m.astype(np.float32) / 255

    def strich(self, pts, w=4, farbe=None, an=.12, ab=.06, in_=None):
        """Freier Strich: schwillt an und laeuft spitz aus. an/ab = Breite an Anfang und Ende."""
        p = glatt(pts, False) if not isinstance(pts[0][-1], bool) else pts
        n = len(p) - 1
        b = [w * ((an if t < .5 else ab) + (1 - (an if t < .5 else ab)) * math.sin(math.pi * t) ** .75) for t in (i / n for i in range(n + 1))]
        m = self.pinsel(p, b)
        self.auftragen(m if in_ is None else m * in_, farbe or self.TUSCHE)

    def umriss(self, p, w, farbe=None, offen=()):
        """Kontur mit Druck: duenn an Ecken, kraeftig in der Mitte und auf der Schattenseite (rechts unten)."""
        n = len(p)
        ecken = [i for i in range(n) if p[i][2]] or [0]
        fl = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n))
        g = 1 if fl > 0 else -1
        b = []
        for i in range(n):
            davor = max([e for e in ecken if e <= i], default=ecken[-1] - n)
            nach = min([e for e in ecken if e > i], default=ecken[0] + n)
            t = (i - davor) / max(1, nach - davor)
            druck = .55 + .45 * math.sin(math.pi * t) ** .7 if len(ecken) > 1 else .95
            q, r = p[i - 1], p[(i + 1) % n]
            dx, dy = r[0] - q[0], r[1] - q[1]
            l = math.hypot(dx, dy) or 1
            b.append(w * druck * (1 + .38 * max(0, g * (dy * .6 - dx * .8) / l)))
        self.auftragen(self.pinsel(p + [p[0]], b + [b[0]]), farbe or self.TUSCHE)

    def form(self, p, ton, schatten=(), licht=(), linie=4.5, tusche=None):
        """ton = (Grund, Schatten, Licht). Schatten/Licht = Pfade, auf die Form beschnitten. Gibt die Maske zurueck."""
        if not isinstance(p[0][-1], bool):
            p = glatt(p)
        m = self.maske(p)
        self.auftragen(m, ton[0])
        for liste, f in ((schatten, ton[1]), (licht, ton[-1])):
            for s in liste:
                s = s if isinstance(s[0][-1], bool) else glatt(s)
                self.auftragen(self.maske(s) * m, f)
        if linie:
            self.umriss(p, linie, tusche)
        return m

    def fertig(self):
        """RGBA premultipliziert in Endgroesse."""
        o = np.dstack([self.c * self.a[..., None], self.a])
        return cv2.resize(o, (self.w, self.h), interpolation=cv2.INTER_AREA)


def auf(rgba, grund):
    """Folie auf einen Hintergrund legen (Farbe oder Bild)."""
    g = rgb(grund) if isinstance(grund, str) else grund
    return rgba[..., :3] + g * (1 - rgba[..., 3:])


def speichern(pfad, bild):
    cv2.imwrite(pfad, (np.clip(bild[..., 2::-1], 0, 1) * 255 + .5).astype(np.uint8))
