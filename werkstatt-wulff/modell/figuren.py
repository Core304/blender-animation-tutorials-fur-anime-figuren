"""Formt die neun Figuren der Werkstatt Wulff und schreibt sie als build/<name>.json + .bin fuer three.js.
Aufruf: python3 figuren.py [name ...]"""
import sys, os, json, zlib
import numpy as np, fast_simplification
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from feld import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d

HIER = os.path.dirname(os.path.abspath(__file__)); ZIEL = os.path.join(HIER, '..', 'build'); os.makedirs(ZIEL, exist_ok=True)
def lin(h):
    c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255.; return (np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)).astype(np.float32)

GRAU, BLAU, TUERKIS = '#8b929b', '#173a63', '#17a9b5'
F = {
 'lars': dict(H=1.80, ks=1.03, kb=1.10, kinn=1.10, wange=1.0, nase=dict(L=.050, w=1.25, hump=.006, drop=.010, tip=.026), auge=.0375, iris='#5a4632', lid=.30,
   sw=.205, breit=1.17, bauch=.052, haut='#d79c7e', haar='#4a3425', braue='#3d2a1e', falten=.5, ohr=1.0, frisur='scheitel', bart='voll', bartfarbe='#5b4333', brille='eckig', weste=True, A=40),
 'eitel': dict(H=1.72, ks=1.0, kb=.97, kinn=.92, wange=.75, nase=dict(L=.060, w=1.2, hump=.010, drop=.018, tip=.027), auge=.036, iris='#6d8894', lid=.42,
   sw=.180, breit=.97, bauch=.030, haut='#dfa88f', haar='#eeeeea', braue='#dcdcd6', falten=1., ohr=1.25, frisur='rest', brille='rund', A=36),
 'gino': dict(H=1.64, ks=1.0, kb=1.03, kinn=1.0, wange=1.1, nase=dict(L=.040, w=1.05, hump=.004, drop=.0, tip=.021), auge=.041, iris='#4c3220', lid=.20,
   sw=.185, breit=1.02, bauch=.012, haut='#d29a75', haar='#231a16', braue='#1f1714', falten=0., ohr=1.0, frisur='kurz', A=36),
 'finn': dict(H=1.97, ks=1.0, kb=.93, kinn=.90, wange=.85, nase=dict(L=.048, w=.92, hump=.0, drop=-.006, tip=.019), auge=.042, iris='#3f8fd8', lid=.24,
   sw=.185, breit=.93, bauch=0., haut='#e8b79c', haar='#e3b878', braue='#b48a52', falten=0., ohr=1.1, frisur='wuschel', brille='rund2', A=34),
 'jona': dict(H=1.87, ks=1.0, kb=1.0, kinn=1.04, wange=.95, nase=dict(L=.044, w=1.0, hump=.005, drop=.002, tip=.020), auge=.040, iris='#5b3a1e', lid=.26,
   sw=.200, breit=1.04, bauch=.004, haut='#d8a180', haar='#15120f', braue='#14100e', falten=0., ohr=.95, frisur='tolle', stoppel=.85, A=36),
 'sebastian': dict(H=1.80, ks=1.0, kb=1.03, kinn=1.03, wange=1.0, nase=dict(L=.043, w=1.1, hump=.003, drop=.0, tip=.022), auge=.039, iris='#5f8a5c', lid=.28,
   sw=.200, breit=1.05, bauch=.012, haut='#e9b196', haar='#c4571c', braue='#a34615', falten=0., ohr=1.0, frisur='kamm', bart='voll', bartfarbe='#c9591d', bartdick=1.25, A=36),
 'erhan': dict(H=1.76, ks=1.0, kb=1.03, kinn=1.06, wange=.95, nase=dict(L=.056, w=1.2, hump=.010, drop=.008, tip=.024), auge=.038, iris='#3e2a1a', lid=.36,
   sw=.195, breit=1.04, bauch=.026, haut='#c98f6c', haar='#211a17', braue='#120d0b', falten=.6, ohr=1.05, frisur='kappe', kappe=True, stoppel=.45, hemd=TUERKIS, A=37),
 'kuzey': dict(H=1.62, ks=1.02, kb=1.14, kinn=1.10, wange=1.45, nase=dict(L=.046, w=1.35, hump=.002, drop=.004, tip=.027), auge=.039, iris='#4a3322', lid=.24,
   sw=.200, breit=1.16, bauch=.075, haut='#d39c7a', haar='#d4d4d0', braue='#8a8886', falten=.6, ohr=1.05, frisur='kranz', hemd=TUERKIS, A=42),
 'kuehl': dict(H=1.78, ks=1.0, kb=.88, kinn=.94, wange=.6, nase=dict(L=.105, w=.88, hump=.012, drop=.006, tip=.018), auge=.036, iris='#7a8794', lid=.44,
   sw=.185, breit=.95, bauch=.006, haut='#e2b09a', haar='#3a3430', braue='#332c28', falten=.55, ohr=1.0, frisur='kappe', helm=True, anzug=True, A=34),
 'mueser': dict(H=1.72, ks=1.13, kb=1.24, kinn=1.35, wange=1.9, fett=1., nase=dict(L=.046, w=1.45, hump=.0, drop=.002, tip=.029), auge=.036, iris='#5a7a52', lid=.46,
   sw=.250, breit=1.50, bauch=.27, haut='#e2a68c', haar='#4a3222', braue='#4a3020', falten=0., ohr=1.0, frisur='kappe', kappe=True, kappenfarbe='#1c2a44', brille='horn', stoppel=.55, latz=True, A=50),
 'wulff': dict(H=1.50, ks=1.02, kb=1.02, kinn=.92, wange=1.35, nase=dict(L=.058, w=1.55, hump=.004, drop=.006, tip=.033), auge=.039, iris='#4f8fc0', lid=.34,
   sw=.170, breit=.96, bauch=.045, haut='#e6ac95', haar='#f2f1ec', braue='#f4f3ee', falten=1.1, ohr=1.40, frisur='opa', bart='voll', bartfarbe='#f1f0ea', bartdick=1.55, lang=True, A=36),
}
MW, MY, MH = .050, -.103, .0034          # Mund: halbe Breite, Hoehe, halber Schlitz

