"""Blitzkrieger: Anime-Schwertkaempfer mit Katana, Umhang und Blitzkraeften.

Grundkoerper, Gesicht und Haare: VRoid-Beispielmodell "HairSample_Male" von pixiv, Lizenz CC0 (steht in der Datei).
Alles andere (Toon-Look, Umhang, Gurt, Schienen, Stiefel, Schwert, Pose, Blitze, Himmel) baut dieses Skript.

Beispiel:  python blitzkrieger.py --out ./ausgabe --bild held
           python blitzkrieger.py --out ./ausgabe --bild vorne dreiviertel hinten gesicht --blend
Eigenes Modell:  --basis mein_modell.vrm   (aus VRoid Studio, VRM 0.x)
"""
import argparse
import math
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Euler, Quaternion, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
import anime_kit as ak
import effekte as fx
import vrm_figur as vf
from vrm_figur import B

BASIS = 'https://raw.githubusercontent.com/madjin/vrm-samples/e16eb187100149a315ad92c3c9968f1d5baa6c7d/vroid/beta/HairSample_Male.vrm'
SONNE = (52, 0, -34)
LOOK = dict(
    cloak=((.18, .23, .50), (.09, .10, .28)), lining=((.10, .62, .82), (.05, .33, .60)),
    gold=((1.0, .80, .26), (.82, .46, .16)), leather=((.17, .16, .23), (.08, .07, .13)),
    steel=((.92, .96, 1.0), (.48, .58, .80)), stone=((.27, .28, .47), (.13, .12, .28)),
)
LICHT = Euler([math.radians(a) for a in SONNE]).to_matrix() @ Vector((0, 0, 1))      # Richtung zur Sonne


def sword(origin, axis, edge, M):
    """Katana entlang axis (Klinge), Schneide zeigt nach edge. Gibt Teile und Klingenspitze."""
    a, e = Vector(axis).normalized(), Vector(edge)
    e = (e - a * e.dot(a)).normalized()
    s = a.cross(e)
    at = lambda l, b=0, c=0: origin + a * l + e * b + s * c
    grip = ak.mesh_object('Griff', *ak.tube([at(-.135), at(-.13), at(-.06), at(.02), at(.072)], [.010, .0145, .0135, .0135, .0145], 12, .75, side=e), M['boots'])
    wrap = ak.mesh_object('Griffband', *ak.merge_parts([ak.tube([at(-.112 + .026 * i), at(-.104 + .026 * i)], [.0158, .0158], 10, .78, side=e) for i in range(8)]
                          + [ak.tube([at(-.146), at(-.130)], [.0145, .0165], 12, .8, side=e), ak.tube([at(.072), at(.082)], [.040, .040], 20, .82, side=e)]), M['gold'])
    n, vs, fs, mi = 26, [], [], []
    L = .88
    curve = lambda l: -.045 * (l / L) ** 2                 # Klinge biegt sich zum Ruecken
    for i in range(n + 1):
        u = i / n
        l = L * u
        w = .041 * (1 - .22 * u) * (1 if u < .93 else max(.02, 1 - ((u - .93) / .07) ** 1.6))
        back = curve(l) - .5 * .041 * (1 - .22 * u)
        for b, c in ((back, 0), (back + w * .55, .0048), (back + w, 0), (back + w * .55, -.0048)):
            vs.append(at(.082 + l, b, c * (1 if u < .98 else .2)))
    for i in range(n):
        for k in range(4):
            q = i * 4
            fs.append((q + k, q + (k + 1) % 4, q + 4 + (k + 1) % 4, q + 4 + k)); mi.append(1 if k in (1, 2) else 0)
    fs += [(0, 1, 2, 3), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]
    blade = ak.mesh_object('Klinge', vs, fs, M['steel'], smooth=False)
    blade.data.materials.append(M['edge'])
    for p, k in zip(blade.data.polygons, mi + [0, 0]):
        p.material_index = k
    pts = [at(.09 + L * i / 8 * .985, curve(L * i / 8)) for i in range(9)]
    return [grip, wrap, blade], pts


def lathe(prof, seg=48):
    """prof: (z, rx, ry, y0)"""
    vs, fs = [], []
    for z, rx, ry, y0 in prof:
        for s in range(seg):
            a = 2 * math.pi * s / seg
            vs.append((rx * math.sin(a), y0 - ry * math.cos(a), z))
    for i in range(len(prof) - 1):
        for s in range(seg):
            a, b = i * seg + s, i * seg + (s + 1) % seg
            fs.append((a, b, b + seg, a + seg))
    return vs, fs


def hull(tree, axis, pts, pad, seg=28, reach=.13):
    """Enge Huelle um ein Koerperteil: Punkte der Achse -> Ringe, die der Kleidung mit Abstand pad folgen."""
    axis = Vector(axis).normalized()
    u = axis.orthogonal().normalized()
    v = axis.cross(u)
    rings = []
    for c, extra in pts:
        c = Vector(c)
        r = []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            d = u * math.cos(a) + v * math.sin(a)
            h = tree.ray_cast(c + d * reach, -d, reach)[0]
            r.append((h - c).length if h else .04)
        m = max(r)
        rings.append((c, [max(.55 * x + .45 * m, x) + pad + extra for x in r]))
    vs, fs = [], []
    for c, r in rings:
        for k in range(seg):
            a = 2 * math.pi * k / seg
            rr = (r[k - 1] + 2 * r[k] + r[(k + 1) % seg]) / 4
            vs.append(c + (u * math.cos(a) + v * math.sin(a)) * rr)
    for i in range(len(rings) - 1):
        for k in range(seg):
            a, b = i * seg + k, i * seg + (k + 1) % seg
            fs.append((a, b, b + seg, a + seg))
    return vs, fs


