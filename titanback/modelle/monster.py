"""Monster von TITANBACK. Teilnamen und Gelenke passen zu src/client/WesenBau.luau."""
import math
from werkzeug import Figur

R = "rumpf"
HORN, HORNS, ZAHN, MAUL, ZUNGE = "#8d7a86", "#fff1dc", "#fff6e6", "#1d0716", "#d8446e"


def auge(f, x, y, z, b, h, farbe, neig=16, kern="#fffbe0"):
    """Schraeges Leuchtauge mit Lid, darum wirkt es wuetend."""
    for s in (-1, 1):
        f.kasten(R, (s * x, y, z + 0.04), (b * 1.3, h * 1.45, 0.14), "#14060f", 0.05, (0, 0, s * neig))
        f.kasten(R, (s * x, y, z - 0.04), (b, h, 0.12), farbe, 0.03, (0, 0, s * neig), licht=True)
        f.kasten(R, (s * (x - b * 0.12), y - 0.01, z - 0.1), (b * 0.24, h * 0.8, 0.06), "#2a0a18", 0.01, (0, 0, s * neig))


def zaehne(f, y, z, breite, n, gr, richtung, teil=R, tief=0.0):
    """Zahnreihe; richtung -1 = haengt nach unten, 1 = steht nach oben. Eckzaehne sind groesser."""
    for i in range(n):
        x = (i / (n - 1) - 0.5) * breite
        g = gr * (1.55 if i in (0, n - 1) else 1.0 if i % 2 else 0.8)
        f.horn(teil, [(x, y, z + tief * abs(x)), (x, y + richtung * g, z - 0.04)], [gr * 0.34, 0], ZAHN, 4, 0.8, dreh0=0.78)


def klaue(f, teil, x, y, z, gr, spiegel=True, n=3, breit=0.32, farbe=HORN):
    for k in range(n):
        dx = (k - (n - 1) / 2) * breit
        f.horn(teil, [(x + dx, y, z - 0.1), (x + dx * 1.15, y - gr * 0.55, z - gr * 0.28), (x + dx * 1.1, y - gr, z - gr * 0.02)], [gr * 0.2, gr * 0.16, 0], farbe, 5, 1, HORNS, spiegel=spiegel)


def hoerner(f, punkte, dicke, farbe=HORN, spitz=HORNS, ringe=0):
    f.horn(R, punkte, dicke, farbe, 7, 1, spitz, spiegel=True)


