"""Die sechs Helden: Burgwachen auf dem Titan. Form: klassische Blockfigur mit Wuerfelkopf, wuchtigen Armen,
breiten Beinen und scharfen Kanten. Kleidung: Waffenrock, Leder, Titanstein mit Adern, Kristalle, Bannerstoff.
Gelenke wie beim R15-Standardkoerper. Masse in Studs, Blick nach -z, rechte Seite der Figur = +x."""
import math
import random
from werkzeug import Figur, hexf, misch

K, B, H = "Head", "UpperTorso", "LowerTorso"
RUA, RLA, RUL, RLL = "RightUpperArm", "RightLowerArm", "RightUpperLeg", "RightLowerLeg"
LUA, LLA, LUL, LLL = "LeftUpperArm", "LeftLowerArm", "LeftUpperLeg", "LeftLowerLeg"
VORN, HINTEN = (0, 0, -1), (0, 0, 1)
STEIN, STEIN2, NACHT, LEDER, LEDER2, EISEN, SILBER, GOLD = "#4a4468", "#6a6390", "#1a1628", "#5a3830", "#7d5040", "#7f84a8", "#d5d9f0", "#f2b544"
ADER, KRISTALL = "#c65cff", "#4fe3ff"


# ------------------------------------------------------------------ Koerper
def kopf(f, farbe=NACHT, rand="#4b4472"):
    f.kasten(K, (0, 4.66, 0), (1.26, 1.26, 1.26), farbe, 0.05, rand=rand)


def schlitze(f, farbe, y=4.7, breit=0.3, hoch=0.1, x=0.29, neig=0.35, z=-0.64):
    """Schmale leuchtende Augen, innen tiefer."""
    b, h = breit / 2, hoch / 2
    f.platte(K, [(-b, -h * 0.2 - neig * b * 0.6), (-b * 0.2, h * 0.9), (b, h + neig * b), (b * 0.5, -h * 0.7)], 0.05, farbe, (x, y, z), fase=0, spiegel=True, licht=True)


def koerper(f, stoff, hemd, hose, aermel, saat=1, schritt=0.08):
    """Grundform: Torso, Blockarme, breite Hosenbeine mit Knicken."""
    f.kasten(B, (0, 3.18, 0), (1.94, 1.66, 0.98), hemd, 0.05)
    f.kasten(H, (0, 2.14, 0), (1.86, 0.5, 0.96), hose, 0.05)
    f.falten(RUA, [(2.92, 1.54, 0, 0.5, 0.52), (3.3, 1.54, 0, 0.51, 0.53), (3.7, 1.53, 0, 0.5, 0.52), (4.02, 1.52, 0, 0.48, 0.5)], aermel, 0.025, True, saat=saat)
    f.falten(RLA, [(1.95, 1.56, 0, 0.52, 0.54), (2.3, 1.56, 0, 0.525, 0.545), (2.65, 1.55, 0, 0.52, 0.54), (2.98, 1.54, 0, 0.505, 0.525)], aermel, 0.03, True, saat=saat + 1)
    for s, t1, t2 in ((1, RUL, RLL), (-1, LUL, LLL)):
        f.falten(t1, [(1.04, s * 0.58, 0, 0.53, 0.56), (1.3, s * 0.56, 0, 0.52, 0.55), (1.7, s * 0.52, 0, 0.5, 0.52), (2.06, s * 0.49, 0, 0.475, 0.49)], hose, 0.045, saat=saat + 2 + s)
        f.falten(t2, [(0.3, s * 0.63, 0, 0.58, 0.63), (0.52, s * 0.62, 0, 0.585, 0.63), (0.8, s * 0.6, 0, 0.56, 0.6), (1.1, s * 0.58, 0, 0.53, 0.56)], hose, 0.055, saat=saat + 5 + s)


def stiefel(f, s, farbe, kappe, metall=True):
    t = RLL if s > 0 else LLL
    x = s * 0.64
    f.kasten(t, (x, 0.2, -0.05), (1.18, 0.36, 1.36), farbe, 0.05)
    f.kasten(t, (x, 0.05, -0.05), (1.24, 0.1, 1.42), "#100d1a", 0.02)
    f.kasten(t, (x, 0.22, -0.66), (1.0, 0.26, 0.26), kappe, 0.05, oben=(0.9, 0.7), metall=metall)
    f.kasten(t, (x, 0.4, -0.02), (1.22, 0.12, 1.34), kappe, 0.03, metall=metall)


def titanbein(f, ader=ADER, kristall=KRISTALL, saat=3):
    """Kickbein: aus dem Stein des Titanen geschlagen, Adern gluehen. Haben alle Helden."""
    x = 0.64
    f.kasten(RLL, (x, 0.72, 0), (1.26, 0.82, 1.32), STEIN, 0.09, oben=(0.96, 0.95), roh=0.025, rand=STEIN2)
    f.kasten(RLL, (x, 0.25, -0.12), (1.36, 0.46, 1.66), STEIN, 0.1, oben=(0.94, 0.86), schub=(0, 0.06), roh=0.02, rand=STEIN2)
    f.kasten(RLL, (x, 0.05, -0.12), (1.42, 0.11, 1.74), "#100d1a", 0.02)
    f.kasten(RLL, (x, 1.14, -0.5), (0.92, 0.56, 0.46), STEIN2, 0.08, (-10, 0, 0), oben=(0.5, 0.6), rand="#8d86b8")
    z = -0.675
    f.band(RLL, [(x - 0.5, 0.94, z), (x - 0.2, 0.78, z - 0.01), (x - 0.08, 0.9, z), (x + 0.22, 0.66, z - 0.01), (x + 0.5, 0.74, z)], 0.055, VORN, ader, 0.015, licht=True)
    f.band(RLL, [(x - 0.2, 0.78, z - 0.01), (x - 0.12, 0.54, z - 0.02)], 0.045, VORN, ader, 0.015, licht=True)
    f.band(RLL, [(x + 0.22, 0.66, z - 0.01), (x + 0.3, 0.5, z - 0.02)], 0.04, VORN, ader, 0.015, licht=True)
    a = x + 0.645
    f.band(RLL, [(a, 1.0, -0.4), (a + 0.01, 0.74, -0.14), (a, 0.86, 0.06), (a + 0.01, 0.56, 0.34), (a, 0.62, 0.56)], 0.055, (1, 0, 0), ader, 0.015, licht=True)
    f.band(RLL, [(a + 0.01, 0.74, -0.14), (a + 0.02, 0.46, -0.24), (a + 0.05, 0.3, -0.5)], 0.045, (1, 0, 0), ader, 0.015, licht=True)
    f.band(RLL, [(x - 0.7, 0.15, -0.9), (x + 0.7, 0.15, -0.9), (x + 0.7, 0.15, 0.7), (x - 0.7, 0.15, 0.7)], 0.05, (0, 1, 0), ader, 0.02, True, licht=True)
    for (px, py, pz), (qx, qy, qz), b in (((1.2, 0.7, 0.2), (1.72, 1.36, 0.42), 0.2), ((1.22, 0.56, -0.02), (1.66, 0.94, -0.14), 0.15), ((1.18, 0.5, 0.4), (1.6, 0.8, 0.72), 0.14)):
        kristallzacke(f, RLL, (px, py, pz), (qx, qy, qz), b, kristall)


