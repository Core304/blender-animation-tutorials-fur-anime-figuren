"""anime_kit - Baukasten fuer Anime-Figuren und Animation in Blender 5.x (getestet mit 5.3.1).

Alles laeuft ohne Oberflaeche: `python skript.py` mit dem pip-Paket `bpy`
oder `blender -b -P skript.py`. Einheiten: Meter. Figur schaut nach -Y, steht auf Z=0.
"""
import math
import os
import shutil
import subprocess

import bpy
import bmesh
from bpy_extras import anim_utils
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree


# ---------------------------------------------------------------- Szene

def new_scene(fps=24, res=(960, 540), samples=16, world=(0.62, 0.80, 0.95)):
    """Leere Szene. 'Standard' statt AgX, sonst werden die Anime-Farben ausgewaschen."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'      # Shader-to-RGB gibt es nur in EEVEE
    s.eevee.taa_render_samples = samples
    s.render.fps = fps
    s.render.resolution_x, s.render.resolution_y = res
    s.view_settings.view_transform = 'Standard'
    s.view_settings.look = 'None'
    w = bpy.data.worlds.new('Welt')
    s.world = w
    # Himmel nur fuer die Kamera sichtbar: Umgebungslicht wuerde die Toon-Stufen aufhellen
    nt = w.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value = lin(world)
    lp = nt.nodes.new('ShaderNodeLightPath')
    out = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(lp.outputs['Is Camera Ray'], bg.inputs[1])
    nt.links.new(bg.outputs[0], out.inputs[0])
    return s


def lin(c, a=1.0):
    """sRGB (wie im Farbwaehler/Hex) -> linear, das Blender-Nodes erwarten."""
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c], a)


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def add_sun(rot_deg=(50, 0, -35), energy=3.0, shadow=True):
    d = bpy.data.lights.new('Sonne', 'SUN')
    d.energy = energy
    d.angle = 0.0                          # harte Schattenkante
    d.use_shadow = shadow
    o = link(bpy.data.objects.new('Sonne', d))
    o.rotation_euler = [math.radians(a) for a in rot_deg]
    return o


def add_camera(loc=(0, -5, 1.0), target=(0, 0, 0.8), lens=70):
    """70-100 mm: lange Brennweite haelt das Gesicht flach wie eine Zeichnung."""
    d = bpy.data.cameras.new('Kamera')
    d.lens = lens
    o = link(bpy.data.objects.new('Kamera', d))
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = o
    return o


# ---------------------------------------------------------------- Material

def toon_material(name, base, shade=None, threshold=0.45, softness=0.01, highlight=None):
    """Licht -> Shader to RGB -> harte Farbstufen -> Emission.

    shade: (sRGB) Schattenfarbe von Hand waehlen (kuehler und satter), nicht nur dunkler.
    highlight: (Farbe, Schwelle) fuer eine dritte Stufe, z. B. Haarglanz.
    """
    if shade is None:
        shade = (base[0] * 0.62, base[1] * 0.55, base[2] * 0.75)
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*base, 1)
    nt = m.node_tree
    nt.nodes.clear()
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Color'].default_value = (0.8, 0.8, 0.8, 1)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    emi = nt.nodes.new('ShaderNodeEmission')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    cr = ramp.color_ramp
    cr.interpolation = 'LINEAR'
    cr.elements[0].position = max(0.0, threshold - softness)
    cr.elements[0].color = lin(shade)
    cr.elements[1].position = min(1.0, threshold + softness)
    cr.elements[1].color = lin(base)
    if highlight:
        col, at = highlight
        e = cr.elements.new(max(0, at - softness)); e.color = lin(base)
        e = cr.elements.new(min(1, at + softness)); e.color = lin(col)
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], emi.inputs[0])
    nt.links.new(emi.outputs[0], out.inputs[0])
    return m


def flat_material(name, color):
    """Unbeleuchtete Farbe: Augen, Mund, Linien."""
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    nt = m.node_tree
    nt.nodes.clear()
    emi = nt.nodes.new('ShaderNodeEmission')
    emi.inputs[0].default_value = lin(color)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(emi.outputs[0], out.inputs[0])
    return m


def add_outline(obj, thickness=0.003, color=(0.10, 0.05, 0.08)):
    """Umgestuelpte Huelle: Solidify mit gedrehten Normalen + Backface Culling."""
    m = bpy.data.materials.get('Outline') or flat_material('Outline', color)
    m.use_backface_culling = True
    m.use_backface_culling_shadow = True   # sonst wirft die Huelle Schatten auf die Figur
    if m.name not in obj.data.materials:
        obj.data.materials.append(m)
    mod = obj.modifiers.new('Outline', 'SOLIDIFY')
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.use_rim = False
    mod.material_offset = len(obj.data.materials) - 1
    return mod


# ---------------------------------------------------------------- Netze

def mesh_object(name, verts, faces, mat=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
    o = link(bpy.data.objects.new(name, me))
    if mat:
        me.materials.append(mat)
    return o


def tube(path, radii, seg=12, flat=1.0, side=None):
    """Schlauch entlang path. flat<1 = flach gedrueckt (Haarstraehnen). Gibt (verts, faces)."""
    path = [Vector(p) for p in path]
    vs, fs = [], []
    n = len(path)
    prev = None
    for i, p in enumerate(path):
        t = (path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized()
        ref = Vector(side) if side else (prev or (Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((1, 0, 0))))
        a = (ref - t * ref.dot(t)).normalized()
        b = t.cross(a)
        prev = a
        for k in range(seg):
            w = 2 * math.pi * k / seg
            vs.append(p + a * math.cos(w) * radii[i] + b * math.sin(w) * radii[i] * flat)
    for i in range(n - 1):
        for k in range(seg):
            k2 = (k + 1) % seg
            fs.append((i * seg + k, i * seg + k2, (i + 1) * seg + k2, (i + 1) * seg + k))
    fs.append(tuple(range(seg)))
    fs.append(tuple(range((n - 1) * seg, n * seg)))
    return vs, fs


def merge_parts(parts):
    vs, fs = [], []
    for v, f in parts:
        o = len(vs)
        vs += list(v)
        fs += [tuple(i + o for i in q) for q in f]
    return vs, fs


def bezier(p0, p1, p2, p3, n):
    p0, p1, p2, p3 = map(Vector, (p0, p1, p2, p3))
    r = []
    for i in range(n):
        t = i / (n - 1)
        u = 1 - t
        r.append(p0 * u**3 + p1 * 3 * u * u * t + p2 * 3 * u * t * t + p3 * t**3)
    return r


def sphere_normals(obj, center, scale=(1, 1, 1), strength=1.0):
    """Gesichtsnormalen von einer Kugel nehmen -> ruhige, saubere Schattenkante im Gesicht."""
    me = obj.data
    c = Vector(center)
    out = []
    for v in me.vertices:
        d = v.co - c
        sph = Vector((d.x / scale[0]**2, d.y / scale[1]**2, d.z / scale[2]**2)).normalized()
        out.append(v.normal.lerp(sph, strength).normalized())
    me.normals_split_custom_set_from_vertices(out)


# ---------------------------------------------------------------- Rig

def build_armature(name, bones):
    """bones: {name: (head, tail, parent)}"""
    arm = bpy.data.armatures.new(name)
    o = link(bpy.data.objects.new(name, arm))
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT')
    for n, (h, t, p) in bones.items():
        b = arm.edit_bones.new(n)
        b.head, b.tail = h, t
        if p:
            b.parent = arm.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in o.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    return o


def bind(obj, rig, weight_fn):
    """weight_fn(co) -> {bone: gewicht}; wird normalisiert, max. 4 Knochen je Punkt."""
    for v in obj.data.vertices:
        w = sorted(weight_fn(v.co).items(), key=lambda x: -x[1])[:4]
        tot = sum(x for _, x in w) or 1
        for b, x in w:
            if x > 1e-4:
                g = obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b)
                g.add([v.index], x / tot, 'REPLACE')
    m = obj.modifiers.new('Armature', 'ARMATURE')
    m.object = rig
    obj.modifiers.move(len(obj.modifiers) - 1, 0)   # Armature VOR Outline
    obj.parent = rig


def chain_weights(joints, blend):
    """Gewichte entlang einer Knochenkette. joints: [(bone, start, ende), ...] in Reihenfolge."""
    def f(co):
        w = {}
        for i, (b, h, t) in enumerate(joints):
            h, t = Vector(h), Vector(t)
            d = (t - h).normalized()
            into = (co - h).dot(d)
            past = (co - t).dot(d)
            a = 1.0 if i == 0 else min(1, max(0, 0.5 + into / (2 * blend)))
            z = 1.0 if i == len(joints) - 1 else min(1, max(0, 0.5 - past / (2 * blend)))
            w[b] = a * z
        return w
    return f


def pose_rot(rig, bone, rot):
    """Drehung in Figur-Achsen (X = nicken, Y = kippen, Z = drehen), egal wie der Knochen rollt.

    rot: Quaternion oder (x, y, z) in Grad. Wirkt relativ zum Elternknochen.
    """
    pb = rig.pose.bones[bone]
    if not isinstance(rot, Quaternion):
        x, y, z = (math.radians(a) for a in rot)
        rot = Quaternion((0, 0, 1), z) @ Quaternion((0, 1, 0), y) @ Quaternion((1, 0, 0), x)
    rest = pb.bone.matrix_local.to_quaternion()
    q = rest.inverted() @ rot @ rest
    if q.dot(pb.rotation_quaternion) < 0:
        q.negate()                          # sonst dreht die Interpolation den langen Weg
    pb.rotation_quaternion = q
    return pb


def pose_loc(rig, bone, offset):
    pb = rig.pose.bones[bone]
    pb.location = pb.bone.matrix_local.to_3x3().inverted() @ Vector(offset)
    return pb


class Poser:
    """Posen nach Zielen statt nach Winkeln: Knochen in Weltrichtungen zeigen lassen, Glieder zu Punkten fuehren.

    Reihenfolge einhalten: erst Eltern, dann Kinder (Huefte, Wirbelsaeule, Kopf, Arme, Beine).
    """
    def __init__(self, rig, tips=None):
        """tips: {knochen: kind}, falls die Knochenenden nicht zum naechsten Gelenk zeigen (VRM/VRoid)."""
        self.rig, self.B, self.tips = rig, rig.data.bones, tips or {}
        self.D, self.P = {}, {}
        for b in self.B:                                  # Ausgangslage
            self.D[b.name], self.P[b.name] = Quaternion(), b.head_local.copy()

    def _refresh(self, b):
        for c in self.B[b].children:
            self.D[c.name] = self.D[b].copy()
            self.P[c.name] = self.P[b] + self.D[b] @ (c.head_local - self.B[b].head_local)
            pose_rot(self.rig, c.name, Quaternion())
            self._refresh(c.name)

    def world(self, b, D):
        """D: Weltdrehung gegenueber der Ruhepose."""
        par = self.B[b].parent
        Dp = self.D[par.name] if par else Quaternion()
        pose_rot(self.rig, b, Dp.inverted() @ D)
        self.D[b] = D
        self._refresh(b)

    def turn(self, b, x=0, y=0, z=0):
        """Drehung in Grad relativ zum Elternknochen, in Figur-Achsen."""
        q = Quaternion((0, 0, 1), math.radians(z)) @ Quaternion((0, 1, 0), math.radians(y)) @ Quaternion((1, 0, 0), math.radians(x))
        par = self.B[b].parent
        self.world(b, (self.D[par.name] if par else Quaternion()) @ q)

    def move(self, b, offset):
        pose_loc(self.rig, b, offset)
        self.P[b] = self.P[b] + Vector(offset)
        self._refresh(b)

    def tail(self, b):
        return self.B[self.tips[b]].head_local if b in self.tips else self.B[b].tail_local

    def rest_dir(self, b):
        return (self.tail(b) - self.B[b].head_local).normalized()

    def aim(self, b, direction, rest_up=None, up=None):
        """Knochen zeigt in direction. rest_up -> up legt zusaetzlich die Verdrehung fest."""
        r, t = self.rest_dir(b), Vector(direction).normalized()
        if up is None:                                    # kuerzester Weg ab der Elternlage
            par = self.B[b].parent
            Dp = self.D[par.name] if par else Quaternion()
            self.world(b, (Dp @ r).rotation_difference(t) @ Dp)
            return
        def frame(a, u):
            u = Vector(u)
            u = (u - a * u.dot(a)).normalized()
            return Matrix((a, u, a.cross(u))).transposed()
        self.world(b, (frame(t, up) @ frame(r, rest_up).transposed()).to_quaternion())

    def reach(self, upper, lower, target, pole):
        """Zwei-Knochen-IK: Ende von lower landet auf target, Gelenk knickt Richtung pole."""
        A = self.P[upper]
        l1 = (self.B[lower].head_local - self.B[upper].head_local).length
        l2 = (self.tail(lower) - self.B[lower].head_local).length
        v = Vector(target) - A
        d = min(v.length, (l1 + l2) * .999)
        n = v.normalized()
        pol = Vector(pole)
        pol = (pol - n * pol.dot(n)).normalized()
        c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
        joint = A + n * l1 * c + pol * l1 * math.sqrt(max(0, 1 - c * c))
        self.aim(upper, joint - A)
        self.aim(lower, A + n * d - joint)

    def key(self, frame, bones=None):
        for pb in self.rig.pose.bones:
            if bones is None or pb.name in bones:
                pb.keyframe_insert('rotation_quaternion', frame=frame)
                if pb.name in ('root', 'hips'):
                    pb.keyframe_insert('location', frame=frame)


# ---------------------------------------------------------------- Animation

def channelbag(id_block):
    ad = id_block.animation_data
    if not ad or not ad.action:
        return None
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)


def fcurves(id_block):
    """Blender 5.x: action.fcurves gibt es nicht mehr, Kurven liegen im Channelbag."""
    b = channelbag(id_block)
    return list(b.fcurves) if b else []


def set_interpolation(id_block, mode='CONSTANT', easing='AUTO', match=None):
    for fc in fcurves(id_block):
        if match and match not in fc.data_path:
            continue
        for k in fc.keyframe_points:
            k.interpolation = mode
            k.easing = easing
        fc.update()


def on_twos(id_block, step=2, offset=1, match=None):
    """Weiche Animation nachtraeglich 'auf Zweier' setzen (nicht-destruktiv)."""
    for fc in fcurves(id_block):
        if match and match not in fc.data_path:
            continue
        m = fc.modifiers.new('STEPPED')
        m.frame_step = step
        m.frame_offset = offset


def cyclic(id_block):
    for fc in fcurves(id_block):
        if not any(m.type == 'CYCLES' for m in fc.modifiers):
            fc.modifiers.new('CYCLES')


def two_bone(hip, ankle, l1, l2):
    """Bein-IK in der YZ-Ebene, Knie zeigt nach vorn (-Y). Gibt Winkel um X in Grad
    (Oberschenkel, Knie) relativ zu gerade nach unten."""
    dy, dz = ankle[0] - hip[0], ankle[1] - hip[1]
    d = min(math.hypot(dy, dz), (l1 + l2) * 0.9995)
    base = math.atan2(dy, -dz)              # + = nach hinten (+Y)
    a = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    k = math.acos(max(-1, min(1, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2))))
    return math.degrees(base - a), math.degrees(math.pi - k)


def _wave(keys, t):
    """Periodische, weiche Kurve durch gleichmaessig verteilte Keyposen (Catmull-Rom)."""
    n = len(keys)
    x = (t % 1.0) * n
    i = int(x)
    f = x - i
    p0, p1, p2, p3 = (keys[(i + j) % n] for j in (-1, 0, 1, 2))
    return 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f
                  + (3 * p1 - p0 - 3 * p2 + p3) * f**3)


def walk(rig, start=1, cycle=24, cycles=1, step=2, stride=0.34, travel=False, energy=1.0):
    """Laufzyklus: Contact, Down, Passing, Up. step=1 fluessig, 2 = Anime 'auf Zweier', 3 = Dreier.

    travel=True bewegt die Figur wirklich vorwaerts, im SELBEN Raster wie die Posen.
    Faehrt der Root weich, waehrend die Posen stehen, rutschen die Fuesse.
    """
    B = rig.data.bones
    hipL, knee, ank = B['thigh.L'].head_local, B['shin.L'].head_local, B['foot.L'].head_local
    l1, l2 = (knee - hipL).length, (ank - knee).length
    e = energy
    keys = []
    total = cycle * cycles
    frames = list(range(0, total, step)) + [total]
    for fr in frames:
        f = start + fr
        t = fr / cycle
        # Becken: tief bei Down (1/8), hoch bei Up (3/8); zweimal pro Zyklus
        bob = -0.022 + _wave([-0.006, -0.024, 0.004, 0.012], t * 2) * e
        sway = 0.012 * math.sin(2 * math.pi * t) * e
        pose_loc(rig, 'hips', (sway, 0, bob))
        twist = -7 * math.cos(2 * math.pi * t) * e   # Becken geht MIT dem vorderen Bein
        pose_rot(rig, 'hips', (0, 0, twist))
        for side, ph in (('L', 0.0), ('R', 0.5)):
            u = (t + ph) % 1.0
            if u < 0.5:                     # Standbein: Fuss faehrt linear zurueck
                y = -stride / 2 + stride * (u / 0.5)
                z = 0.0
                toe = 14 * max(0, 1 - u / 0.08) - 26 * max(0, (u - 0.38) / 0.12)
            else:                           # Schwungbein
                s = (u - 0.5) / 0.5
                ss = s * s * (3 - 2 * s)
                y = stride / 2 - stride * ss
                z = 0.085 * math.sin(math.pi * s) ** 1.2 * e
                toe = -26 * (1 - s) ** 2 + 14 * s**3
            heel = 0.035 * max(0, (u - 0.38) / 0.12) if u < 0.5 else 0.035 * max(0, 1 - (u - 0.5) / 0.15)
            hx = (hipL.x if side == 'L' else -hipL.x) * math.sin(math.radians(twist))
            th, kn = two_bone((hipL.y + hx, hipL.z + bob), (ank.y + y, ank.z + z + heel), l1, l2)
            # Beckendrehung aus dem Bein herausrechnen, damit der Fuss geradeaus zeigt
            un = Quaternion((0, 0, 1), -math.radians(twist))
            pose_rot(rig, f'thigh.{side}', un @ Quaternion((1, 0, 0), math.radians(th)))
            pose_rot(rig, f'shin.{side}', (kn, 0, 0))
            pose_rot(rig, f'foot.{side}', (-(th + kn) - toe, 0, 0))
        pose_rot(rig, 'spine', (3 * e, 0, -twist * 0.8))
        pose_rot(rig, 'chest', (0, 0, -twist * 1.2))
        # Kopf bleibt ruhig und kommt minimal verspaetet (Overlap)
        lag = t - 0.04
        pose_rot(rig, 'head', (-2 + 1.6 * math.sin(4 * math.pi * lag) * e, 0, twist))
        for side, sg in (('L', 1), ('R', -1)):
            sw = 24 * math.cos(2 * math.pi * t) * sg * e      # Arm gegen gleichseitiges Bein
            sw2 = 24 * math.cos(2 * math.pi * (t - 0.05)) * sg * e
            pose_rot(rig, f'upper_arm.{side}', (sw, -sg * ARM_DOWN, 0))
            pose_rot(rig, f'forearm.{side}', (-16 + 0.35 * min(0, sw2), 0, 0))
        for i, n in enumerate(b.name for b in B if b.name.startswith('hair')):
            pose_rot(rig, n, (4 + 5 * math.sin(4 * math.pi * (t - 0.12 - 0.04 * i)) * e, 0, 0))
        if travel:
            pose_loc(rig, 'root', (0, -2 * stride * t, 0))
            rig.pose.bones['root'].keyframe_insert('location', frame=f)
        rig.pose.bones['hips'].keyframe_insert('location', frame=f)
        for pb in rig.pose.bones:
            if pb.name != 'root':
                pb.keyframe_insert('rotation_quaternion', frame=f)
        keys.append(f)
    set_interpolation(rig, 'CONSTANT' if step > 1 else 'LINEAR')
    s = bpy.context.scene
    s.frame_start, s.frame_end = start, start + total - 1   # letzter Key == erster, nicht doppelt rendern
    return keys


ARM_DOWN = 0.0   # wird vom Figurenbauer gesetzt, falls die Arme in T-/A-Pose gebaut sind


def shape_key(obj, name, fn):
    if not obj.data.shape_keys:
        obj.shape_key_add(name='Basis')
    k = obj.shape_key_add(name=name)
    k.value = 0.0                          # in 5.3 startet ein neuer Key sonst mit 1
    for i, v in enumerate(obj.data.vertices):
        k.data[i].co = fn(v.co.copy())
    return k


def key_shape(obj, name, frames_values):
    kb = obj.data.shape_keys.key_blocks[name]
    for f, v in frames_values:
        kb.value = v
        kb.keyframe_insert('value', frame=f)
    set_interpolation(obj.data.shape_keys, 'CONSTANT', match=f'"{name}"')


def blink(objs, frame):
    """Anime-Blinzeln: zu in 2 Bildern, 2 halten, auf in 4. Nie linear durchblenden."""
    for o in objs:
        key_shape(o, 'blink', [(frame - 1, 0), (frame, 0.6), (frame + 2, 1), (frame + 4, 0.5), (frame + 6, 0)])


# ---------------------------------------------------------------- Pruefen und Ausgeben

def foot_slide(rig, start, end, bone='foot.L', ground=0.006):
    """(groesster Rutsch in m/Bild, Anzahl Bodenbilder). Braucht walk(travel=True).

    Gut: Rutsch < 0.005 * step UND rund 40 % der Bilder am Boden. Wenige Bodenbilder heissen:
    der Fuss schwebt (Bein zu kurz fuer die Schrittlaenge), nicht dass alles stimmt.
    """
    s = bpy.context.scene
    rest = rig.data.bones[bone].head_local.z
    worst, last, n = 0.0, None, 0
    for f in range(start, end + 1):
        s.frame_set(f)
        p = rig.matrix_world @ rig.pose.bones[bone].head
        if p.z - rest < ground:
            n += 1
            if last is not None:
                worst = max(worst, (p.xy - last.xy).length)
            last = p.copy()
        else:
            last = None
    return worst, n


def render_frames(outdir, frames=None, hold=1):
    """hold=2: 'auf Zweier' nur jedes 2. Bild rendern und kopieren (halbe Zeit).
    Nur wenn sich auch Kamera und Effekte in diesem Raster bewegen."""
    s = bpy.context.scene
    os.makedirs(outdir, exist_ok=True)
    s.render.image_settings.file_format = 'PNG'
    frames = frames or range(s.frame_start, s.frame_end + 1)
    files = []
    for i, f in enumerate(frames, 1):
        s.render.filepath = os.path.join(outdir, f'{i:04d}.png')
        if hold > 1 and (i - 1) % hold:
            shutil.copyfile(files[-1], s.render.filepath)
            files.append(s.render.filepath)
            continue
        s.frame_set(f)
        bpy.ops.render.render(write_still=True)
        files.append(s.render.filepath)
    return files


def contact_sheet(outdir, out, cols=4, width=480):
    """Alle Bilder auf ein Blatt: schnellste Kontrolle von Posen und Boegen."""
    n = len([x for x in os.listdir(outdir) if x.endswith('.png')])
    rows = math.ceil(n / cols)
    subprocess.run([shutil.which('ffmpeg') or 'ffmpeg', '-y', '-loglevel', 'error', '-i',
                    os.path.join(outdir, '%04d.png'), '-vf',
                    f'scale={width}:-1,tile={cols}x{rows}', '-frames:v', '1', out], check=True)


def make_mp4(outdir, out, fps=24, loops=1):
    subprocess.run([shutil.which('ffmpeg') or 'ffmpeg', '-y', '-loglevel', 'error',
                    '-stream_loop', str(loops - 1), '-framerate', str(fps), '-i',
                    os.path.join(outdir, '%04d.png'), '-c:v', 'libx264', '-crf', '16',
                    '-pix_fmt', 'yuv420p', out], check=True)
