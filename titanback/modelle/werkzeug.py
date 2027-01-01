"""Baukasten fuer TITANBACK-Figuren (Blender 5.3, python -m bpy).

Gebaut wird direkt in Roblox-Koordinaten: x = rechts der Figur, y = oben, Blick nach -z, 1 Einheit = 1 Stud.
Jede Figur besteht aus Teilen (Gelenken). Farbe steckt in den Ecken, also braucht nichts eine Textur.
"""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree


def hexf(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def misch(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def lin(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def _gegen(teil):
    for a, b in (("Right", "Left"), ("Left", "Right")):
        if teil.startswith(a):
            return b + teil[len(a):]
    return teil[:-1] + {"R": "L", "L": "R"}[teil[-1]] if teil[-1] in "RL" and teil[:3] in ("arm", "bei", "flu") else teil


class Figur:
    def __init__(self, name):
        self.name = name
        self.teile = {}  # teil -> Liste (verts, faces, farben, kante?)
        self.saat = random.Random(name)

    # ---- Ablage ----
    def _ab(self, teil, bm, farbe, art, spiegel, licht, metall=False, rand=None):
        """art: "hart" (glatt bis 50 Grad), "weich" (fast alles glatt), "flach" (jede Flaeche kantig). rand = Farbe gebrochener Kanten."""
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        kante = bm.faces.layers.int.get("kante")
        v = [x.co.copy() for x in bm.verts]
        for i, x in enumerate(bm.verts):
            x.index = i
        f = [([x.index for x in fl.verts], kante and fl[kante] or 0) for fl in bm.faces]
        bm.free()
        c = hexf(farbe) if isinstance(farbe, str) else farbe
        merk = (art or "hart", hexf(rand) if rand else None)
        endung = "_licht" if licht else "_metall" if metall else ""
        self.teile.setdefault(teil + endung, []).append((v, f, c, merk))
        if spiegel:
            sv = [Vector((-p.x, p.y, p.z)) for p in v]
            sf = [(list(reversed(i)), k) for i, k in f]
            if isinstance(c, tuple) and len(c) == 4:
                c = (c[0], c[1], Vector((-c[2].x, c[2].y, c[2].z)), Vector((-c[3].x, c[3].y, c[3].z)))
            self.teile.setdefault(_gegen(teil) + endung, []).append((sv, sf, c, merk))

    @staticmethod
    def _kanten(bm, breite, stufen=1, winkel=0.45):
        if breite <= 0:
            return
        lay = bm.faces.layers.int.new("kante")
        e = [x for x in bm.edges if len(x.link_faces) == 2 and x.calc_face_angle(0) > winkel]
        r = bmesh.ops.bevel(bm, geom=e, offset=breite, segments=stufen, profile=0.6, affect="EDGES", clamp_overlap=True)
        for fl in r["faces"]:
            fl[lay] = 1

    @staticmethod
    def _setz(bm, pos, dreh):
        m = Matrix.Translation(Vector(pos)) @ Euler([math.radians(a) for a in dreh], "YXZ").to_matrix().to_4x4()
        bmesh.ops.transform(bm, matrix=m, verts=bm.verts)

    # ---- Formen ----
    def kasten(self, teil, pos, gr, farbe, fase=0.06, dreh=(0, 0, 0), oben=(1, 1), schub=(0, 0), stufen=1, spiegel=False, licht=False, metall=False, rand=None, roh=0.0):
        """Quader mit gebrochenen Kanten. oben = Skalierung der Oberseite, schub = Versatz der Oberseite, roh = Zufall (Stein)."""
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts:
            hoch = v.co.y > 0
            v.co.x *= gr[0] * (oben[0] if hoch else 1)
            v.co.z *= gr[2] * (oben[1] if hoch else 1)
            v.co.y *= gr[1]
            if hoch:
                v.co.x += schub[0]
                v.co.z += schub[1]
            if roh:
                v.co += Vector([self.saat.uniform(-roh, roh) * g for g in gr])
        self._kanten(bm, fase, stufen, 0.3)
        self._setz(bm, pos, dreh)
        self._ab(teil, bm, farbe, None, spiegel, licht, metall, rand)

    def horn(self, teil, punkte, dicke, farbe, seiten=6, flach=1.0, spitzfarbe=None, spiegel=False, licht=False, dreh0=0.0, metall=False):
        """Schlauch durch punkte; dicke je Punkt, letzte 0 = Spitze. Fuer Hoerner, Haare, Krallen, Schals."""
        pts = [Vector(p) for p in punkte]
        bm = bmesh.new()
        alt, reihen = None, []
        for i, p in enumerate(pts):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            if alt is None:
                ref = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((0, 1, 0))
                n = (ref - t * ref.dot(t)).normalized()
            else:
                n = (alt - t * alt.dot(t)).normalized()
            alt = n
            b = t.cross(n)
            d = dicke[i]
            if d <= 0:
                reihen.append([bm.verts.new(p)])
                continue
            r = []
            for k in range(seiten):
                a = 2 * math.pi * k / seiten + dreh0
                r.append(bm.verts.new(p + b * math.cos(a) * d + n * math.sin(a) * d * flach))
            reihen.append(r)
        for a, b in zip(reihen, reihen[1:]):
            for k in range(seiten):
                q = [a[k % len(a)], a[(k + 1) % len(a)], b[(k + 1) % len(b)], b[k % len(b)]]
                e = []
                for x in q:
                    if x not in e:
                        e.append(x)
                bm.faces.new(e)
        for r in (reihen[0], reihen[-1]):
            if len(r) > 2:
                bm.faces.new(r)
        if spitzfarbe is None:
            self._ab(teil, bm, farbe, None, spiegel, licht, metall)
        else:
            self._ab(teil, bm, (hexf(farbe), hexf(spitzfarbe), pts[0].copy(), pts[-1].copy()), None, spiegel, licht, metall)

    def platte(self, teil, umriss, tiefe, farbe, pos=(0, 0, 0), dreh=(0, 0, 0), fase=0.03, spiegel=False, licht=False, metall=False, rand=None):
        """Umriss in x/y, in z um tiefe herausgezogen."""
        bm = bmesh.new()
        f = bm.faces.new([bm.verts.new((x, y, -tiefe / 2)) for x, y in umriss])
        r = bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in r["geom"]:
            if isinstance(v, bmesh.types.BMVert):
                v.co.z += tiefe
        self._kanten(bm, fase, 1, 0.5)
        self._setz(bm, pos, dreh)
        self._ab(teil, bm, farbe, None, spiegel, licht, metall, rand)

    def walze(self, teil, pos, r, h, farbe, seiten=12, dreh=(0, 0, 0), fase=0.04, r2=None, spiegel=False, licht=False, metall=False, rand=None):
        """Zylinder entlang y."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seiten, radius1=r, radius2=r if r2 is None else r2, depth=h)
        bmesh.ops.transform(bm, matrix=Matrix.Rotation(-math.pi / 2, 4, "X"), verts=bm.verts)
        self._kanten(bm, fase, 1, 0.8)
        self._setz(bm, pos, dreh)
        self._ab(teil, bm, farbe, None, spiegel, licht, metall, rand)

    def kugel(self, teil, pos, r, farbe, fein=2, streck=(1, 1, 1), spiegel=False, licht=False, metall=False, roh=0.0):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=fein, radius=1)
        for v in bm.verts:
            f = 1 + self.saat.uniform(-roh, roh)
            v.co = Vector((v.co.x * r * streck[0] * f, v.co.y * r * streck[1] * f, v.co.z * r * streck[2] * f))
        self._setz(bm, pos, (0, 0, 0))
        self._ab(teil, bm, farbe, None, spiegel, licht, metall)

    def falten(self, teil, ringe, farbe, knick=0.05, spiegel=False, ecke=0.09, rand=None, saat=1):
        """Kantiger Stoff: Block aus Ringen (y, mitte_x, mitte_z, halbe Breite, halbe Tiefe) mit zufaelligen Knicken."""
        r = random.Random(saat)
        bm = bmesh.new()
        lay = bm.faces.layers.int.new("kante")
        lagen = []
        for j, (y, cx, cz, a, b) in enumerate(ringe):
            um = []
            for sx, sz, lx, lz in ((-1, -1, 1, 0), (1, -1, 0, 1), (1, 1, -1, 0), (-1, 1, 0, -1)):
                for u in (ecke, 0.36, 0.66, 1 - ecke):
                    um.append((cx + sx * a + lx * 2 * a * u, cz + sz * b + lz * 2 * b * u, u in (0.36, 0.66)))
            rand_ring = j in (0, len(ringe) - 1)
            lagen.append([bm.verts.new((x + (r.uniform(-knick, knick) if m and not rand_ring else 0) * (abs(z - cz) < b * 0.99), y + (r.uniform(-0.05, 0.05) if m and not rand_ring else 0),
                                        z + (r.uniform(-knick, knick) if m and not rand_ring else 0) * (abs(z - cz) >= b * 0.99))) for x, z, m in um])
        n = 16
        for p, q in zip(lagen, lagen[1:]):
            for k in range(n):
                o = [p[k], p[(k + 1) % n], q[(k + 1) % n], q[k]]
                if k % 4 == 3:
                    bm.faces.new(o)[lay] = 1
                elif r.random() < 0.5:
                    bm.faces.new((o[0], o[1], o[2])); bm.faces.new((o[0], o[2], o[3]))
                else:
                    bm.faces.new((o[0], o[1], o[3])); bm.faces.new((o[1], o[2], o[3]))
        bm.faces.new(lagen[0]); bm.faces.new(lagen[-1])
        self._ab(teil, bm, farbe, "flach", spiegel, False, rand=rand)

    def tuch(self, teil, punkte, flaechen, farbe, dick=0.05, rand=None, spiegel=False, licht=False, metall=False, art="flach"):
        """Flaeche mit Dicke aus 3D-Punkten. Der offene Rand bekommt die Farbe rand."""
        bm = bmesh.new()
        v = [bm.verts.new(p) for p in punkte]
        for f in flaechen:
            bm.faces.new([v[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.normal_update()
        lay = bm.faces.layers.int.new("kante")
        bm.verts.index_update()
        aussen = [bm.verts.new(x.co + x.normal * dick / 2) for x in v]
        innen = [bm.verts.new(x.co - x.normal * dick / 2) for x in v]
        alt = list(bm.faces)
        for f in alt:
            i = [x.index for x in f.verts]
            bm.faces.new([aussen[k] for k in i])
            bm.faces.new([innen[k] for k in reversed(i)])
        for e in [e for e in bm.edges if len(e.link_faces) == 1 and e.verts[0] in v and e.verts[1] in v]:
            i, j = e.verts[0].index, e.verts[1].index
            bm.faces.new((aussen[i], aussen[j], innen[j], innen[i]))[lay] = 1
        bmesh.ops.delete(bm, geom=v, context="VERTS")
        self._ab(teil, bm, farbe, art, spiegel, licht, metall, rand)

    def band(self, teil, punkte, breite, normal, farbe, dick=0.03, zu=False, spiegel=False, licht=False, metall=False, tief=0.02):
        """Flacher Streifen entlang von 3D-Punkten mit sauberen Gehrungen, z.B. Zierkanten und Gurte."""
        p = [Vector(x) for x in punkte]
        n = Vector(normal).normalized()
        bm = bmesh.new()
        r = []
        for i, q in enumerate(p):
            vor = (q - p[i - 1]).normalized() if i or zu else None
            nach = (p[(i + 1) % len(p)] - q).normalized() if i < len(p) - 1 or zu else None
            d = ((vor or nach) + (nach or vor)).normalized()
            s = d.cross(n).normalized()
            h = breite / 2 / max(0.35, d.dot(nach or vor))
            r.append([bm.verts.new(q + s * h + n * dick), bm.verts.new(q - s * h + n * dick), bm.verts.new(q - s * h - n * tief), bm.verts.new(q + s * h - n * tief)])
        for a, b in list(zip(r, r[1:])) + ([(r[-1], r[0])] if zu else []):
            for k in range(4):
                bm.faces.new((a[k], a[(k + 1) % 4], b[(k + 1) % 4], b[k]))
        if not zu:
            bm.faces.new(r[0]); bm.faces.new(r[-1])
        self._ab(teil, bm, farbe, "hart", spiegel, licht, metall)

    def klinge(self, teil, von, nach, breite, normal, farbe, rand=None, dick=0.12, bauch=0.32, spiegel=False, licht=False, metall=False, biege=0.0):
        """Splitter oder Federblatt: Grat in der Mitte, Spitze vorn, umlaufend eine feine Kante in rand."""
        a, b, n = Vector(von), Vector(nach), Vector(normal).normalized()
        d = (b - a)
        s = d.normalized().cross(n).normalized()
        n = s.cross(d.normalized()).normalized()
        def lage(w, l):
            um = [a, a + d * bauch * 0.45 + s * breite * 0.42 * w, a + d * bauch + s * breite * 0.5 * w + s * biege * 0.4, a + d * l + s * biege, a + d * (bauch + 0.12) - s * breite * 0.5 * w + s * biege * 0.4, a + d * bauch * 0.5 - s * breite * 0.42 * w]
            return um
        def koerper(um, dicke, c, m, heb):
            bm = bmesh.new()
            r = [bm.verts.new(x + n * heb) for x in um]
            o, u = [bm.verts.new(a + d * bauch * k + s * biege * 0.3 * k + n * (heb + dicke / 2)) for k in (0.35, 1.25)], [bm.verts.new(a + d * bauch * k + s * biege * 0.3 * k + n * (heb - dicke / 2)) for k in (0.35, 1.25)]
            for g in (o, u):
                for q in ((r[0], r[1], g[0]), (r[1], r[2], g[1], g[0]), (r[2], r[3], g[1]), (r[3], r[4], g[1]), (r[4], r[5], g[0], g[1]), (r[5], r[0], g[0])):
                    bm.faces.new(q)
            self._ab(teil, bm, c, "flach", spiegel, licht, m)
        koerper(lage(1, 1), dick, farbe, metall, 0)
        if rand:
            koerper(lage(1.2, 1.07), dick * 0.45, rand, True, 0)

    def ring(self, teil, mitte, r, dick, von, bis, farbe, stufen=24, ebene="xy", seiten=6, licht=False, metall=False, spitz=False, flach=1.0):
        m = Vector(mitte)
        p, d = [], []
        for i in range(stufen + 1):
            w = math.radians(von + (bis - von) * i / stufen)
            x, y = math.sin(w) * r, math.cos(w) * r
            p.append(m + (Vector((x, y, 0)) if ebene == "xy" else Vector((x, 0, y)) if ebene == "xz" else Vector((0, y, x))))
            k = i / stufen
            d.append(dick * (max(0.08, math.sin(math.pi * k)) if spitz else 1))
        self.horn(teil, p, d, farbe, seiten, flach, licht=licht, metall=metall)

    # ---- Fertigstellen ----
    def netze(self, ao=0.5, verlauf=0.16, kante=0.16, strahlen=40):
        """Gibt {teil: (verts, tris, normals je Ecke, farben je Ecke)} zurueck, Farben mit gemalter Verschattung."""
        av, af = [], []
        for name, l in self.teile.items():
            if "_licht" in name:
                continue
            for v, f, _, _ in l:
                o = len(av)
                av += v
                af += [[i + o for i in x] for x, _ in f]
        baum = BVHTree.FromPolygons(av, af)
        ymin, ymax = min(p.y for p in av), max(p.y for p in av)
        rnd = random.Random(5)
        kugel = []
        while len(kugel) < strahlen:
            d = Vector([rnd.gauss(0, 1) for _ in range(3)])
            if d.length > 0.01:
                kugel.append(d.normalized())
        gross = (ymax - ymin)
        weit = gross * 0.22
        raus = {}
        for name, l in self.teile.items():
            V, T, N, C = [], [], [], []
            hell = "_licht" in name
            for v, f, c, (art, rand) in l:
                grenz = {"weich": 0.2, "hart": 0.62, "flach": 0.9999}[art]
                me = bpy.data.meshes.new("t")
                me.from_pydata(v, [], [x for x, _ in f])
                bm = bmesh.new()
                bm.from_mesh(me)
                bm.normal_update()
                bm.faces.ensure_lookup_table()
                kanten = [k for _, k in f]
                # Normalen: flaechengewichtet, harte Kanten ab 50 Grad
                fn = [x.normal.copy() for x in bm.faces]
                fa = [x.calc_area() for x in bm.faces]
                cache = {}
                o = len(V)
                V += v
                for fi, fl in enumerate(bm.faces):
                    ecken = []
                    for vt in fl.verts:
                        n = Vector()
                        for g in vt.link_faces:
                            if fn[g.index].dot(fn[fi]) > grenz:
                                n += fn[g.index] * fa[g.index]
                        n = n.normalized() if n.length > 1e-9 else fn[fi]
                        if hell:
                            col = c if len(c) == 3 else misch(c[0], c[1], _anteil(vt.co, c))
                        else:
                            key = (vt.index, round(fn[fi].x, 1), round(fn[fi].y, 1), round(fn[fi].z, 1))
                            if key not in cache:
                                p = vt.co + fn[fi] * gross * 0.004 + (fl.calc_center_median() - vt.co) * 0.12
                                tr = 0.0
                                for d in kugel:
                                    e = d if d.dot(fn[fi]) > 0 else -d
                                    h = baum.ray_cast(p, e, weit)
                                    if h[0] is not None:
                                        tr += 1 - h[3] / weit * 0.6
                                cache[key] = 1 - ao * min(1, tr / strahlen * 1.25)
                            basis = rand if rand and kanten[fi] else c if len(c) == 3 else misch(c[0], c[1], _anteil(vt.co, c))
                            s = cache[key]
                            s *= 1 - verlauf * (1 - (vt.co.y - ymin) / gross)
                            s *= 1 + 0.07 * fn[fi].y
                            if kanten[fi] and not rand:
                                s *= 1 + kante
                            # Schatten kippen leicht ins Violette statt ins Graue
                            d = max(0.0, 1 - s)
                            col = tuple(min(1, max(0, b * s + d * z)) for b, z in zip(basis, (0.035, 0.0, 0.09)))
                        ecken.append((o + vt.index, n, col))
                    for i in range(1, len(ecken) - 1):
                        for e in (ecken[0], ecken[i], ecken[i + 1]):
                            T.append(e[0])
                            N.append(e[1])
                            C.append(e[2])
                bm.free()
                bpy.data.meshes.remove(me)
            raus[name] = (V, T, N, C)
        return raus


def _anteil(p, c):
    a, b = c[2], c[3]
    d = b - a
    return min(1, max(0, (p - a).dot(d) / max(1e-9, d.dot(d))))


def zu_blender(p):
    """Roblox -> Blender: Standard-FBX-Export dreht genau zurueck."""
    return Vector((p.x, -p.z, p.y))


def objekt(name, netz, material, sammlung):
    V, T, N, C = netz
    me = bpy.data.meshes.new(name)
    me.from_pydata([zu_blender(p) for p in V], [], [T[i:i + 3] for i in range(0, len(T), 3)])
    att = me.color_attributes.new("Farbe", "FLOAT_COLOR", "CORNER")
    for i, c in enumerate(C):
        att.data[i].color = (*lin(c), 1)
    for p in me.polygons:
        p.use_smooth = True
    me.normals_split_custom_set([zu_blender(n) for n in N])
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    sammlung.objects.link(ob)
    return ob


def materialien():
    """(Stoff, Licht, Metall) fuer Vorschau und FBX."""
    def neu(name, leucht, metall):
        m = bpy.data.materials.get(name)
        if m:
            return m
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        a = nt.nodes.new("ShaderNodeVertexColor")
        a.layer_name = "Farbe"
        nt.links.new(a.outputs["Color"], b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = 0.34 if metall else 0.62
        b.inputs["Metallic"].default_value = 0.3 if metall else 0.0
        if leucht:
            nt.links.new(a.outputs["Color"], b.inputs["Emission Color"])
            b.inputs["Emission Strength"].default_value = 1.6
        return m
    return neu("Stoff", False, False), neu("Licht", True, False), neu("Metall", False, True)


def material_fuer(teil):
    s, l, m = materialien()
    return l if "_licht" in teil else m if "_metall" in teil else s