def kristallzacke(f, teil, von, nach, r, farbe, spiegel=False):
    m = [a + (b - a) * 0.62 for a, b in zip(von, nach)]
    f.horn(teil, [von, m, nach], [r * 0.75, r, 0], farbe, 5, 1, licht=True, spiegel=spiegel)


# ------------------------------------------------------------------ Bausteine
def schnalle(f, teil, pos, b=0.26, h=0.26, farbe=SILBER, d=0.05, dreh=0):
    x, y, z = pos
    w = math.radians(dreh)
    e = [(x + math.cos(w) * u - math.sin(w) * v, y + math.sin(w) * u + math.cos(w) * v, z) for u, v in ((-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, h / 2), (-b / 2, h / 2))]
    f.band(teil, e, d, VORN, farbe, 0.05, True, metall=True)
    f.kasten(teil, (x, y, z - 0.02), (d * 0.8, h * 0.8, 0.05), farbe, 0.01, (0, 0, dreh), metall=True)


def guertel(f, farbe=LEDER, metall=GOLD, y=2.36):
    f.kasten(H, (0, y, 0), (1.98, 0.24, 1.08), farbe, 0.035, rand=LEDER2)
    schnalle(f, H, (0, y, -0.56), 0.36, 0.34, metall, 0.07)


def beutel(f, x, farbe=LEDER, akzent=GOLD, y=2.08):
    f.kasten(H, (x, y, -0.6), (0.42, 0.44, 0.26), farbe, 0.05, oben=(1.05, 1.05), rand=LEDER2)
    f.kasten(H, (x, y + 0.16, -0.63), (0.46, 0.2, 0.28), LEDER2, 0.04)
    f.kasten(H, (x, y + 0.08, -0.785), (0.1, 0.12, 0.04), akzent, 0.015, metall=True)


def bahn(f, teil, oben, unten, breit_o, breit_u, farbe, rand, z_vorn=True, spitz=0.25, bug=0.06, dick=0.06, teile=4, dreh=0.0, spiegel=False):
    """Haengende Stoffbahn (Waffenrock, Schaerpe) mit Metallkante."""
    (x0, y0, z0), (x1, y1, z1) = oben, unten
    p, fl = [], []
    for i in range(teile + 1):
        u = i / teile
        b = breit_o + (breit_u - breit_o) * u
        for s in (-1, 0, 1):
            y = y0 + (y1 - y0) * u - (spitz if s == 0 and i == teile else 0)
            z = z0 + (z1 - z0) * u + (-1 if z_vorn else 1) * bug * ((i % 2) * (1 if s else -1) + (0.6 if s == 0 else 0))
            p.append((x0 + (x1 - x0) * u + s * b / 2, y, z))
    for i in range(teile):
        for s in range(2):
            a = i * 3 + s
            fl.append((a, a + 1, a + 4, a + 3))
    f.tuch(teil, p, fl, farbe, dick, rand, spiegel)
    n = VORN if z_vorn else HINTEN
    k = [p[teile * 3], p[teile * 3 + 1], p[teile * 3 + 2]]
    f.band(teil, [(x, y + 0.09, z + n[2] * dick / 2) for x, y, z in k], 0.07, n, rand, 0.02, spiegel=spiegel, metall=True)


def umhang(f, oben_y, unten_y, breit_o, breit_u, farbe, rand, risse=False, z0=0.56, z1=1.35, x=0.0, wellen=5, saat=1, spitzen=0.18):
    r = random.Random(saat)
    n, m = wellen * 2, 6
    p, fl = [], []
    for i in range(m + 1):
        u = i / m
        for j in range(n + 1):
            v = j / n * 2 - 1
            b = breit_o + (breit_u - breit_o) * u ** 0.8
            y = oben_y + (unten_y - oben_y) * u
            if i == m:
                y += (r.uniform(-0.5, 0.35) if risse else (-spitzen if j % 2 else 0))
            falte = (0.12 if j % 2 else -0.1) * (0.35 + u)
            p.append((x + v * b / 2, y, z0 + (z1 - z0) * u ** 1.25 + falte + abs(v) * -0.12))
    for i in range(m):
        for j in range(n):
            a = i * (n + 1) + j
            fl.append((a, a + 1, a + n + 2, a + n + 1))
    f.tuch(B, p, fl, farbe, 0.07, rand)
    if not risse:
        k = p[m * (n + 1):]
        f.band(B, [(a, b + 0.1, c + 0.035) for a, b, c in k], 0.08, HINTEN, rand, 0.02, metall=True)
    return p


def kragen(f, farbe, rand, hoch=4.5, weit=1.0, offen=0.34):
    """Hoher, nach aussen gestellter Kragen mit spitzen Aufschlaegen."""
    u = [(offen * 0.6, 3.3, -0.55), (0.6, 3.92, -0.58), (0.74, 4.0, -0.2), (0.74, 4.0, 0.36), (0.42, 4.0, 0.56)]
    o = [(offen + 0.36, 3.72, -0.76), (0.98 * weit, hoch - 0.12, -0.82), (1.14 * weit, hoch + 0.06, -0.16), (1.04 * weit, hoch + 0.14, 0.56), (0.5, hoch + 0.1, 0.88)]
    unten = [(-a, b, c) for a, b, c in u] + [q for q in reversed(u)]
    oben = [(-a, b, c) for a, b, c in o] + [q for q in reversed(o)]
    n = len(unten)
    f.tuch(B, unten + oben, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], farbe, 0.07, rand)


def waffenrock(f, farbe, rand, zeichen=None):
    """Stoff ueber Brust und Huefte, seitlich offen, mit Kante und Wappen."""
    f.kasten(B, (0, 3.2, -0.02), (1.42, 1.64, 1.1), farbe, 0.05, oben=(1.08, 1), rand=rand)
    for s in (-1, 1):
        f.band(B, [(s * 0.62, 2.42, -0.575), (s * 0.64, 3.3, -0.575), (s * 0.44, 3.98, -0.575)], 0.06, VORN, rand, 0.02, metall=True)
    bahn(f, H, (0, 2.26, -0.6), (0, 1.02, -0.86), 0.98, 1.16, farbe, rand)
    bahn(f, H, (0, 2.26, 0.58), (0, 0.98, 0.82), 1.1, 1.3, farbe, rand, False)