CLOAK = [  # z, rx, ry, y0, halber Oeffnungswinkel vorn
    (.960, .170, .149, -.004, .62), (.93, .180, .159, -.004, .64), (.85, .206, .184, 0, .72), (.70, .240, .216, .006, .92),
    (.52, .264, .244, .014, 1.10), (.36, .286, .268, .022, 1.25)]


def cloak_mesh(M, side):
    """Ein Mantelschoss (side 1 = links): vorn offen, hinten Schlitz, aussen Stoff, innen Futter, Rand gold, Falten nach unten staerker."""
    R, N = 30, 52
    def row(z):
        for a, b in zip(CLOAK, CLOAK[1:]):
            if z >= b[0]:
                k = (a[0] - z) / (a[0] - b[0])
                return [p + (q - p) * k for p, q in zip(a[1:], b[1:])]
        return CLOAK[-1][1:]
    def grid(inset):
        r = []
        for i in range(R + 1):
            t = i / R
            for j in range(N + 1):
                a0 = j / N
                z = .960 - .600 * t
                rx, ry, y0, op = row(z)
                a = op + (math.pi - .22 * max(0, t - .12) - op) * a0
                f = 1 + t ** 1.2 * (.095 * math.sin(a * 10 + 1.2 * math.sin(a * 2 + side)) + .045 * math.sin(a * 4 + side))
                zz = z + .045 * t * math.cos(a)                     # hinten laenger
                r.append((side * (rx * f - inset) * math.sin(a), y0 - (ry * f - inset) * math.cos(a), zz))
        return r
    vs, W = grid(0) + grid(.007), N + 1
    off = (R + 1) * W
    fs, mi = [], []
    for i in range(R):
        for j in range(N):
            a = i * W + j
            edge = 1 if j < 2 or j >= N - 2 or i >= R - 1 else 0
            fs.append((a, a + 1, a + W + 1, a + W)); mi.append(edge)
            fs.append((off + a, off + a + W, off + a + W + 1, off + a + 1)); mi.append(edge or 2)
        for j in (0, N):
            a = i * W + j
            fs.append((a, a + W, off + a + W, off + a)); mi.append(1)
    for j in range(N):
        for i in (0, R):
            a = i * W + j
            fs.append((a, a + 1, off + a + 1, off + a)); mi.append(1)
    o = ak.mesh_object('Umhang.' + ('L' if side > 0 else 'R'), vs, fs, M['cloak'])
    o.data.materials.append(M['gold'])
    o.data.materials.append(M['lining'])
    for p, k in zip(o.data.polygons, mi):
        p.material_index = k
    return o


def basis(path):
    if path:
        return path
    ziel = os.path.join(os.path.expanduser('~'), '.cache', 'anime-studio', 'HairSample_Male.vrm')
    if not os.path.exists(ziel):
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        urllib.request.urlretrieve(BASIS, ziel + '.teil')
        os.replace(ziel + '.teil', ziel)
    return ziel


