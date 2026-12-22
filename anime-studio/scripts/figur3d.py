"""Prozedurale Anime-Figur (ca. 5 Koepfe hoch) mit Rig, Toon-Shader, Konturen, Blinzeln.

Beispiel:  python figur3d.py --out ./ausgabe --anim walk --step 2
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import anime_kit as ak

LOOK = dict(
    skin=((1.0, 0.87, 0.78), (0.95, 0.68, 0.64)),
    hair=((0.16, 0.24, 0.62), (0.07, 0.09, 0.34)),
    hair_hi=(0.45, 0.62, 0.95),
    iris=(0.05, 0.42, 0.80), iris_dark=(0.02, 0.10, 0.35),
    jacket=((0.93, 0.94, 0.98), (0.56, 0.62, 0.84)),
    accent=((0.90, 0.16, 0.20), (0.52, 0.05, 0.18)),
    skirt=((0.10, 0.13, 0.30), (0.04, 0.05, 0.16)),
    shoe=((0.20, 0.11, 0.09), (0.09, 0.04, 0.05)),
)

HEAD_C = Vector((0, -0.005, 1.30))
HEAD_R = Vector((0.132, 0.140, 0.165))


def head_point(d):
    """Einheitsrichtung -> Punkt auf dem Anime-Kopf (runder Schaedel, spitzes Kinn)."""
    x, y, z = d
    low = max(0.0, -z)
    narrow = 1 - 0.42 * low ** 1.6
    yy = y * HEAD_R.y
    if y < 0:
        yy *= 1 - 0.10 * low
    else:
        yy *= 1 - 0.55 * low ** 1.2          # Hinterkopf laeuft in den Nacken
    yy -= 0.062 * low ** 2.2                 # Kinn vor den Hals ziehen, sonst fehlt die Kinnlinie
    return HEAD_C + Vector((x * HEAD_R.x * narrow, yy, z * HEAD_R.z))


def sphere(fn, seg=40, rings=28):
    vs, fs = [fn((0, 0, 1))], []
    for r in range(1, rings):
        a = math.pi * r / rings
        for s in range(seg):
            b = 2 * math.pi * s / seg
            vs.append(fn((math.sin(a) * math.sin(b), -math.sin(a) * math.cos(b), math.cos(a))))
    vs.append(fn((0, 0, -1)))
    for s in range(seg):
        fs.append((0, 1 + s, 1 + (s + 1) % seg))
        L = 1 + (rings - 2) * seg
        fs.append((len(vs) - 1, L + (s + 1) % seg, L + s))
    for r in range(rings - 2):
        for s in range(seg):
            a, b = 1 + r * seg + s, 1 + r * seg + (s + 1) % seg
            fs.append((a, a + seg, b + seg, b))
    return vs, fs


class Face:
    """Setzt flache Formen (Augen, Brauen, Mund) exakt auf die Kopfoberflaeche."""
    def __init__(self, head):
        me = head.data
        self.tree = BVHTree.FromPolygons([v.co.copy() for v in me.vertices],
                                         [tuple(p.vertices) for p in me.polygons])

    def y(self, x, z, lift):
        hit, _, _, _ = self.tree.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
        return (hit.y if hit else -0.1) - lift

    def decal(self, name, outline, mat, lift, rings=5):
        """outline: Liste (x, z), konvex. Wird mit Innenringen gefuellt, damit sie sich anschmiegt."""
        n = len(outline)
        cx = sum(p[0] for p in outline) / n
        cz = sum(p[1] for p in outline) / n
        vs = [(cx, self.y(cx, cz, lift), cz)]
        fs = []
        for r in range(1, rings + 1):
            k = r / rings
            for x, z in outline:
                X, Z = cx + (x - cx) * k, cz + (z - cz) * k
                vs.append((X, self.y(X, Z, lift), Z))
        for i in range(n):
            fs.append((0, 1 + i, 1 + (i + 1) % n))
        for r in range(rings - 1):
            for i in range(n):
                a, b = 1 + r * n + i, 1 + r * n + (i + 1) % n
                fs.append((a, a + n, b + n, b))
        o = ak.mesh_object(name, vs, fs, mat)
        return o

    def stroke(self, name, pts, widths, mat, lift):
        """Tuschestrich mit variabler Breite entlang (x, z)-Punkten."""
        vs, fs = [], []
        for i, (x, z) in enumerate(pts):
            a = Vector(pts[max(i - 1, 0)])
            b = Vector(pts[min(i + 1, len(pts) - 1)])
            t = (b - a).normalized()
            nx, nz = -t.y, t.x
            for s in (-0.5, 0, 0.5):
                X, Z = x + nx * widths[i] * s, z + nz * widths[i] * s
                vs.append((X, self.y(X, Z, lift), Z))
        for i in range(len(pts) - 1):
            for j in (0, 1):
                a = i * 3 + j
                fs.append((a, a + 1, a + 4, a + 3))
        return ak.mesh_object(name, vs, fs, mat)


def ellipse(cx, cz, rx, rz, n=28, square=1.0):
    r = []
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        r.append((cx + rx * math.copysign(abs(c) ** square, c), cz + rz * math.copysign(abs(s) ** square, s)))
    return r


def bones():
    b = {
        'root': ((0, 0, 0), (0, 0.15, 0), None),
        'hips': ((0, 0, 0.74), (0, 0, 0.82), 'root'),
        'spine': ((0, 0, 0.82), (0, 0, 0.94), 'hips'),
        'chest': ((0, 0, 0.94), (0, 0, 1.07), 'spine'),
        'neck': ((0, 0.01, 1.07), (0, 0.005, 1.15), 'chest'),
        'head': ((0, 0.005, 1.15), (0, 0, 1.46), 'neck'),
        'hair_back': ((0, 0.12, 1.30), (0, 0.15, 1.02), 'head'),
    }
    for s, g in (('L', 1), ('R', -1)):
        b[f'upper_arm.{s}'] = ((g * 0.105, 0, 1.045), (g * 0.150, 0.005, 0.86), 'chest')
        b[f'forearm.{s}'] = ((g * 0.150, 0.005, 0.86), (g * 0.180, -0.005, 0.69), f'upper_arm.{s}')
        b[f'hand.{s}'] = ((g * 0.180, -0.005, 0.69), (g * 0.190, -0.01, 0.61), f'forearm.{s}')
        b[f'thigh.{s}'] = ((g * 0.058, 0, 0.73), (g * 0.058, -0.008, 0.405), 'hips')
        b[f'shin.{s}'] = ((g * 0.058, -0.008, 0.405), (g * 0.058, 0.0, 0.075), f'thigh.{s}')
        b[f'foot.{s}'] = ((g * 0.058, 0.0, 0.075), (g * 0.058, -0.10, 0.02), f'shin.{s}')
    return b


def build(look=LOOK, outline=0.0032):
    M = lambda n, k, **kw: ak.toon_material(n, *look[k], **kw)
    skin = M('Haut', 'skin', threshold=0.32)
    hair = M('Haar', 'hair', threshold=0.36, highlight=(look['hair_hi'], 0.80))
    jacket, accent, skirt, shoe = M('Jacke', 'jacket'), M('Akzent', 'accent'), M('Rock', 'skirt'), M('Schuh', 'shoe')
    white, ink = ak.flat_material('Weiss', (1, 1, 1)), ak.flat_material('Tusche', (0.05, 0.025, 0.05))
    iris, dark = ak.flat_material('Iris', look['iris']), ak.flat_material('IrisDunkel', look['iris_dark'])
    mouth = ak.flat_material('Mund', (0.55, 0.10, 0.13))
    line = ak.flat_material('Hautlinie', (0.70, 0.28, 0.27))

    B = bones()
    rig = ak.build_armature('Rig', B)
    P = {k: (Vector(v[0]), Vector(v[1])) for k, v in B.items()}
    solid = lambda bone: (lambda co: {bone: 1})
    parts = []

    # Kopf
    head = ak.mesh_object('Kopf', *sphere(head_point), skin)
    ak.sphere_normals(head, HEAD_C, HEAD_R, 0.9)
    face = Face(head)
    neck = ak.mesh_object('Hals', *ak.tube([(0, .012, 1.05), (0, .010, 1.12), (0, .005, 1.19)], [.036, .031, .032], 16), skin)

    # Augen: gross, tief sitzend (Augenlinie unter Kopfmitte)
    eyes = []
    for g in (1, -1):
        cx, cz = g * 0.054, 1.268
        n = lambda t: f'{t}.{"L" if g > 0 else "R"}'
        eyes += [
            face.decal(n('Augenweiss'), ellipse(cx, cz, .031, .036, square=.85), white, .0012),
            face.decal(n('IrisD'), ellipse(cx - g * .002, cz - .001, .0225, .0335), dark, .0020),
            face.decal(n('IrisH'), ellipse(cx - g * .002, cz - .012, .0175, .0195), iris, .0027),
            face.decal(n('Pupille'), ellipse(cx - g * .002, cz + .001, .0085, .0135), ink, .0034),
            face.decal(n('Glanz1'), ellipse(cx + .008, cz + .015, .0078, .0092, 16), white, .0042),
            face.decal(n('Glanz2'), ellipse(cx - .009, cz - .017, .0036, .0042, 12), white, .0042),
        ]
        lash = [(cx + g * (-.033 + .072 * i / 12), cz + .014 + .029 * math.sin(math.pi * min(1, .12 + .80 * i / 12))) for i in range(13)]
        lash[-1] = (lash[-1][0], lash[-1][1] - .001)
        eyes.append(face.stroke(n('Wimper'), lash, [.004 + .0085 * math.sin(math.pi * (.10 + .75 * i / 12)) for i in range(13)], ink, .0048))
        low = [(cx + g * (-.006 + .030 * i / 6), cz - .037 + .007 * (i / 6) ** 2) for i in range(7)]
        eyes.append(face.stroke(n('Unterlid'), low, [.0008, .0018, .0024, .0026, .0024, .0018, .0008], line, .0030))
        shut = cz - .022
        for o in eyes[-8:]:
            is_line = 'Wimper' in o.name
            hi = 'Glanz' in o.name
            def shape(co, is_line=is_line, hi=hi, cx=cx):
                bow = -.010 * (1 - ((co.x - cx) / .036) ** 2)
                if is_line:                 # Wimper klappt herunter und wird zum Bogen
                    mid = cz + .014 + .029 * math.sin(math.pi * min(1, .12 + .80 * (g * (co.x - cx) + .033) / .072))
                    z = shut + bow + (co.z - mid) * .55
                    return Vector((co.x, face.y(co.x, z, .0048), z))
                z = shut + bow + (co.z - cz) * .02
                y = face.y(co.x, z, -.004)  # Augenteile verschwinden hinter der Haut
                return Vector((co.x, y, z))
            ak.shape_key(o, 'blink', shape)
        brow = [(cx + g * (-.026 + .054 * i / 8), cz + .066 + .008 * math.sin(math.pi * i / 8 * .9)) for i in range(9)]
        parts.append((face.stroke(n('Braue'), brow, [.002, .0040, .0050, .0052, .0050, .0044, .0036, .0026, .001], dark, .003), 'head', False))
    m = face.decal('Mund', ellipse(0, 1.183, .0125, .0030, 20), mouth, .0016, 3)
    ak.shape_key(m, 'open', lambda co: Vector((co.x * 1.15, face.y(co.x * 1.15, 1.180 + (co.z - 1.183) * 4.0, .0016), 1.180 + (co.z - 1.183) * 4.0)))
    nose = face.stroke('Nase', [(.0015, 1.2165), (.0035, 1.2125), (.0005, 1.2110)], [.001, .0026, .001], line, .0016)
    parts += [(o, 'head', False) for o in eyes + [m, nose]] + [(head, 'head', True), (neck, 'neck', True)]

    # Haare: Kappe + einzelne Straehnen
    def cap(d):
        x, y, z = d
        p = HEAD_C + Vector((x * HEAD_R.x * 1.13, y * HEAD_R.y * 1.15 + .008, z * HEAD_R.z * 1.13 + .004))
        front = max(0.0, -y)
        floor = 1.225 + .165 * min(1.0, front * 1.9)
        if p.z < floor:
            p = Vector((p.x * .985, p.y * .985 + front * .03, floor + (p.z - floor) * .06))
        return p
    hp = [sphere(cap, 40, 28)]
    top = HEAD_C + Vector((0, -.02, HEAD_R.z * 1.10))
    F = -HEAD_R.y
    def lock(tx, tz, w, ty=None, bulge=1.0, root=None, n=11):
        """Pony-Straehne vom Scheitel zur Spitze (tx, tz), liegt vor der Stirn."""
        ty = ty if ty is not None else F * 1.12 * math.sqrt(max(.12, 1 - (tx / .165) ** 2))
        r = Vector(root) if root else top + Vector((tx * .30, 0, 0))
        c1 = r + Vector((tx * .60, F * .75 * bulge, .014 - abs(tx) * .50))
        c2 = Vector((tx * 1.12, ty * 1.10 - .004, tz + .085))
        path = ak.bezier(r, c1, c2, (tx, ty, tz), n)
        rad = [w * (math.sin(math.pi * min(1, .28 + .72 * (i / (n - 1)))) ** .75 if i < n - 1 else .02) + .0006 for i in range(n)]
        return ak.tube(path, rad, 10, .34, side=None)
    for tx, tz, w in ((-.098, 1.255, .026), (-.066, 1.292, .029), (-.030, 1.283, .030), (.006, 1.300, .026),
                      (.036, 1.286, .030), (.070, 1.294, .029), (.100, 1.252, .026)):
        hp.append(lock(tx, tz, w))
    for g in (1, -1):                        # lange Seitenstraehnen rahmen das Gesicht
        hp.append(ak.tube(ak.bezier((g * .085, -.075, 1.42), (g * .165, -.115, 1.36), (g * .142, -.110, 1.20), (g * .122, -.088, 1.085), 12),
                          [.016, .024, .027, .028, .028, .027, .025, .022, .018, .013, .007, .0008], 10, .5))
    ahoge = ak.tube(ak.bezier((0, .0, 1.475), (.005, -.02, 1.55), (.05, -.05, 1.57), (.075, -.045, 1.525), 9), [.007, .008, .009, .009, .008, .007, .005, .003, .0005], 8, .5)
    hp.append(ahoge)
    parts.append((ak.mesh_object('Haare', *ak.merge_parts(hp), hair), 'head', True))
    back = []
    for i in range(9):
        a = math.radians(-78 + 156 * i / 8)
        sx, cy = math.sin(a), math.cos(a)
        ln = 1.00 + .035 * (i % 2) + .05 * abs(sx)
        back.append(ak.tube(ak.bezier((sx * .10, .03 + cy * .10, 1.40), (sx * .165, .02 + cy * .165, 1.32),
                                      (sx * .150, .02 + cy * .150, 1.16), (sx * .135, .03 + cy * .150, ln), 12),
                            [.030, .038, .042, .043, .043, .041, .038, .034, .028, .020, .011, .0008], 10, .6))
    hb = ak.mesh_object('Hinterhaar', *ak.merge_parts(back), hair)
    parts.append((hb, 'HB', True))
    for o in (hb, bpy.data.objects['Haare']):
        o.visible_shadow = False             # Haarschatten wuerde das halbe Gesicht verdunkeln

    # Rumpf, Rock, Kragen
    def lathe(prof, seg=32):
        """prof: (z, rx, ry[, y]) von unten nach oben."""
        vs, fs = [], []
        for r in prof:
            z, rx, ry = r[:3]
            y0 = r[3] if len(r) > 3 else 0
            for s in range(seg):
                a = 2 * math.pi * s / seg
                vs.append((rx * math.sin(a), y0 - ry * math.cos(a), z))
        for i in range(len(prof) - 1):
            for s in range(seg):
                a, b = i * seg + s, i * seg + (s + 1) % seg
                fs.append((a, b, b + seg, a + seg))
        return vs, fs
    torso = ak.mesh_object('Jacke', *lathe([(.755, .083, .062), (.80, .076, .058), (.84, .072, .055), (.89, .076, .058), (.95, .088, .068, -.004),
                                            (1.00, .097, .070, -.003), (1.04, .100, .062), (1.065, .080, .052), (1.082, .046, .042, .006)]), jacket)
    parts.append((torso, 'T', True))
    pleats = 24
    vs, fs = [], []
    sk = ((.825, .078, 0), (.79, .092, .001), (.74, .115, .004), (.68, .138, .007), (.615, .160, .010))
    for z, r, d in sk:
        for s in range(pleats * 2):
            a = math.pi * s / pleats
            rr = r + (d if s % 2 else -d)
            vs.append((rr * math.sin(a), -rr * .86 * math.cos(a), z))
    n = pleats * 2
    for i in range(len(sk) - 1):
        for s in range(n):
            fs.append((i * n + s, i * n + (s + 1) % n, (i + 1) * n + (s + 1) % n, (i + 1) * n + s))
    parts.append((ak.mesh_object('Rock', vs, fs, skirt, smooth=False), 'S', True))
    tie = ak.merge_parts([ak.tube([(0, -.058, 1.068), (0, -.076, 1.045), (0, -.083, 1.02)], [.010, .013, .010], 10, .7)] +
                         [ak.tube([(0, -.079, 1.045), (g * .024, -.086, 1.052), (g * .052, -.080, 1.040)], [.006, .017, .013], 10, .5, side=(0, 0, 1)) for g in (1, -1)] +
                         [ak.tube([(g * .004, -.080, 1.035), (g * .018, -.087, 1.000), (g * .028, -.084, .965)], [.006, .011, .009], 8, .4, side=(1, 0, 0)) for g in (1, -1)])
    parts.append((ak.mesh_object('Schleife', *tie, accent), 'chest', True))

    def along(chain, n):
        pts = []
        for a, b in chain:
            pts += [a.lerp(b, i / n) for i in range(n)]
        return pts + [chain[-1][1]]
    def lerp_r(r, n):
        out = []
        for i in range(n):
            x = i / (n - 1) * (len(r) - 1)
            j = min(int(x), len(r) - 2)
            out.append(r[j] + (r[j + 1] - r[j]) * (x - j))
        return out
    for s in 'LR':
        g = 1 if s == 'L' else -1
        ua, fa, ha = P[f'upper_arm.{s}'], P[f'forearm.{s}'], P[f'hand.{s}']
        arm = along([ua, fa], 7)
        arm[0] = arm[0] + Vector((-g * .022, 0, .006))
        w = ak.chain_weights([(f'upper_arm.{s}', *ua), (f'forearm.{s}', *fa)], .035)
        parts.append((ak.mesh_object(f'Aermel.{s}', *ak.tube(arm, lerp_r([.030, .038, .035, .031, .030, .031, .034], len(arm)), 16), jacket), w, True))
        d = (ha[1] - ha[0])
        palm = ak.tube([ha[0] - d * .25, ha[0] + d * .15, ha[0] + d * .55, ha[0] + d * .95, ha[0] + d * 1.18], [.015, .019, .022, .016, .005], 12, .60, side=(0, 1, 0))
        th = ak.tube([ha[0] + d * .20 + Vector((0, -.012, 0)), ha[0] + d * .5 + Vector((-g * .006, -.027, 0)), ha[0] + d * .78 + Vector((-g * .006, -.029, 0))], [.009, .008, .004], 8)
        parts.append((ak.mesh_object(f'Hand.{s}', *ak.merge_parts([palm, th]), skin), f'hand.{s}', True))
        tl, sl, ft = P[f'thigh.{s}'], P[f'shin.{s}'], P[f'foot.{s}']
        leg = along([tl, sl], 9)
        w = ak.chain_weights([(f'thigh.{s}', *tl), (f'shin.{s}', *sl)], .04)
        up = [p for p in leg if p.z > .30]
        dn = [p for p in leg if p.z < .345]
        up[-1] = Vector((up[-1].x, up[-1].y, .300))
        parts.append((ak.mesh_object(f'Bein.{s}', *ak.tube(up, lerp_r([.056, .058, .053, .045, .040, .041], len(up)), 18), skin), w, True))
        parts.append((ak.mesh_object(f'Socke.{s}', *ak.tube(dn, lerp_r([.0435, .044, .038, .031, .029], len(dn)), 18), skirt), w, True))
        x = ft[0].x
        sh = ak.tube([(x, .048, .034), (x, .036, .036), (x, .0, .040), (x, -.045, .031), (x, -.085, .026), (x, -.108, .021)], [.012, .030, .036, .033, .027, .010], 16, 1.0, side=(1, 0, 0))
        sh = ([Vector((v.x, v.y, max(v.z, .002))) for v in map(Vector, sh[0])], sh[1])
        parts.append((ak.mesh_object(f'Schuh.{s}', *sh, shoe), f'foot.{s}', True))

    torso_w = ak.chain_weights([('hips', *P['hips']), ('spine', *P['spine']), ('chest', *P['chest'])], .05)
    hair_w = lambda co: {'head': min(1, max(0, (co.z - 1.10) / .20)), 'hair_back': 1 - min(1, max(0, (co.z - 1.10) / .20))}
    def skirt_w(co):
        k = min(1, max(0, (.80 - co.z) / .20)) * .55     # Rock folgt den Beinen nur teilweise
        side = min(1, max(0, .5 + co.x / .10))
        return {'hips': 1 - k, 'thigh.L': k * side, 'thigh.R': k * (1 - side)}
    objs = {}
    for o, w, line_on in parts:
        w = {'T': torso_w, 'HB': hair_w, 'S': skirt_w}.get(w, w) if isinstance(w, str) else w
        if line_on:
            ak.add_outline(o, outline * (.7 if 'Hand' in o.name or o.name == 'Schleife' else 1))
        ak.bind(o, rig, solid(w) if isinstance(w, str) else w)
        objs[o.name] = o
    return rig, objs, eyes


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--out', default='./ausgabe')
    a.add_argument('--anim', choices=['still', 'walk'], default='still')
    a.add_argument('--step', type=int, default=2)
    a.add_argument('--res', type=int, nargs=2, default=(720, 900))
    a.add_argument('--samples', type=int, default=16)
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    a = a.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    s = ak.new_scene(res=a.res, samples=a.samples)
    rig, objs, eyes = build()
    ground = ak.mesh_object('Boden', [(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [(0, 1, 2, 3)],
                            ak.toon_material('Boden', (.70, .86, .72), (.45, .66, .62)))
    ak.add_sun((52, 0, -34))
    if a.anim == 'still':
        for name, loc, tgt, lens in (('vorne', (0, -5, .95), (0, 0, .77), 85), ('dreiviertel', (2.6, -4.2, 1.05), (0, 0, .77), 85),
                                     ('gesicht', (.55, -2.4, 1.32), (0, 0, 1.29), 110), ('seite', (5, 0, .95), (0, 0, .77), 85)):
            ak.add_camera(loc, tgt, lens)
            s.render.filepath = os.path.abspath(os.path.join(a.out, name + '.png'))
            bpy.ops.render.render(write_still=True)
    else:
        ak.add_camera((3.3, -3.9, 1.0), (0, 0, .77), 85)
        ak.walk(rig, step=a.step)
        ak.blink(eyes, 13)
        fr = os.path.abspath(os.path.join(a.out, 'frames'))
        ak.render_frames(fr, hold=a.step)
        ak.contact_sheet(fr, os.path.join(a.out, 'uebersicht.png'), 6, 300)
        ak.make_mp4(fr, os.path.join(a.out, 'walk.mp4'), s.render.fps, loops=4)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(a.out, 'figur3d.blend')))


if __name__ == '__main__':
    main()
