"""2D-Anime-Figur mit Grease Pencil: Legetrick-Rig (Ebenen an Knochen) + ausgetauschte Zeichnungen.

Beispiel:  python figur2d.py --out ./ausgabe
Zeichenebene ist XZ, Blick von -Y. Ebenen werden von hinten nach vorn angelegt.
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Matrix, Vector
import anime_kit as ak

INK = (0.13, 0.07, 0.12)


def gp_material(name, fill=None, line=INK):
    m = bpy.data.materials.new(name)
    bpy.data.materials.create_gpencil_data(m)
    g = m.grease_pencil
    g.show_stroke = line is not None
    g.color = ak.lin(line or INK)
    g.show_fill = fill is not None
    if fill:
        g.fill_color = ak.lin(fill)
    return m


def smooth(pts, closed=True, n=8):
    """Weiche Kurve durch Kontrollpunkte. Punkt mit 3. Wert 1 = scharfe Ecke (z. B. Haarspitze)."""
    N = len(pts)
    P = [Vector(p[:2]) for p in pts]
    hard = [len(p) > 2 and p[2] for p in pts]
    out = []
    for i in range(N if closed else N - 1):
        p1, p2 = P[i], P[(i + 1) % N]
        p0 = P[(i - 1) % N] if closed or i else p1
        p3 = P[(i + 2) % N] if closed or i + 2 < N else p2
        m1 = Vector((0, 0)) if hard[i] else (p2 - p0) / 2
        m2 = Vector((0, 0)) if hard[(i + 1) % N] else (p3 - p1) / 2
        for k in range(n):
            t = k / n
            out.append(p1 * (2*t**3 - 3*t*t + 1) + m1 * (t**3 - 2*t*t + t) + p2 * (-2*t**3 + 3*t*t) + m2 * (t**3 - t*t))
    if not closed:
        out.append(P[-1])
    return out


class Drawing2D:
    def __init__(self, name='Figur2D'):
        self.gp = bpy.data.grease_pencils.new(name)
        self.obj = ak.link(bpy.data.objects.new(name, self.gp))
        self.gp.stroke_depth_order = '2D'     # Reihenfolge = Ebenen, nicht Abstand zur Kamera
        self.mats = {}
        self.no_line = set()

    def mat(self, name, fill=None, line=INK):
        if name not in self.mats:
            self.gp.materials.append(gp_material(name, fill, line))
            self.mats[name] = len(self.gp.materials) - 1
            if line is None:
                self.no_line.add(self.mats[name])
        return self.mats[name]

    def layer(self, name, rig=None, bone=None):
        l = self.gp.layers.new(name)
        l.use_lights = False
        if bone:
            l.parent = rig
            l.parent_bone = bone
            # matrix_parent_inverse ist in 5.3 schreibgeschuetzt: Ruhelage ueber die
            # Ebenen-Transformation herausrechnen, sonst springt die Ebene zum Knochen
            bpy.context.view_layer.update()
            m = l.matrix_parent_inverse.inverted() @ (rig.matrix_world @ rig.data.bones[bone].matrix_local).inverted()
            l.translation = m.to_translation()
            l.rotation = m.to_euler()
        return l

    def frame(self, layer, number, shapes):
        """shapes: [(punkte, material, breite, geschlossen, taper)]. Neue Nummer = neue Zeichnung."""
        d = layer.frames.new(number).drawing
        d.add_strokes([len(p) for p, *_ in shapes])
        for i, (pts, mat, width, closed, taper) in enumerate(shapes):
            s = d.strokes[i]
            s.cyclic = closed
            s.material_index = mat
            s.hide_stroke = mat in self.no_line   # show_stroke=False am Material reicht in 5.3 nicht
            s.fill_id = i + 1 if closed else 0
            for j, p in enumerate(pts):
                q = s.points[j]
                q.position = (p[0], 0, p[1])
                k = 1.0
                if taper:                     # Strich laeuft an den Enden duenn aus
                    k = max(.12, math.sin(math.pi * j / (len(pts) - 1)) ** .6)
                q.radius = width * k
                q.opacity = 1
        d.tag_positions_changed()


def mirror(pts):
    return [(-p[0], *p[1:]) for p in reversed(pts)]


def ell(cx, cz, rx, rz, n=36):
    return [Vector((cx + rx * math.cos(2 * math.pi * i / n), cz + rz * math.sin(2 * math.pi * i / n))) for i in range(n)]


def build(W=0.0032):
    B = {'root': ((0, 0, 0), (0, 0, .1), None),
         'body': ((0, 0, .55), (0, 0, .95), 'root'),
         'head': ((0, 0, 1.08), (0, 0, 1.40), 'body'),
         'hair_back': ((0, 0, 1.38), (0, 0, 1.0), 'head'),
         'bangs': ((0, 0, 1.46), (0, 0, 1.30), 'head'),
         'arm.L': ((.135, 0, .985), (.185, 0, .76), 'body'), 'fore.L': ((.185, 0, .76), (.175, 0, .55), 'arm.L'),
         'arm.R': ((-.135, 0, .985), (-.205, 0, .78), 'body'), 'fore.R': ((-.205, 0, .78), (-.265, 0, 1.0), 'arm.R'),
         'hand.R': ((-.265, 0, 1.0), (-.28, 0, 1.10), 'fore.R')}
    rig = ak.build_armature('Rig2D', B)
    rig.hide_render = True
    D = Drawing2D()
    skin, skin_s = D.mat('Haut', (1, .87, .78)), D.mat('HautSchatten', (.96, .70, .66), None)
    hair, hair_s = D.mat('Haar', (.94, .47, .42)), D.mat('HaarSchatten', (.72, .26, .34), None)
    hair_h = D.mat('HaarGlanz', (1, .74, .64), None)
    top, top_s = D.mat('Pulli', (.98, .97, .93)), D.mat('PulliSchatten', (.74, .74, .88), None)
    blue, white = D.mat('Kragen', (.22, .32, .62)), D.mat('Weiss', (1, 1, 1), None)
    iris, irisd = D.mat('Iris', (.30, .72, .55), None), D.mat('IrisD', (.07, .28, .27), None)
    ink, mouth = D.mat('Tusche', INK, None), D.mat('Mund', (.72, .20, .26))
    line, blush = D.mat('Linie'), D.mat('Wangen', (1, .70, .66), None)
    S = smooth
    f = lambda pts, m, w=W, c=True, t=False: (pts, m, w, c, t)

    # Hinterhaar
    right = [(0, 1.50), (.10, 1.485), (.175, 1.40), (.195, 1.27), (.205, 1.12), (.235, .985, 1), (.185, 1.02), (.175, .955, 1), (.125, 1.02), (.10, .97, 1), (.05, 1.04)]
    D.frame(D.layer('Hinterhaar', rig, 'hair_back'), 1, [f(S(right + mirror(right[1:])), D.mat('HaarHinten', (.72, .26, .34)))])
    # linker Arm (haengt)
    a = D.layer('ArmL', rig, 'arm.L')
    D.frame(a, 1, [f(S([(.105, 1.00), (.150, .985), (.195, .90), (.222, .76), (.150, .755), (.125, .88)]), top), f(S([(.112, .93), (.135, .90), (.165, .76), (.150, .755), (.125, .88)]), top_s)])
    a = D.layer('UnterarmL', rig, 'fore.L')
    D.frame(a, 1, [f(S([(.158, .57), (.152, .52), (.172, .485), (.196, .51), (.198, .57)]), skin), f(S([(.150, .775), (.186, .795), (.222, .775), (.212, .66), (.208, .565), (.150, .565), (.147, .67)]), top)])
    # Koerper
    b = D.layer('Koerper', rig, 'body')
    half = [(0, 1.03), (.05, 1.03), (.115, 1.005), (.140, .955), (.118, .84), (.112, .74), (.128, .60), (.135, .52, 1)]
    D.frame(b, 1, [f(S([(-.040, 1.13), (.040, 1.13), (.044, 1.05), (.03, .985), (-.03, .985), (-.044, 1.05)]), skin),
                   f(S([(-.040, 1.12), (.040, 1.12), (.044, 1.07), (0, 1.045), (-.044, 1.085)]), skin_s),
                   f(S(half[1:] + mirror(half[1:])), top),
                   f(S([(.060, .93), (.118, .93), (.112, .84), (.106, .74), (.122, .60), (.130, .525, 1), (.055, .525, 1), (.075, .70), (.085, .82)]), top_s),
                   f(S([(.050, 1.045), (.105, 1.012), (.085, .945, 1), (0, .895, 1), (0, .935, 1)]), blue), f(S(mirror([(.050, 1.045), (.105, 1.012), (.085, .945, 1), (0, .895, 1), (0, .935, 1)])), blue),
                   f(S([(0, .915), (.055, .945), (.070, .905), (.050, .875)]), mouth), f(S(mirror([(0, .915), (.055, .945), (.070, .905), (.050, .875)])), mouth), f(ell(0, .912, .014, .016), mouth)])
    # Kopf
    h = D.layer('Kopf', rig, 'head')
    jaw = [(0, 1.108), (.030, 1.122), (.092, 1.180), (.126, 1.262), (.130, 1.36), (.08, 1.45)]
    D.frame(h, 1, [f(S(jaw + mirror(jaw[1:])), skin),
                   f(S([(-.124, 1.35), (-.05, 1.335), (.02, 1.315), (.124, 1.33), (.126, 1.38), (0, 1.43), (-.12, 1.40)]), skin_s),
                   f(ell(.080, 1.193, .019, .009), blush), f(ell(-.080, 1.193, .019, .009), blush),
                   f(S([(.004, 1.202), (.008, 1.194), (.001, 1.191)], False), line, .0014, False, True)])
    # Augen: jede Lidstellung ist eine eigene Zeichnung
    e = D.layer('Augen', rig, 'head')
    def eyes(open_):
        sh = []
        for g in (1, -1):
            c, z = g * .062, 1.250
            if open_ > 0:
                k = open_
                lid = z - .040 + .080 * k
                clip = lambda pts: [Vector((p.x, min(p.y, lid))) for p in pts]
                sh += [f(clip(ell(c, z, .033, .040)), white), f(clip(ell(c - g * .002, z - .002, .024, .037)), irisd), f(clip(ell(c - g * .002, z - .014, .0185, .0215)), iris),
                       f(clip(ell(c - g * .002, z, .009, .015)), ink)]
                if k > .7:
                    sh += [f(ell(c + .009, z + .017, .0085, .010, 20), white), f(ell(c - .010, z - .020, .004, .0045, 16), white)]
                up = [(c + g * (-.036 + .076 * i / 10), lid - .024 * k + .026 * k * math.sin(math.pi * min(1, .16 + .74 * i / 10))) for i in range(11)]
                sh.append(f(S(up, False, 4), line, .0050, False, True))
            else:
                cl = [(c + g * (-.036 + .074 * i / 10), z - .020 - .011 * math.sin(math.pi * i / 10)) for i in range(11)]
                sh.append(f(S(cl, False, 4), line, .0044, False, True))
            br = [(c + g * (-.026 + .056 * i / 6), z + .064 + .009 * math.sin(math.pi * i / 6)) for i in range(7)]
            sh.append(f(S(br, False, 4), line, .0026, False, True))
        return sh
    for fr, o in ((1, 1), (21, .5), (23, 0), (27, .5), (29, 1)):
        D.frame(e, fr, eyes(o))
    # Mund: Lippenformen austauschen
    m = D.layer('Mund', rig, 'head')
    closed = [f(S([(-.018, 1.162), (0, 1.155), (.018, 1.162)], False), line, .0020, False, True)]
    small = [f(S([(-.014, 1.163), (.014, 1.163), (.008, 1.146), (-.008, 1.146)]), mouth, .0018)]
    wide = [f(S([(-.024, 1.167), (0, 1.164), (.024, 1.167), (.013, 1.140), (-.013, 1.140)]), mouth, .0018)]
    for fr, sh in ((1, closed), (7, small), (9, wide), (13, small), (15, wide), (19, closed), (31, small), (33, wide), (43, closed)):
        D.frame(m, fr, sh)
    # Pony
    p = D.layer('Pony', rig, 'bangs')
    fr = [(0, 1.505), (.095, 1.485), (.160, 1.405), (.172, 1.29), (.158, 1.17), (.140, 1.085, 1), (.128, 1.20), (.122, 1.31), (.100, 1.355), (.092, 1.285, 1), (.060, 1.36),
          (.040, 1.285, 1), (.012, 1.37), (-.018, 1.275, 1), (-.042, 1.36), (-.078, 1.290, 1), (-.100, 1.36), (-.122, 1.31), (-.128, 1.20), (-.140, 1.085, 1), (-.158, 1.17), (-.172, 1.29), (-.160, 1.405), (-.095, 1.485)]
    D.frame(p, 1, [f(S(fr), hair), f(S([(.142, 1.42), (.168, 1.30), (.155, 1.17), (.141, 1.10, 1), (.140, 1.25)]), hair_s),
                   f(S([(-.125, 1.425), (-.06, 1.452), (.02, 1.455), (.10, 1.435), (.095, 1.418), (.055, 1.432, 1), (.03, 1.420, 1), (-.01, 1.434, 1), (-.04, 1.418, 1), (-.08, 1.424, 1), (-.115, 1.405, 1)]), hair_h),
                   f(S([(.012, 1.37), (.022, 1.42), (.015, 1.47)], False), line, .0018, False, True), f(S([(-.100, 1.36), (-.095, 1.41), (-.07, 1.45)], False), line, .0018, False, True)])
    # winkender Arm
    a = D.layer('ArmR', rig, 'arm.R')
    D.frame(a, 1, [f(S([(-.105, 1.00), (-.150, .985), (-.200, .90), (-.244, .785), (-.205, .738), (-.165, .775), (-.125, .88)]), top), f(S([(-.112, .92), (-.175, .80), (-.205, .745), (-.165, .775), (-.125, .88)]), top_s)])
    a = D.layer('HandR', rig, 'hand.R')
    hand = [(-.250, .985), (-.238, 1.030), (-.212, 1.052, 0), (-.222, 1.068), (-.250, 1.058), (-.252, 1.118), (-.262, 1.128), (-.271, 1.070), (-.276, 1.134), (-.288, 1.136), (-.290, 1.070), (-.302, 1.124), (-.313, 1.120), (-.306, 1.060), (-.322, 1.095), (-.331, 1.088), (-.318, 1.030), (-.290, .985)]
    D.frame(a, 1, [f(S(hand, True, 5), skin)])
    a = D.layer('UnterarmR', rig, 'fore.R')
    D.frame(a, 1, [f(S([(-.170, .775), (-.200, .745), (-.240, .775), (-.275, .88), (-.302, .990), (-.236, 1.005), (-.205, .90)]), top), f(S([(-.180, .775), (-.200, .750), (-.238, .778), (-.268, .87), (-.225, .80)]), top_s)])
    return rig, D


def animate(rig, end=48, step=2):
    """Winken: Vorbereitung, Bogen, Hand kommt nach dem Unterarm (Overlap)."""
    for fr in range(1, end + 2, step):
        t = (fr - 1) / end
        w = 2 * math.pi * 3 * t
        R = lambda b, deg: ak.pose_rot(rig, b, (0, deg, 0))
        br = math.sin(2 * math.pi * t)
        ak.pose_loc(rig, 'body', (0, 0, .004 * br))
        R('body', .8 * br)
        R('head', 3.0 * math.sin(2 * math.pi * t - .5))
        R('hair_back', -2.6 * math.sin(2 * math.pi * t - 1.3))
        R('bangs', -.8 * math.sin(2 * math.pi * t - 1.0))
        R('arm.L', 1.2 * br)
        R('fore.L', 1.5 * math.sin(2 * math.pi * t - .6))
        R('arm.R', 3 * math.sin(w))
        R('fore.R', 13 * math.sin(w - .35))
        R('hand.R', 15 * math.sin(w - 1.0))
        rig.pose.bones['body'].keyframe_insert('location', frame=fr)
        for pb in rig.pose.bones:
            pb.keyframe_insert('rotation_quaternion', frame=fr)
    ak.set_interpolation(rig, 'CONSTANT' if step > 1 else 'LINEAR')
    s = bpy.context.scene
    s.frame_start, s.frame_end = 1, end


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--out', default='./ausgabe')
    a.add_argument('--res', type=int, nargs=2, default=(720, 900))
    a.add_argument('--still', action='store_true')
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    a = a.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    s = ak.new_scene(res=a.res, samples=8, world=(.99, .90, .80))
    rig, D = build()
    animate(rig)
    c = ak.add_camera((0, -5, 1.02), (0, 0, 1.02), 50)
    c.data.type = 'ORTHO'                     # 2D: keine Perspektive
    c.data.ortho_scale = 1.08
    fr = os.path.abspath(os.path.join(a.out, 'frames2d'))
    if a.still:
        ak.render_frames(fr, [1])
    else:
        ak.render_frames(fr, hold=2)
        ak.contact_sheet(fr, os.path.join(a.out, 'uebersicht2d.png'), 8, 240)
        ak.make_mp4(fr, os.path.join(a.out, 'winken2d.mp4'), s.render.fps, loops=3)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(a.out, 'figur2d.blend')))


if __name__ == '__main__':
    main()
