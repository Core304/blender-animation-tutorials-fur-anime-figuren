"""Stilisierte Anime-Effekte fuer Blender 5.x: Energiestrahl, Blitz, Feuerball (getestet mit 5.3.1).

Beispiel:  python effekte.py --effekt strahl --out ./ausgabe
In eigenen Szenen:  import effekte; o = effekte.beam(length=6); o.location = hand
Alle Effekte zeigen entlang +X und haengen an einem Empty, das man frei bewegen und drehen kann.
"""
import argparse
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import anime_kit as ak

BLUE = dict(kern=(.80, .97, 1.0), hell=(.25, .85, 1.0), rand=(.05, .25, 1.0))
RED = dict(kern=(1.0, .88, .85), hell=(1.0, .35, .30), rand=(.95, .03, .08))


# ---------------------------------------------------------------- Bausteine

class Nodes:
    """Kleiner Helfer, damit Shader-Netze lesbar bleiben."""
    def __init__(self, name):
        self.mat = bpy.data.materials.new(name)
        self.t = self.mat.node_tree
        self.t.nodes.clear()
        # DITHERED: harte Kanten (Alpha 0 oder 1) werden richtig sortiert. BLENDED sortiert
        # Vorder- und Rueckseite desselben Netzes falsch und erzeugt Kamm-Muster.
        self.mat.surface_render_method = 'DITHERED'

    def add(self, kind, inputs=None, **props):
        n = self.t.nodes.new(kind)
        for k, v in props.items():
            setattr(n, k, v)
        for k, v in (inputs or {}).items():
            s = n.inputs[k]
            if isinstance(v, bpy.types.NodeSocket):
                self.t.links.new(v, s)
            else:
                s.default_value = v
        return n

    def ramp(self, fac, stops, mode='LINEAR'):
        n = self.add('ShaderNodeValToRGB', {0: fac})
        cr = n.color_ramp
        cr.interpolation = mode
        while len(cr.elements) < len(stops):
            cr.elements.new(1)
        for e, (p, c) in zip(cr.elements, stops):
            e.position = p
            e.color = ak.lin(c) if not isinstance(c, (int, float)) else (c, c, c, 1)
        return n.outputs[0]

    def math(self, op, a, b=0.0, clamp=False):
        return self.add('ShaderNodeMath', {0: a, 1: b}, operation=op, use_clamp=clamp).outputs[0]

    def finish(self, color, strength, alpha=None):
        e = self.add('ShaderNodeEmission', {0: color, 1: strength}).outputs[0]
        if alpha is not None:
            tr = self.add('ShaderNodeBsdfTransparent').outputs[0]
            e = self.add('ShaderNodeMixShader', {0: alpha, 1: tr, 2: e}).outputs[0]
        self.add('ShaderNodeOutputMaterial', {0: e})
        return self.mat


def drive(socket, expr, index=None):
    """Treiber wie im Node-Editor mit '#frame/2'."""
    d = socket.driver_add('default_value', index) if index is not None else socket.driver_add('default_value')
    d.driver.expression = expr


def bloom(strength=0.9, size=0.6, threshold=0.8):
    """Leuchten im Compositor. Ohne Bloom sehen alle Effekte nach Plastik aus."""
    s = bpy.context.scene
    g = bpy.data.node_groups.new('Leuchten', 'CompositorNodeTree')
    g.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    rl = g.nodes.new('CompositorNodeRLayers')
    gl = g.nodes.new('CompositorNodeGlare')
    out = g.nodes.new('NodeGroupOutput')
    for k, v in (('Type', 'Bloom'), ('Strength', strength), ('Size', size), ('Threshold', threshold)):
        gl.inputs[k].default_value = v
    g.links.new(rl.outputs['Image'], gl.inputs['Image'])
    g.links.new(gl.outputs['Image'], out.inputs[0])
    s.compositing_node_group = g
    s.render.use_compositing = True
    return g


def group(name):
    e = ak.link(bpy.data.objects.new(name, None))
    e.empty_display_size = .2
    return e