def build(path=None, look=LOOK, outline=.0024):
    fig = vf.Figur(basis(path))
    rig, body, face = fig.rig, fig.meshes['Body'], fig.face
    hair = next(o for k, o in fig.meshes.items() if k.startswith('Hair'))
    H = {k: rig.data.bones[B(k)].head_local.copy() for k in vf.KURZ if B(k) in rig.data.bones}
    ramp = lambda x, a, b: min(1, max(0, (x - a) / (b - a)))
    for v in body.data.vertices:
        g = 1 if v.co.x > 0 else -1
        s = 'L' if g > 0 else 'R'
        if .105 < v.co.z < .52 and abs(v.co.x) < .3:       # Hosenbein in den Stiefel stecken
            a, b = H[f'shin.{s}'], H[f'foot.{s}']
            c = b.lerp(a, (v.co.z - b.z) / (a.z - b.z)) + Vector((0, .012, 0))
            k = 1 - (.36 + .14 * ramp(v.co.z, .34, .17)) * ramp(v.co.z, .56, .43)
            v.co.x, v.co.y = c.x + (v.co.x - c.x) * k, c.y + (v.co.y - c.y) * k
        elif .78 < v.co.z < 1.10 and abs(v.co.x) < .3:     # Guertel schnuert den Hoodie
            k = 1 - .16 * min(ramp(v.co.z, .78, .83), ramp(v.co.z, 1.10, .97))
            v.co.x, v.co.y = v.co.x * k, -.004 + (v.co.y + .004) * k
        elif abs(v.co.x) > .38 and abs(v.co.x) < .598:     # Aermel unter der Armschiene
            k = 1 - .30 * ramp(abs(v.co.x), .38, .43)
            v.co.y, v.co.z = -.012 + (v.co.y + .012) * k, 1.390 + (v.co.z - 1.390) * k
    tree = BVHTree.FromPolygons([v.co for v in body.data.vertices], [tuple(p.vertices) for p in body.data.polygons])
    M = {k: ak.toon_material(k, *look[k]) for k in look}
    def glow(name, c, k):
        m = ak.flat_material(name, c)
        next(n for n in m.node_tree.nodes if n.type == 'EMISSION').inputs[1].default_value = k
        return m
    M['edge'], M['glow'] = glow('Schneide', (.62, .96, 1.0), 1.5), glow('Leuchtband', (.35, .90, 1.0), 2.0)
    M['boots'] = M['leather']

    # ---- Materialien des Grundmodells in den Zeichentrick-Look bringen
    for m in fig.materialien():
        n = m.name
        if 'Iris' in n:
            vf.toon(m, None, lit=False, strength=1.15, verlauf=[(0, (.02, .03, .14)), (.10, (.04, .20, .55)), (.32, (.12, .70, .98)), (.75, (.75, 1, 1))])
        elif 'Highlight' in n or 'EyeWhite' in n or 'Mouth' in n or 'EyeExtra' in n:
            vf.toon(m, None, lit=False)
        elif 'Eyelash' in n or 'Eyeline' in n or 'Brow' in n:
            vf.toon(m, None, lit=False, tint=(.10, .10, .24))
        elif 'Face_00_SKIN' in n:
            vf.toon(m, (.96, .74, .74), threshold=.12, sonne=LICHT, kugel='kugel')
        elif 'SKIN' in n:
            vf.toon(m, (.96, .74, .74), threshold=.25)
        elif 'HAIR' in n:
            vf.toon(m, (.52, .50, .78), threshold=.10, sonne=LICHT, spitze=((.16, .80, 1.0), 1.4, .30),
                    verlauf=[(0, (.05, .05, .15)), (.010, (.10, .12, .32)), (.024, (.17, .21, .50)), (.055, (.46, .62, 1.0))])
        elif 'Tops' in n:
            vf.toon(m, (.60, .66, .90), threshold=.30)
        elif 'Bottoms' in n:
            vf.toon(m, (.50, .46, .70), threshold=.30, verlauf=[(0, (.07, .07, .14)), (.03, (.17, .18, .31)), (.12, (.30, .33, .52))])
        elif 'Shoes' in n:
            vf.toon(m, (.55, .50, .70), threshold=.30, verlauf=[(0, (.06, .05, .11)), (.05, (.20, .19, .28)), (.3, (.42, .42, .56))])
    C = H['head'] + Vector((0, -.012, .105))
    fig.gesicht_ruhig(C, (.095, .12, .14), .92)

    # ---- Haare: aufgeladen, Spitzen heben sich
    uv, w = hair.data.uv_layers.active.data, [1.0] * len(hair.data.vertices)
    for l in hair.data.loops:
        w[l.vertex_index] = uv[l.index].uv.y
    for v in hair.data.vertices:
        d = v.co - C
        k = max(0, 1 - w[v.index]) ** 1.3
        front = min(1, max(0, (-.045 - d.y) / .05)) * min(1, max(0, 1 - (d.z - .06) / .05))   # Pony ruhiger lassen
        out = Vector((d.x, d.y * .9, 0)).normalized()
        zack = .75 + .5 * math.sin(v.co.x * 60 + v.co.y * 47)
        v.co += (out * .042 + Vector((0, .010, .012))) * k * zack * (1 - .85 * front)

    # Zusatzstraehnen am Scheitel: wild nach oben und hinten, mit derselben UV-Richtung wie das Modell
    S, rnd = [], random.Random(12)
    top = Vector((0, .010, C.z + .115))
    for az, el, ln, wd in ((-62, 40, .13, .046), (-28, 58, .13, .050), (20, 62, .14, .050), (60, 42, .13, .046), (100, 46, .15, .052), (150, 62, .17, .056),
                           (205, 60, .17, .056), (258, 46, .15, .052), (120, 26, .16, .054), (165, 34, .18, .058), (212, 30, .18, .058), (244, 22, .16, .054), (180, 8, .15, .052)):
        a_, e_ = math.radians(az), math.radians(el)
        d = Vector((math.sin(a_) * math.cos(e_), -math.cos(a_) * math.cos(e_), math.sin(e_)))
        o = C + Vector((d.x * .078, d.y * .092 + .008, d.z * .100))
        ln *= rnd.uniform(.72, 1.28)
        back = Vector((d.x * .55 + .42, .95, .22 + .25 * d.z))                # Wind von der Schwertseite
        flow = (back - d * back.dot(d) * .75 + d * .42).normalized()       # liegt an, Spitze steht ab
        tip = o + flow * ln + d * ln * .30 + Vector((rnd.uniform(-.015, .015), 0, rnd.uniform(0, .02)))
        n = 12
        path = ak.bezier(o - flow * .03 - d * .01, o + d * .030 + flow * ln * .15, o + flow * ln * .66 + d * .026, tip, n)
        rad = [wd * (.62 + .38 * math.sin(math.pi * min(1, i / (n - 1) * 1.6))) * (1 - (i / (n - 1)) ** 1.9) + .0004 for i in range(n)]
        S.append(ak.tube(path, rad, 10, .30, side=flow.cross(d)))
    extra = ak.mesh_object('Zusatzhaar', *ak.merge_parts(S), hair.data.materials[0])
    lay = extra.data.uv_layers.new(name=hair.data.uv_layers.active.name)
    for l in extra.data.loops:
        lay.data[l.index].uv = (.12 + .16 * (l.vertex_index % 10) / 10, 1 - (l.vertex_index % 120) // 10 / 11)
    extra.visible_shadow = False

    # ---- Zusatzknochen fuer den Umhang
    bones = {'coat.B1': ((0, .17, .95), (0, .21, .68), B('hips')), 'coat.B2': ((0, .21, .68), (0, .27, .37), 'coat.B1')}
    for s, g in (('L', 1), ('R', -1)):
        bones[f'coat.{s}1'] = ((g * .20, 0, .95), (g * .25, 0, .68), B('hips'))
        bones[f'coat.{s}2'] = ((g * .25, 0, .68), (g * .31, 0, .37), f'coat.{s}1')
    vf.neue_knochen(rig, bones)
    parts = []
    add = lambda o, w, ln=True: parts.append((o, w, ln))

    def coat_w(co):
        a = abs(math.degrees(math.atan2(co.x, -co.y)))
        q = min(1, max(0, (a - 85) / 80)); q = q * q * (3 - 2 * q)
        lo = min(1, max(0, (.76 - co.z) / .16)); lo = lo * lo * (3 - 2 * lo)
        k = min(1, max(0, (.955 - co.z) / .08))
        s = 'L' if co.x > 0 else 'R'
        r = {B('hips'): 1 - k}
        for b, v in ((f'coat.{s}', 1 - q), ('coat.B', q)):
            r[b + '1'], r[b + '2'] = k * v * (1 - lo), k * v * lo
        return r
    add(extra, B('head'))
    for side in (1, -1):
        add(cloak_mesh(M, side), coat_w)

    # ---- Guertel, Schnalle, Scheide
    belt = lambda z0, z1, k: lathe([(z0, .173 + k, .152 + k, -.004), (z0 + .004, .178 + k, .157 + k, -.004), (z1 - .004, .178 + k, .157 + k, -.004), (z1, .173 + k, .152 + k, -.004)])
    add(ak.mesh_object('Guertel', *belt(.925, .980, 0), M['leather']), B('hips'))
    add(ak.mesh_object('Guertelnaht', *ak.merge_parts([belt(.938, .943, .0015), belt(.971, .976, .0015)]), M['gold']), B('hips'), False)
    add(ak.mesh_object('Schnalle', *ak.merge_parts([ak.tube([(0, -.152, .9525), (0, -.169, .9525)], [.046, .042], 4, .80, side=(1, 0, 1))]), M['gold'], smooth=False), B('hips'))
    add(ak.mesh_object('Schnallenkern', *ak.tube([(0, -.156, .9525), (0, -.1735, .9525)], [.021, .017], 4, .80, side=(1, 0, 1)), M['glow'], smooth=False), B('hips'), False)
    sc = ak.bezier((.195, -.185, 1.005), (.215, .10, .965), (.265, .40, .880), (.275, .74, .730), 18)
    add(ak.mesh_object('Scheide', *ak.tube(sc, [.0225] * 17 + [.016], 14, .62, side=(0, 0, 1)), M['leather']), B('hips'))
    ring = lambda i, f: ak.tube([sc[i], sc[i].lerp(sc[i + 1], f)], [.0262, .0262], 14, .66, side=(0, 0, 1))
    add(ak.mesh_object('Scheidenringe', *ak.merge_parts([ring(0, .45), ring(4, .30), ring(7, .30), ring(16, .95)]), M['gold']), B('hips'))

    # ---- Arm- und Beinschienen
    for s, g in (('L', 1), ('R', -1)):
        fa, ha = H[f'forearm.{s}'], H[f'hand.{s}']
        p = lambda x: Vector((g * x, -.010, 1.386))
        xs = (.428, .432, .470, .510, .550, .576, .580)
        add(ak.mesh_object(f'Armschiene.{s}', *hull(tree, (1, 0, 0), [(p(x), 0 if 0 < i < 6 else -.012) for i, x in enumerate(xs)], .005), M['leather']), B(f'forearm.{s}'))
        band = lambda a, b, k: hull(tree, (1, 0, 0), [(p(a), -.004), (p(a + .002), k), (p(b - .002), k), (p(b), -.004)], .008)
        add(ak.mesh_object(f'Armringe.{s}', *ak.merge_parts([band(.426, .442, 0), band(.566, .582, 0)]), M['gold']), B(f'forearm.{s}'))
        add(ak.mesh_object(f'Armlicht.{s}', *ak.merge_parts([band(.488, .494, .001), band(.512, .518, .001)]), M['glow']), B(f'forearm.{s}'), False)
        # nur Flaechen dieses Beins, sonst misst der Strahl innen das andere Bein mit
        bein = BVHTree.FromPolygons([v.co for v in body.data.vertices], [tuple(q_.vertices) for q_ in body.data.polygons if q_.center.x * g > 0 and q_.center.z < .60])
        a, b = H[f'shin.{s}'], H[f'foot.{s}']
        q = lambda z: b.lerp(a, (z - b.z) / (a.z - b.z))
        zs = (.445, .441, .40, .34, .28, .22, .16, .125, .121)
        add(ak.mesh_object(f'Stiefel.{s}', *hull(bein, (0, 0, 1), [(q(z), 0 if 0 < i < 8 else -.012) for i, z in enumerate(zs)], .004), M['leather']), B(f'shin.{s}'))
        band = lambda z0, z1, k: hull(bein, (0, 0, 1), [(q(z0), -.004), (q(z0 + .003), k), (q(z1 - .003), k), (q(z1), -.004)], .008)
        add(ak.mesh_object(f'Stiefelringe.{s}', *ak.merge_parts([band(.424, .447, .001), band(.250, .264, 0), band(.150, .164, 0)]), M['gold']), B(f'shin.{s}'))

    # ---- Leuchtendes Blitzzeichen auf Brust und Ruecken (liegt auf dem Stoff)
    kd = KDTree(len(body.data.vertices))
    for v in body.data.vertices:
        kd.insert(v.co, v.index)
    kd.balance()
    def stoff_w(co):
        i = kd.find(co)[1]
        return {body.vertex_groups[g.group].name: g.weight for g in body.data.vertices[i].groups}
    def emblem(name, cx, cz, k, back, mat, lift):
        vs, fs = [], []
        sgn = -1 if back else 1
        def on(x, z):
            h = tree.ray_cast(Vector((x, sgn * -.5, z)), Vector((0, sgn, 0)))[0]
            return Vector((x, (h.y if h else 0) - sgn * lift, z))
        poly = [(.30, .50), (-.26, -.06), (-.02, -.06), (-.30, -.50), (.28, .10), (.04, .10)]   # klassischer Zackenblitz
        tri = [(0, 1, 2), (0, 2, 5), (5, 2, 4), (2, 3, 4)]
        n = 10
        for t in tri:
            A, B_, C_ = (Vector(poly[i]) for i in t)
            idx = {}
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    q = A + (B_ - A) * i / n + (C_ - A) * j / n
                    idx[i, j] = len(vs)
                    vs.append(on(cx + q.x * k * sgn, cz + q.y * k))
            for i in range(n):
                for j in range(n - i):
                    fs.append((idx[i, j], idx[i + 1, j], idx[i, j + 1]))
                    if j < n - i - 1:
                        fs.append((idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]))
        o = ak.mesh_object(name, vs, fs, mat)
        add(o, stoff_w, False)
    emblem('Emblem', 0, 1.085, .150, False, M['cloak'], .004)
    emblem('Rueckenemblem', 0, 1.18, .24, True, M['glow'], .005)

    # ---- Katana
    grip = Vector((-.668, -.030, 1.3745))
    sw, blade = sword(grip, (-.10, -1, 0), (-1, 0, 0), M)
    for o in sw:
        add(o, B('hand.R'))

    objs = {}
    for o, w_, ln in parts:
        if ln:
            thin = any(t in o.name for t in ('Klinge', 'Griff', 'ringe', 'Schnalle'))
            ak.add_outline(o, outline * (.6 if thin else 1), (.04, .03, .10))
        ak.bind(o, rig, (lambda co, b=w_: {b: 1}) if isinstance(w_, str) else w_)
        objs[o.name] = o
    for o, d in ((body, outline), (hair, outline * .8)):
        ak.add_outline(o, d, (.04, .03, .10))
    # Kontur im Gesicht nur an der Haut, nicht an Wimpern und Augen
    skin = {i for i, m in enumerate(face.data.materials) if 'Face_00_SKIN' in m.name}
    g = face.vertex_groups.new(name='Kontur')
    g.add(sorted({i for p in face.data.polygons if p.material_index in skin for i in p.vertices}), 1, 'REPLACE')
    mod = ak.add_outline(face, outline * .8)
    mod.vertex_group, mod.thickness_vertex_group = 'Kontur', 0
    hair.visible_shadow = False
    info = dict(blade=blade, palm=H['hand.L'] + Vector((.085, 0, -.075)), M=M, objs=objs)
    return fig, info