def kraxler():
    f = Figur("kraxler")
    rot, hell, tief = "#a32447", "#d13a5c", "#6b1535"
    # Oberkopf und Unterkiefer mit echtem Maul dazwischen
    f.kasten(R, (0, 3.75, 0.05), (2.95, 1.9, 2.35), rot, 0.24, oben=(0.9, 0.88), stufen=2)
    f.kasten(R, (0, 1.75, 0.0), (2.9, 1.05, 2.45), tief, 0.2, oben=(1.04, 1.03), stufen=2)
    f.kasten(R, (0, 2.6, 0.3), (2.5, 1.0, 1.7), MAUL, 0.05)
    f.kasten(R, (0, 2.32, -0.5), (1.2, 0.2, 1.0), ZUNGE, 0.08, (8, 0, 0))
    zaehne(f, 2.86, -1.0, 2.3, 6, 0.36, -1)
    zaehne(f, 2.24, -1.08, 2.4, 5, 0.34, 1)
    f.kasten(R, (0, 4.02, -1.14), (2.7, 0.34, 0.34), hell, 0.11, (14, 0, 0))
    auge(f, 0.62, 3.62, -1.18, 0.74, 0.34, "#ffd83a")
    f.kasten(R, (0.16, 3.2, -1.17), (0.13, 0.13, 0.1), MAUL, 0.02, spiegel=True)
    f.kasten(R, (0, 1.62, -1.24), (1.5, 0.6, 0.12), "#e08a78", 0.08)
    # Hoerner, Rueckenkamm, Ohren
    hoerner(f, [(0.95, 4.5, 0.1), (1.5, 4.95, 0.05), (1.78, 5.5, -0.2), (1.62, 6.1, -0.62)], [0.42, 0.36, 0.25, 0])
    for i, (y, z, g) in enumerate(((4.62, 0.0, 0.5), (4.6, 0.6, 0.66), (4.2, 1.15, 0.7), (3.3, 1.25, 0.6), (2.4, 1.25, 0.46))):
        f.horn(R, [(0, y, z), (0, y + g * (0.9 if i < 3 else 0.35), z + g * (0.4 if i < 2 else 0.9))], [0.3, 0], tief, 4, 0.7, "#ff7a5a", dreh0=0.78)
    f.platte(R, [(0, 0.22), (0.86, 0.36), (0.3, -0.26), (0, -0.24)], 0.16, hell, (1.4, 3.7, 0.2), (0, 20, 0), 0.04, spiegel=True)
    f.kasten(R, (1.3, 3.0, 0.3), (0.5, 0.5, 0.7), tief, 0.1, (0, 0, 10), spiegel=True)
    # Arme mit Klauen
    f.kasten("armR", (2.0, 3.35, 0), (0.92, 1.3, 1.0), hell, 0.16, stufen=2, spiegel=True)
    f.horn("armR", [(2.2, 3.8, 0.1), (2.66, 4.2, 0.24)], [0.26, 0], tief, 4, 1, "#ff7a5a", spiegel=True)
    f.kasten("armR", (2.08, 2.0, -0.08), (1.1, 1.7, 1.14), rot, 0.18, oben=(0.76, 0.76), stufen=2, spiegel=True)
    f.kasten("armR", (2.08, 1.2, -0.12), (1.16, 0.3, 1.2), tief, 0.09, spiegel=True)
    klaue(f, "armR", 2.08, 1.12, -0.28, 0.8, breit=0.38)
    f.kasten("beinR", (0.8, 0.86, 0.05), (1.0, 1.1, 1.1), tief, 0.14, spiegel=True)
    f.kasten("beinR", (0.8, 0.22, -0.16), (1.14, 0.44, 1.5), rot, 0.13, oben=(0.86, 0.8), schub=(0, 0.1), spiegel=True)
    for d in (-0.34, 0, 0.34):
        f.horn("beinR", [(0.8 + d, 0.2, -0.82), (0.8 + d, 0.06, -1.22)], [0.15, 0], HORN, 4, 1, HORNS, spiegel=True)
    return f


