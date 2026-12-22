"""VRM-Modell (z. B. aus VRoid Studio) ohne Add-on laden, Toon-Look geben, Mimik und Finger steuern.

Nach dem Laden schaut die Figur nach -Y, +X ist ihre linke Seite (wie bei figur3d.py), Masse in Metern.
Lizenz der Datei immer mit lizenz() pruefen: nur Modelle verwenden, deren Regeln das erlauben.
"""
import json
import math
import os
import shutil
import struct
import tempfile

import bpy
from mathutils import Matrix, Quaternion, Vector
import anime_kit as ak

KURZ = {'hips': 'C_Hips', 'spine': 'C_Spine', 'chest': 'C_Chest', 'upper_chest': 'C_UpperChest', 'neck': 'C_Neck', 'head': 'C_Head'}
for _s in 'LR':
    for _k, _v in dict(shoulder='Shoulder', upper_arm='UpperArm', forearm='LowerArm', hand='Hand', thigh='UpperLeg', shin='LowerLeg', foot='Foot', toe='ToeBase').items():
        KURZ[f'{_k}.{_s}'] = f'{_s}_{_v}'


def header(path):
    b = open(path, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    return json.loads(b[20:20 + n])


def lizenz(path):
    m = header(path)['extensions']['VRM']['meta']
    return {k: m.get(k) for k in ('title', 'author', 'licenseName', 'commercialUssageName', 'violentUssageName', 'otherLicenseUrl')}


def B(name):
    """Kurzname -> VRoid-Knochen, z. B. B('hand.R')."""
    return 'J_Bip_' + KURZ[name]


class Figur:
    def __init__(self, path):
        js = header(path)
        tmp = os.path.join(tempfile.mkdtemp(), 'figur.glb')
        shutil.copyfile(path, tmp)                       # VRM ist glTF mit Zusatzdaten
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=tmp)
        new = [o for o in bpy.data.objects if o not in before]
        self.rig = next(o for o in new if o.type == 'ARMATURE')
        self.meshes = {}
        turn = Matrix.Rotation(math.pi, 4, 'Z')
        for o in new:
            if o.type == 'MESH' and o.find_armature():
                o.data.transform(o.matrix_world, shape_keys=True)
                o.data.transform(turn, shape_keys=True)
                o.matrix_world = Matrix()
                self.meshes[o.name.split('.')[0]] = o
            elif o.type != 'ARMATURE':
                bpy.data.objects.remove(o)
        self.rig.data.transform(turn @ self.rig.matrix_world)
        self.rig.matrix_world = Matrix()
        for o in self.meshes.values():
            o.matrix_parent_inverse = Matrix()
            o.matrix_basis = Matrix()
        for pb in self.rig.pose.bones:
            pb.rotation_mode = 'QUATERNION'
            pb.custom_shape = None
        # Mimik: Gruppen der VRM-Datei -> Shape Keys
        self.mimik = {}
        for g in js['extensions']['VRM']['blendShapeMaster']['blendShapeGroups']:
            self.mimik[g['name']] = [(b['index'], b['weight'] / 100) for b in g.get('binds', [])]
        self.face = next(o for o in self.meshes.values() if o.data.shape_keys)

    def ausdruck(self, frame=None, **werte):
        """ausdruck(Angry=.8, A=.3): mischt die Gesichter der VRM-Datei."""
        kb = self.face.data.shape_keys.key_blocks
        soll = {}
        for name, w in werte.items():
            for i, k in self.mimik[name]:
                soll[i] = min(1, soll.get(i, 0) + w * k)
        for i in range(1, len(kb)):
            kb[i].value = soll.get(i - 1, 0)
            if frame is not None:
                kb[i].keyframe_insert('value', frame=frame)

    def gesicht_ruhig(self, center, scale, strength=.9):
        """Kugelnormalen der Ruhepose als Attribut 'kugel' speichern (fuer toon(..., kugel='kugel'))."""
        me = self.face.data
        at = me.attributes.new('kugel', 'FLOAT_VECTOR', 'POINT')
        for v in me.vertices:
            d = v.co - Vector(center)
            k = Vector((d.x / scale[0] ** 2, d.y / scale[1] ** 2, d.z / scale[2] ** 2)).normalized()
            at.data[v.index].vector = v.normal.lerp(k, strength).normalized()

    def gesichtslicht(self, p, sonne, frame=None):
        """Nach jeder Kopfdrehung aufrufen: rechnet die Lichtrichtung in den Raum des Kopfes um."""
        for m in self.face.data.materials:
            n = m.node_tree.nodes.get('Licht')
            if n:
                n.inputs[1].default_value = p.D[B('head')].inverted() @ Vector(sonne).normalized()
                if frame is not None:
                    n.inputs[1].keyframe_insert('default_value', frame=frame)

    def materialien(self):
        r = []
        for o in self.meshes.values():
            r += [m for m in o.data.materials if m and m not in r]
        return r


