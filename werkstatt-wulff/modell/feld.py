"""Kleine Bildhauer-Werkzeuge: Formen als Distanzfelder auf einem Gitter, daraus glatte, durchgehende Netze."""
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates, gaussian_filter

V = lambda *a: np.array(a, np.float32)
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def norm(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)

def ell(P, c, r):
    q = P - V(*c); r = V(*r)
    k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1)
    return np.where(k1 < 1e-6, -min(r), k0 * (k0 - 1) / np.maximum(k1, 1e-6))
def kugel(P, c, r): return np.linalg.norm(P - V(*c), axis=-1) - r
def seg_t(P, a, b):
    a = V(*a); b = V(*b); d = b - a
    t = np.clip(((P - a) @ d) / max(d @ d, 1e-9), 0, 1)
    return t, np.linalg.norm(P - a - t[..., None] * d, axis=-1)
def kegel(P, a, b, ra, rb):
    t, d = seg_t(P, a, b); return d - (ra + (rb - ra) * t)
def kasten(P, c, h, r=0.):
    q = np.abs(P - V(*c)) - (V(*h) - r)
    return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def spiegel(P):
    Q = P.copy(); Q[..., 0] = np.abs(Q[..., 0]); return Q

class Feld:
    def __init__(s, lo, hi, h, fn=None):
        s.lo = V(*lo); s.h = h
        n = np.ceil((V(*hi) - s.lo) / h).astype(int) + 1; s.n = n
        ax = [s.lo[i] + h * np.arange(n[i], dtype=np.float32) for i in range(3)]
        s.ax = ax
        s.P = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32)
        s.a = fn(s.P).astype(np.float32) if fn else np.full(n, .1, np.float32)
    def box(s, lo, hi):
        i0 = np.clip(np.floor((np.asarray(lo) - s.lo) / s.h).astype(int), 0, s.n - 1)
        i1 = np.clip(np.ceil((np.asarray(hi) - s.lo) / s.h).astype(int) + 1, 1, s.n)
        return tuple(slice(a, b) for a, b in zip(i0, i1))
    def straehne(s, pts, radii, k):
        """eine Haarstraehne: verjuengte Kurve, weich angesetzt"""
        pts = np.asarray(pts, np.float32); m = max(radii) + k * 1.5
        b = s.box(pts.min(0) - m, pts.max(0) + m); P = s.P[b]
        if P.size == 0: return
        d = None
        for i in range(len(pts) - 1):
            e = kegel(P, pts[i], pts[i + 1], radii[i], radii[i + 1])
            d = e if d is None else np.minimum(d, e)
        s.a[b] = smin(s.a[b], d, k)
    def falte(s, pts, amp, w):
        """Stofffalte: Wulst entlang einer Kurve mit Taelern daneben"""
        pts = np.asarray(pts, np.float32); m = w * 3
        b = s.box(pts.min(0) - m, pts.max(0) + m); P = s.P[b]
        if P.size == 0: return
        n = len(pts) - 1; best = np.full(P.shape[:-1], 9., np.float32); T = np.zeros_like(best)
        for i in range(n):
            t, d = seg_t(P, pts[i], pts[i + 1]); u = d < best
            best = np.where(u, d, best); T = np.where(u, (i + t) / n, T)
        g = (best / w) ** 2
        s.a[b] -= amp * np.sin(np.pi * np.clip(T, .03, .97)) ** .7 * (1 - .75 * g) * np.exp(-g)
    def netz(s, glatt=0.):
        a = gaussian_filter(s.a, glatt) if glatt else s.a
        v, f, _, _ = marching_cubes(a, 0.)
        g = np.stack(np.gradient(gaussian_filter(a, .6)), -1)
        n = np.stack([map_coordinates(g[..., i], v.T, order=1) for i in range(3)], -1)
        return (v * s.h + s.lo).astype(np.float32), f[:, ::1].astype(np.uint32), norm(n).astype(np.float32)
    def probe(s, p, aussen=.06):
        return map_coordinates(s.a, ((p - s.lo) / s.h).T, order=1, cval=aussen)

def rauschen(P, f, seed=0):
    """billiges weiches Rauschen aus gedrehten Sinuswellen"""
    r = np.random.RandomState(seed); o = 0
    for i in range(5):
        d = norm(r.randn(3).astype(np.float32)) * f * (1 + .5 * i)
        o = o + np.sin(P @ d + r.rand() * 6.28 + 1.3 * np.sin(P @ np.roll(d, 1) * .7)) / (1 + .5 * i)
    return o / 2.6

def flaechennormalen(v, f):
    n = np.zeros_like(v); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    for i in range(3): np.add.at(n, f[:, i], c)
    return norm(n)
