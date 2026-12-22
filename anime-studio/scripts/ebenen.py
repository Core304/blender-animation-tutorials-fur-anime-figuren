"""ebenen - ein fertiges 2D-Figurenbild (einfarbiger Hintergrund) freistellen und in bewegliche Ebenen zerlegen.

Alles rechnet mit RGBA premultipliziert, float32 0..1, Farbreihenfolge RGB.
"""
import cv2
import numpy as np


def freistellen(pfad, boden=None, bodenfarbe=None, tol=16):
    """Hintergrund entfernen. boden = y, ab dem auch die Schattenfarbe (RGB) des Bodens verschwindet."""
    im = cv2.cvtColor(cv2.imread(pfad)[:, :, :3], cv2.COLOR_BGR2RGB)
    H, W = im.shape[:2]
    f = im.astype(np.float32)
    bg = np.median(np.concatenate([f[:200, :60].reshape(-1, 3), f[:200, -60:].reshape(-1, 3)]), 0)
    weg = np.abs(f - bg).max(2) < tol
    if boden:
        weg |= (np.arange(H)[:, None] > boden) & (np.abs(f - np.array(bodenfarbe)).max(2) < 34)
    n, lab = cv2.connectedComponents(weg.astype(np.uint8), connectivity=4)
    st = np.bincount(lab.ravel())
    rand = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    aus = np.isin(lab, [i for i in range(1, n) if i in rand])
    return im, aus, lab, st, bg


def saubere_ebene(im, m, bg, band=2.6):
    """Maske -> RGBA. Am Rand wird der alte Hintergrund aus jedem Pixel herausgerechnet, so bleibt die Linie weich und ohne Saum."""
    n, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    f = im.astype(np.float32)
    d = np.abs(f - bg).max(2)
    innen = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    stark = cv2.dilate(d * m, np.ones((5, 5), np.uint8))
    a = np.clip((d - 6) / np.maximum(stark * .92 - 6, 12), 0, 1)
    a = np.where(innen > band, 1, np.where(m > 0, a, 0)).astype(np.float32)
    c = np.clip((f - (1 - a[..., None]) * bg) / np.maximum(a[..., None], .2), 0, 255) / 255
    return np.dstack([c * a[..., None], a]).astype(np.float32)


def zwickel(im, aus, punkte, tol=26):
    """Kleine eingeschlossene Hintergrundreste (zwischen Straehnen) per Fuellung ab den Punkten entfernen."""
    for p in punkte:
        m = np.zeros((im.shape[0] + 2, im.shape[1] + 2), np.uint8)
        cv2.floodFill(im.copy(), m, p, 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
        t = m[1:-1, 1:-1] > 0
        if t.sum() < 400:
            aus = aus | t
    return aus


def schneide(ebene, poly, weich=.8, innen=True):
    m = np.zeros(ebene.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array(poly, np.int32)], 255, cv2.LINE_AA)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), weich)
    return ebene * (m if innen else 1 - m)[..., None]


def gross(ebene, k, box=None):
    """Ausschnitt sauber vergroessern: Kanten bleiben scharf wie gezeichnet. Gibt (ebene, x0, y0, k)."""
    x0, y0, x1, y1 = box or (0, 0, ebene.shape[1], ebene.shape[0])
    e = cv2.resize(ebene[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    for _ in range(2):                                      # glaetten und nachschaerfen
        w = cv2.bilateralFilter(np.clip(e[..., :3], 0, 1), 0, .10, k * .8)
        e = np.dstack([w, e[..., 3]])
    s = cv2.GaussianBlur(e, (0, 0), k * .55)
    lo, hi = cv2.erode(e, np.ones((k + 1, k + 1))), cv2.dilate(e, np.ones((k + 1, k + 1)))
    e = np.clip(np.clip(e + 1.5 * (e - s), lo, hi), 0, 1)
    e[..., :3] = np.minimum(e[..., :3], e[..., 3:])
    return e.astype(np.float32), x0, y0, k


def welle(ebene, gewicht, t, dx=6, dy=4, lang=70):
    """Stoff und Haar im Wind: verschiebt Bildteile dort, wo gewicht > 0 ist. t = 0..1 ist ein Zyklus."""
    H, W = ebene.shape[:2]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    p = 2 * np.pi * t
    u = gewicht * (dx * np.sin(p + y / lang * 2.1 + x / lang * .8) + dx * .4 * np.sin(2 * p + x / lang * 2))
    v = gewicht * dy * np.cos(p + x / lang * 1.7)
    return cv2.remap(ebene, x + u, y + v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)


def setze(bild, ebene, massstab, von, nach, winkel=0, alpha=1.):
    """Ebene auf das Bild legen: Punkt `von` (Ebene) landet auf `nach` (Bild), gedreht (Grad, gegen Uhrzeiger) und skaliert."""
    s = massstab
    while s < .5:                                           # sauber verkleinern
        ebene = cv2.resize(ebene, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        von, s = (von[0] / 2, von[1] / 2), s * 2
    M = cv2.getRotationMatrix2D((float(von[0]), float(von[1])), winkel, s)
    M[:, 2] += np.array(nach, float) - np.array(von, float)
    e = cv2.warpAffine(ebene, M, (bild.shape[1], bild.shape[0]), flags=cv2.INTER_LINEAR if s <= 1 else cv2.INTER_CUBIC)
    e = np.clip(e, 0, 1) * alpha
    bild[:] = bild * (1 - e[..., 3:]) + e[..., :3]
    return e[..., 3]


def randlicht(ebene, farbe, richtung=(-1, -.4), breite=7, staerke=1.):
    """Harte Lichtkante an der Seite, von der das Licht kommt - macht aus der Figur einen Teil der Szene."""
    a = ebene[..., 3]
    M = np.float32([[1, 0, -richtung[0] * breite], [0, 1, -richtung[1] * breite]])
    v = cv2.warpAffine(a, M, (a.shape[1], a.shape[0]))
    r = np.clip(a - v, 0, 1)
    r = np.clip((cv2.GaussianBlur(r, (0, 0), 1.2) - .25) * 2.5, 0, 1)[..., None] * a[..., None] * staerke
    e = ebene.copy()
    e[..., :3] = e[..., :3] * (1 - r) + np.array(farbe, np.float32) * r
    return e


def toene(ebene, farbe, k):
    e = ebene.copy()
    e[..., :3] = e[..., :3] * (1 - k + k * np.array(farbe, np.float32))
    return e