def steinschulter(f, s, ader, kristall, gross=1.0, zacken=((0.1, 0.9, 0.0, 0.2), (0.42, 0.68, -0.2, 0.15), (0.3, 0.72, 0.26, 0.16))):
    """Schulter aus Titanstein mit Kristallen."""
    t = RUA if s > 0 else LUA
    g = gross
    f.kasten(t, (s * 1.66, 3.92, 0), (1.34 * g, 0.62 * g, 1.36 * g), STEIN, 0.1, (0, 0, -s * 12), oben=(0.72, 0.74), roh=0.05, rand=STEIN2)
    f.kasten(t, (s * 1.84, 3.5, 0), (1.0 * g, 0.44 * g, 1.24 * g), STEIN2, 0.08, (0, 0, -s * 16), oben=(0.9, 0.9), roh=0.05, rand="#8d86b8")
    f.band(t, [(s * 1.1, 3.78, -0.7 * g), (s * 1.4, 3.94, -0.68 * g), (s * 1.6, 3.76, -0.7 * g), (s * 1.94, 3.86, -0.66 * g), (s * 2.16, 3.66, -0.66 * g)], 0.055, VORN, ader, 0.02, licht=True)
    f.band(t, [(s * 1.6, 3.76, -0.7 * g), (s * 1.74, 3.5, -0.66 * g)], 0.045, VORN, ader, 0.03, licht=True)
    for dx, l, dz, r in zacken:
        kristallzacke(f, t, (s * (1.5 + dx), 4.02, dz), (s * (1.62 + dx * 2.1), 4.1 + l, dz * 1.9), r, kristall)


def armschiene(f, s, farbe, rand, zier=None, metall=True, y=2.42):
    t = RLA if s > 0 else LLA
    f.kasten(t, (s * 1.57, y, 0), (1.16, 0.62, 1.2), farbe, 0.05, oben=(1.04, 1.04), metall=metall, rand=None if metall else rand)
    f.kasten(t, (s * 1.57, y + 0.33, 0), (1.26, 0.1, 1.3), rand, 0.03, metall=True)
    f.kasten(t, (s * 1.57, y - 0.31, 0), (1.2, 0.08, 1.24), rand, 0.025, metall=True)
    if zier:
        raute(f, t, (s * 1.57, y, -0.62), 0.17, 0.24, zier, licht=True)
        raute(f, t, (s * 1.57, y, -0.6), 0.25, 0.34, rand, metall=True)


def raute(f, teil, pos, b, h, farbe, licht=False, metall=False, d=0.06):
    f.platte(teil, [(0, h), (b, 0), (0, -h), (-b, 0)], d, farbe, pos, fase=0.015, licht=licht, metall=metall)


def wappen(f, y, farbe, ader, z=-0.585, g=1.0, hinten=False):
    """Zeichen der Titanreiter: gehoernter Titankopf."""
    s = -1 if hinten else 1
    w = (0, 180 if hinten else 0, 0)
    f.platte(B, [(-0.16 * g, 0.12 * g), (0.16 * g, 0.12 * g), (0.13 * g, -0.12 * g), (0, -0.28 * g), (-0.13 * g, -0.12 * g)], 0.05, farbe, (0, y, z), w, 0.015, metall=True)
    for k in (-1, 1):
        f.platte(B, [(k * 0.13 * g, 0.04 * g), (k * 0.3 * g, 0.08 * g), (k * 0.36 * g, 0.4 * g), (k * 0.24 * g, 0.2 * g), (k * 0.13 * g, 0.16 * g)], 0.05, farbe, (0, y, z), w, 0.01, metall=True)
        f.kasten(B, (k * 0.07 * g, y + 0.0 * g, z - 0.03 * s), (0.07 * g, 0.045 * g, 0.03), ader, 0.005, (0, 0, k * 18 * s), licht=True)


def hoerner(f, farbe=STEIN2, spitz=KRISTALL, gross=1.0, y=4.98):
    """Titanhoerner am Helm, Spitzen aus Kristall."""
    g = gross
    p = [(0.6, y, 0), (0.98 * g, y + 0.12 * g, 0), (1.26 * g, y + 0.5 * g, -0.06), (1.24 * g, y + 0.92 * g, -0.2)]
    f.horn(K, p, [0.23 * g, 0.21 * g, 0.16 * g, 0.105 * g], farbe, 6, 1, "#a7a0cf", spiegel=True)
    f.horn(K, [p[-1], (1.1 * g, y + 1.38 * g, -0.42)], [0.115 * g, 0], spitz, 6, 1, spiegel=True, licht=True)


def splitter(f, teil, mitte, farbe, n=3, gross=1.0, s=1, licht=True, metall=False):
    """Schwebende Kristallsplitter neben der Schulter."""
    x, y, z = mitte
    for i in range(n):
        g = gross * (1 - i * 0.2)
        a = (x + s * i * -0.1, y - i * 0.42 * gross, z)
        f.horn(teil, [(a[0] - 0.2 * g * s, a[1] - 0.12 * g, z), (a[0], a[1], z), (a[0] + 0.34 * g * s, a[1] + 0.24 * g, z)], [0, 0.12 * g, 0], farbe, 4, 0.7, licht=licht, metall=metall)


# ------------------------------------------------------------------ Helden
def kai():
    """KAI, der Kicker: blauer Waffenrock, rotes Stirnband, Steinschulter mit Kristallen."""
    f = Figur("kai")
    blau, tief, rot = "#2458d6", "#17307c", "#f0304f"
    koerper(f, blau, NACHT, "#39346a", "#2f3f8e", 3)
    kopf(f)
    schlitze(f, KRISTALL, 4.62, 0.34, 0.12)
    f.kasten(K, (0, 4.98, 0), (1.36, 0.26, 1.36), rot, 0.035, rand="#ff7d90")
    f.kasten(K, (0, 4.98, -0.7), (0.5, 0.22, 0.08), SILBER, 0.03, metall=True)
    raute(f, K, (0, 4.98, -0.76), 0.08, 0.08, KRISTALL, licht=True)
    # Wehende Bandenden
    for (y, l, h, w) in ((5.0, 1.5, 0.12, 0.26), (4.9, 1.15, -0.42, 0.22)):
        p = []
        for i in range(5):
            u = i / 4
            cx, cz, cy = 0.16 + u * 0.62 + 0.1 * math.sin(i * 2), 0.7 + u * l, y + h * u + 0.1 * math.sin(i * 1.7)
            p += [(cx, cy + w * 0.5 * (1 + u * 0.3), cz), (cx, cy - w * 0.5 * (1 + u * 0.3) - (0.12 if i == 4 else 0), cz + (0.16 if i == 4 else 0))]
        f.tuch(K, p, [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(4)], rot, 0.05, "#ff7d90")
    # Zackige Haarkante oben
    for x, z, h, k in ((-0.42, -0.3, 0.42, -0.2), (0.0, -0.38, 0.56, -0.1), (0.42, -0.26, 0.4, 0.16), (-0.3, 0.2, 0.6, 0.14), (0.24, 0.16, 0.68, 0.2), (0.0, 0.5, 0.5, 0.34), (-0.5, 0.5, 0.34, 0.2), (0.5, 0.52, 0.36, 0.26)):
        f.horn(K, [(x, 5.18, z), (x * 1.15, 5.24 + h * 0.4, z + k * 0.4), (x * 1.3, 5.26 + h, z + k)], [0.3, 0.22, 0], "#2b2547", 4, 1, "#5b52a0", dreh0=0.78)
    waffenrock(f, blau, SILBER)
    wappen(f, 3.42, SILBER, ADER, g=1.15)
    guertel(f, LEDER, SILBER)
    beutel(f, -0.7)
    # Schraeger Gurt
    f.band(B, [(-0.98, 3.0, -0.6), (-0.3, 2.72, -0.6), (0.98, 2.62, -0.6)], 0.17, VORN, LEDER2, 0.03)
    schnalle(f, B, (-0.5, 2.8, -0.64), 0.2, 0.24, SILBER, 0.045, -20)
    steinschulter(f, -1, ADER, KRISTALL, 1.05)
    f.kasten(RUA, (1.56, 3.86, 0), (1.14, 0.42, 1.18), blau, 0.05, oben=(0.94, 0.94), rand=SILBER)
    f.band(RUA, [(1.0, 3.7, -0.6), (2.13, 3.7, -0.6)], 0.07, VORN, SILBER, 0.02, metall=True)
    armschiene(f, 1, LEDER, SILBER, metall=False)
    armschiene(f, -1, EISEN, SILBER, KRISTALL)
    # Bandagen
    for i, w in enumerate((5, -6, 4)):
        f.kasten(RLA, (1.56, 2.08 - i * 0.06 + 0.0, 0), (1.1 + 0.01 * i, 0.05, 1.14), "#c9c2dd", 0.01, (0, 0, w))
    stiefel(f, -1, LEDER, EISEN)
    f.kasten(LLL, (-0.61, 0.98, -0.6), (0.66, 0.5, 0.18), EISEN, 0.05, (-4, 0, 0), oben=(0.7, 0.7), metall=True)
    titanbein(f)
    return f