def flatterer():
    f = Figur("flatterer")
    lila, hell, tief, pink = "#7a34c4", "#a45cf0", "#45187e", "#ff6be0"
    f.kasten(R, (0, 2.05, 0), (2.3, 1.5, 2.1), lila, 0.24, oben=(0.94, 0.9), stufen=2)
    f.kasten(R, (0, 0.95, 0.08), (1.9, 0.62, 1.8), tief, 0.15, oben=(1.12, 1.1), stufen=2)
    f.kasten(R, (0, 1.36, 0.2), (1.76, 0.5, 1.5), MAUL, 0.04)
    zaehne(f, 1.42, -0.92, 1.5, 5, 0.32, -1)
    zaehne(f, 1.16, -0.8, 1.3, 4, 0.24, 1)
    f.kasten(R, (0, 2.42, -1.04), (2.1, 0.26, 0.28), hell, 0.09, (14, 0, 0))
    auge(f, 0.5, 2.06, -1.05, 0.64, 0.36, pink, 20)
    f.kasten(R, (0, 1.72, -1.1), (0.34, 0.24, 0.2), tief, 0.07)
    # Riesenohren
    f.platte(R, [(-0.36, 0), (0.4, -0.1), (0.62, 0.9), (0.42, 1.9), (0.0, 1.0)], 0.22, lila, (0.72, 2.6, 0.1), (0, 14, -16), 0.06, spiegel=True)
    f.platte(R, [(-0.18, 0.1), (0.24, 0.06), (0.4, 0.86), (0.32, 1.46), (0.04, 0.9)], 0.08, "#ff9aec", (0.72, 2.6, -0.03), (0, 14, -16), 0.02, spiegel=True)
    f.horn(R, [(0, 2.7, -0.5), (0, 3.2, -0.56), (0, 3.7, -0.9)], [0.24, 0.16, 0], HORN, 6, 1, HORNS)
    f.kasten(R, (0, 2.0, 0.98), (1.5, 1.2, 0.5), hell, 0.16)
    f.horn(R, [(0, 1.1, 0.9), (0, 0.8, 1.7), (0, 1.0, 2.4), (0, 1.5, 2.8)], [0.26, 0.18, 0.12, 0.1], tief, 6, 1)
    f.platte(R, [(0, 0.5), (0.4, 0), (0, -0.4), (-0.4, 0)], 0.16, pink, (0, 1.72, 2.94), (-60, 0, 0), 0.04, licht=True)
    # Fluegel: Knochen + gezackte Haut
    F = "fluegelR"
    um = [(1.0, 0.0), (2.2, 0.62), (3.6, 1.0), (4.4, 0.5), (6.6, -0.1), (5.4, -0.34), (5.0, -1.3), (4.0, -0.66), (3.2, -1.6), (2.5, -0.72), (1.4, -1.1)]
    f.platte(F, [(x, y) for x, y in um], 0.12, hell, (0, 2.4, 0.42), (74, 0, 0), 0.03, spiegel=True)
    f.horn(F, [(1.05, 2.4, 0.2), (2.4, 2.72, -0.42), (3.6, 2.74, -0.62), (5.0, 2.5, -0.2), (6.7, 2.4, 0.5)], [0.3, 0.26, 0.26, 0.17, 0], tief, 6, 1, lila, spiegel=True)
    f.horn(F, [(3.6, 2.7, -0.6), (4.3, 2.55, 0.6), (5.0, 2.4, 1.72)], [0.15, 0.11, 0], tief, 5, 1, spiegel=True)
    f.horn(F, [(3.5, 2.7, -0.6), (3.3, 2.55, 0.8), (3.2, 2.4, 2.0)], [0.15, 0.11, 0], tief, 5, 1, spiegel=True)
    f.horn(F, [(3.6, 2.75, -0.6), (3.66, 3.0, -1.1), (3.6, 2.9, -1.5)], [0.2, 0.14, 0], HORN, 5, 1, HORNS, spiegel=True)
    f.kasten("beinR", (0.55, 0.42, 0.1), (0.46, 0.7, 0.5), tief, 0.08, spiegel=True)
    klaue(f, "beinR", 0.55, 0.24, 0.0, 0.52, breit=0.22)
    return f