def lathe_x(name, prof, mat, seg=48):
    """Drehkoerper um die X-Achse, prof: [(x, radius)]."""
    vs, fs = [], []
    for x, r in prof:
        for k in range(seg):
            a = 2 * math.pi * k / seg
            vs.append((x, r * math.cos(a), r * math.sin(a)))
    for i in range(len(prof) - 1):
        for k in range(seg):
            a, b = i * seg + k, i * seg + (k + 1) % seg
            fs.append((a, b, b + seg, a + seg))
    return ak.mesh_object(name, vs, fs, mat)


def polar(obj, rmax):
    """Attribut (Radius 0-1, cos, sin): Texturen laufen strahlenfoermig und ohne Naht."""
    at = obj.data.attributes.new('polar', 'FLOAT_VECTOR', 'POINT')
    for i, v in enumerate(obj.data.vertices):
        r = math.hypot(v.co.y, v.co.z)
        at.data[i].vector = (r / rmax, v.co.y / max(r, 1e-6), v.co.z / max(r, 1e-6))


def glow_material(name, c, edge, strength=3.0):
    """Kern hell, Rand farbig: Layer Weight > Color Ramp > Emission."""
    n = Nodes(name)
    f = n.add('ShaderNodeLayerWeight', {'Blend': .5}).outputs['Facing']
    return n.finish(n.ramp(f, [(0, c['kern']), (edge * .55, c['hell']), (edge, c['rand'])]), strength)


def wobble(obj, strength, scale, name):
    """Displace mit Voronoi; ein bewegtes Empty zieht das Muster durch das Netz."""
    tx = bpy.data.textures.new(name, 'VORONOI')
    tx.noise_scale = scale
    e = group(name + '_Treiber')
    m = obj.modifiers.new('Wabern', 'DISPLACE')
    m.texture, m.texture_coords, m.texture_coords_object = tx, 'OBJECT', e
    m.strength, m.mid_level = strength, .5
    e.driver_add('location', 0).driver.expression = 'frame*0.09'
    e.hide_render = True
    return e


# ---------------------------------------------------------------- Energiestrahl

def beam(length=6.0, radius=.13, c=BLUE, burst=12, name='Strahl'):
    """Kugel + Zylinder (Kern), wabernde Huelle, Druckwelle, Funken. burst = Bilder je Druckwelle."""
    root = group(name)
    parts = [ak.mesh_object('Quelle', *_ball(radius * 1.9), glow_material('Quelle', c, .75)),
             lathe_x('Kern', [(length * i / 24, radius) for i in range(25)], glow_material('Kern', c, .80))]

    # Huelle: gestrecktes Voronoi, harte Kante, wandert nach vorn
    n = Nodes('Huelle')
    tc = n.add('ShaderNodeTexCoord').outputs['Object']
    mp = n.add('ShaderNodeMapping', {'Vector': tc, 'Scale': (.16, 1.0, 1.0)})
    drive(mp.inputs['Location'], '-frame*0.0415', 0)
    v = n.add('ShaderNodeTexVoronoi', {'Vector': mp.outputs[0], 'Scale': 5.1}, distance='MANHATTAN').outputs['Distance']
    a = n.ramp(v, [(0, 0), (.80, 1)], 'CONSTANT')
    x = n.add('ShaderNodeSeparateXYZ', {0: tc}).outputs[0]
    col = n.ramp(n.math('DIVIDE', x, length), [(0, c['hell']), (1, c['rand'])])
    shell = lathe_x('Huelle', [(length * i / 90, radius * (.9 + .95 * min(1, i / 14))) for i in range(91)], n.finish(col, 2.6, a))
    e = wobble(shell, .11, .55, 'HuelleRauschen')
    tw = shell.modifiers.new('Drall', 'SIMPLE_DEFORM')
    tw.deform_method, tw.deform_axis, tw.angle = 'TWIST', 'X', math.pi

    parts += [shell, shockwave(radius * 6.5, c, burst), sparks(radius * 13, c)]
    for o in parts:
        o.parent = root
        o.visible_shadow = False
    return root