# ---------------------------------------------------------------- Posen

def fuss(p, s, yaw, pitch=0):
    p.world(f'foot.{s}', Quaternion((0, 0, 1), math.radians(yaw)) @ Quaternion((1, 0, 0), math.radians(pitch)))


def pose_ruhig(fig):
    p = vf.Poser(fig.rig)
    p.move('hips', (0, 0, -.012))
    p.turn('chest', x=-2); p.turn('head', x=2)
    for s, g in (('L', 1), ('R', -1)):
        p.aim(f'thigh.{s}', (g * .16, 0, -1)); p.aim(f'shin.{s}', (g * .09, .03, -1)); fuss(p, s, g * 14)
        p.turn(f'shoulder.{s}', y=g * 6)
        p.aim(f'upper_arm.{s}', (g * .52, .04, -.86)); p.aim(f'forearm.{s}', (g * .34, -.22, -.92))
    p.aim('hand.R', (-.25, -.12, -.95), (0, -1, 0), (-.15, -.92, -.10))
    p.aim('hand.L', (.20, -.10, -.97), (0, -1, 0), (0, -1, 0))
    vf.faust(p, 'R')
    vf.faust(p, 'L', .28, .3)
    fig.gesichtslicht(p, LICHT)
    fig.ausdruck(Fun=.25)
    return p