def brocken():
    f = Figur("brocken")
    rot, hell, tief, stein, stein2, glut = "#8f2348", "#b93a5a", "#571433", "#5b5480", "#7b74a6", "#ff8a3a"
    f.kasten(R, (0, 5.0, 0.2), (5.5, 3.0, 4.1), rot, 0.36, oben=(0.94, 0.9), stufen=2)
    f.kasten(R, (0, 2.7, 0.1), (5.0, 1.8, 4.1), tief, 0.32, oben=(1.06, 1.03), stufen=2)
    f.kasten(R, (0, 3.8, 0.4), (4.3, 1.2, 3.2), MAUL, 0.05)
    zaehne(f, 4.0, -1.7, 3.9, 7, 0.55, -1)
    for s in (-1, 1):  # Hauer
        f.horn(R, [(s * 1.9, 3.3, -1.75), (s * 2.3, 3.7, -2.4), (s * 2.24, 4.7, -2.7)], [0.42, 0.36, 0], HORN, 6, 1, HORNS)
    f.kasten(R, (0, 5.62, -1.86), (5.0, 0.62, 0.7), stein, 0.18, (12, 0, 0), roh=0.03)
    auge(f, 1.05, 4.98, -1.9, 1.15, 0.46, "#ffc83a", 15)
    # Steinpanzer auf Kopf und Ruecken, darunter Glut
    f.kasten(R, (0, 6.75, 0.5), (5.2, 1.3, 3.8), stein, 0.2, oben=(0.8, 0.76), roh=0.05)
    for x, y, z, a, b, c, d in ((-1.7, 7.4, 0.4, 2.3, 1.4, 2.4, (8, 10, 14)), (1.6, 7.5, 0.9, 2.5, 1.7, 2.5, (-6, 20, -12)), (0.1, 7.9, 1.0, 1.9, 1.5, 2.0, (4, 40, 6)),
                                (-1.3, 5.8, 2.3, 2.6, 2.3, 1.2, (-10, 8, 10)), (1.4, 5.3, 2.35, 2.4, 2.6, 1.2, (-8, -12, -8)), (0.1, 3.6, 2.2, 2.8, 1.9, 1.0, (4, 0, 6))):
        f.kasten(R, (x, y, z), (a, b, c), stein2 if (x > 0) else stein, 0.16, d, oben=(0.74, 0.74), roh=0.07)
    f.kasten(R, (0, 6.16, 0.5), (5.3, 0.16, 3.9), glut, 0.02, licht=True)
    f.kasten(R, (0.2, 4.6, 2.36), (3.4, 0.2, 0.5), glut, 0.02, (0, 0, 12), licht=True)
    hoerner(f, [(2.3, 6.5, 0.0), (3.3, 7.0, -0.1), (3.9, 7.9, -0.5), (3.7, 9.0, -1.2)], [0.72, 0.64, 0.44, 0])
    # Bauchplatte (faellt weg, wenn der Panzer bricht)
    f.kasten("panzer", (0, 2.5, -2.05), (3.9, 1.7, 0.6), stein2, 0.18, (-3, 0, 0), oben=(1.08, 1), roh=0.03)
    f.kasten("panzer", (0, 2.5, -2.4), (1.0, 1.0, 0.3), stein, 0.12, (0, 0, 45))
    f.kasten("panzer", (0, 2.5, -2.56), (0.46, 0.46, 0.12), glut, 0.04, (0, 0, 45), licht=True)
    A = "armR"
    f.kasten(A, (3.8, 5.6, 0), (2.1, 2.0, 2.3), hell, 0.26, stufen=2, spiegel=True)
    f.kasten(A, (4.0, 6.5, 0.1), (2.6, 1.3, 2.7), stein, 0.2, (0, 8, -12), oben=(0.7, 0.72), roh=0.05, spiegel=True)
    f.horn(A, [(4.5, 7.0, 0.1), (5.3, 7.7, 0.2)], [0.5, 0], stein2, 5, 1, spiegel=True)
    f.kasten(A, (4.1, 3.4, -0.2), (2.6, 2.9, 2.6), rot, 0.3, oben=(0.72, 0.74), stufen=2, spiegel=True)
    f.kasten(A, (4.12, 2.5, -0.22), (2.9, 1.1, 2.9), stein2, 0.2, roh=0.03, spiegel=True)
    f.kasten(A, (4.12, 3.12, -0.22), (2.5, 0.16, 2.55), glut, 0.02, spiegel=True, licht=True)
    klaue(f, A, 4.1, 2.1, -0.5, 1.5, breit=0.86)
    f.kasten("beinR", (1.5, 1.3, 0.1), (2.0, 1.8, 2.1), tief, 0.22, spiegel=True)
    f.kasten("beinR", (1.5, 0.42, -0.2), (2.3, 0.84, 2.7), stein, 0.2, oben=(0.84, 0.8), schub=(0, 0.15), roh=0.02, spiegel=True)
    for d in (-0.66, 0, 0.66):
        f.horn("beinR", [(1.5 + d, 0.36, -1.4), (1.5 + d, 0.12, -2.05)], [0.3, 0], HORN, 5, 1, HORNS, spiegel=True)
    return f


