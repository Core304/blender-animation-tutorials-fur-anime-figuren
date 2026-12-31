"""Vorschau: python bild.py ausgabe.png breite hoehe proben  name[:dreh] ..."""
import math
import sys
import bpy
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import figuren, monster
from werkzeug import material_fuer, objekt, zu_blender
from mathutils import Euler, Matrix, Vector

ziel, B, H, proben, *namen = sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
alle = {f.__name__: f for f in figuren.HELDEN + monster.MONSTER}
x, hoch, vorn = 0.0, 0, 0
for n in namen:
    name, _, w = n.partition(":")
    f = alle[name]()
    netze = f.netze()
    w, _, pose = w.partition("p")
    if pose:
        w = w or "0"
        P = figuren.POSEN[name]

        def mat(t):
            elt, g = figuren.GELENKE[t]
            m = Matrix.Translation(g) @ Euler([math.radians(a) for a in P.get(t, (0, 0, 0))], "YXZ").to_matrix().to_4x4() @ Matrix.Translation([-a for a in g])
            return (mat(elt) @ m) if elt else m
        for t, (V, T, N, C) in list(netze.items()):
            m = mat(t.split("_")[0])
            r = m.to_3x3()
            netze[t] = ([m @ p for p in V], T, [r @ n for n in N], C)
    tris = sum(len(v[1]) // 3 for v in netze.values())
    pts = [p for v in netze.values() for p in v[0]]
    a = math.radians(float(w or 0))
    m = Matrix.Rotation(a, 4, "Z")
    ps = [m @ zu_blender(p) for p in pts]
    lo, hi = min(p.x for p in ps), max(p.x for p in ps)
    # Kamera steht auf +y, darum laeuft x nach links
    x -= hi
    obs = [objekt(f"{name}_{t}", v, material_fuer(t), sc.collection) for t, v in netze.items()]
    for o in obs:
        o.matrix_world = Matrix.Translation((x, 0, -min(p.z for p in ps))) @ m
    x += lo - (hi - lo) * 0.06 - 0.25
    hoch = max(hoch, max(p.z for p in ps) - min(p.z for p in ps))
    print(name, "Dreiecke", tris, "Teile", len(netze))
mitte, breite = x / 2, -x

def licht(pos, gr, staerke, farbe, zielp):
    l = bpy.data.lights.new("l", "AREA")
    l.size, l.energy, l.color = gr, staerke, farbe
    l.specular_factor = 0.35
    o = bpy.data.objects.new("l", l)
    o.location = pos
    o.rotation_euler = (Vector(zielp) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    o.visible_glossy = False
    sc.collection.objects.link(o)
g = max(breite, hoch * 1.6)
z = (mitte, 0, hoch * 0.5)
licht((mitte + g * 0.5, g * 0.9, hoch + g * 0.5), g * 0.5, 30 * g * g, (1, 0.95, 1), z)
licht((mitte - g * 0.8, g * 0.6, hoch * 0.6), g * 0.5, 10 * g * g, (0.62, 0.7, 1), z)
licht((mitte + g * 0.7, -g * 0.6, hoch * 1.1), g * 0.35, 15 * g * g, (0.72, 0.3, 1), z)
licht((mitte - g * 0.7, -g * 0.6, hoch * 1.0), g * 0.35, 12 * g * g, (0.2, 0.75, 1), z)
wo = bpy.data.worlds.new("w")
sc.world = wo
wo.use_nodes = True
wo.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.03, 0.13, 1)
wo.node_tree.nodes["Background"].inputs[1].default_value = 1.0
# Himmel im Bild so dunkel wie der ferne Boden, sonst sieht man einen Horizont
nt = wo.node_tree
dunkel, mix, strahl = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeLightPath")
dunkel.inputs[0].default_value = (0.0092, 0.0062, 0.026, 1)
nt.links.new(strahl.outputs["Is Camera Ray"], mix.inputs[0])
nt.links.new(nt.nodes["Background"].outputs[0], mix.inputs[1])
nt.links.new(dunkel.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], nt.nodes["World Output"].inputs[0])
bpy.ops.mesh.primitive_plane_add(size=g * 400, location=(mitte, 0, 0))
bm = bpy.data.materials.new("Boden")
bm.use_nodes = True
p = bm.node_tree.nodes["Principled BSDF"]
p.inputs["Base Color"].default_value = (0.03, 0.02, 0.08, 1)
p.inputs["Roughness"].default_value = 0.6
bpy.context.object.data.materials.append(bm)
cam = bpy.data.cameras.new("k")
cam.lens = 70
ko = bpy.data.objects.new("k", cam)
sc.collection.objects.link(ko)
sc.camera = ko
sc.render.resolution_x, sc.render.resolution_y = int(B), int(H)
asp = int(B) / int(H)
ab = max(breite / asp, hoch * 1.12) * 1.06 * asp / (36 / 70)
ko.location = (mitte, ab, hoch * 0.5 + ab * 0.12)
ko.rotation_euler = (Vector((mitte, 0, hoch * 0.49)) - ko.location).to_track_quat("-Z", "Y").to_euler()
sc.render.engine = "CYCLES"
sc.cycles.samples = int(proben)
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.render.filepath = ziel
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