def ruby():
    """RUBY, die Brecherin: Hoernerhelm, Fellkragen, Steinarm, Kriegshammer."""
    f = Figur("ruby")
    pink, tief, glut = "#e0287a", "#7c1650", "#ff5fb8"
    koerper(f, pink, NACHT, "#4c2c5e", "#64245a", 11)
    kopf(f)
    # Helm mit T-Schlitz
    f.kasten(K, (0, 5.1, 0), (1.4, 0.48, 1.4), "#6d7196", 0.06, oben=(0.86, 0.86), metall=True)
    f.kasten(K, (0.53, 4.5, -0.02), (0.36, 0.98, 1.38), "#6d7196", 0.05, spiegel=True, metall=True)
    f.kasten(K, (0, 4.62, 0.4), (1.38, 1.2, 0.56), "#565a80", 0.05, metall=True)
    f.platte(K, [(-0.13, 0.42), (0.13, 0.42), (0.08, -0.36), (0, -0.46), (-0.08, -0.36)], 0.12, GOLD, (0, 4.74, -0.7), fase=0.03, metall=True)
    f.band(K, [(-0.7, 4.93, -0.71), (0.7, 4.93, -0.71)], 0.1, VORN, GOLD, 0.03, metall=True)
    schlitze(f, glut, 4.66, 0.28, 0.12, 0.23, 0.4, -0.65)
    hoerner(f, "#5c5480", glut, 1.05)
    # Fellkragen aus Bueschen
    r = random.Random(4)
    for reihe, (n, y, a, b, h, c) in enumerate(((16, 3.86, 1.02, 0.66, 0.36, "#8a6250"), (14, 4.04, 0.88, 0.58, 0.3, "#d3a988"))):
        for i in range(n):
            w = (i + reihe * 0.5) * 360 / n
            x, z = math.sin(math.radians(w)), -math.cos(math.radians(w))
            f.kasten(B, (x * a, y + r.uniform(-0.03, 0.03), z * b), (0.46, h, 0.3), c, 0.07, (r.uniform(-22, -12), 180 - w, r.uniform(-12, 12)), oben=(0.7, 0.8), roh=0.03)
    f.kasten(B, (0, 3.94, 0), (1.5, 0.28, 1.1), "#7a5446", 0.08)
    f.kasten(B, (0, 3.12, 0), (2.02, 1.3, 1.08), pink, 0.05, rand="#ff86bd")
    f.platte(B, [(-0.8, 0.5), (0.8, 0.5), (0.72, -0.2), (0, -0.62), (-0.72, -0.2)], 0.12, "#6d7196", (0, 3.24, -0.58), fase=0.04, metall=True)
    wappen(f, 3.26, GOLD, glut, -0.67, 1.1)
    guertel(f, LEDER, GOLD)
    for s in (-1, 1):
        f.kasten(H, (s * 0.68, 1.96, -0.06), (0.64, 0.62, 1.16), tief, 0.05, (0, 0, s * 6), oben=(0.92, 0.95), rand=GOLD)
    bahn(f, H, (0, 2.24, -0.6), (0, 1.16, -0.84), 0.7, 0.62, pink, GOLD)
    # Steinarm rechts, viel zu gross
    f.kasten(RUA, (1.78, 3.66, 0), (1.44, 1.1, 1.46), STEIN, 0.12, (0, 0, -6), oben=(0.8, 0.82), roh=0.04, rand=STEIN2)
    f.kasten(RLA, (1.86, 2.44, 0), (1.56, 1.3, 1.6), STEIN, 0.13, oben=(0.8, 0.8), roh=0.03, rand=STEIN2)
    f.kasten(RLA, (1.86, 1.82, -0.02), (1.44, 0.4, 1.5), STEIN2, 0.1, roh=0.03, rand="#8d86b8")
    for i in range(3):
        f.kasten(RLA, (1.4 + i * 0.46, 1.84, -0.74), (0.38, 0.36, 0.26), STEIN2, 0.07, rand="#8d86b8")
    f.band(RLA, [(1.2, 2.86, -0.7), (1.56, 2.6, -0.76), (1.72, 2.74, -0.75), (2.06, 2.36, -0.79), (2.5, 2.5, -0.78)], 0.07, VORN, glut, 0.02, licht=True)
    f.band(RLA, [(1.56, 2.6, -0.76), (1.5, 2.2, -0.81)], 0.055, VORN, glut, 0.02, licht=True)
    f.band(RLA, [(2.06, 2.36, -0.79), (2.14, 2.08, -0.82)], 0.055, VORN, glut, 0.02, licht=True)
    f.band(RUA, [(1.3, 3.96, -0.7), (1.6, 3.7, -0.73), (1.9, 3.84, -0.71), (2.34, 3.5, -0.72)], 0.06, VORN, glut, 0.03, licht=True)
    f.band(RLA, [(2.62, 2.7, -0.4), (2.64, 2.4, -0.1), (2.62, 2.56, 0.12), (2.64, 2.16, 0.42)], 0.06, (1, 0, 0), glut, 0.03, licht=True)
    for v, n, g in (((1.9, 4.06, 0.1), (2.3, 4.86, 0.24), 0.22), ((2.16, 3.9, -0.3), (2.66, 4.4, -0.5), 0.16), ((1.64, 4.1, 0.36), (1.74, 4.66, 0.66), 0.16)):
        kristallzacke(f, RUA, v, n, g, glut)
    f.kasten(LUA, (-1.56, 3.84, 0), (1.18, 0.46, 1.22), "#6d7196", 0.05, (0, 0, 6), oben=(0.8, 0.84), metall=True)
    f.kasten(LUA, (-1.6, 3.56, 0), (1.16, 0.16, 1.2), GOLD, 0.04, (0, 0, 6), metall=True)
    armschiene(f, -1, "#6d7196", GOLD, glut)
    # Hammer auf dem Ruecken
    f.walze(B, (0.1, 3.0, 0.82), 0.1, 3.5, LEDER2, 6, (0, 0, 40), 0.02)
    for d in (-0.9, -0.5, -0.1):
        f.walze(B, (0.1 - math.sin(math.radians(40)) * d * -1, 3.0 - math.cos(math.radians(40)) * -d, 0.82), 0.13, 0.12, GOLD, 6, (0, 0, 40), 0.02, metall=True)
    f.kasten(B, (-1.06, 4.38, 0.84), (1.7, 1.0, 1.0), STEIN, 0.12, (0, 0, 40), roh=0.02, rand=STEIN2)
    for s in (-1, 1):
        f.kasten(B, (-1.06 + s * 0.56, 4.38 + s * 0.47, 0.84), (0.2, 1.14, 1.14), GOLD, 0.05, (0, 0, 40), metall=True)
    raute(f, B, (-1.06, 4.38, 0.32), 0.22, 0.26, glut, licht=True)
    raute(f, B, (-1.06, 4.38, 1.36), 0.22, 0.26, glut, licht=True)
    stiefel(f, -1, LEDER, GOLD)
    f.kasten(LLL, (-0.61, 0.98, -0.6), (0.7, 0.54, 0.18), "#6d7196", 0.05, (-4, 0, 0), oben=(0.7, 0.7), metall=True)
    titanbein(f, glut, glut)
    return f