def _ball(r):
    vs, fs = [], []
    S, R = 32, 20
    for i in range(R + 1):
        a = math.pi * i / R
        for k in range(S):
            b = 2 * math.pi * k / S
            vs.append((r * math.cos(a), r * math.sin(a) * math.cos(b), r * math.sin(a) * math.sin(b)))
    for i in range(R):
        for k in range(S):
            q = (i * S + k, i * S + (k + 1) % S, (i + 1) * S + (k + 1) % S, (i + 1) * S + k)
            fs.append(q)
    return vs, fs


def shockwave(r, c=BLUE, burst=12):
    """Zackige Druckwelle: Wave Texture ueber den Radius, vom Rauschen zerfranst."""
    n = Nodes('Druckwelle')
    p = n.add('ShaderNodeAttribute', attribute_name='polar').outputs['Vector']
    noise = n.add('ShaderNodeTexNoise', {'Vector': n.add('ShaderNodeMapping', {'Vector': p, 'Scale': (.5, 5.0, 5.0)}).outputs[0], 'Scale': 1.6, 'Detail': 2.0})
    rad = n.add('ShaderNodeSeparateXYZ', {0: p}).outputs[0]
    # t laeuft je Welle von 0 bis 1; Ring = zwischen innerer und aeusserer Kante
    t = n.add('ShaderNodeValue')
    t.outputs[0].driver_add('default_value').driver.expression = f'(frame % {burst})/{burst}'
    t = t.outputs[0]
    zack = n.math('MULTIPLY', n.math('SUBTRACT', noise.outputs[0], .5), 1.5)
    outer = n.math('ADD', n.math('POWER', t, .5), n.math('MULTIPLY', zack, .22))
    inner = n.math('ADD', n.math('SUBTRACT', n.math('MULTIPLY', t, 1.25), .22), zack)
    a = n.math('MULTIPLY', n.math('LESS_THAN', rad, n.math('MINIMUM', outer, .98)), n.math('GREATER_THAN', rad, inner))
    m = n.finish(n.ramp(rad, [(0, c['kern']), (.55, c['hell']), (1, c['rand'])]), 2.2, a)
    o = lathe_x('Druckwelle', [(-.12 * r * (i / 16) ** 2, r * (i + .2) / 16) for i in range(17)], m, 160)
    polar(o, r)
    return o


def sparks(r, c=BLUE, speed=.045, amount=.095):
    """Funken: stark gestrecktes Voronoi auf einem Trichter. Kein Partikelsystem, kein Baken."""
    n = Nodes('Funken')
    p = n.add('ShaderNodeAttribute', attribute_name='polar').outputs['Vector']
    mp = n.add('ShaderNodeMapping', {'Vector': p, 'Scale': (.8, 2.6, 2.6)})
    drive(mp.inputs['Location'], f'-frame*{speed}', 0)
    v = n.add('ShaderNodeTexVoronoi', {'Vector': mp.outputs[0], 'Scale': 3.4}).outputs['Distance']
    rad = n.add('ShaderNodeSeparateXYZ', {0: p}).outputs[0]
    limit = n.math('MULTIPLY', n.math('SUBTRACT', 1.0, rad, True), amount * 1.6)     # aussen kleiner
    a = n.math('MULTIPLY', n.math('LESS_THAN', v, limit), n.math('GREATER_THAN', rad, .12))
    o = lathe_x('Funken', [(-.75 * r * i / 24, r * (.05 + .95 * i / 24)) for i in range(25)], n.finish(ak.lin(c['hell']), 3.0, a), 160)
    polar(o, r)
    return o


# ---------------------------------------------------------------- Blitz