def pose_held(fig):
    """Tiefer Stand, Schwert zum Himmel, linke Hand vorn mit Blitz."""
    p = vf.Poser(fig.rig)
    p.move('hips', (0, .02, -.150))
    p.turn('hips', x=6, z=-22)
    p.turn('spine', x=4, z=4)
    p.turn('chest', x=2, y=-4, z=8)
    p.turn('upper_chest', y=-3, z=4)
    p.turn('neck', x=-3, z=4)
    p.turn('head', x=1, y=6, z=8)
    p.reach('thigh.L', 'shin.L', (.27, -.33, .121), (.40, -1, .1)); fuss(p, 'L', 18)
    p.reach('thigh.R', 'shin.R', (-.29, .33, .121), (-.80, -.7, .1)); fuss(p, 'R', -52)
    p.turn('shoulder.R', y=18, z=-4)
    p.aim('upper_arm.R', (-.93, -.16, .20))
    p.aim('forearm.R', (-.22, -.42, .88))
    p.aim('hand.R', (.40, -.74, .42), (0, -1, 0), (-.60, -.02, .80))
    vf.faust(p, 'R')
    p.turn('shoulder.L', y=4, z=-12)
    p.aim('upper_arm.L', (.66, -.58, -.46))
    p.aim('forearm.L', (.40, -.88, .22))
    p.aim('hand.L', (.36, -.70, .62), (0, -1, 0), (-.86, -.10, .48))
    vf.faust(p, 'L', .24, .1)
    p.aim('coat.B1', (.22, .72, -.60)); p.aim('coat.B2', (.46, .80, -.22))
    p.aim('coat.L1', (.74, .22, -.60)); p.aim('coat.L2', (.88, .36, -.18))
    p.aim('coat.R1', (-.70, .42, -.62)); p.aim('coat.R2', (-.62, .66, -.46))
    fig.gesichtslicht(p, LICHT)
    fig.ausdruck(Angry=.85, E=.18)
    return p