def taro():
    """TARO, der Spaeher: spitze Kapuze, Moosmantel aus Blaettern, Kristallbogen."""
    f = Figur("taro")
    gruen, tief, hell, gift = "#2f7d46", "#184a35", "#63b356", "#a6ff4d"
    koerper(f, gruen, "#2a2230", "#584440", "#2b5c42", 23)
    kopf(f)
    schlitze(f, gift, 4.62, 0.32, 0.11)
    kapuze(f, gruen, hell, spitz=(0.1, 5.72, 0.86))
    kragen(f, tief, hell, 4.3, 0.95)
    f.kasten(B, (0, 3.12, 0), (2.04, 1.34, 1.08), LEDER, 0.05, rand=LEDER2)
    f.kasten(B, (0, 3.2, -0.5), (0.5, 1.4, 0.16), "#2a2230", 0.03)
    for i in range(4):  # Schnuerung
        y = 2.7 + i * 0.27
        f.band(B, [(-0.24, y, -0.585), (0.24, y + 0.15, -0.585)], 0.045, VORN, "#d9c79a", 0.02)
        f.band(B, [(0.24, y, -0.585), (-0.24, y + 0.15, -0.585)], 0.045, VORN, "#d9c79a", 0.03)
    # Blaettermantel ueber der rechten Schulter
    r = random.Random(8)
    for reihe, (y, n, l, br) in enumerate(((3.72, 6, 1.05, 0.52), (3.98, 6, 0.98, 0.5), (4.14, 5, 0.8, 0.44))):
        for i in range(n):
            w = math.radians(-78 + 156 * (i + 0.5) / n + reihe * 7)
            dx, dz = math.cos(w), math.sin(w)
            f.klinge(RUA, (1.42 + dx * (0.42 - reihe * 0.12), y, dz * (0.46 - reihe * 0.1)), (1.5 + dx * (0.95 + r.uniform(0, 0.14) - reihe * 0.1), y - l * r.uniform(0.85, 1.1), dz * 1.0), br, (dx, 0.5, dz), misch(hexf(gruen), hexf(tief if i % 2 else hell), r.uniform(0.2, 0.7)), hell if reihe == 2 else None, 0.09)
    raute(f, B, (0.86, 3.86, -0.68), 0.17, 0.17, GOLD, metall=True)
    raute(f, B, (0.86, 3.86, -0.72), 0.09, 0.09, gift, licht=True)
    guertel(f, LEDER, GOLD)
    beutel(f, 0.68)
    beutel(f, -0.68)
    bahn(f, H, (0, 2.24, -0.6), (0.06, 1.14, -0.84), 0.52, 0.44, gruen, GOLD)
    bahn(f, H, (0, 2.26, 0.58), (0, 0.9, 0.86), 1.5, 1.7, tief, hell, False)
    armschiene(f, 1, LEDER, GOLD, gift, metall=False)
    armschiene(f, -1, LEDER, GOLD, metall=False)
    f.kasten(LUA, (-1.56, 3.86, 0), (1.14, 0.4, 1.18), LEDER, 0.05, oben=(0.9, 0.9), rand=GOLD)
    for i in range(3):
        f.klinge(LUA, (-1.7, 3.98, -0.34 + i * 0.34), (-2.46, 4.42 - i * 0.05, -0.5 + i * 0.5), 0.34, (0, 1, 0), tief, hell, 0.08)
    # Bogen aus Titanhorn, Sehne leuchtet
    bg = [(-1.62, 5.2, 0.96), (-1.14, 4.86, 0.92), (-0.62, 4.2, 0.9), (-0.34, 3.3, 0.9), (-0.42, 2.4, 0.9), (-0.8, 1.6, 0.92), (-1.32, 1.2, 0.96)]
    f.horn(B, bg, [0.04, 0.12, 0.15, 0.19, 0.15, 0.12, 0.04], STEIN2, 5, 1)
    f.walze(B, (-0.35, 3.3, 0.9), 0.21, 0.5, LEDER, 6, (0, 0, -4), 0.02)
    f.horn(B, [bg[0], bg[-1]], [0.022, 0.022], gift, 4, 1, licht=True)
    kristallzacke(f, B, (-1.0, 4.74, 0.92), (-0.62, 5.2, 0.92), 0.13, gift)
    kristallzacke(f, B, (-0.68, 1.74, 0.92), (-0.3, 1.34, 0.92), 0.13, gift)
    # Koecher
    f.kasten(B, (0.62, 3.5, 0.82), (0.56, 1.7, 0.5), LEDER, 0.06, (0, 0, -16), oben=(1.12, 1.12), rand=LEDER2)
    f.kasten(B, (0.84, 4.28, 0.82), (0.7, 0.16, 0.62), GOLD, 0.03, (0, 0, -16), metall=True)
    for dx, dz in ((-0.18, -0.1), (0.04, 0.1), (0.2, -0.08)):
        f.kasten(B, (0.93 + dx, 4.58, 0.82 + dz), (0.05, 0.6, 0.05), "#d9c79a", 0, (0, 0, -16))
        f.klinge(B, (0.98 + dx, 4.66, 0.82 + dz), (1.1 + dx, 5.1, 0.82 + dz), 0.2, VORN, gift if dx > 0 else "#e9dff2", None, 0.05)
    stiefel(f, -1, LEDER, GOLD)
    titanbein(f, gift, gift)
    return f