def zuender():
    f = Figur("zuender")
    eisen, eisen2, glut, rot, tief = "#3b3358", "#5e5588", "#ff8a2e", "#b23a3a", "#6e1f33"
    f.kugel(R, (0, 2.65, 0), 1.9, eisen, 2)
    f.walze(R, (0, 2.65, 0), 1.98, 0.42, eisen2, 14, (0, 0, 0), 0.07)
    for i in range(8):
        a = math.radians(i * 45 + 22.5)
        f.kugel(R, (math.cos(a) * 1.98, 2.65, math.sin(a) * 1.98), 0.15, "#ffc24a", 1)
    f.walze(R, (0, 4.5, 0), 0.72, 0.6, eisen2, 10, fase=0.08)
    f.walze(R, (0, 4.86, 0), 0.52, 0.2, "#ffc24a", 10, fase=0.04)
    f.horn(R, [(0, 4.86, 0), (0.06, 5.3, 0.05), (-0.16, 5.66, 0), (-0.2, 6.02, 0)], [0.14, 0.13, 0.12, 0.1], "#e8c79a", 6, 1)
    f.kugel("lunte", (-0.2, 6.15, 0), 0.34, "#ffe27a", 1, licht=True)
    for i in range(5):
        a = i * 1.2566
        f.horn("lunte", [(-0.2, 6.15, 0), (-0.2 + math.cos(a) * 0.72, 6.25 + (i % 2) * 0.42, math.sin(a) * 0.72)], [0.17, 0], glut, 4, 1, licht=True)
    # Irres Grinsen, von innen gluehend
    f.platte(R, [(-1.16, 0.34), (-0.6, 0.06), (0.6, 0.06), (1.16, 0.34), (0.86, -0.4), (0.4, -0.68), (-0.4, -0.68), (-0.86, -0.4)], 0.5, "#14060f", (0, 2.22, -1.62), fase=0.03)
    f.platte(R, [(-1.0, 0.2), (-0.56, -0.02), (0.56, -0.02), (1.0, 0.2), (0.76, -0.34), (0.36, -0.56), (-0.36, -0.56), (-0.76, -0.34)], 0.1, glut, (0, 2.22, -1.86), fase=0, licht=True)
    for i in range(6):
        x = -0.8 + i * 0.32
        f.horn(R, [(x, 2.34 + abs(x) * 0.2, -1.94), (x, 1.98 + abs(x) * 0.14, -1.97)], [0.16, 0], ZAHN, 4, 0.7, dreh0=0.78)
        if 0 < i < 5:
            f.horn(R, [(x + 0.14, 1.58 + abs(x) * 0.2, -1.9), (x + 0.14, 1.94, -1.95)], [0.14, 0], ZAHN, 4, 0.7, dreh0=0.78)
    auge(f, 0.66, 3.2, -1.76, 0.78, 0.44, "#ffb83a", 18)
    f.kasten(R, (0, 3.62, -1.56), (2.3, 0.3, 0.5), eisen2, 0.1, (28, 0, 0))
    hoerner(f, [(1.0, 4.1, 0), (1.6, 4.5, -0.05), (1.86, 5.2, -0.35)], [0.36, 0.28, 0])
    f.kasten("armR", (2.2, 2.7, 0), (0.7, 1.2, 0.74), rot, 0.12, spiegel=True)
    f.kasten("armR", (2.26, 1.92, -0.05), (0.92, 0.66, 0.94), tief, 0.14, spiegel=True)
    klaue(f, "armR", 2.26, 1.68, -0.2, 0.46, breit=0.28)
    f.kasten("beinR", (0.8, 0.7, 0), (0.72, 0.9, 0.78), rot, 0.1, spiegel=True)
    f.kasten("beinR", (0.8, 0.2, -0.16), (0.96, 0.4, 1.3), tief, 0.11, oben=(0.86, 0.8), schub=(0, 0.1), spiegel=True)
    return f