# ---------------------------------------------------------------- Licht, Himmel, Kraefte

def rim(mats, color=(.35, .88, 1.0), side=(1, .35, .25), width=.30):
    """Farbige Lichtkante im Blitzlicht: nur am Rand und nur auf der angeleuchteten Seite."""
    for m in mats:
        t = m.node_tree
        em = next((n for n in t.nodes if n.type == 'EMISSION'), None)
        if not em or not em.inputs[0].links:
            continue
        def N(kind, **k):
            n = t.nodes.new(kind)
            for a, b in k.items():
                setattr(n, a, b)
            return n
        lw, geo, dot = N('ShaderNodeLayerWeight'), N('ShaderNodeNewGeometry'), N('ShaderNodeVectorMath', operation='DOT_PRODUCT')
        lw.inputs[0].default_value = .5
        t.links.new(geo.outputs['Normal'], dot.inputs[0])
        dot.inputs[1].default_value = Vector(side).normalized()
        a, b, c = N('ShaderNodeMath', operation='GREATER_THAN'), N('ShaderNodeMath', operation='GREATER_THAN'), N('ShaderNodeMath', operation='MULTIPLY')
        t.links.new(lw.outputs['Facing'], a.inputs[0]); a.inputs[1].default_value = 1 - width
        t.links.new(dot.outputs['Value'], b.inputs[0]); b.inputs[1].default_value = .35
        t.links.new(a.outputs[0], c.inputs[0]); t.links.new(b.outputs[0], c.inputs[1])
        mix = N('ShaderNodeMix', data_type='RGBA')
        t.links.new(c.outputs[0], mix.inputs[0])
        t.links.new(em.inputs[0].links[0].from_socket, mix.inputs[6])
        mix.inputs[7].default_value = ak.lin(color)
        t.links.new(mix.outputs[2], em.inputs[0])


def follow(obj, rig, bone):
    """In Ruhepose gebautes Objekt haengt am Knochen, als waere es mitgeskinnt."""
    c = obj.constraints.new('ARMATURE')
    t = c.targets.new()
    t.target, t.subtarget, t.weight = rig, bone, 1.0
    return obj


def posed(p, bone, co):
    """Wo ein Punkt aus der Ruhepose liegt, wenn er am Knochen haengt."""
    return p.P[bone] + p.D[bone] @ (Vector(co) - p.B[bone].head_local)