def kapuze(f, farbe, rand, spitz=None, tief=0.0):
    """Kantige Kapuze: offene Schale um den Wuerfelkopf mit vorgezogenem Dach."""
    a = 0.76
    vorn = [(-a, 3.98, -0.56), (-a - 0.05, 4.5, -0.74 - tief), (-a + 0.02, 5.18, -0.78 - tief), (0, 5.52, -0.96 - tief), (a - 0.02, 5.18, -0.78 - tief), (a + 0.05, 4.5, -0.74 - tief), (a, 3.98, -0.56)]
    mitte = [(-a - 0.08, 3.96, 0.1), (-a - 0.12, 4.5, 0.06), (-a, 5.26, 0.04), (0, 5.56, 0.0), (a, 5.26, 0.04), (a + 0.12, 4.5, 0.06), (a + 0.08, 3.96, 0.1)]
    hint = [(-0.62, 3.96, 0.66), (-0.72, 4.5, 0.8), (-0.52, 5.12, 0.76), (0, 5.36, 0.78), (0.52, 5.12, 0.76), (0.72, 4.5, 0.8), (0.62, 3.96, 0.66)]
    p = vorn + mitte + hint
    fl = [(i, i + 1, i + 8, i + 7) for i in list(range(6)) + list(range(7, 13))]
    fl += [(14, 15, 19, 20), (15, 16, 18, 19), (16, 17, 18)]
    f.tuch(K, p, fl, farbe, 0.09, rand)
    f.kasten(K, (0, 4.6, 0.12), (1.36, 1.3, 1.1), "#0f0c1a", 0.03)
    if spitz:
        x, y, z = spitz
        f.horn(K, [(0, 5.16, 0.36), (x * 0.4, 5.44, 0.7), (x, y - 0.36, z + 0.24), (x * 1.4, y - 0.7, z + 0.62)], [0.46, 0.34, 0.2, 0], farbe, 4, 1, rand, dreh0=0.78)


def mira():
    """MIRA, die Baumeisterin: Laternenhelm, Lederschuerze, Kristallofen auf dem Ruecken."""
    f = Figur("mira")
    orange, tief, glut, creme = "#ee7a1e", "#96420f", "#ffb02e", "#eadcc6"
    koerper(f, orange, "#2a2230", "#4c3e62", orange, 37)
    kopf(f)
    # Helm als Laterne: ein grosses rundes Auge und ein kleines
    f.kasten(K, (0, 5.14, 0), (1.42, 0.42, 1.42), orange, 0.06, oben=(0.84, 0.84), rand="#ffb679")
    f.kasten(K, (0, 4.92, 0), (1.5, 0.12, 1.5), "#8a5a2a", 0.03, metall=True)
    f.kasten(K, (0, 4.12, 0), (1.36, 0.2, 1.36), "#8a5a2a", 0.04, metall=True)
    f.walze(K, (0.27, 4.58, -0.68), 0.36, 0.24, "#b57a34", 10, (90, 0, 0), 0.04, metall=True)
    f.walze(K, (0.27, 4.58, -0.79), 0.25, 0.06, glut, 10, (90, 0, 0), 0.01, licht=True)
    f.walze(K, (-0.34, 4.62, -0.66), 0.23, 0.2, "#b57a34", 8, (90, 0, 0), 0.03, metall=True)
    f.walze(K, (-0.34, 4.62, -0.76), 0.14, 0.05, glut, 8, (90, 0, 0), 0.01, licht=True)
    for w in range(0, 360, 60):
        a = math.radians(w)
        f.kasten(K, (0.27 + math.cos(a) * 0.35, 4.58 + math.sin(a) * 0.35, -0.8), (0.07, 0.07, 0.05), GOLD, 0.01, (0, 0, w), metall=True)
    f.walze(K, (0.44, 5.5, 0.1), 0.09, 0.5, "#8a5a2a", 6, metall=True)
    kristallzacke(f, K, (0.44, 5.66, 0.1), (0.44, 6.16, 0.1), 0.17, glut)
    # Halstuch und Schuerze
    f.kasten(B, (0, 3.98, 0), (1.56, 0.34, 1.2), creme, 0.07, rand="#ffffff")
    f.tuch(B, [(-0.7, 3.96, -0.62), (0.7, 3.96, -0.62), (0.0, 3.3, -0.74), (0, 3.86, -0.76)], [(0, 3, 2), (3, 1, 2)], creme, 0.06, orange)
    f.kasten(B, (0, 3.12, 0), (2.04, 1.36, 1.08), orange, 0.05, rand="#ffb679")
    f.kasten(B, (0, 2.94, -0.54), (1.36, 1.12, 0.12), LEDER, 0.04, oben=(0.84, 1), rand=LEDER2)
    bahn(f, H, (0, 2.3, -0.6), (0, 1.14, -0.84), 1.36, 1.54, LEDER, GOLD, spitz=0.0)
    for s in (-1, 1):
        f.band(B, [(s * 0.52, 3.44, -0.62), (s * 0.7, 3.98, -0.6)], 0.15, VORN, LEDER2, 0.03)
        f.kasten(B, (s * 0.53, 3.42, -0.64), (0.14, 0.14, 0.06), GOLD, 0.02, metall=True)
    zahn = [(math.cos(math.radians(w)) * q, math.sin(math.radians(w)) * q) for w0 in range(0, 360, 45) for w, q in ((w0 - 15, 0.21), (w0 - 9, 0.31), (w0 + 9, 0.31), (w0 + 15, 0.21))]
    f.platte(B, zahn, 0.07, GOLD, (0, 2.98, -0.62), fase=0.012, metall=True)
    f.walze(B, (0, 2.98, -0.65), 0.11, 0.06, glut, 8, (90, 0, 0), 0, licht=True)
    guertel(f, LEDER2, GOLD)
    beutel(f, 0.76)
    beutel(f, -0.76)
    # Hammer und Schluessel am Guertel
    f.kasten(H, (-1.02, 1.94, 0.1), (0.1, 0.9, 0.12), LEDER2, 0.02)
    f.kasten(H, (-1.04, 2.36, 0.1), (0.24, 0.24, 0.5), EISEN, 0.04, metall=True)
    # Arme: hochgekrempelt, Lederhandschuhe, rechts ein Zahnradarm
    for s, t in ((1, RUA), (-1, LUA)):
        f.kasten(t, (s * 1.54, 3.04, 0), (1.14, 0.22, 1.18), creme, 0.05, rand="#ffffff")
    armschiene(f, -1, LEDER, GOLD, metall=False)
    f.kasten(RUA, (1.62, 3.84, 0), (1.3, 0.5, 1.3), "#b57a34", 0.06, (0, 0, -8), oben=(0.76, 0.8), metall=True)
    f.platte(RUA, [(x * 1.5, y * 1.5) for x, y in zahn], 0.12, GOLD, (2.2, 3.66, 0), (0, 90, 0), 0.015, metall=True)
    f.walze(RUA, (2.27, 3.66, 0), 0.18, 0.08, glut, 8, (0, 0, 90), 0.01, licht=True)
    f.kasten(RLA, (1.57, 2.42, 0), (1.22, 1.0, 1.24), "#8a5a2a", 0.06, oben=(0.96, 0.96), metall=True)
    for y in (2.1, 2.74):
        f.kasten(RLA, (1.57, y, 0), (1.32, 0.12, 1.34), GOLD, 0.03, metall=True)
    f.kasten(RLA, (1.57, 2.42, -0.62), (0.62, 0.32, 0.06), "#1a1220", 0.02)
    for i in range(3):
        f.kasten(RLA, (1.38 + i * 0.19, 2.42, -0.66), (0.11, 0.24, 0.05), glut, 0.01, licht=True)
    # Kristallofen
    f.kasten(B, (0, 3.24, 0.86), (1.5, 1.7, 0.72), "#8a5a2a", 0.07, metall=True)
    for y in (2.5, 3.98):
        f.kasten(B, (0, y, 0.86), (1.62, 0.16, 0.84), GOLD, 0.03, metall=True)
    f.kasten(B, (0, 3.24, 1.2), (0.96, 1.04, 0.08), "#1a1220", 0.02)
    for (x, y, h, r) in ((-0.24, 2.84, 0.72, 0.15), (0.06, 2.82, 0.94, 0.2), (0.32, 2.84, 0.54, 0.13)):
        kristallzacke(f, B, (x, y, 1.24), (x * 1.1, y + h, 1.26), r, glut)
    for s in (-1, 1):
        f.walze(B, (s * 0.52, 4.42, 0.88), 0.17, 0.9, "#8a5a2a", 8, (0, 0, -s * 8), 0.03, metall=True)
        f.walze(B, (s * 0.585, 4.88, 0.88), 0.22, 0.14, GOLD, 8, (0, 0, -s * 8), 0.02, metall=True)
        f.horn(B, [(s * 0.6, 4.94, 0.88), (s * 0.64, 5.14, 0.9), (s * 0.74, 5.5, 0.98)], [0.12, 0.15, 0], glut, 6, 1, licht=True)
    stiefel(f, -1, LEDER, "#b57a34")
    titanbein(f, glut, glut)
    return f