def toon(mat, shade, threshold=.35, softness=.015, tint=(1, 1, 1), lit=True, strength=1.0, clip=True,
         verlauf=None, sonne=None, spitze=None, kugel=None):
    """Textur bleibt, Licht wird zur harten Zeichentrick-Stufe: hell = Textur, dunkel = Textur x Schattenfarbe.

    verlauf: [(helligkeit, farbe), ...] faerbt die Textur um und behaelt ihre Falten und Straehnen.
    sonne:   Richtung zum Licht. Schattiert nur nach Normale, ohne Schlagschatten (Gesicht, Haare).
    kugel:   Name eines Vektor-Attributs mit Ruhe-Normalen (siehe Figur.gesicht_ruhig): der Gesichtsschatten
             bleibt sauber, auch wenn Mund und Brauen sich bewegen.
    spitze:  (farbe, staerke, bis_v) laesst Haarspitzen leuchten (VRoid: UV v = 0 ist die Spitze).
    """
    t = mat.node_tree
    img = None
    bsdf = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf and bsdf.inputs['Base Color'].links:
        todo = [bsdf.inputs['Base Color'].links[0].from_node]
        while todo and not img:
            n = todo.pop()
            if n.type == 'TEX_IMAGE':
                img = n.image
            todo += [l.from_node for i in n.inputs for l in i.links]
    if not img:
        img = next((n.image for n in t.nodes if n.type == 'TEX_IMAGE' and n.image), None)
    t.nodes.clear()
    N, L = t.nodes.new, t.links.new
    out, emi = N('ShaderNodeOutputMaterial'), N('ShaderNodeEmission')
    emi.inputs[1].default_value = strength
    col = N('ShaderNodeMix'); col.data_type, col.blend_type = 'RGBA', 'MULTIPLY'
    col.name = 'Farbe'
    col.inputs[0].default_value = 1
    col.inputs[7].default_value = ak.lin(tint)
    if img:
        tex = N('ShaderNodeTexImage'); tex.image = img; tex.name = 'Textur'
        c0 = tex.outputs[0]
        if verlauf:
            bw, vr = N('ShaderNodeRGBToBW'), N('ShaderNodeValToRGB')
            el = vr.color_ramp.elements
            el[0].position, el[0].color = verlauf[0][0], ak.lin(verlauf[0][1])
            el[1].position, el[1].color = verlauf[-1][0], ak.lin(verlauf[-1][1])
            for at, farbe in verlauf[1:-1]:
                el.new(at).color = ak.lin(farbe)
            L(c0, bw.inputs[0]); L(bw.outputs[0], vr.inputs[0])
            c0 = vr.outputs[0]
        L(c0, col.inputs[6])
    else:
        col.inputs[6].default_value = (1, 1, 1, 1)
    c = col.outputs[2]
    if lit:
        d, s, r = N('ShaderNodeBsdfDiffuse'), N('ShaderNodeShaderToRGB'), N('ShaderNodeValToRGB')
        d.inputs[0].default_value = (.8, .8, .8, 1)
        e = r.color_ramp.elements
        e[0].position, e[0].color = threshold - softness, ak.lin(shade)
        e[1].position, e[1].color = threshold + softness, (1, 1, 1, 1)
        if sonne is None:
            L(d.outputs[0], s.inputs[0]); L(s.outputs[0], r.inputs[0])
        else:
            t.nodes.remove(d); t.nodes.remove(s)
            geo, dot = N('ShaderNodeNewGeometry'), N('ShaderNodeVectorMath')
            dot.name = 'Licht'
            if kugel:
                t.nodes.remove(geo)
                geo = N('ShaderNodeAttribute')
                geo.attribute_name = kugel
            dot.operation = 'DOT_PRODUCT'
            dot.inputs[1].default_value = Vector(sonne).normalized()
            L(geo.outputs['Vector' if kugel else 'Normal'], dot.inputs[0]); L(dot.outputs['Value'], r.inputs[0])
        m = N('ShaderNodeMix'); m.data_type, m.blend_type = 'RGBA', 'MULTIPLY'
        m.inputs[0].default_value = 1
        L(c, m.inputs[6]); L(r.outputs[0], m.inputs[7])
        c = m.outputs[2]
    if spitze:
        farbe, k, bis = spitze
        uv, sep, mr, m = N('ShaderNodeUVMap'), N('ShaderNodeSeparateXYZ'), N('ShaderNodeMapRange'), N('ShaderNodeMix')
        mr.interpolation_type = 'SMOOTHSTEP'
        mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 0, bis, 1, 0
        m.data_type = 'RGBA'
        m.inputs[7].default_value = (*[x * k for x in ak.lin(farbe)[:3]], 1)
        L(uv.outputs[0], sep.inputs[0]); L(sep.outputs[1], mr.inputs[0]); L(mr.outputs[0], m.inputs[0]); L(c, m.inputs[6])
        c = m.outputs[2]
    L(c, emi.inputs[0])
    if img and clip:                         # Wimpern, Haarspitzen, Augen: Alpha der Textur
        mix, tr = N('ShaderNodeMixShader'), N('ShaderNodeBsdfTransparent')
        L(tex.outputs[1], mix.inputs[0]); L(tr.outputs[0], mix.inputs[1]); L(emi.outputs[0], mix.inputs[2])
        L(mix.outputs[0], out.inputs[0])
        mat.surface_render_method = 'DITHERED'
    else:
        L(emi.outputs[0], out.inputs[0])
    mat.use_backface_culling = False
    return img