def himmel(center, size=9):
    """Gewitterhimmel in gemalten Stufen: heller Schein hinter der Figur, Wolkenkanten aus Rauschen."""
    m = bpy.data.materials.new('Himmel')
    t = m.node_tree
    t.nodes.clear()
    N, L = t.nodes.new, t.links.new
    tc, noise, ln, mp = N('ShaderNodeTexCoord'), N('ShaderNodeTexNoise'), N('ShaderNodeVectorMath'), N('ShaderNodeMapping')
    ln.operation = 'LENGTH'
    mp.inputs['Scale'].default_value = (1.0, 1, 2.6)
    noise.inputs['Scale'].default_value, noise.inputs['Detail'].default_value, noise.inputs['Roughness'].default_value = .42, 4, .48
    L(tc.outputs['Object'], ln.inputs[0]); L(tc.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], noise.inputs[0])
    a, b, c = (N('ShaderNodeMath') for _ in range(3))
    a.operation, b.operation, c.operation = 'MULTIPLY', 'MULTIPLY_ADD', 'ADD'
    L(ln.outputs['Value'], a.inputs[0]); a.inputs[1].default_value = .175
    L(noise.outputs[0], b.inputs[0]); b.inputs[1].default_value, b.inputs[2].default_value = .85, -.425
    L(a.outputs[0], c.inputs[0]); L(b.outputs[0], c.inputs[1])
    rp = N('ShaderNodeValToRGB')
    e = rp.color_ramp.elements
    stops = [(.0, (.50, .66, .98)), (.12, (.36, .47, .86)), (.23, (.26, .33, .70)), (.35, (.19, .23, .55)), (.48, (.14, .16, .42)), (.62, (.10, .11, .31))]
    e[0].position, e[0].color = stops[0][0], ak.lin(stops[0][1])
    e[1].position, e[1].color = stops[-1][0], ak.lin(stops[-1][1])
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        e.new(p1 - .012).color = ak.lin(c0)
        if p1 != stops[-1][0]:
            e.new(p1).color = ak.lin(c1)
    em, o = N('ShaderNodeEmission'), N('ShaderNodeOutputMaterial')
    L(c.outputs[0], rp.inputs[0]); L(rp.outputs[0], em.inputs[0]); L(em.outputs[0], o.inputs[0])
    ob = ak.mesh_object('Himmel', [(-size, 0, -size), (size, 0, -size), (size, 0, size), (-size, 0, size)], [(0, 1, 2, 3)], m)
    ob.location = center
    ob.visible_shadow = False
    return ob


def steine(M, n=34, seed=3):
    """Schwebende Brocken: zeigen, wie viel Kraft in der Luft liegt."""
    import bmesh
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(.95, 2.1)
        if abs(math.sin(a) * d) < .6:
            continue
        r = rnd.choice((.015, .02, .03, .045, .06)) * rnd.uniform(.8, 1.2)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        for v in bm.verts:
            v.co *= rnd.uniform(.65, 1.2)
        me = bpy.data.meshes.new('Stein')
        bm.to_mesh(me); bm.free()
        o = ak.link(bpy.data.objects.new('Stein', me))
        me.materials.append(M['stone'])
        o.location = (math.sin(a) * d, math.cos(a) * d * .8, rnd.uniform(.05, 1.5) * (1 if r < .04 else .55))
        o.rotation_euler = [rnd.uniform(0, 6) for _ in range(3)]
        ak.add_outline(o, .0022)


def funken(M, zentren, n=60, seed=8):
    rnd = random.Random(seed)
    vs, fs = [], []
    for i in range(n):
        c, s = rnd.choice(zentren)
        p = Vector(c) + Vector([rnd.gauss(0, s) for _ in range(3)])
        r, l = rnd.uniform(.0025, .006), rnd.uniform(1, 3.2)
        k = len(vs)
        d = (p - Vector(c)).normalized() * r * l
        q = d.cross(Vector((0, 1, 0))).normalized() * r
        vs += [p + d, p + q, p - d, p - q]
        fs.append((k, k + 1, k + 2, k + 3))
    o = ak.mesh_object('Funken', vs, fs, M['glow'])
    o.visible_shadow = False
    return o


def kraefte(fig, p, info):
    """Blitze an Klinge, Hand, Koerper, Boden und der Einschlag. Alles im Raum der Pose."""
    L, M = fx.lightning, info['M']
    kl = [posed(p, B('hand.R'), q) for q in info['blade']]
    hand = posed(p, B('hand.L'), info['palm'])
    L(kl[0], kl[-1], bolts=1, points=32, thickness=.0036, jag=.34, branch1=.8, seed=11, name='KlingenBlitz')
    L(kl[-1] + Vector((.25, 1.2, 2.4)), kl[-1], bolts=2, points=128, thickness=.022, jag=.085, branch1=.5, seed=77, name='Einschlag')
    rnd = random.Random(4)
    zufall = lambda: Vector([rnd.gauss(0, 1) for _ in range(3)]).normalized()
    for i in range(8):
        L(hand + zufall() * .045, hand + zufall() * rnd.uniform(.12, .20), bolts=1, points=16, thickness=.0045, jag=.22, branch1=.7, seed=20 + i, name=f'HandBlitz{i}')
    kern = ak.mesh_object('Kern', *ak.tube([hand + Vector((0, 0, z * .034)) for z in (-.6, -.5, -.2, .2, .5, .6)], [.002, .013, .020, .020, .013, .002], 16), M['kern'])
    kern.visible_shadow = False
    for i, (a, b) in enumerate((((.30, -.38, .10), (.50, -.52, .52)), ((.62, -.10, .02), (.30, -.30, .30)), ((-.70, .10, .02), (-.36, .20, .42)),
                                ((-.20, -.42, .02), (.12, -.50, .10)), ((-.62, .45, .02), (-1.15, .10, .05)), ((.70, .20, .02), (1.2, -.10, .16)))):
        L(a, b, bolts=1, points=32, thickness=.0062, jag=.17, branch1=.8, seed=60 + i, name=f'BodenBlitz{i}')
    for i, (x, y, z) in enumerate(((2.45, 5.2, 5.2),)):
        L((x, y, z), (x + rnd.uniform(-.5, .5), y, -.1), bolts=1, points=128, thickness=.020, jag=.09, seed=40 + i, name=f'Fernblitz{i}')
    funken(M, [(hand, .16), (kl[-1], .22), (kl[4], .20), ((0, 0, .5), .55)], 110)