def dieb():
    f = Figur("dieb")
    gruen, hell, tief, tuch = "#1f9a8c", "#4fd9b4", "#10574f", "#37285e"
    f.kasten(R, (0, 2.55, 0), (2.1, 1.35, 1.65), gruen, 0.2, oben=(1.08, 1), stufen=2)
    f.kasten(R, (0, 1.6, 0.05), (1.6, 0.8, 1.35), tief, 0.14, oben=(1.16, 1.1), stufen=2)
    f.platte(R, [(-0.66, 0.16), (0.7, 0.3), (0.5, -0.12), (0.1, -0.24), (-0.4, -0.14)], 0.12, MAUL, (0, 2.14, -0.82), fase=0.02)
    for i in range(5):
        f.horn(R, [(-0.44 + i * 0.24, 2.3 + i * 0.02, -0.9), (-0.44 + i * 0.24, 2.06 + i * 0.02, -0.92)], [0.11, 0], "#ffd76a" if i == 3 else ZAHN, 4, 0.8, dreh0=0.78)
    # Kapuze mit Zipfel, Maske
    f.kasten(R, (0, 3.24, 0.1), (2.36, 0.6, 1.86), tuch, 0.18, oben=(0.8, 0.8), stufen=2)
    f.kasten(R, (0, 2.74, -0.1), (2.34, 0.6, 1.72), "#1a1232", 0.1)
    f.horn(R, [(0, 3.3, 0.3), (0.1, 3.9, 0.9), (0.3, 3.9, 1.6), (0.36, 3.3, 2.0)], [0.76, 0.5, 0.28, 0.12], tuch, 6, 1)
    f.kugel(R, (0.36, 3.2, 2.02), 0.26, "#ffc24a", 1)
    auge(f, 0.52, 2.76, -0.98, 0.62, 0.4, "#9dffd9", 14)
    f.horn(R, [(0.95, 2.7, 0), (1.7, 2.95, 0.15), (2.5, 3.4, 0.4)], [0.4, 0.3, 0], hell, 4, 0.45, gruen, spiegel=True)
    f.kasten(R, (0, 2.42, -1.0), (0.26, 0.22, 0.5), hell, 0.07, (10, 0, 0))
    f.kasten(R, (0, 1.94, 0), (1.9, 0.2, 1.6), "#ffc24a", 0.05)
    # Sack
    S = "sack"
    f.kugel(S, (0, 2.7, 1.9), 1.35, "#b07a4e", 2, (1, 0.96, 0.92), roh=0.05)
    f.walze(S, (0, 3.92, 1.8), 0.42, 0.3, "#ffc24a", 8)
    f.walze(S, (0, 4.24, 1.8), 0.34, 0.44, "#c8915e", 8, r2=0.62)
    f.kasten(S, (0.5, 2.9, 3.0), (0.7, 0.7, 0.2), "#8f5c3a", 0.05, (0, 0, 14))
    f.horn("beute", [(0, 3.9, 1.7), (0, 4.6, 1.7), (0, 5.5, 1.7)], [0.4, 0.5, 0], "#55e6ff", 6, 1, "#d6fbff", licht=True)
    f.horn("beute", [(0.3, 4.0, 1.6), (0.62, 4.5, 1.5), (0.95, 5.0, 1.45)], [0.24, 0.28, 0], "#ff6be0", 6, 1, "#ffd0f6", licht=True)
    f.kasten("armR", (1.42, 2.4, 0), (0.56, 1.2, 0.6), gruen, 0.1, spiegel=True)
    f.kasten("armR", (1.44, 1.62, -0.05), (0.74, 0.56, 0.78), tuch, 0.12, spiegel=True)
    klaue(f, "armR", 1.44, 1.4, -0.14, 0.4, breit=0.22, farbe=hell)
    f.kasten("beinR", (0.56, 0.8, 0), (0.6, 0.94, 0.66), gruen, 0.09, spiegel=True)
    f.kasten("beinR", (0.56, 0.2, -0.2), (0.76, 0.4, 1.36), tuch, 0.11, oben=(0.8, 0.8), schub=(0, 0.1), spiegel=True)
    f.horn("beinR", [(0.56, 0.26, -0.8), (0.56, 0.4, -1.16), (0.56, 0.76, -1.24)], [0.22, 0.16, 0], tuch, 5, 1, spiegel=True)
    return f