def nox():
    """NOX, die Nachtwache: tiefe Kapuze, zerrissener Bannerumhang, Kristallklingen, Mondsichel."""
    f = Figur("nox")
    lila, tief, leucht, grau = "#6234c4", "#35257a", "#c678ff", "#443a72"
    koerper(f, tief, NACHT, "#372e64", "#40366f", 41)
    kopf(f, "#0f0c1a", "#2a2348")
    schlitze(f, leucht, 4.62, 0.38, 0.1, 0.27, 0.5, -0.65)
    kapuze(f, tief, leucht, tief=0.12)
    f.kasten(B, (0, 3.12, 0), (2.02, 1.36, 1.06), tief, 0.05, rand="#5a4a9a")
    # Halstuch in Lagen
    f.tuch(B, [(-0.92, 4.06, -0.4), (0, 3.94, -0.82), (0.92, 4.06, -0.4), (0.62, 3.5, -0.62), (0, 3.02, -0.78), (-0.62, 3.5, -0.62)], [(0, 1, 5), (1, 4, 5), (1, 2, 3), (1, 3, 4)], lila, 0.08, leucht)
    f.tuch(B, [(-0.96, 4.12, -0.34), (0, 4.02, -0.88), (0.96, 4.12, -0.34), (0.5, 3.78, -0.74), (0, 3.52, -0.88), (-0.5, 3.78, -0.74)], [(0, 1, 5), (1, 4, 5), (1, 2, 3), (1, 3, 4)], "#5b36b4", 0.08, leucht)
    f.kasten(B, (0, 4.0, 0.1), (1.86, 0.22, 1.12), lila, 0.06)
    for i, y in enumerate((2.66, 2.9)):
        f.band(B, [(-1.02, y + 0.08, -0.55), (0, y - 0.06, -0.555), (1.02, y + 0.08, -0.55)], 0.12, VORN, grau, 0.03)
        schnalle(f, B, (0.36 - i * 0.7, y, -0.59), 0.18, 0.2, SILBER, 0.04)
    guertel(f, grau, SILBER)
    for s in (-1, 1):
        bahn(f, H, (s * 0.52, 2.26, -0.58), (s * 0.68, 0.98, -0.86), 0.72, 0.62, tief, leucht, spitz=0.34)
    # Umhang: zerrissenes Banner
    umhang(f, 4.02, 0.72, 1.7, 2.7, lila, leucht, True, 0.62, 1.5, saat=6)
    wappen(f, 2.45, SILBER, leucht, 1.16, 1.7, True)
    # Schultern: Klingenfaecher links, Platte rechts
    for i, (dy, l, br) in enumerate(((0.62, 1.24, 0.42), (0.36, 1.36, 0.46), (0.02, 1.26, 0.46), (-0.32, 1.02, 0.42))):
        f.klinge(LUA, (-1.2, 3.96 - i * 0.12, -0.18 + i * 0.05), (-1.2 - l, 3.96 + dy, 0.0 + i * 0.05), br, (0, 0.25, -1), grau, leucht if i % 2 == 0 else SILBER, 0.14)
    f.kasten(LUA, (-1.56, 3.84, 0), (1.12, 0.44, 1.2), grau, 0.05, oben=(0.8, 0.86), rand="#6a5cae")
    f.ring(LUA, (-1.3, 3.86, -0.66), 0.2, 0.05, 40, 320, SILBER, 12, metall=True)
    raute(f, LUA, (-1.3, 3.86, -0.66), 0.09, 0.09, leucht, licht=True)
    f.kasten(RUA, (1.6, 3.86, 0), (1.22, 0.44, 1.24), grau, 0.05, (0, 0, -8), oben=(0.74, 0.8), rand="#6a5cae")
    f.band(RUA, [(1.02, 3.7, -0.63), (2.16, 3.54, -0.63)], 0.06, VORN, leucht, 0.02, licht=True)
    armschiene(f, 1, grau, SILBER, leucht)
    armschiene(f, -1, grau, SILBER, leucht)
    # Zwei Kristallklingen ueber Kreuz
    for s in (-1, 1):
        z = 0.62 + (0.09 if s > 0 else 0)
        w = math.radians(42) * s
        d = lambda l, q=0: (math.sin(-w) * l + math.cos(w) * q, 3.3 + math.cos(w) * l + math.sin(w) * q, z)
        f.klinge(B, d(-0.5), d(-2.6), 0.36, VORN, leucht, None, 0.12, 0.2, licht=True)
        f.kasten(B, d(0.9), (0.18, 0.9, 0.18), LEDER, 0.03, (0, 0, math.degrees(w)))
        f.kasten(B, d(0.42), (0.62, 0.13, 0.24), SILBER, 0.03, (0, 0, math.degrees(w)), metall=True)
        raute(f, B, d(1.42), 0.13, 0.16, leucht, licht=True, d=0.18)
    # Mondsichel schwebt hinter dem Kopf
    f.ring(K, (0.14, 4.98, 1.0), 1.36, 0.13, -150, 96, leucht, 30, licht=True, spitz=True)
    stiefel(f, -1, "#2a2348", SILBER)
    f.kasten(LLL, (-0.61, 0.98, -0.6), (0.66, 0.5, 0.18), grau, 0.05, (-4, 0, 0), oben=(0.7, 0.7), rand="#6a5cae")
    titanbein(f, leucht, leucht)
    return f