def schleife(rig, n=24, step=2):
    """Endlosschleife auf Zweiern: Umhang weht, Steine schweben; die Blitze wechseln von selbst."""
    s = bpy.context.scene
    s.frame_start, s.frame_end = 1, n
    ruhe = {b: rig.pose.bones[b].rotation_quaternion.copy() for b in (x.name for x in rig.pose.bones) if b.startswith('coat')}
    steine_ = [o for o in bpy.data.objects if o.name.startswith('Stein')]
    hoehe = [o.location.z for o in steine_]
    for f in range(1, n + 2, step):
        t = 2 * math.pi * (f - 1) / n
        for i, (b, q) in enumerate(ruhe.items()):
            tief = 1.0 if b.endswith('2') else .45                      # Saum schwingt staerker und spaeter
            ak.pose_rot(rig, b, (0, 0, 0))
            rig.pose.bones[b].rotation_quaternion = q @ Quaternion((1, 0, 0), math.radians(9 * tief * math.sin(t - 1.1 * tief - i * .5))) @ Quaternion((0, 0, 1), math.radians(5 * tief * math.sin(t - i)))
            rig.pose.bones[b].keyframe_insert('rotation_quaternion', frame=f)
        for i, (o, z) in enumerate(zip(steine_, hoehe)):
            o.location.z = z + .022 * math.sin(t + i * 1.7)
            o.keyframe_insert('location', index=2, frame=f)
    ak.set_interpolation(rig, 'CONSTANT')
    for o in steine_:
        ak.set_interpolation(o, 'CONSTANT')


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--out', default='./ausgabe')
    a.add_argument('--basis', help='eigenes VRM-Modell statt des CC0-Beispiels')
    a.add_argument('--bild', nargs='+', default=['held'], choices=['vorne', 'dreiviertel', 'seite', 'hinten', 'gesicht', 'haende', 'held', 'heldnah', 'heldhand'])
    a.add_argument('--res', type=int, nargs=2, default=(1080, 1440))
    a.add_argument('--samples', type=int, default=32)
    a.add_argument('--schleife', nargs=2, type=int, metavar=('VON', 'BIS'), help='Bilder VON..BIS der Endlosschleife (1-24) rendern, z. B. verteilt auf mehrere Prozesse')
    a.add_argument('--blend', action='store_true')
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    a = a.parse_args(argv)
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    held = any(b.startswith('held') for b in a.bild)
    s = ak.new_scene(res=a.res, samples=a.samples, world=(.08, .08, .26) if held else (.80, .86, .95))
    fig, info = build(a.basis)
    M = info['M']
    M['kern'] = ak.flat_material('Kernlicht', (.85, 1, 1))
    next(n for n in M['kern'].node_tree.nodes if n.type == 'EMISSION').inputs[1].default_value = 3
    ak.add_sun(SONNE)
    ak.mesh_object('Boden', [(-12, -12, 0), (12, -12, 0), (12, 12 if not held else 5.4, 0), (-12, 12 if not held else 5.4, 0)], [(0, 1, 2, 3)],
                   ak.toon_material('Boden', *(((.16, .17, .42), (.08, .07, .24)) if held else ((.70, .76, .88), (.52, .57, .76)))))
    if held:
        p = pose_held(fig)
        bpy.context.view_layer.update()
        rim([m for m in bpy.data.materials if any(k in m.name for k in ('HAIR', 'CLOTH', 'cloak', 'leather', 'gold', 'stone', 'lining'))])
        kraefte(fig, p, info)
        himmel((0, 5.5, 1.7))
        steine(M)
        fx.bloom(.65, .5, 1.15)
        schleife(fig.rig)
    else:
        pose_ruhig(fig)
    hr = fig.rig.pose.bones[B('hand.R')]
    bpy.context.view_layer.update()
    hp = hr.matrix.translation
    V = dict(vorne=((0, -7, 1.05), (0, 0, .93), 95), dreiviertel=((3.4, -6.0, 1.35), (0, 0, .93), 95), seite=((7, 0, 1.0), (0, .1, .93), 95), hinten=((-2.2, 6.6, 1.4), (0, 0, .93), 95),
             gesicht=((.55, -3.0, 1.74), (0, 0, 1.66), 165), haende=(hp + Vector((-.6, -1.3, .25)), hp + Vector((0, -.05, -.06)), 110),
             held=((.60, -4.9, .36), (-.17, 0, 1.08), 66), heldhand=(hp + Vector((.15, -1.4, -.25)), hp + Vector((0, -.05, .05)), 110),
             heldnah=((.45, -3.4, 1.15), (-.10, -.05, 1.52), 100))
    s.frame_set(3)
    if a.schleife:
        ak.add_camera(*V[a.bild[0]])
        for f in range(a.schleife[0], a.schleife[1] + 1):
            if f % 2:                                        # auf Zweiern: gerade Bilder sind Kopien
                s.frame_set(f)
                s.render.filepath = os.path.join(out, f'{f // 2 + 1:04d}.png')
                bpy.ops.render.render(write_still=True)
        return
    for b in a.bild:
        ak.add_camera(*V[b])
        s.render.filepath = os.path.join(out, b + '.png')
        bpy.ops.render.render(write_still=True)
    if a.blend:
        s.render.filepath = '//render/'
        bpy.ops.file.pack_all()
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'blitzkrieger.blend'), compress=True)


if __name__ == '__main__':
    main()