class Figur:
    def __init__(s, name):
        s.name = name; s.c = c = F[name]; s.r = np.random.RandomState(zlib.crc32(name.encode()) % 9999)
        H = c['H']; k = s.k = c['ks']; s.teile = []; s.felder = []
        s.K = V(0, H - .195 * k, .012)                                     # Kopfmitte
        kinn = H - .39 * k; f = kinn / 1.362
        s.A = np.radians(c['A'] - 13); s.a = V(np.sin(s.A), -np.cos(s.A), 0); s.n = V(np.cos(s.A), np.sin(s.A), 0)
        s.y = lambda v: v * f                                              # Koerperhoehen skaliert
        s.S = V(c['sw'] * .955, s.y(1.222), -.005); s.LO, s.LU = .272 * f, .245 * f
        s.E = s.S + s.a * s.LO; s.W = s.E + s.a * s.LU
        s.hs = 1.10 if H > 1.7 else 1.04
        s.hy = s.y(.80); s.hx = .090 * (.5 + .5 * c['breit'])
        s.J = {'root': [0, 0, 0], 'hips': [0, s.y(.83), 0], 'spine': [0, s.y(.95), 0], 'chest': [0, s.y(1.09), 0], 'neck': [0, s.y(1.33), -.005],
               'head': [0, float(s.K[1] - .13 * k), -.01]}
        for q, d in (('L', 1), ('R', -1)):
            m = lambda p: [float(p[0] * d), float(p[1]), float(p[2])]
            s.J.update({'clav' + q: m(V(.03, s.y(1.27), 0)), 'arm' + q: m(s.S), 'fore' + q: m(s.E), 'hand' + q: m(s.W),
                        'leg' + q: m(V(s.hx, s.hy, 0)), 'shin' + q: m(V(s.hx + .008, s.y(.45), .005)), 'foot' + q: m(V(s.hx + .012, .075, -.01))})
        # Finger (in Armkoordinaten: u nach aussen, s entlang, w nach vorn)
        h = s.hs; LW = s.LO + s.LU; s.LW = LW
        s.fing = []
        for i, (w, l) in enumerate(((.0345, .070), (.0115, .080), (-.0115, .074), (-.0335, .058))):
            fan = w * .22
            s.fing.append([V(-.002 * h, LW + .100 * h, w * h), V(-.006 * h, LW + (.100 + l * .52) * h, (w + fan * .6) * h), V(-.016 * h, LW + (.100 + l) * h, (w + fan) * h), .0102 * h])
        s.fing.append([V(-.004 * h, LW + .040 * h, .034 * h), V(-.013 * h, LW + .078 * h, .064 * h), V(-.019 * h, LW + .112 * h, .073 * h), .0118 * h])
        for q, d in (('L', 1), ('R', -1)):
            for i, g in enumerate(s.fing):
                for j in (0, 1):
                    p = s.welt(g[j]); s.J[f'f{i}{"ab"[j]}{q}'] = [float(p[0] * d), float(p[1]), float(p[2])]
        s.namen = list(s.J)
    def welt(s, L): return s.S + L[..., 0:1] * s.n + L[..., 1:2] * s.a + L[..., 2:3] * V(0, 0, 1)
    def lokal(s, P):
        d = P - s.S; return np.stack([d @ s.n, d @ s.a, d[..., 2]], -1)

    # ---------- Kopf ----------
    def kopf(s):
        c, k = s.c, s.k; r = c['auge']; n = c['nase']; kb = c['kb']
        lo, hi = s.K + V(-.175 - .02 * bool(c.get('fett')), -.30, -.20) * k, s.K + V(.175 + .02 * bool(c.get('fett')), .25, .275) * k
        fe = Feld(lo, hi, .0029); P = (fe.P - s.K) / k; Q = spiegel(P)
        a = ell(Q, (0, .045, -.012), (.121 * kb, .150, .140))                                                   # Schaedel
        a = smin(a, ell(Q, (0, -.055, .030), (.094 * kb, .128, .100)), .05)                                     # Gesicht
        a = smin(a, ell(Q, (0, -.148, .062), (.046 * c['kinn'], .036, .044)), .045)                              # Kinn
        a = smin(a, ell(Q, (.062 * kb, -.105, .015), (.034 * c['kinn'], .050, .055)), .04)                         # Kiefer
        a = smin(a, ell(Q, (.056 * kb, -.045, .078), (.033 * c['wange'], .030 * c['wange'] ** .5, .030)), .035)     # Wangen
        if c.get('fett'):                                                                                        # Hamsterbacken und Doppelkinn
            a = smin(a, ell(Q, (.108, -.092, .040), (.070, .074, .074)), .058); a = smin(a, ell(Q, (0, -.172, .030), (.138, .046, .094)), .020); a = smin(a, ell(Q, (0, -.216, .004), (.140, .036, .092)), .014)
        a = smin(a, kegel(Q, (0, .068, .102), (.060 * kb, .072, .080), .021, .016), .030)                          # Brauenbogen
        schaedel = a.copy()
        a = smax(a, -kugel(Q, (.047, .022, .100), r * 1.10), .012)                                               # Augenhoehlen
        zt = .120 + n['L']
        nase = kegel(Q, (0, .040, .112), (0, .004, .128 + n['L'] * .42 + n['hump']), .013 * n['w'], .0155 * n['w'])
        nase = smin(nase, kegel(Q, (0, .004, .128 + n['L'] * .42 + n['hump']), (0, -.040 - n['drop'], zt), .0155 * n['w'], n['tip'] * .92), .012)
        nase = smin(nase, ell(Q, (0, -.041 - n['drop'], zt), (n['tip'] * n['w'], n['tip'] * .92, n['tip'])), .010)
        nase = smin(nase, ell(Q, (.0195 * n['w'], -.048 - n['drop'] * .4, .121 + n['L'] * .25), (.0125 * n['w'], .0125, .017)), .010)
        if n['L'] > .08: nase = smin(nase, kegel(Q, (0, -.034, .118), (0, -.034 - n['drop'], zt - .012), .0165, n['tip'] * .80), .014); nase = smin(nase, kegel(Q, (0, .016, .112), (0, -.012, zt - .030), .0150, .0150), .014); nase = smin(nase, kegel(Q, (0, -.010, .112), (0, -.024, zt - .024), .0150, .0145), .014)   # lange Nase: geschlossen bis zur Lippe
        a = smin(a, nase, .016)
        a = smax(a, -ell(Q, (.0105 * n['w'], -.062 - n['drop'] * .8, .124 + n['L'] * .42), (.0058, .006, .009)), .004)  # Nasenloecher
        # Ohren
        o = c['ohr']; O = Q - V(.112 * kb + .010, -.004, -.012); w = .45
        O = np.stack([O[..., 0] * np.cos(w) + O[..., 2] * np.sin(w), O[..., 1], -O[..., 0] * np.sin(w) + O[..., 2] * np.cos(w)], -1)
        ohr = smin(ell(O, (0, .010, 0), (.011, .036 * o, .025 * o)), ell(O, (0, -.024 * o, .006), (.010, .018 * o, .014)), .012)
        ohr = smax(ohr, -ell(O, (.013, .010, .003), (.012, .025 * o, .015 * o)), .006)
        ohr = smin(ohr, kegel(O, (.004, .018 * o, .002), (.004, -.008, -.006), .0045, .004), .005)
        a = smin(a, ohr, .012)
        # Hals bis in den Kragen
        hy = (s.y(1.24) - s.K[1]) / k; hr = .060 * (.55 + .45 * c['breit'])
        a = smin(a, kegel(Q, (0, hy, -.022), (0, -.11, -.014), hr * 1.10, hr), .030)
        a = smin(a, ell(Q, (0, -.195, .030), (.012, .017, .012)), .015)
        fe.a = (a * k).astype(np.float32); sk = Feld.__new__(Feld); sk.__dict__.update(fe.__dict__); sk.a = (schaedel * k).astype(np.float32)
        s.fk, s.sk = fe, sk
        W = lambda x, y, z: (V(x, y, z) * k + s.K)
        zf = lambda x, y: s.vorn(fe, x, y)
        def linie(pts, amp, w):  # Linie auf der Haut
            fe.falte([W(x, y, zf(x, y)) for x, y in pts], amp * k, w * k)
        s.mund = lambda x: MY + .9 * x * x
        # Lippen, Nasolabial, Lachfalten
        L = np.linspace(-1, 1, 9) * MW
        linie([(x, s.mund(x) + .0078) for x in L], .0036, .0060); linie([(x, s.mund(x) - .0088) for x in L], .0048, .0072)
        for d in (1, -1):
            linie([(d * .028 * n['w'], -.050), (d * .045, -.070), (d * .058, -.095)], -.0022 - .0022 * c['falten'], .0055)
            if c['falten'] > .3:
                linie([(d * .020, -.012 - r * .55), (d * .047, -.022 - r * .75), (d * .076, -.010 - r * .5)], .0036 * c['falten'], .0065)   # Traenensack
                for i in range(3): linie([(d * .092 * kb, .030 - i * .012), (d * .104 * kb, .040 - i * .020)], -.0022 * c['falten'], .0035)
        if c['falten'] > .3:
            for i in range(3): linie([(x, .108 + i * .019 - 1.6 * x * x) for x in np.linspace(-.055, .055, 7)], -.0026 * c['falten'], .0045)
        linie([(x, -.127 + 1.2 * x * x) for x in np.linspace(-.022, .022, 5)], -.0028, .0065)        # Kinnfalte
        s.zm = zf(0, MY)
        cav = ell((fe.P - s.K) / k - np.stack([0 * P[..., 0], .9 * P[..., 0] ** 2, 0 * P[..., 0]], -1), (0, MY, s.zm - .016), (MW, MH, .036)) * k
        s.cav = cav; fe.a = np.maximum(fe.a, -cav)
        s.gridP = P
        v, f, nn = fe.netz()
        p = (v - s.K) / k
        # Farbe
        haut = lin(c['haut']); col = np.tile(haut, (len(v), 1)); q = np.abs(p * V(1, 0, 0)) + p * V(0, 1, 1)
        def tupf(farbe, m): col[:] = col * (1 - m[:, None]) + farbe * m[:, None]
        rot = haut * V(1.12, .62, .56)
        g = lambda x, y, z, r: np.exp(-(((q - V(x, y, z)) / V(*r)) ** 2).sum(-1))
        tupf(rot, .55 * g(.060, -.040, .10, (.032, .028, .06))); tupf(rot, .60 * g(0, -.045, zt + .01, (.026, .026, .035)))
        tupf(rot, .55 * ss(.112 * kb, .130 * kb, q[:, 0]))
        tupf(haut * V(.72, .55, .55), .45 * g(.047, .000, .11, (.040, .030, .05)))
        x = p[:, 0]; dy = p[:, 1] - s.mund(x)
        lip = np.exp(-(dy / .0125) ** 4) * ss(1.06, .90, np.abs(x) / MW) * ss(s.zm - .040, s.zm - .012, p[:, 2])
        tupf(haut * V(.86, .46, .44), .72 * lip)
        e = ell(p - np.stack([0 * x, .9 * x * x, 0 * x], -1), (0, MY, s.zm - .016), (MW, MH, .036))
        innen = ss(.0022, .0008, np.abs(e)) * ss(s.zm - .003, s.zm - .010, p[:, 2])
        tupf(lin('#3a0d10'), innen); s.innen = innen
        if c.get('bartfarbe'): tupf(lin(c['bartfarbe']) * .85, .95 * ss(.35, .75, s.bartmaske(p, 1.0)))   # Haut unter dem Bart nicht durchblitzen lassen
        st = c.get('stoppel', 0) * s.bartmaske(p, 1.0); tupf(lin(c['haar']) * .8 + haut * .22, .62 * st)
        s.offen(v); mo = s.morphs(v, f, nn)
        # geschlossener Mund als Grundform
        v2 = v + s.schliessen(p) * k
        s.teil('kopf', 'haut', v2, f, nn, col, s.w_kopf(v), morph=mo, stoppel=st, probe=v)
        s.felder.append(fe)
        s.augen = dict(r=float(r * k), x=float(.047 * k), y=float(s.K[1] + .022 * k), z=float(s.K[2] + .100 * k), iris=c['iris'], lid=c['lid'],
                       brauY=float(s.K[1] + (.022 + r * 1.32) * k), brauZ=[[float(s.K[2] + (zf(x, .022 + r * 1.32 + h) + .0045) * k) for x in np.linspace(.012, .092, 7)] for h in (-.024, -.012, 0, .012, .024, .036)],
                       brauX=[float(x * k) for x in np.linspace(.012, .092, 7)], braue=c['braue'], haut=c['haut'], dick={'erhan': 1.9, 'lars': 1.25, 'kuehl': .8, 'eitel': 1.15, 'jona': 1.2, 'sebastian': 1.15}.get(s.name, 1.) * float(k))
        s.mundinfo = dict(y=float(s.K[1] + MY * k), z=float(s.K[2] + s.zm * k), w=float(MW * k))
    def vorn(s, fe, x, y):
        k = s.k; i = int(round((x * k + s.K[0] - fe.lo[0]) / fe.h)); j = int(round((y * k + s.K[1] - fe.lo[1]) / fe.h))
        col = fe.a[np.clip(i, 0, fe.n[0] - 1), np.clip(j, 0, fe.n[1] - 1)]; idx = np.where(col < 0)[0]
        if len(idx) == 0: return .09
        m = idx[-1]; t = col[m] / (col[m] - col[m + 1]) if m + 1 < len(col) else 0
        return float((fe.lo[2] + (m + t) * fe.h - s.K[2]) / k)
    def w_kopf(s, v):
        w = {'head': ss(s.K[1] - .245 * s.k, s.K[1] - .165 * s.k, v[:, 1])}; w['neck'] = 1 - w['head']
        u = ss(s.y(1.31), s.y(1.26), v[:, 1]); w['neck'] = w['neck'] * (1 - u); w['chest'] = u * (1 - w['head']); return w
    # Mund: alle Formen sind Verschiebungsfelder, damit Bart und Haut gleich mitgehen
    def offen(s, v): pass
    def _m(s, p):
        x, y, z = p.T; dy = y - s.mund(np.clip(x, -MW * 1.4, MW * 1.4)); t = np.clip(np.abs(x) / MW, 0, 1); prof = np.sqrt(np.maximum(1 - t ** 2, 0))
        vorn = ss(.0, .055, z); return x, y, z, dy, prof, vorn
    def schliessen(s, p):
        x, y, z, dy, prof, vorn = s._m(p); o = np.zeros_like(p); ab = np.abs(dy)
        o[:, 1] = -np.sign(dy) * MH * .93 * prof * np.exp(-(np.maximum(ab - MH, 0) / .009) ** 2) * ss(s.zm - .058, s.zm - .05, z); return o
    def morphfelder(s, p):
        x, y, z, dy, prof, vorn = s._m(p); sx = np.sign(x); ax = np.abs(x); ab = np.abs(dy); unten = dy < 0
        nah = np.exp(-(ab / .035) ** 2); out = {}
        lipw = np.exp(-(ab / .030) ** 2); breit = np.exp(-(ax / .085) ** 4)
        o = np.zeros_like(p); d = np.where(unten, lipw * prof + (1 - lipw) * breit * ss(0, .03, ab), 0) * vorn * ss(-.275, -.20, y)
        o[:, 1] = -.034 * d + np.where(unten, 0, .0065 * prof * np.exp(-(ab / .018) ** 2) * vorn); o[:, 2] = -.006 * d; out['offen'] = o
        ecke = np.exp(-((ax - MW) / .026) ** 2 - (dy / .030) ** 2) * vorn; zug = np.clip(ax / MW, 0, 1.0) * np.exp(-(np.maximum(ax - MW, 0) / .022) ** 2) * nah * vorn
        o = np.zeros_like(p); o[:, 0] = sx * .012 * zug; o[:, 2] = -.007 * zug * (ax / MW); o[:, 1] = .002 * ecke; out['breit'] = o
        o = np.zeros_like(p); o[:, 0] = -x * .40 * np.exp(-(ab / .042) ** 2) * np.exp(-(ax / .085) ** 2.5) * vorn; rr = np.exp(-(ax / .038) ** 2 - (dy / .024) ** 2) * vorn
        o[:, 2] = .015 * rr; o[:, 1] = np.where(unten, -1, 1) * .004 * prof * np.exp(-(ab / .012) ** 2) * vorn; out['rund'] = o
        wa = np.exp(-((ax - .062) / .030) ** 2 - ((y + .050) / .026) ** 2) * vorn
        for nm, sel in (('lachL', ss(-.012, .012, x)), ('lachR', ss(.012, -.012, x))):
            o = np.zeros_like(p); o[:, 1] = (.017 * ecke + .008 * wa) * sel; o[:, 0] = sx * .009 * ecke * sel; o[:, 2] = (-.004 * ecke + .007 * wa) * sel; out[nm] = o
        o = np.zeros_like(p); o[:, 1] = -.014 * ecke + np.where(unten, .004, .002) * prof * nah * vorn; o[:, 0] = -sx * .003 * ecke; out['ernst'] = o
        return out
    def morphs(s, v, f, nn):
        p = (v - s.K) / s.k; basis = v + s.schliessen(p) * s.k; n0 = flaechennormalen(basis, f); out = {}
        for nm, o in s.morphfelder(p).items():
            o = (o * s.k).astype(np.float32); out[nm] = (o, flaechennormalen(basis + o, f) - n0)
        return out

    # ---------- Haare ----------
    def haarlinie(s, P, yf=.108, z0=.012, yb=-.112, spitz=0.):
        """>0 heisst: hier wachsen Haare"""
        x, y, z = np.abs(P[..., 0]), P[..., 1], P[..., 2]
        vorn = y - (yf - 1.9 * np.maximum(x - .040, 0) ** 1.35 + spitz * ss(.075, .03, np.abs(x - .055)) * .03)
        unten = np.where(z > -.030, -.018, -.018 + (yb + .018) * ss(-.030, -.075, z))
        seite = np.minimum(z0 - z + .35 * np.maximum(y - .03, 0), y - unten)
        return np.maximum(np.minimum(vorn, .30 - z), seite)
    def bartmaske(s, p, voll=1.):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]
        yl = np.interp(z, [-.01, .02, .06, .095, .13], [.01, -.012, -.050, -.078, -.076]).astype(np.float32)
        L = np.minimum(yl - y, z + .005); L = np.minimum(L, y + .183)
        schn = np.minimum(np.minimum(-.064 - y, y + .097), .058 - x) + .004; L = np.maximum(L, np.where(z > .07, schn, -1))
        m = ss(-.004, .010, L); lip = np.sqrt((x / (MW * 1.02)) ** 2 + ((y - s.mund(x)) / .0165) ** 2); return m * ss(.92, 1.15, lip)
    def schale(s, mask, T, basis=None):
        g = Feld.__new__(Feld); g.__dict__.update(s.sk.__dict__); g.a = ((s.sk.a if basis is None else basis) - (T * mask - .007) * s.k).astype(np.float32); return g
    def wurzeln(s, n, L, grenze=.004):
        """gleichmaessig verteilte Punkte auf der Kopfhaut innerhalb der Haarlinie"""
        i = np.arange(n * 3) + .5; ph = np.arccos(1 - 2 * i / (n * 3)); th = np.pi * (1 + 5 ** .5) * i
        d = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], -1).astype(np.float32)
        t = np.linspace(.05, .26, 90, dtype=np.float32); o = V(0, .0, -.01)
        R = o + d[:, None] * t[None, :, None]; val = s.sk.probe((R * s.k + s.K).reshape(-1, 3), .1).reshape(len(d), -1)
        j = np.argmax(val > 0, 1); p = R[np.arange(len(d)), j]; n_ = norm(p - V(0, .02, -.01))
        ok = L(p) > grenze; return p[ok], n_[ok]
    def straehnen(s, g, p, n, fluss, laenge, r0, lift, k=.006, spitze=.25, wirr=.15, kr=.0):
        for a, nn in zip(p, n):
            f = np.asarray(fluss(a), np.float32); f = f + s.r.randn(3) * wirr; f = norm(f - nn * (f @ nn))
            l = (laenge(a) if callable(laenge) else laenge) * s.r.uniform(.8, 1.2); li = (lift(a) if callable(lift) else lift) * s.r.uniform(.7, 1.3); rr = (r0(a) if callable(r0) else r0) * s.r.uniform(.85, 1.15)
            pts = []; q = a.copy(); fl = f.copy()
            for i in range(5):
                u = i / 4; e = q + nn * 0
                pts.append(e + norm(e - V(0, .02, -.01)) * li * np.sin(min(u * 1.5, 1) * np.pi / 2))
                q = q + fl * l / 4 - norm(q - V(0, .02, -.01)) * l / 4 * .16; m = norm(q - V(0, .02, -.01)); fl = norm(fl - m * (fl @ m) * .6 + np.cross(m, fl) * kr)
            W = np.array(pts) * s.k + s.K
            g.straehne(W, [rr * s.k * x for x in (1, 1.05, .95, .7, spitze)], k)
    def frisur(s):
        c = s.c; st = c['frisur']; P = s.gridP; L = None
        if st == 'scheitel':
            L = lambda p: s.haarlinie(p, .118, spitz=1.)
            g = s.schale(ss(-.004, .012, L(P)), .017)
            p, n = s.wurzeln(150, L); 
            fl = lambda a: (V(1.0 if a[0] > -.045 else -1.0, .15, -.45) if a[1] > .07 else V(0, -1, -.35))
            s.straehnen(g, p, n, fl, .075, .0125, lambda a: .014 if a[1] > .09 else .008)
        elif st == 'rest':
            L = lambda p: np.minimum(s.haarlinie(p, .30), .055 - p[..., 1])
            g = s.schale(ss(-.004, .010, L(P)), .013); p, n = s.wurzeln(120, L)
            s.straehnen(g, p, n, lambda a: V(0, -.75, -.7), .045, .0070, .012, wirr=.35)
            for x in np.linspace(-.05, .05, 7):
                q = V(x, .19 - abs(x) * .55, .01 + s.r.uniform(-.02, .02)); s.straehnen(g, [q], [norm(q - V(0, .02, -.01))], lambda a: V(.8, .1, .25), .075, .0032, .011, k=.003, spitze=.7)
        elif st == 'opa':       # Glatze vorn, langes weisses Haar steht seitlich und hinten ab
            L = lambda p: np.minimum(s.haarlinie(p, .30, z0=.020), .100 - .55 * np.maximum(p[..., 2] + .02, 0) - p[..., 1])
            g = s.schale(ss(-.004, .012, L(P)), .026); p, n = s.wurzeln(190, L)
            s.straehnen(g, p, n, lambda a: V(np.sign(a[0]) * .55, .10 if a[1] > .03 else -.55, -.75), .085, .0120, .034, wirr=.45, kr=.25, spitze=.18)
            for x in np.linspace(-.035, .035, 5):
                q = V(x, .19 - abs(x) * .55, .0); s.straehnen(g, [q], [norm(q - V(0, .02, -.01))], lambda a: V(x * 12, .5, -.5), .085, .0038, .030, k=.003, spitze=.5)
        elif st == 'kurz':
            L = lambda p: s.haarlinie(p, .100, spitz=.7)
            g = s.schale(ss(-.003, .008, L(P)) * (.45 + .55 * ss(.02, .09, P[..., 1])), .0165); p, n = s.wurzeln(330, L)
            s.straehnen(g, p, n, lambda a: V(a[0] * 2, .15, .9 if a[1] > .08 else -.2) if a[1] > .07 else V(0, -1, -.1), lambda a: .026 if a[1] > .07 else .015, lambda a: .0068 if a[1] > .07 else .0045, lambda a: .015 if a[1] > .07 else .006, k=.004, wirr=.3)
        elif st == 'wuschel':
            L = lambda p: s.haarlinie(p, .100)
            g = s.schale(ss(-.004, .012, L(P)), .022); p, n = s.wurzeln(150, L)
            s.straehnen(g, p, n, lambda a: V(a[0] * 7 + .5, -.1, 1.0) if a[1] > .10 and a[2] > -.05 else V(a[0] * 2, -.9, -.35), lambda a: .088 if a[1] > .09 else .060, .0115, lambda a: .030 if a[1] > .09 else .016, wirr=.45, spitze=.18, kr=.22)
        elif st == 'tolle':
            L = lambda p: s.haarlinie(p, .102, spitz=.5)
            T = (.35 + .65 * ss(.03, .10, P[..., 1])) * (1 + .5 * ss(.0, .09, P[..., 2]) * ss(.09, .14, P[..., 1]))
            g = s.schale(ss(-.004, .010, L(P)) * T, .023); p, n = s.wurzeln(170, L)
            s.straehnen(g, p, n, lambda a: V(.28 + a[0] * 1.5, .75, -.85) if a[1] > .085 else V(0, -.85, -.5), lambda a: .085 if a[1] > .10 else .030, lambda a: .0125 if a[1] > .09 else .0065, lambda a: .045 if a[1] > .10 and a[2] > .02 else (.026 if a[1] > .09 else .007), wirr=.14, spitze=.2)
        elif st == 'kamm':
            L = lambda p: s.haarlinie(p, .108, spitz=.6)
            g = s.schale(ss(-.004, .012, L(P)), .020); p, n = s.wurzeln(170, L)
            s.straehnen(g, p, n, lambda a: V(-.7, .25, -.55) if a[1] > .085 else V(0, -.9, -.5), lambda a: .080 if a[1] > .09 else .040, .0115, lambda a: .026 if a[1] > .10 else .010, wirr=.2, spitze=.25, kr=-.15)
        elif st == 'kappe':
            L = lambda p: np.minimum(s.haarlinie(p, .30), .050 - p[..., 1])
            g = s.schale(ss(-.004, .010, L(P)), .010 if c.get('kappe') else .006); p, n = s.wurzeln(220, L)
            s.straehnen(g, p, n, lambda a: V(0, -1, -.3), .026, .0058, .007, k=.004)
        elif st == 'kranz':
            L = lambda p: np.minimum(s.haarlinie(p, .30, z0=.022), .066 - p[..., 1])
            g = s.schale(ss(-.004, .012, L(P)), .030); p, n = s.wurzeln(230, L)
            s.straehnen(g, p, n, lambda a: V(0, -.6, -.6), .036, .0115, .030, wirr=.7, kr=.5, spitze=.4)
        if st in ('kurz', 'tolle', 'kamm', 'scheitel', 'rest', 'kappe', 'kranz', 'opa'):
            o = c['ohr']; g.a = smax(g.a, -ell(spiegel(P), (.128 * c['kb'], -.004, .004), (.030, .036 * o, .023 * o)) * s.k, .005)
        v, f, nn = g.netz(.5); h = lin(c['haar']); q = (v - s.K) / s.k
        t = .82 + .30 * rauschen(q * V(1, .5, 1), 95, 3)[:, None]; s.teil('haar', 'haar', v, f, nn, np.clip(h * t, 0, 1), {'head': np.ones(len(v))}); s.felder.append(g)
    def bart(s):
        c = s.c; T = c.get('bartdick', 1.); P = s.gridP; m = s.bartmaske(P)
        g = s.schale(m, .0175 * T * (1 + .5 * ss(-.11, -.17, P[..., 1]))); p, n = s.wurzeln(330, lambda q: np.where(q[..., 1] > -.168, s.bartmaske(q), 0) - .55, 0)
        s.straehnen(g, p, n, lambda a: V(a[0] * 9 if a[1] > -.095 and abs(a[0]) < .055 else a[0] * .8, -1 if a[1] < -.09 or abs(a[0]) > .05 else -.35, .10), lambda a: .024 if a[1] > -.10 else .012 if a[1] < -.140 else .034 * T if abs(a[0]) > .065 else .016, lambda a: .0055 if a[1] > -.10 else .0085, lambda a: .010 if a[1] > -.10 else .0165 * T, k=.0045, wirr=.22, spitze=.3)
        lim = (.0175 * T * m + .010 - .007) * s.k; unten = ss(-.135, -.155, P[..., 1]); g.a = np.where(unten > 0, np.maximum(g.a, s.sk.a - lim * unten - .05 * (1 - unten)), g.a).astype(np.float32)   # keine Zotteln unter dem Kinn
        # Mund freihalten
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; lip = (np.sqrt((x / (MW * .97)) ** 2 + ((y - s.mund(x)) / .0125) ** 2) - 1) * .0125
        g.a = np.maximum(g.a, np.where(z > .05, -lip * s.k, -1))
        v, f, nn = g.netz(.45); q = (v - s.K) / s.k; h = lin(c['bartfarbe'])
        col = np.clip(h * (.80 + .34 * rauschen(q * V(1, .45, 1), 100, 5)[:, None]), 0, 1)
        if s.name == 'lars': gr = .55 * np.exp(-((q[:, 0]) / .035) ** 2) * ss(-.12, -.16, q[:, 1]); col = col * (1 - gr[:, None]) + lin('#9a928a') * gr[:, None]
        mo = s.morphs(v, f, nn); s.teil('bart', 'haar', v + s.schliessen(q) * s.k, f, nn, col, {'head': np.ones(len(v))}, morph=mo, probe=v); s.felder.append(g)
    def brille(s):
        c = s.c; k = s.k; art = c['brille']; g = Feld(s.K + V(-.150 if not c.get('fett') else -.175, -.06, -.06) * k, s.K + V(.150 if not c.get('fett') else .175, .10, .20) * k, .0022)
        z = .100 + c['auge'] + .012; r = {'eckig': .0036, 'horn': .0050}.get(art, .0027)
        W = lambda pts: np.array(pts, np.float32) * k + s.K; t = np.linspace(0, 2 * np.pi, 25); s.glas = []
        for d in (1, -1):
            e = {'eckig': .42, 'horn': .78}.get(art, 1.); a, b = (.047, .033) if art == 'eckig' else (.045, .037) if art == 'horn' else ((.041, .040) if art == 'rund' else (.046, .043))
            cx = .0505; X = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** e * a; Y = np.sign(np.sin(t)) * np.abs(np.sin(t)) ** e * b
            Z = z - .16 * np.maximum(X * 1 + cx - .02, 0) ** 1.0 * .55
            ring = np.stack([d * (cx + X), .016 + Y, Z], -1); g.straehne(W(ring), [r * k] * 25, .001); s.glas.append((ring[:-1] * k + s.K).round(5).tolist())
            g.straehne(W([(d * (cx + a), .024, Z[0]), (d * .122 * c['kb'], .026, .060), (d * .128 * c['kb'], .022, .0), (d * .124 * c['kb'], .004, -.035)]), [r * k * 1.1] * 4, .001)
        g.straehne(W([(-.012, .022, z + .001), (0, .027, z + .004), (.012, .022, z + .001)]), [r * k] * 3, .001)
        v, f, nn = g.netz(.3); col = lin({'eckig': '#1b1a1c', 'rund': '#8b7a55', 'rund2': '#2c2f38', 'horn': '#2a1710'}[art]); s.teil('brille', 'lack', v, f, nn, np.tile(col, (len(v), 1)), {'head': np.ones(len(v))}, ao=False)
    def kopfbedeckung(s):
        P = s.gridP; k = s.k; x, y, z = P[..., 0], P[..., 1], P[..., 2]; sk = s.sk.a / k; g = s.schale(0, 0)
        if s.c.get('kappe'):
            kh = .030 if s.c.get('fett') else 0.; rand = y - (.080 + kh + .10 * -z * .35); a = sk - .020 - .010 * ss(.10, .19, y); a = smax(a, -rand, .006)
            a = smax(a, -(sk - .008), .004)
            sch = smax(ell(P, (0, .092 + kh, .145), (.098, .060, .098)), np.abs(y - (.094 + kh - 2.6 * x * x - .55 * (z - .13) - .0)) - .0045, .004); sch = np.maximum(sch, .085 - z)
            a = smin(a, sch, .006); a = smin(a, ell(P, (0, .222, -.012), (.010, .007, .010)), .004)
            for t in np.arange(6) * np.pi / 3 + .52:   # Naehte
                d = np.abs(x * np.cos(t) - (z + .012) * np.sin(t)); a = a + .0018 * np.exp(-(d / .0028) ** 2) * ss(.09, .11, y) * (z < .12)
            a = a + .0016 * np.exp(-((rand - .016) / .0025) ** 2)
            g.a = (a * k).astype(np.float32); v, f, nn = g.netz(.35); col = np.tile(lin(s.c.get('kappenfarbe', '#12a0ae')), (len(v), 1)); q = (v - s.K) / k
            s.teil('kappe', 'stoff', v, f, nn, col * (.94 + .1 * rauschen(q, 60, 2)[:, None]), {'head': np.ones(len(v))})
        else:
            c0 = (0, .078, -.012); a = ell(P, c0, (.150, .148, .178)); a = smax(a, -(y - .080 + .06 * z), .010)
            kr = smax(ell(P, (0, .083, .004), (.168, .060, .215)), np.abs(y - (.083 - .10 * z - 1.0 * x * x)) - .0055, .006); a = smin(a, kr, .010)
            for xx, h in ((0, .012), (.045, .008), (-.045, .008)):
                a = smin(a, np.maximum(ell(P, (c0[0], c0[1], c0[2]), (.150 + h * .3, .148 + h, .178 + h * .6)), np.maximum(np.abs(x - xx) - .010, .092 - y)), .008)
            a = smax(a, -ell(P, c0, (.140, .138, .166)), .003)
            g.a = (a * k).astype(np.float32); v, f, nn = g.netz(.5); s.teil('helm', 'helm', v, f, nn, np.tile(lin('#eceff2'), (len(v), 1)), {'helm': np.ones(len(v))})
        s.felder.append(g)

    # ---------- Koerper ----------
    def profil(s, mehr=0., art='hemd'):
        c = s.c; b = c['breit']; w = c['bauch']; Y = np.array([.60, .745, .80, .90, 1.00, 1.10, 1.18, 1.245, 1.285, 1.32, 1.36]) 
        X = np.array([.202, .203, .192, .169, .168, .181, .184, .158, .112, .076, .054]) * b; Z = np.array([.118, .124, .122, .115, .117, .126, .126, .112, .088, .068, .050]) * (b * .6 + .4)
        bu = np.exp(-((Y - .92) / np.where(Y < .92, .115, .20)) ** 2) if c.get('fett') else np.exp(-((Y - .90) / .13) ** 2); X = X + bu * w * .45 + mehr; Z = Z + bu * w * .62 + mehr; C = bu * w * .50 + np.where(Y > 1.2, -.008, .004)
        if art == 'jacke': X[:3] += .004
        yy = np.linspace(Y[0], Y[-1], 160); X, Z, C = [PchipInterpolator(Y, q)(yy) for q in (X, Z, C)]; X, Z, C = [gaussian_filter1d(q, 3, mode='nearest') for q in (X, Z, C)]
        return s.y(1) * yy, X, Z, C
    def rumpf(s, P, mehr=0., art='hemd'):
        Y, X, Z, C = s.profil(mehr, art); y = P[..., 1]; wx = np.interp(y, Y, X); wz = np.interp(y, Y, Z); cz = np.interp(y, Y, C)
        wx, wz, cz = [q.astype(np.float32) for q in (wx, wz, cz)]
        r = ((np.abs(P[..., 0]) / wx) ** 2.35 + (np.abs(P[..., 2] - cz) / wz) ** 2.35) ** (1 / 2.35)
        return (r - 1) * np.minimum(wx, wz) * .92
    def auf(s, th, y, mehr=0.):
        Y, X, Z, C = s.profil(mehr); return V(np.interp(y, Y, X) * np.sign(np.cos(th)) * abs(np.cos(th)) ** .85, y, np.interp(y, Y, C) + np.interp(y, Y, Z) * np.sign(np.sin(th)) * abs(np.sin(th)) ** .85)
    def koerperbox(s, y0, y1, m=.05):
        x = .30 * max(s.c['breit'], 1) + .10; z = .19 + s.c['bauch'] * 1.4; return (-x, s.y(y0), -.21 - s.c['bauch'] * .2), (x, s.y(y1), z + m * .4)
    def falten_rumpf(s, fe, amp=1., mehr=0.):
        r = s.r
        for d in (1, -1):
            for h, th0 in ((1, .55), (-1, -.55)):
                for i in range(4):     # Zug aus der Achsel
                    y0 = s.y(1.185 - .012 * i); th1 = h * (.95 + .22 * i + r.uniform(-.1, .1)); y1 = s.y(1.13 - .055 * i + r.uniform(-.02, .02))
                    pts = [s.auf(h * .28 + (th1 - h * .28) * u if d > 0 else np.pi - (h * .28 + (th1 - h * .28) * u), y0 + (y1 - y0) * u ** 1.3, mehr) for u in np.linspace(0, 1, 6)]
                    fe.falte(pts, amp * r.uniform(.005, .0085), r.uniform(.010, .014))
        for i in range(20):            # Stauchen am Bund
            th = r.uniform(0, 6.28); y = s.y(r.uniform(.765, .985)); sp = r.uniform(.35, .85); sl = r.uniform(-.045, .045)
            fe.falte([s.auf(th + sp * (u - .5) * 2, y + sl * u + .02 * np.sin(u * 3.1), mehr) for u in np.linspace(0, 1, 7)], amp * r.uniform(.004, .0088), r.uniform(.009, .015))
        for i in range(7):             # Laengszuege
            th = r.uniform(.5, 2.6) * r.choice([1, -1]); y = s.y(r.uniform(.95, 1.05)); fe.falte([s.auf(th + .25 * u * r.choice([1, -1]), y - s.y(.15) * u, mehr) for u in np.linspace(0, 1, 6)], amp * r.uniform(.003, .0055), .013)
    def aermel(s, P, L, r0, r1, a=0.):
        q = s.lokal(spiegel(P)); t = np.clip(q[..., 1] / L, 0, 1); rad = r0 + (r1 - r0) * t
        d = np.sqrt((q[..., 0]) ** 2 + (q[..., 2] * .96) ** 2) - rad; kap = np.linalg.norm(q * V(1, 1, .96) - np.stack([0 * t, np.clip(q[..., 1], 0, L), 0 * t], -1), axis=-1) - rad
        return np.where(q[..., 1] < L * .7, kap, d), q
    def falten_aermel(s, fe, L, r0, r1, n, amp=1., von=.2):
        r = s.r
        for i in range(n):
            t = von + (1 - von) * (i + r.uniform(.2, .8)) / n; t = min(t, .93); rr = r0 + (r1 - r0) * t; th = r.uniform(0, 6.28); sp = r.uniform(1.0, 2.0); sl = r.uniform(-.03, .03)
            for d in (1, -1):
                pts = [s.welt(V(np.cos(th + d * .7 + sp * u) * rr, L * t + sl * u, np.sin(th + d * .7 + sp * u) * rr)) * V(d, 1, 1) for u in np.linspace(0, 1, 6)]
                fe.falte(pts, amp * r.uniform(.0045, .0085), r.uniform(.008, .012))
    def w_rumpf(s, v, arm_r=.075, lang=False):
        y = v[:, 1]; ax = np.abs(v[:, 0]); q = s.lokal(spiegel(v)); per = np.hypot(q[:, 0], q[:, 2])
        wa = ss(-.035, .075, q[:, 1]) * ss(arm_r * 1.62, arm_r * 1.02, per); cl = ss(.055, .150, ax) * ss(s.y(1.13), s.y(1.25), y) * .85
        h = ss(s.y(.93), s.y(.84), y); c = ss(s.y(.98), s.y(1.08), y); sp = np.maximum(1 - h - c, 0); r = 1 - wa
        L = v[:, 0] > 0; w = {'hips': h * r, 'spine': sp * r}
        nk = ss(s.y(1.30), s.y(1.345), y) * .4; w['neck'] = c * r * (1 - cl) * nk; w['chest'] = c * r * (1 - cl) * (1 - nk)
        fo = ss(s.LO - .055, s.LO + .055, q[:, 1]) if lang else 0 * y
        for q_, m in (('L', L), ('R', ~L)): w['clav' + q_] = c * r * cl * m; w['arm' + q_] = wa * m * (1 - fo); w['fore' + q_] = wa * m * fo
        return w
    def hemd(s):
        c = s.c; lg = c.get('lang'); hoch = s.y(.765); L = s.LW - .010 if lg else .185 * s.y(1); r0, r1 = .060 * (.4 + .6 * c['breit']), (.050 if lg else .068) * (.4 + .6 * c['breit']); lo, hi = s.koerperbox(.74, 1.38)
        if lg: lo, hi = (lo[0] - .06, min(lo[1], s.W[1]) - .04, lo[2]), (hi[0] + .06, hi[1], hi[2])
        fe = Feld(lo, hi, .0046); P = fe.P; a = s.rumpf(P); arm, q = s.aermel(P, L, r0, r1); a = smin(a, arm, .050)
        fe.a = a.astype(np.float32); s.falten_rumpf(fe); s.falten_aermel(fe, L, r0, r1, 11 if lg else 5); s.roh = fe.a.copy()
        a = fe.a; sr = q[..., 1]; per = np.hypot(q[..., 0], q[..., 2]); 
        a = a - .0030 * np.exp(-((sr - L + .010) / .007) ** 4) * (per < .10) * (np.abs(P[..., 0]) > s.S[0]) # Saum am Aermel
        a = np.where(per < .13, smax(a, np.where(np.abs(P[..., 0]) > s.S[0] + .02, sr - L, -1), .004), a)
        a = np.where((sr > L - .035) & (np.abs(P[..., 0]) > s.S[0] + .02), smax(a, -(per - r1 + .010), .003), a)                      # hohl innen
        hem = hoch + .010 * np.cos(np.arctan2(P[..., 2], P[..., 0]) * 2); a = a - .0025 * np.exp(-((P[..., 1] - hem - .012) / .008) ** 4); a = smax(a, hem - P[..., 1], .005)
        # Kragen: Ring um den Hals
        ky = s.y(1.318); hr = .062 * (.55 + .45 * c['breit']) * s.k; oben = P[..., 1] - (ky - .16 * (P[..., 2]) + .004); a = smax(a, oben, .006)
        a = np.maximum(a, -(np.maximum(np.hypot(P[..., 0], P[..., 2] + .008) - hr - .006, s.y(1.27) - P[..., 1])))
        R = np.hypot(P[..., 0], (P[..., 2] + .004) * .97) - hr - .015; ring = np.hypot(R, (P[..., 1] - (ky - .012 - .16 * P[..., 2])) * .62) - .0088; a = smin(a, ring, .005)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.45); col = np.tile(lin(c.get('hemd', GRAU)), (len(v), 1)) * (.96 + .07 * rauschen(v, 22, 1)[:, None])
        s.teil('hemd', 'stoff', v, f, nn, col, s.w_rumpf(v, .068, lang=True) if lg else s.w_rumpf(v, r1)); s.felder.append(fe)
        # Schild
        s.schild = s.brust(s.felder[-1])
    def brust(s, fe, x=.078, y=1.165):
        x *= s.c['breit']; Y = s.y(y); zz = np.linspace(.25 + s.c['bauch'], 0, 300); 
        def z(x, y):
            a = fe.probe(np.array([[x, y, q] for q in zz], np.float32)); return float(zz[np.argmax(a < 0)])
        p = V(x, Y, z(x, Y)); dx = V(x + .02, Y, z(x + .02, Y)) - V(x - .02, Y, z(x - .02, Y)); dy = V(x, Y + .012, z(x, Y + .012)) - V(x, Y - .012, z(x, Y - .012))
        n = norm(np.cross(dx, dy)); return dict(p=[float(q) for q in p + n * .004], n=[float(q) for q in n])
    def arme(s):
        c = s.c; h = s.hs; LW = s.LW; dick = .5 + .5 * c['breit']; fe = Feld((-.075, -LW - .235, -.075), (.075, .0, .115), .0024); P = fe.P * V(1, -1, 1)   # u, s, w
        a = kegel(P, (0, .03, 0), (0, s.LO, 0), .046 * dick, .040 * dick); a = smin(a, kegel(P, (.0, s.LO, -.002), (0, s.LO + .09, 0), .041 * dick, .040 * dick), .03)
        a = smin(a, kegel(P, (0, s.LO + .08, 0), (0, LW, 0), .039 * dick, .0265 * dick), .03)
        a = smin(a, ell(P, (.004, s.LO, -.034 * dick), (.018, .024, .016)), .02)
        a = smin(a, ell(P, (.0, LW + .055 * h, .001), (.0205 * h, .060 * h, .046 * h)), .022); a = smin(a, ell(P, (-.012 * h, LW + .050 * h, .026 * h), (.016 * h, .030 * h, .020 * h)), .012)
        fi = None
        for i, (p0, p1, p2, r) in enumerate(s.fing):
            st = V(0, LW + .055 * h, p0[2] * .85) if i < 4 else V(-.004, LW + .018 * h, .016 * h)
            d = smin(kegel(P, st, p0, r * 1.05, r * 1.08), kegel(P, p0, p1, r * 1.05, r * .97), .004); d = smin(d, kegel(P, p1, p2, r * .98, r * .86), .003)
            d = smin(d, ell(P, p1, (r * 1.07, r * .9, r * 1.07)), .004); fi = d if fi is None else smin(fi, d, .0035)
        a = smin(a, fi, .010); fe.a = a.astype(np.float32)
        for i in range(4):   # Kerben: Handlinien, Knoechel
            g = s.fing[i]; m = V(1, -1, 1)
            for t in (-.004, .0, .004): fe.falte([(g[1] + V(.010 * h, t, -.006)) * m, (g[1] + V(.0115 * h, t, 0)) * m, (g[1] + V(.010 * h, t, .006)) * m], -.0012, .0022)
        fe.falte([V(-.022, -LW, -.02), V(-.026, -LW, 0), V(-.022, -LW, .02)], -.002, .004)
        v, f, nn = fe.netz(.3); L = v * V(1, -1, 1); haut = lin(c['haut']); col = np.tile(haut, (len(v), 1)); rot = haut * V(1.08, .66, .60); mk = np.zeros(len(v)); na = np.zeros(len(v))
        for i, (p0, p1, p2, r) in enumerate(s.fing):
            for p in (p0, p1): mk = np.maximum(mk, .5 * np.exp(-(np.linalg.norm(L - p - V(r * .8, 0, 0), axis=1) / (r * 1.0)) ** 2))
            mk = np.maximum(mk, .55 * np.exp(-(np.linalg.norm(L - p2, axis=1) / (r * 1.3)) ** 2))
            nd = norm(p2 - p1); c0 = p2 + V(r * .9, 0, 0) + nd * r * .05 if i < 4 else p2 + V(r * .5, 0, r * .6); na = np.maximum(na, ss(1.1, .85, np.linalg.norm((L - c0) / (r * V(.6, .85, .68)), axis=1)))
        col = col * (1 - mk[:, None]) + rot * mk[:, None]; col = col * (1 - .55 * na[:, None]) + .55 * na[:, None] * np.clip(haut * V(1.2, 1.15, 1.15), 0, 1)
        S = L[:, 1]; w = {}; fo = ss(s.LO - .05, s.LO + .05, S); ha = ss(LW - .025, LW + .022, S); w['armL'] = 1 - fo; w['foreL'] = fo * (1 - ha)
        D = np.stack([np.minimum(seg_t(L, g[0], g[1])[1], seg_t(L, g[1], g[2])[1]) for g in s.fing], 1); best = D.argmin(1); rest = ha.copy()
        for i, (p0, p1, p2, r) in enumerate(s.fing):
            t0 = (L - p0) @ norm(p1 - p0); t1 = (L - p1) @ norm(p2 - p1); m = (best == i) * (1. if i < 4 else ss(r * 2.6, r * 1.5, D[:, 4])); a0 = ss(-.008, .010, t0) * m * ha; b0 = ss(-.007, .007, t1) * a0
            w[f'f{i}aL'] = a0 - b0; w[f'f{i}bL'] = b0; rest = rest - a0
        w['handL'] = rest; W = s.welt(L); R = np.stack([s.n, -s.a, V(0, 0, 1)]); N = nn @ R
        ao = s.ao_eigen(fe, v, nn)
        weg = S < (LW - .085 if c.get('anzug') or c.get('lang') else .185 * s.y(1) - .055); f = f[~weg[f].all(1)]; u, f = np.unique(f, return_inverse=True); f = f.reshape(-1, 3); W, N, col, ao = W[u], N[u], col[u], ao[u]; w = {k_: q_[u] for k_, q_ in w.items()}   # Arm unter dem Aermel weglassen
        s.teil('armL', 'haut', W, f, N, col, w, ao=ao); s.teil('armR', 'haut', W * V(-1, 1, 1), f[:, ::-1], N * V(-1, 1, 1), col, {k.replace('L', 'R') if k.endswith('L') else k: q for k, q in w.items()}, ao=ao)
    def ao_eigen(s, fe, v, n):
        o = 0
        for i, d in enumerate((.004, .009, .018)): o = o + np.maximum(d - fe.probe(v + n * d, d), 0) / d * (.8, .6, .5)[i]
        return np.clip(1 - o * .8, .15, 1)
    def hose(s):
        c = s.c; b = c['breit']; lo, hi = s.koerperbox(.0, .90); hi = (hi[0], hi[1], hi[2]); fe = Feld((lo[0] + .06, .02, lo[2] + .02), (hi[0] - .06, s.y(.90), hi[2]), .0056); P = fe.P; Q = spiegel(P)
        kn = V(*s.J['shinL']); fu = V(*s.J['footL']); a = np.maximum(s.rumpf(P, .012 if c.get('latz') else -.008), s.y(.735) - P[..., 1]); rs = (.5 + .5 * b) * (1.18 if c.get('fett') else 1)
        bein = smin(kegel(Q, (s.hx - .006, s.hy - s.y(.045), 0), kn, .092 * rs, .073 * rs), kegel(Q, kn, fu - V(0, .035, -.008), .073 * rs, .080 * rs), .03)
        a = smin(a, bein, .035); a = smax(a, .040 - P[..., 1], .004); a = smax(a, -(np.abs(P[..., 0]) - .0035 + 1.0 * np.maximum(P[..., 1] - s.y(.70), 0)), .012)
        fe.a = a.astype(np.float32); r = s.r
        def ring(y, th, sp, sl, amp, w, d):
            t = np.clip((s.hy - y) / (s.hy - fu[1]), 0, 1); cx = s.hx + .012 * t; rr = (np.interp(y, [.05, s.y(.45), s.hy], [.080, .073, .098])) * rs
            fe.falte([V(d * (cx + rr * np.cos(th + sp * u)), y + sl * u, rr * np.sin(th + sp * u)) for u in np.linspace(0, 1, 7)], amp, w)
        for d in (1, -1):
            for i in range(6): ring(.075 + .030 * i + r.uniform(-.008, .008), r.uniform(0, 6.28), r.uniform(1.4, 2.8), r.uniform(-.03, .03), r.uniform(.006, .0115), r.uniform(.011, .016), d)   # Stauchung am Schuh
            for i in range(7): ring(s.y(.45) + r.uniform(-.09, .09), r.choice([1.57, -1.57]) + r.uniform(-1.4, .4), r.uniform(.8, 1.7), r.uniform(-.045, .045), r.uniform(.004, .0085), r.uniform(.010, .015), d)
            for i in range(4): ring(s.y(.70) - .03 * i, 2.2 - .2 * i, -1.2, .05, .0065, .013, d)
        a = fe.a; ty = s.y(.60)   # Beintasche mit Klappe
        T = kasten(Q - V(s.hx + .078 * rs, ty, .0), (0, 0, 0), (.022, .070, .062), .012) + .0; T2 = kasten(Q - V(s.hx + .082 * rs, ty + .058, .0), (0, 0, 0), (.022, .017, .066), .008)
        if not c.get('anzug'): a = smin(a, T, .008); a = smin(a, T2, .003)
        ph = np.arctan2(Q[..., 2], Q[..., 0] - s.hx); a = a + .0022 * np.exp(-(Q[..., 2] / .0035) ** 2) * (Q[..., 0] > s.hx) * (P[..., 1] < s.y(.5))
        a = a - .0025 * np.exp(-((P[..., 1] - .062) / .009) ** 4)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.45); q = np.abs(v[:, 0]); y = v[:, 1]; le = ss(s.hy + .035, s.hy - .085, y); sh = ss(kn[1] + .055, kn[1] - .055, y); L = ss(-.012, .012, v[:, 0])
        w = {'hips': 1 - le}; w.update({'legL': le * L * (1 - sh), 'shinL': le * L * sh, 'legR': le * (1 - L) * (1 - sh), 'shinR': le * (1 - L) * sh})
        col = np.tile(lin('#23262e' if c.get('anzug') else BLAU), (len(v), 1)) * (.92 + .16 * rauschen(v, 18, 4)[:, None] + .18 * (np.exp(-((y - kn[1]) / .06) ** 2) * (v[:, 2] > 0))[:, None] * (0 if c.get('anzug') else 1))
        s.teil('hose', 'stoff', v, f, nn, np.clip(col, 0, 1), w); s.felder.append(fe)
    def schuhe(s):
        fu = V(*s.J['footL']); fe = Feld((fu[0] - .09, -.004, -.13), (fu[0] + .09, .155, .25), .0042); P = fe.P - V(fu[0], 0, 0)
        a = smin(ell(P, (.004, .050, .125), (.056, .047, .075)), kegel(P, (0, .055, -.05), (.002, .062, .07), .047, .048), .03); a = smin(a, kegel(P, (0, .07, -.03), (0, .14, -.035), .050, .050), .025); a = smax(a, .018 - P[..., 1], .004)
        so = np.maximum(((np.abs(P[..., 0] - .003) / .058) ** 2.6 + (np.abs(P[..., 2] - .055) / .152) ** 2.6) ** (1 / 2.6) - 1, -9) * .055; so = smax(so, np.abs(P[..., 1] - .014) - .013, .004); a = smin(a, so, .002)
        if not s.c.get('anzug'): a = a - .003 * ss(.100, .106, P[..., 2]) * (P[..., 1] > .03)
        fe.a = a.astype(np.float32)
        for i in range(5): fe.falte([V(fu[0] + x, .098 + .012 * i * .8 - 2.5 * x * x, .070 - .020 * i) for x in (-.026, 0, .026)], .0045, .0042)
        v, f, nn = fe.netz(.4); col = np.where((v[:, 1] < .027)[:, None], lin('#15161a'), lin('#2a2523' if not s.c.get('anzug') else '#17120f')); m = V(-1, 1, 1); ao = s.ao_eigen(fe, v, nn); e = np.ones(len(v))
        s.teil('schuhL', 'leder', v, f, nn, col, {'footL': e}, ao=ao); s.teil('schuhR', 'leder', v * m, f[:, ::-1], nn * m, col, {'footR': e}, ao=ao)
    def weste(s):
        lo, hi = s.koerperbox(.70, 1.40); fe = Feld(lo, (hi[0], hi[1], hi[2] + .03), .0050); P = fe.P; Q = spiegel(P); aussen = smin(s.rumpf(P, .022), kugel(Q, s.S - V(.050, .012, 0), .082), .05)
        q = s.lokal(Q); fe.a = aussen.astype(np.float32); s.falten_rumpf(fe, .75, .022); a = fe.a
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; hem = s.y(.742)
        a = a - .003 * np.exp(-((y - hem - .014) / .010) ** 4)
        a = smax(a, hem - y, .006); a = smax(a, y - s.y(1.318) + .22 * z, .008)
        per = np.hypot(q[..., 0], q[..., 2]); a = smax(a, np.where(Q[..., 0] > .05, np.minimum(q[..., 1] + .002, .092 - per), -1), .010)
        offen = np.interp(y, [s.y(.74), s.y(1.0), s.y(1.18), s.y(1.32)], [.040, .036, .052, .082]).astype(np.float32); rand = np.abs(x) - offen
        a = np.where(z > 0, a - .0045 * np.exp(-((rand - .007) / .007) ** 4), a); a = np.where(z > .02, smax(a, -rand, .006), a)
        a = smax(a, -(s.rumpf(P, .006)), .004)
        st = np.abs(np.hypot(x, (z + .010) * .95) - (.062 * (.55 + .45 * s.c['breit']) + .030) - .25 * np.maximum(y - s.y(1.31), 0)) - .0075; st = np.maximum(st, np.abs(y - (s.y(1.335) - .20 * z)) - .034); st = np.where(z > .0, np.maximum(st, .045 - np.abs(x)), st); a = smin(a, st - .002, .012)
        for (yy, hh) in ((.86, .055),): 
            t = kasten(np.stack([Q[..., 0] - .118 * s.c['breit'], y - s.y(yy), a * 1.0], -1), (0, 0, 0), (.044, hh, .0055), .004); t2 = kasten(np.stack([Q[..., 0] - .118 * s.c['breit'], y - s.y(yy) - hh + .004, a], -1), (0, 0, 0), (.047, .013, .0095), .004); a = np.where(z > .03, np.minimum(a, np.minimum(t, t2)), a)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.45); w = s.w_rumpf(v, .070)
        col = np.tile(lin('#12305a'), (len(v), 1)) * (.94 + .10 * rauschen(v, 20, 9)[:, None]); s.teil('weste', 'stoff', v, f, nn, col, w); s.felder.append(fe); s.schild = s.brust(fe, .098, 1.150)
    def latz(s):
        # Latzhose: Bund, Latz und Traeger liegen als Schale auf dem Hemd
        c = s.c; h = s.felder[-1]; fe = Feld.__new__(Feld); fe.__dict__.update(h.__dict__); P = fe.P; x, y, z = np.abs(P[..., 0]), P[..., 1], P[..., 2]; b = c['breit']; g = s.roh
        yb, yh, xl, xs = s.y(1.165), s.y(.985), .098 * b, .086 * b
        latz = np.maximum(np.maximum(x - xl - .10 * np.maximum(yb - .02 - y, 0), y - yb), -z); bund = y - yh + .03 * (z > 0) * 0; tr = np.maximum(np.abs(x - xs - .10 * np.maximum(-z, 0)) - .019, s.y(.95) - y)
        reg = smin(np.minimum(latz, tr), bund, .012); rand = np.exp(-((reg + .008) / .0028) ** 2)
        a = g - .011 + .0022 * rand; a = smax(a, reg, .004); a = smax(a, -(g - .001), .003); a = smax(a, s.y(.790) - y, .004); a = smax(a, s.rumpf(P, .040), .004)   # nicht bis auf die Aermel
        tief = g - .011
        t = kasten(np.stack([P[..., 0], y - s.y(1.045), tief], -1), (0, 0, 0), (.062 * b, .040, .0055), .004); t2 = kasten(np.stack([P[..., 0], y - s.y(1.087), tief], -1), (0, 0, 0), (.065 * b, .008, .0085), .004); a = np.where(z > .03, np.minimum(a, np.minimum(t, t2)), a)
        t = kasten(np.stack([x - .175 * b, y - s.y(.86), tief], -1), (0, 0, 0), (.004, .05, .006), .003); a = np.where(z > .03, np.minimum(a, t), a)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.45); col = np.tile(lin(BLAU), (len(v), 1)) * (.92 + .16 * rauschen(v, 18, 4)[:, None]); s.teil('latz', 'stoff', v, f, nn, np.clip(col, 0, 1), s.w_rumpf(v, .075)); s.felder.append(fe); s.schild = s.brust(fe, .0, 1.130)
        # Knoepfe
        kn = Feld.__new__(Feld); kn.__dict__.update(fe.__dict__); kn.a = np.maximum(np.hypot(x - xs, y - yb + .020) - .0145, np.where(z > .03, np.abs(tief + .004) - .007, 1)).astype(np.float32); v, f, nn = kn.netz(.3); s.teil('knopf', 'lack', v, f, nn, np.tile(lin('#c9a24a'), (len(v), 1)), s.w_rumpf(v, .001), ao=False)
    def anzug(s):
        # weisses Hemd
        lo, hi = s.koerperbox(.90, 1.40); fe = Feld(lo, hi, .0046); P = fe.P; x, y, z = P[..., 0], P[..., 1], P[..., 2]; hr = .060 * (.55 + .45 * s.c['breit']); ky = s.y(1.345)
        a = smax(s.rumpf(P, -.010), y - s.y(1.31), .005); R = np.hypot(x, (z + .008) * .97) - hr - .010; kr = np.maximum(np.abs(R - .10 * np.maximum(ky - y, 0)) - .0042, np.abs(y - (s.y(1.322) - .22 * z)) - .026); kr = np.where(z > .02, np.maximum(kr, .012 - np.abs(x) - .55 * (y - s.y(1.30)) * -1), kr); a = smin(a, kr, .003)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.4); s.teil('hemd', 'stoff', v, f, nn, np.tile(lin('#d9dee6'), (len(v), 1)), s.w_rumpf(v, .001)); s.felder.append(fe); s.fh = fe
        # Jacke
        lo, hi = s.koerperbox(.66, 1.40); fe = Feld((lo[0] - .06, min(lo[1], s.W[1]) - .04, lo[2]), (hi[0] + .06, hi[1], hi[2] + .02), .0050); P = fe.P; x, y, z = P[..., 0], P[..., 1], P[..., 2]; L = s.LW - .012; r0, r1 = .064, .050
        a = s.rumpf(P, .014, 'jacke'); arm, q = s.aermel(P, L, r0, r1); a = smin(a, arm, .035); fe.a = a.astype(np.float32); s.falten_rumpf(fe, .55, .014); s.falten_aermel(fe, L, r0, r1, 11, .9, .12); a = fe.a; ax = np.abs(x)
        Yv = [s.y(.68), s.y(.93), s.y(.98), s.y(1.20), s.y(1.31), s.y(1.36)]; vv = np.interp(y, Yv, [.050, .0015, .004, .050, .070, .070]).astype(np.float32); rand = ax - vv
        rev = np.where((z > 0) & (y > s.y(.975)), np.exp(-(np.maximum(rand - (.022 + .030 * ss(s.y(.98), s.y(1.20), y)), 0) / .0035) ** 2) * ss(-.002, .002, rand), 0); kerbe = np.exp(-((y - s.y(1.215) - .25 * (ax - .07)) / .0035) ** 2) * (rand > .022); a = a - .0075 * rev * (1 - kerbe)
        a = np.where(z > .0, smax(a, -np.maximum(-rand * -1 * -1, 0) - rand * -0 - (rand) * 1.0, .004), a)
        a = smax(a, s.y(.675) + .25 * np.maximum(.05 - ax, 0) * (z > 0) - y, .005); a = smax(a, y - s.y(1.325) + .25 * z, .008); a = smax(a, -s.rumpf(P, .002), .003) * 1.0
        per = np.hypot(q[..., 0], q[..., 2]); am = (ax > s.S[0] + .03); a = np.where(am, smax(a, q[..., 1] - L, .004), a); a = np.where(am & (q[..., 1] > L - .03), smax(a, -(per - r1 + .008), .003), a)
        kt = (np.hypot(x - .006, y - s.y(.955)) < .0095) | (np.hypot(x - .006, y - s.y(.875)) < .0095); a = np.where((z > .05) & kt, a - .006, a)
        ta = kasten(np.stack([np.abs(x) - .105, y - s.y(.83), a], -1), (0, 0, 0), (.040, .013, .0055), .003); a = np.where(z > .02, np.minimum(a, ta), a)
        fe.a = a.astype(np.float32); v, f, nn = fe.netz(.4); w = s.w_rumpf(v, .068, lang=True); s.teil('jacke', 'stoff', v, f, nn, np.tile(lin('#2b2f3a'), (len(v), 1)) * (.95 + .08 * rauschen(v, 25, 3)[:, None]), w); s.felder.append(fe); s.schild = s.brust(fe, .115, 1.130)
        # Krawatte
        zf = lambda y: float(np.interp(y, *[np.array(t) for t in ((s.y(.9), s.y(1.0), s.y(1.1), s.y(1.2), s.y(1.29)),) ] , ) if False else s._z(s.fh, 0, y))
        g = Feld((-.05, s.y(.93), .0), (.05, s.y(1.36), .24), .0036); ys = np.linspace(s.y(.965), s.y(1.275), 9); zs = [zf(t) + .007 for t in ys]; Zf = np.interp(g.P[..., 1], ys, zs); br = np.interp(g.P[..., 1], [ys[0] - .001, ys[0] + .035, ys[4], ys[-1]], [.001, .033, .027, .015])
        a = np.maximum(np.abs(g.P[..., 0]) - br, np.abs(g.P[..., 2] - Zf + 3 * g.P[..., 0] ** 2) - .0055) ; a = np.maximum(a, np.maximum(ys[0] - g.P[..., 1], g.P[..., 1] - ys[-1])); a = smin(a, ell(g.P, (0, ys[-1] + .006, zs[-1] + .003), (.0185, .020, .013)), .003); g.a = a.astype(np.float32)
        v, f, nn = g.netz(.6); s.teil('krawatte', 'seide', v, f, nn, np.tile(lin('#1f57c9'), (len(v), 1)), s.w_rumpf(v, .001))
    def _z(s, fe, x, y):
        zz = np.linspace(.26, 0, 400); return float(zz[np.argmax(fe.probe(np.array([[x, y, q] for q in zz], np.float32)) < 0)])

    # ---------- Ausgabe ----------
    def teil(s, name, mat, v, f, n, col, w, morph=None, stoppel=None, ao=True, probe=None):
        s.teile.append(dict(name=name, mat=mat, v=v.astype(np.float32), f=np.ascontiguousarray(f).astype(np.uint32), n=n.astype(np.float32), col=np.clip(col, 0, 1), w=w, morph=morph, st=stoppel, ao=ao, probe=v if probe is None else probe))
    def bauen(s):
        s.kopf(); s.frisur()
        if s.c.get('bart'): s.bart()
        if s.c.get('brille'): s.brille()
        if s.c.get('kappe') or s.c.get('helm'): s.J['helm'] = [0, float(s.K[1] + .06 * s.k), float(s.K[2])]; s.namen = list(s.J); s.kopfbedeckung()
        s.anzug() if s.c.get('anzug') else s.hemd()
        if s.c.get('weste'): s.weste()
        if s.c.get('latz'): s.latz()
        s.arme(); s.hose(); s.schuhe(); s.schreiben()
    def schreiben(s):
        blob = bytearray(); teile = []; idx = {n: i for i, n in enumerate(s.namen)}
        def rein(a): 
            while len(blob) % 4: blob.append(0)
            o = len(blob); blob.extend(a.tobytes()); return o
        for t in s.teile:
            if t['mat'] == 'haar':       # lose Kruemel entfernen
                n_ = len(t['v']); e = np.concatenate([t['f'][:, :2], t['f'][:, 1:]]); _, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n_, n_)), directed=False); gr = np.bincount(lab); gut = gr > max(400, .02 * n_)
                innen = s.sk.probe(t['probe'], .1) < -.0045 * s.k; t['f'] = t['f'][gut[lab[t['f'][:, 0]]] & ~innen[t['f']].all(1)]
            if t['mat'] == 'haar':
                u, inv = np.unique(t['f'], return_inverse=True); t['f'] = inv.reshape(-1, 3).astype(np.uint32)
                for k in ('v', 'n', 'col', 'probe'): t[k] = t[k][u]
                t['w'] = {k: a[u] for k, a in t['w'].items()}
                if t['morph']: t['morph'] = {k: (a[u], b[u]) for k, (a, b) in t['morph'].items()}
            if t['name'] not in ('brille', 'krawatte'):      # schlankes Netz: viele Dreiecke nur dort, wo Form ist
                ziel = {'kopf': .45, 'armL': .28, 'armR': .28, 'haar': .45, 'bart': .40, 'hose': .30}.get(t['name'], .36)
                _, f2 = 0, 0; q, f2 = fast_simplification.simplify(t['probe'].copy(), t['f'].astype(np.int32), 1 - ziel, agg=4); _, i = cKDTree(t['probe']).query(q); u, inv = np.unique(i, return_inverse=True); f2 = inv[f2].astype(np.uint32)
                f2 = f2[(f2[:, 0] != f2[:, 1]) & (f2[:, 1] != f2[:, 2]) & (f2[:, 0] != f2[:, 2])]
                if t['name'] == 'kopf': s.innen = s.innen[u]
                t.update(v=t['v'][u], n=t['n'][u], col=t['col'][u], probe=t['probe'][u], f=f2, w={k: a[u] for k, a in t['w'].items()})
                if t['st'] is not None: t['st'] = t['st'][u]
                if not isinstance(t['ao'], bool): t['ao'] = t['ao'][u]
                if t['morph']: t['morph'] = {k: (a[u], b[u]) for k, (a, b) in t['morph'].items()}
            p, n = t['probe'], t['n']
            if t['ao'] is True:
                o = 0
                for d, g in ((.005, .55), (.012, .55), (.025, .5), (.05, .45)):
                    m = np.full(len(p), d, np.float32)
                    for fe in s.felder: m = np.minimum(m, fe.probe(p + n * d, .2))
                    o = o + np.maximum(d - m, 0) / d * g
                ao = np.clip(1 - .75 * o, .12, 1)
            elif t['ao'] is False: ao = np.ones(len(p))
            else: ao = t['ao']
            if t['name'] == 'kopf': ao = np.where(s.innen > .3, np.minimum(ao, .5), ao)
            W = np.zeros((len(p), len(s.namen)), np.float32)
            for k, q in t['w'].items(): W[:, idx[k]] += np.maximum(q, 0)
            i4 = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, i4, 1); w4 = w4 / np.maximum(w4.sum(1, keepdims=True), 1e-6)
            rgba = np.concatenate([np.sqrt(t['col']), ao[:, None]], 1)       # Wurzel: spart Banding, der Shader quadriert
            q = np.round(w4 * 255).astype(int); q[:, 0] += 255 - q.sum(1)
            e = dict(name=t['name'], mat=t['mat'], nv=len(p), ni=int(t['f'].size), pos=rein(t['v']), nor=rein(np.round(t['n'] * 32767).clip(-32767, 32767).astype(np.int16)), col=rein((rgba * 255).astype(np.uint8)), si=rein(i4.astype(np.uint8)), sw=rein(q.astype(np.uint8)), idx=rein(t['f']))
            if t['morph']: e['morph'] = {k: [rein(a.astype(np.float32)), rein(b.astype(np.float32))] for k, (a, b) in t['morph'].items()}
            if t['st'] is not None and t['st'].max() > 0: e['stoppel'] = rein((t['st'] * 255).astype(np.uint8))
            teile.append(e)
        elt = {'root': None, 'hips': 'root', 'spine': 'hips', 'chest': 'spine', 'neck': 'chest', 'head': 'neck', 'helm': 'head'}
        for q in 'LR':
            elt.update({'clav' + q: 'chest', 'arm' + q: 'clav' + q, 'fore' + q: 'arm' + q, 'hand' + q: 'fore' + q, 'leg' + q: 'hips', 'shin' + q: 'leg' + q, 'foot' + q: 'shin' + q})
            for i in range(5): elt[f'f{i}a{q}'] = 'hand' + q; elt[f'f{i}b{q}'] = f'f{i}a{q}'
        kn = [dict(n=n, p=elt[n], j=[round(float(x), 5) for x in s.J[n]]) for n in s.namen]
        info = dict(name=s.name, H=s.c['H'], A=float(s.A), knochen=kn, teile=teile, augen=s.augen, mund=s.mundinfo, schild=s.schild, glas=getattr(s, 'glas', None), kopf=[float(x) for x in s.K], k=s.k, brille=s.c.get('brille'), mat=dict(haut=s.c['haut']))
        open(f'{ZIEL}/{s.name}.bin', 'wb').write(blob); json.dump(info, open(f'{ZIEL}/{s.name}.json', 'w')); print(s.name, sum(t['nv'] for t in teile), 'Punkte', len(blob) >> 20, 'MB', flush=True)

if __name__ == '__main__':
    for n in sys.argv[1:] or F: Figur(n).bauen()