def lightning(start=(0, 0, 0), end=(0, 0, 4), bolts=2, points=96, thickness=.016, branch1=.35, branch2=.45,
              jag=.11, c=BLUE, variants=6, hold=2, frames=48, seed=1, name='Blitz'):
    """Verzweigter Blitz von start nach end. Alle `hold` Bilder eine neue Form, wie von Hand gezeichnet."""
    root = group(name)
    a, b = Vector(start), Vector(end)
    glut = [x * .5 + y * .5 for x, y in zip(c['kern'], c['rand'])]     # farbiger Kern, sonst leuchtet er grau
    m_core, m_side = Nodes('BlitzKern').finish(ak.lin(glut), 7.0), Nodes('BlitzAst').finish(ak.lin(c['hell']), 3.0)

    def jagged(p, q, amp, depth, rnd):
        pts = [p, q]
        for _ in range(depth):
            new = [pts[0]]
            for u, w in zip(pts, pts[1:]):
                d = w - u
                side = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1)))
                side -= d * side.dot(d) / max(d.length_squared, 1e-9)
                new += [(u + w) / 2 + side * amp * .5, w]
            pts, amp = new, amp * .54
        return pts

    for i in range(variants):
        rnd = random.Random(seed * 1000 + i)
        cu = bpy.data.curves.new(f'{name}.{i}', 'CURVE')
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 1.0, 1
        cu.materials.append(m_core)
        cu.materials.append(m_side)

        def spline(pts, r0, r1, mat):
            s = cu.splines.new('POLY')
            s.points.add(len(pts) - 1)
            s.material_index = mat
            for k, (sp, p) in enumerate(zip(s.points, pts)):
                sp.co = (*p, 1)
                sp.radius = r0 + (r1 - r0) * k / (len(pts) - 1)

        L = (b - a).length
        depth = max(3, round(math.log2(points)))
        for j in range(bolts):
            main = jagged(a, b, L * jag, depth, rnd)
            spline(main, thickness * (1 if j == 0 else .6), thickness * (.7 if j == 0 else .4), 0)
            for k in range(4, len(main) - 6, 5):
                if rnd.random() < branch1:
                    d = (main[min(k + 6, len(main) - 1)] - main[k]).normalized()
                    side = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized()
                    ln = L * rnd.uniform(.05, .17)
                    tip = main[k] + (d + side * .9).normalized() * ln
                    br = jagged(main[k], tip, ln * .22, 4, rnd)
                    spline(br, thickness * .45, thickness * .05, 1)
                    if rnd.random() < branch2:
                        q = br[len(br) // 2]
                        side = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized()
                        spline(jagged(q, q + (d + side).normalized() * ln * .5, ln * .1, 3, rnd), thickness * .28, thickness * .03, 1)
        o = ak.link(bpy.data.objects.new(f'{name}.{i}', cu))
        o.parent = root
        o.visible_shadow = False
        for step, f in enumerate(range(1, frames + 1, hold)):
            off = step % variants != i
            o.hide_render = o.hide_viewport = off
            o.keyframe_insert('hide_render', frame=f)
            o.keyframe_insert('hide_viewport', frame=f)
        ak.set_interpolation(o, 'CONSTANT')
    return root


# ---------------------------------------------------------------- Feuerball

def fireball(radius=.42, tail=3.2, name='Feuerball'):
    """Drei Lagen: Feuerkoerper, helle Schlieren aussen, Funken. Fliegt Richtung +X, Schweif nach -X."""
    root = group(name)

    def shape(k, t, n=70):
        r = radius * k
        prof = []
        for i in range(n + 1):
            u = i / n
            if u < .25:
                a = math.pi / 2 * (u / .25)
                prof.append((r * math.cos(a), max(.002, r * math.sin(a))))
            else:
                w = (u - .25) / .75
                prof.append((-t * w, r * (1 - .55 * w ** 1.3)))
        return prof

    def swirl(n, scale, stretch, speed, twist):
        """Verdrehte, nach hinten laufende Koordinaten."""
        tc = n.add('ShaderNodeTexCoord').outputs['Object']
        x = n.add('ShaderNodeSeparateXYZ', {0: tc}).outputs[0]
        rot = n.add('ShaderNodeVectorRotate', {'Vector': tc, 'Angle': n.math('MULTIPLY', x, twist)}, rotation_type='X_AXIS').outputs[0]
        mp = n.add('ShaderNodeMapping', {'Vector': rot, 'Scale': (stretch, 1, 1)})
        drive(mp.inputs['Location'], f'frame*{speed}', 0)
        nz = n.add('ShaderNodeTexNoise', {'Vector': mp.outputs[0], 'Scale': scale, 'Detail': 1.5}).outputs[0]
        back = n.math('DIVIDE', n.math('MULTIPLY', x, -1.0), tail)      # 0 am Kopf, 1 am Schweifende
        return nz, back

    n = Nodes('Feuer')
    nz, back = swirl(n, 3.4 / radius * .42, .28, .075, 1.3)
    heat = n.math('SUBTRACT', n.math('ADD', nz, .32), n.math('MULTIPLY', back, .80))
    a = n.math('GREATER_THAN', heat, .37)
    col = n.ramp(n.math('ADD', n.math('MULTIPLY', back, 1.35), n.math('MULTIPLY', n.math('SUBTRACT', .5, nz), .9)),
                 [(0, (1, .93, .25)), (.13, (1, .74, .06)), (.30, (1, .36, .03)), (.62, (.93, .09, .03)), (1, (.55, .02, .03))])
    body = lathe_x('Feuer', shape(1, tail), n.finish(col, 1.5, a))
    wobble(body, radius * .30, radius * 1.6, 'FeuerRauschen')

    n = Nodes('Schlieren')
    nz, back = swirl(n, 2.6 / radius * .42, .13, .10, 1.2)
    band = n.math('LESS_THAN', n.math('ABSOLUTE', n.math('SUBTRACT', nz, .5)), n.math('MULTIPLY', n.math('SUBTRACT', 1.0, back, True), .016))
    front = n.math('GREATER_THAN', back, .02)
    wisps = lathe_x('Schlieren', shape(1.22, tail * .85), n.finish(ak.lin((1, .55, .28)), 1.2, n.math('MULTIPLY', band, front)))

    n = Nodes('Glut')
    tc = n.add('ShaderNodeTexCoord').outputs['Object']
    mp = n.add('ShaderNodeMapping', {'Vector': tc, 'Scale': (.16, 1, 1)})
    drive(mp.inputs['Location'], 'frame*0.05', 0)
    v = n.add('ShaderNodeTexVoronoi', {'Vector': mp.outputs[0], 'Scale': 3.6 / radius * .42}).outputs['Distance']
    x = n.add('ShaderNodeSeparateXYZ', {0: tc}).outputs[0]
    a = n.math('MULTIPLY', n.math('LESS_THAN', v, .085), n.math('LESS_THAN', x, -.05))
    glut = lathe_x('Glut', [(q[0], q[1] * (1 + .25 * i / 70)) for i, q in enumerate(shape(1.38, tail * 1.25))], n.finish(ak.lin((1, .62, .12)), 3.0, a))
    for o in (body, wisps, glut):
        o.parent = root
        o.visible_shadow = False
    return root


# ---------------------------------------------------------------- Beispiel

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--effekt', choices=['strahl', 'blitz', 'feuerball'], required=True)
    p.add_argument('--out', default='./ausgabe')
    p.add_argument('--res', type=int, nargs=2, default=(960, 540))
    p.add_argument('--frames', type=int, default=48)
    p.add_argument('--still', type=int, nargs='*', help='nur diese Bilder rendern')
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    a = p.parse_args(argv)
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    s = ak.new_scene(res=a.res, samples=8, world=(.05, .03, .13) if a.effekt != 'feuerball' else (.13, .08, .09))
    s.frame_start, s.frame_end = 1, a.frames
    hold = 1
    if a.effekt == 'strahl':
        beam(length=14)
        ak.add_camera((-4.6, -4.4, 1.5), (.75, 0, -.05), 48)
        bloom(.8, .6)
    elif a.effekt == 'blitz':
        lightning((0, 0, 3.6), (0, 0, 0), frames=a.frames)
        ak.add_camera((0, -10, 1.8), (0, 0, 1.8), 50)
        bloom(1.0, .7)
        hold = 2
    else:
        fireball()
        ak.add_camera((-1.15, -7.5, .5), (-1.15, 0, 0), 60)
        bloom(.7, .7, .6)
    fr = os.path.join(out, 'frames_' + a.effekt)
    ak.render_frames(fr, a.still, hold=1 if a.still else hold)
    if not a.still:
        ak.make_mp4(fr, os.path.join(out, a.effekt + '.mp4'), s.render.fps, loops=2)
    s.render.filepath = '//render/'
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, a.effekt + '.blend'), compress=True)


if __name__ == '__main__':
    main()