def koenig():
    f = Figur("koenig")
    rot, hell, tief, stein, glut = "#8a1c44", "#bd3358", "#4a0f2e", "#4c4674", "#ff7a2e"
    f.kasten(R, (0, 8.6, 0.6), (8.8, 4.8, 7.0), rot, 0.55, oben=(0.92, 0.88), stufen=2)
    f.kasten(R, (0, 4.6, 0.4), (8.2, 3.0, 7.0), tief, 0.5, oben=(1.05, 1.03), stufen=2)
    f.kasten(R, (0, 6.4, 0.9), (7.0, 2.0, 5.6), MAUL, 0.08)
    f.kasten(R, (0, 5.9, -1.0), (3.6, 0.5, 3.4), ZUNGE, 0.2, (8, 0, 0))
    zaehne(f, 6.7, -2.6, 6.4, 8, 0.85, -1)
    zaehne(f, 5.85, -2.8, 6.0, 7, 0.7, 1)
    for s in (-1, 1):
        f.horn(R, [(s * 3.2, 5.4, -2.8), (s * 4.1, 6.0, -4.0), (s * 4.2, 7.6, -4.8), (s * 3.7, 8.8, -5.0)], [0.72, 0.66, 0.44, 0], HORN, 7, 1, HORNS)
    f.kasten(R, (0, 9.4, -2.9), (8.0, 0.95, 1.1), stein, 0.28, (12, 0, 0), roh=0.02)
    auge(f, 1.75, 8.4, -2.95, 1.9, 0.76, "#ffd23a", 15)
    # Rammschild am Unterkiefer
    f.platte(R, [(-3.4, 1.0), (3.4, 1.0), (2.9, -1.0), (0, -2.0), (-2.9, -1.0)], 0.9, stein, (0, 4.5, -3.6), (-4, 0, 0), 0.2)
    f.platte(R, [(-2.4, 0.6), (2.4, 0.6), (2.0, -0.7), (0, -1.4), (-2.0, -0.7)], 0.5, "#7b74a6", (0, 4.5, -4.1), (-4, 0, 0), 0.14)
    for x, y in ((-1.7, 4.5), (0, 4.2), (1.7, 4.5)):
        f.horn(R, [(x, y, -4.2), (x, y, -5.5)], [0.5, 0], HORN, 5, 1, HORNS)
    # Krone, schief und zu klein
    for i in range(10):
        a = math.radians(i * 36 + 18)
        x, z = math.cos(a) * 2.5, math.sin(a) * 2.2 + 0.4
        g = 2.3 if i % 2 == 0 else 1.5
        f.horn(R, [(x, 11.4, z), (x * 1.08, 11.5 + g * 0.5, z * 1.08), (x * 1.18, 11.6 + g, z * 1.18)], [0.62, 0.46, 0], "#ffb52e", 4, 0.7, "#fff0a8")
    f.walze(R, (0, 11.4, 0.4), 2.7, 0.9, "#ffb52e", 10, (0, 18, 0), 0.12)
    for i in range(5):
        a = math.radians(i * 72 - 90)
        f.kasten(R, (math.cos(a) * 2.68, 11.4, math.sin(a) * 2.68 + 0.4), (0.52, 0.52, 0.52), "#ff4f7a" if i % 2 else "#55e6ff", 0.1, (45, math.degrees(-a), 0), licht=True)
    hoerner(f, [(3.6, 10.0, 0.2), (5.4, 10.8, 0.1), (6.6, 12.4, -0.6), (6.5, 14.4, -1.9)], [1.2, 1.08, 0.76, 0])
    f.horn(R, [(3.9, 9.0, 1.4), (5.2, 9.4, 1.8), (6.0, 10.2, 2.2)], [0.7, 0.5, 0], HORN, 6, 1, HORNS, spiegel=True)
    # Ruecken: Steinplatten mit Glut
    f.kasten(R, (0, 8.0, 3.9), (7.0, 5.6, 0.8), glut, 0.1, licht=True)
    for x, y, a, b, w in ((-2.2, 10.0, 4.0, 2.6, 8), (2.1, 10.1, 3.9, 2.7, -9), (0, 8.0, 3.8, 2.6, 4), (-2.7, 6.4, 3.4, 2.6, -8), (2.7, 6.3, 3.4, 2.7, 9), (0, 5.0, 3.4, 2.2, -3)):
        f.kasten(R, (x, y, 4.3), (a, b, 1.5), stein, 0.24, (0, 0, w), oben=(0.84, 0.8), roh=0.05)
        f.horn(R, [(x, y, 4.8), (x, y + 0.7, 6.4)], [0.7, 0], stein, 5, 1, "#8f88bd")
    A = "armR"
    f.kasten(A, (5.9, 8.4, 0), (3.0, 3.0, 3.2), hell, 0.38, stufen=2, spiegel=True)
    f.kasten(A, (6.2, 9.7, 0.1), (3.9, 1.9, 4.0), stein, 0.3, (0, 6, -12), oben=(0.68, 0.7), roh=0.04, spiegel=True)
    f.horn(A, [(6.8, 10.3, 0.1), (8.0, 11.6, 0.3)], [0.8, 0], HORN, 6, 1, HORNS, spiegel=True)
    f.kasten(A, (6.3, 5.2, -0.3), (3.7, 4.4, 3.7), rot, 0.44, oben=(0.7, 0.72), stufen=2, spiegel=True)
    f.kasten(A, (6.35, 4.6, -0.32), (3.7, 0.9, 3.75), "#ffb52e", 0.16, spiegel=True)
    f.kasten(A, (6.35, 3.6, -0.32), (4.1, 1.5, 4.0), stein, 0.28, roh=0.02, spiegel=True)
    klaue(f, A, 6.3, 3.0, -0.7, 2.1, breit=1.2)
    f.kasten("beinR", (2.6, 2.0, 0.2), (3.0, 2.8, 3.2), tief, 0.32, spiegel=True)
    f.kasten("beinR", (2.6, 0.62, -0.3), (3.4, 1.24, 4.2), stein, 0.28, oben=(0.84, 0.8), schub=(0, 0.2), roh=0.02, spiegel=True)
    for d in (-1.0, 0, 1.0):
        f.horn("beinR", [(2.6 + d, 0.55, -2.2), (2.6 + d, 0.2, -3.2)], [0.46, 0], HORN, 5, 1, HORNS, spiegel=True)
    return f


MONSTER = [kraxler, flatterer, brocken, zuender, dieb, koenig]

# Drehpunkte der beweglichen Teile (rechte Seite, links gespiegelt)
GELENKE = {
    "kraxler": {"armR": (2.0, 3.8, 0), "beinR": (0.8, 1.35, 0)},
    "flatterer": {"fluegelR": (1.0, 2.4, 0.2), "beinR": (0.55, 0.75, 0.1)},
    "brocken": {"armR": (3.7, 6.2, 0), "beinR": (1.5, 2.1, 0)},
    "zuender": {"armR": (2.1, 3.2, 0), "beinR": (0.8, 1.1, 0)},
    "dieb": {"armR": (1.35, 2.9, 0), "beinR": (0.56, 1.2, 0)},
    "koenig": {"armR": (5.6, 9.2, 0), "beinR": (2.6, 3.2, 0)},
}