TIPS = {}
for _s in 'LR':
    for _a, _b in (('shoulder', 'upper_arm'), ('upper_arm', 'forearm'), ('forearm', 'hand'), ('thigh', 'shin'), ('shin', 'foot'), ('foot', 'toe')):
        TIPS[B(f'{_a}.{_s}')] = B(f'{_b}.{_s}')
    TIPS[B(f'hand.{_s}')] = f'J_Bip_{_s}_Middle1'
    for _i, _n in ((1, 'Thumb2'), (2, 'Thumb3'), (3, 'Thumb3_end')):
        TIPS[f'J_Bip_{_s}_Thumb{_i}'] = f'J_Bip_{_s}_{_n}'


class Poser(ak.Poser):
    """Wie ak.Poser, versteht aber die Kurznamen ('hand.R') fuer VRoid-Knochen."""
    def __init__(self, rig):
        super().__init__(rig, TIPS)

    def world(self, b, D):
        super().world(self.n(b), D)

    @staticmethod
    def n(b):
        return B(b) if b in KURZ else b

    def turn(self, b, **k):
        super().turn(self.n(b), **k)

    def move(self, b, o):
        super().move(self.n(b), o)

    def aim(self, b, *a, **k):
        super().aim(self.n(b), *a, **k)

    def reach(self, a, b, *r, **k):
        super().reach(self.n(a), self.n(b), *r, **k)


def neue_knochen(rig, bones):
    """{name: (kopf, ende, eltern)} an ein vorhandenes Rig haengen (Umhang, Zoepfe, Baender)."""
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = rig.data.edit_bones
    for n, (h, t, p) in bones.items():
        e = eb.new(n)
        e.head, e.tail, e.parent = h, t, eb[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    for n in bones:
        rig.pose.bones[n].rotation_mode = 'QUATERNION'


def faust(p, seite, staerke=1.0, daumen=1.0):
    """Finger um einen Griff schliessen (Griff liegt quer unter der Handflaeche). p: Poser, seite 'L'/'R'."""
    g = 1 if seite == 'L' else -1
    for f in ('Index', 'Middle', 'Ring', 'Little'):
        for i, a in enumerate((66, 82, 48), 1):
            p.turn(f'J_Bip_{seite}_{f}{i}', y=g * a * staerke)
    D = p.D[B(f'hand.{seite}')].copy()
    for i, d in enumerate(((.50, -.62, -.60), (.90, -.35, -.15), (.92, -.05, .30)), 1):   # legt sich ueber die Finger
        b = f'J_Bip_{seite}_Thumb{i}'
        ruhe = p.rest_dir(b)
        p.aim(b, D @ ruhe.lerp(Vector((g * d[0], d[1], d[2])).normalized(), daumen))