def arik():
    """ARIK, der Burgherr: schwebende Zinnenkrone, Burgschultern, weisses Banner als Umhang."""
    f = Figur("arik")
    weiss, blau, licht = "#ece8f6", "#2c2a66", "#ffd45a"
    koerper(f, blau, NACHT, "#38347c", "#3c3888", 53)
    kopf(f, NACHT, GOLD)
    schlitze(f, licht, 4.64, 0.36, 0.1, 0.28, 0.42)
    # Schwebende Krone aus Burgzinnen
    y = 5.66
    f.kasten(K, (0, y, 0), (1.2, 0.12, 1.2), GOLD, 0.03, metall=True)
    for a in range(4):
        w = math.radians(a * 90)
        c, s = round(math.cos(w)), round(math.sin(w))
        for k in (-0.44, 0.0, 0.44):
            px, pz = -s * k + c * 0.0 + s * 0.0, -c * 0.0
            x0, z0 = (k, -0.54) if a == 0 else (k, 0.54) if a == 2 else (0.54, k) if a == 1 else (-0.54, k)
            h = 0.62 if (k == 0 and a == 0) else 0.4 if k == 0 else 0.26
            f.horn(K, [(x0, y + 0.04, z0), (x0 * 1.06, y + 0.06 + h * 0.4, z0 * 1.06), (x0 * 1.16, y + 0.08 + h, z0 * 1.16)], [0.19, 0.15, 0], GOLD, 4, 1, metall=True, dreh0=0.78)
    raute(f, K, (0, y + 0.02, -0.64), 0.12, 0.15, KRISTALL, licht=True)
    # Ring aus Mauersteinen mit Leuchtkante, eine Luecke
    for i in range(11):
        w = math.radians(-128 + i * 25.6)
        x, yy = math.sin(w) * 1.52, 5.0 + math.cos(w) * 1.52
        f.kasten(K, (x, yy, 0.98), (0.54, 0.26, 0.2), STEIN2, 0.04, (0, 0, -math.degrees(w)), roh=0.02, rand="#a7a0cf")
        if i % 2 == 0:
            f.kasten(K, (math.sin(w) * 1.72, 5.0 + math.cos(w) * 1.72, 0.98), (0.26, 0.2, 0.2), STEIN2, 0.03, (0, 0, -math.degrees(w)), rand="#a7a0cf")
    f.ring(K, (0, 5.0, 0.98), 1.35, 0.035, -138, 138, licht, 30, licht=True, seiten=5)
    kragen(f, blau, GOLD, 4.36, 0.98, 0.3)
    waffenrock(f, weiss, GOLD)
    wappen(f, 3.3, GOLD, ADER, -0.6, 1.35)
    f.kasten(B, (0, 2.62, 0), (2.08, 0.3, 1.22), blau, 0.04, rand=GOLD)
    guertel(f, LEDER, GOLD)
    # Schultern: kleine Burgtuerme aus Titanstein
    for s, t in ((1, RUA), (-1, LUA)):
        f.kasten(t, (s * 1.64, 3.86, 0), (1.36, 0.5, 1.36), STEIN2, 0.07, (0, 0, -s * 4), roh=0.015, rand="#a7a0cf")
        f.kasten(t, (s * 1.64, 3.58, 0), (1.44, 0.12, 1.44), GOLD, 0.03, (0, 0, -s * 4), metall=True)
        f.kasten(t, (s * 1.66, 4.12, 0), (1.46, 0.14, 1.46), STEIN, 0.04, (0, 0, -s * 4), rand=STEIN2)
        for dx in (-0.54, 0, 0.54):
            for dz in (-0.54, 0, 0.54):
                if dx or dz:
                    f.kasten(t, (s * 1.67 + dx, 4.3 - s * dx * 0.07, dz), (0.32, 0.28, 0.32), STEIN2, 0.04, (0, 0, -s * 4), rand="#a7a0cf")
        f.kasten(t, (s * 1.64, 3.86, -0.69), (0.2, 0.3, 0.05), licht, 0.02, (0, 0, -s * 4), licht=True)
        kristallzacke(f, t, (s * 1.67, 4.16, 0), (s * 1.72, 5.0, 0), 0.22, ADER)
    armschiene(f, 1, weiss, GOLD, licht, False)
    armschiene(f, -1, weiss, GOLD, licht, False)
    # Banner als Umhang
    umhang(f, 4.04, 0.62, 1.8, 2.9, weiss, GOLD, False, 0.62, 1.55, saat=2)
    wappen(f, 2.9, GOLD, ADER, 1.16, 2.0, True)
    for s in (-1, 1):
        raute(f, B, (s * 0.8, 3.86, -0.72), 0.16, 0.16, GOLD, metall=True)
        raute(f, B, (s * 0.8, 3.86, -0.76), 0.08, 0.08, ADER, licht=True)
    f.kasten(LUL, (-0.54, 1.6, -0.54), (0.8, 0.7, 0.12), weiss, 0.04, (-3, 0, 0), oben=(0.9, 1), rand=GOLD)
    f.kasten(LLL, (-0.61, 0.98, -0.62), (0.7, 0.56, 0.18), GOLD, 0.05, (-4, 0, 0), oben=(0.66, 0.7), metall=True)
    stiefel(f, -1, weiss, GOLD)
    titanbein(f, ADER, ADER)
    return f


HELDEN = [kai, ruby, taro, mira, nox, arik]

# Posen fuer Bilder: Gelenk -> Drehung in Grad (x: + = nach vorn, z: + = nach rechts)
STAND = {RUA: (6, 0, 9), LUA: (6, 0, -9), RLA: (16, 0, -3), LLA: (16, 0, 3), RUL: (0, 0, 5), LUL: (0, 0, -5)}
POSEN = {n: STAND for n in ("kai", "ruby", "taro", "mira", "nox", "arik")}
GELENKE = {H: (None, (0, 2.2, 0)), B: (H, (0, 2.4, 0)), K: (B, (0, 4.0, 0)), RUA: (B, (1.25, 3.72, 0)), LUA: (B, (-1.25, 3.72, 0)), RLA: (RUA, (1.5, 2.98, 0)), LLA: (LUA, (-1.5, 2.98, 0)),
           RUL: (H, (0.5, 1.98, 0)), LUL: (H, (-0.5, 1.98, 0)), RLL: (RUL, (0.5, 1.12, 0)), LLL: (LUL, (-0.5, 1.12, 0))}
