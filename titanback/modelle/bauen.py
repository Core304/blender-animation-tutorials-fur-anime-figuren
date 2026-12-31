"""Baut alle Figuren und schreibt
  src/client/Modelldaten/<figur>_<n>.luau   Meshdaten fuer das Spiel (werden beim Start gebaut)
  modelle/fbx/<figur>.fbx                   zum Hochladen mit dem 3D-Importer in Studio
Aufruf: python modelle/bauen.py [figur ...]      (Python 3.13, pip install bpy==5.3.1)"""
import base64
import os
import struct
import sys

ORT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ORT)
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import figuren  # noqa: E402
import monster  # noqa: E402
from werkzeug import material_fuer, misch, objekt  # noqa: E402

DATEN = os.path.join(ORT, "..", "src", "client", "Modelldaten")
FBX = os.path.join(ORT, "fbx")
GRENZE = 170_000  # Roblox-Skripte duerfen hoechstens 200.000 Zeichen haben


def licht_trennen(f):
    """Jede Leuchtfarbe wird ein eigenes Teil, weil Neon in Roblox nur eine Farbe je Teil kennt."""
    farben = {}
    for name in [n for n in f.teile if n.endswith("_licht")]:
        gruppen = {}
        for stueck in f.teile.pop(name):
            c = stueck[2]
            c = c if len(c) == 3 else misch(c[0], c[1], 0.45)
            gruppen.setdefault(tuple(round(x, 3) for x in c), []).append((stueck[0], stueck[1], c, stueck[3]))
        for i, (c, l) in enumerate(gruppen.items()):
            n = name + (str(i + 1) if i else "")
            f.teile[n] = l
            farben[n] = c
    return farben


def okta(n):
    s = abs(n.x) + abs(n.y) + abs(n.z) or 1
    x, y = n.x / s, n.y / s
    if n.z < 0:
        x, y = (1 - abs(y)) * (1 if x >= 0 else -1), (1 - abs(x)) * (1 if y >= 0 else -1)
    return round(max(-1, min(1, x)) * 127) + 127, round(max(-1, min(1, y)) * 127) + 127


def packe(netz, hell):
    V, T, N, C = netz
    benutzt = [V[i] for i in set(T)]
    lo = Vector([min(p[k] for p in benutzt) for k in range(3)])
    hi = Vector([max(p[k] for p in benutzt) for k in range(3)])
    gr = Vector([max(1e-3, hi[k] - lo[k]) for k in range(3)])
    ecken, idx, liste = {}, [], []
    for t, n, c in zip(T, N, C):
        p = V[t]
        q = tuple(round((p[k] - lo[k]) / gr[k] * 65535) for k in range(3))
        # Farben leicht runden, damit sich mehr Ecken teilen lassen
        k = q + okta(n) + ((0, 0, 0) if hell else tuple(min(255, round(x * 255 / 3) * 3) for x in c))
        if k not in ecken:
            ecken[k] = len(ecken)
            liste.append(k)
        idx.append(ecken[k])
    dreiecke = [idx[i:i + 3] for i in range(0, len(idx), 3) if len(set(idx[i:i + 3])) == 3]
    assert len(liste) < 65536
    raus = struct.pack("<II", len(liste), len(dreiecke))
    raus += b"".join(struct.pack("<3H", *k[:3]) for k in liste) + b"".join(bytes(k[3:5]) for k in liste)
    if not hell:
        raus += b"".join(bytes(k[5:]) for k in liste)
    raus += b"".join(struct.pack("<3H", *d) for d in dreiecke)
    return (lo + hi) / 2, gr, raus, len(liste), len(dreiecke)


def v3(p):
    return "Vector3.new(%s)" % ", ".join(("%.4f" % x).rstrip("0").rstrip(".") for x in p)


def main(namen):
    os.makedirs(DATEN, exist_ok=True)
    os.makedirs(FBX, exist_ok=True)
    for bau in figuren.HELDEN + monster.MONSTER:
        name = bau.__name__
        if namen and name not in namen:
            continue
        bpy.ops.wm.read_factory_settings(use_empty=True)
        f = bau()
        farben = licht_trennen(f)
        netze = f.netze()
        for alt in os.listdir(DATEN):
            if alt.startswith(name + "_"):
                os.remove(os.path.join(DATEN, alt))
        gelenke = {}
        for t, p in monster.GELENKE.get(name, {}).items():
            gelenke[t] = p
            gelenke[t[:-1] + "L"] = (-p[0], p[1], p[2])
        bloecke, eck, drei = [], 0, 0
        for t, netz in netze.items():
            mitte, gr, roh, ne, nd = packe(netz, t in farben)
            eck, drei = eck + ne, drei + nd
            g = gelenke.get(t.split("_")[0])
            zeile = "\t%s = {\n\t\tmitte = %s,\n\t\tgroesse = %s,\n" % (t, v3(mitte), v3(gr))
            if g:
                zeile += "\t\tgelenk = %s,\n" % v3(g)
            if t in farben:
                zeile += "\t\tlicht = Color3.fromRGB(%d, %d, %d),\n" % tuple(round(x * 255) for x in farben[t])
            if "_metall" in t:
                zeile += "\t\tmetall = true,\n"
            zeile += '\t\tnetz = "%s",\n\t},\n' % base64.b64encode(roh).decode()
            assert len(zeile) < GRENZE, (name, t, len(zeile))
            if not bloecke or len(bloecke[-1]) + len(zeile) > GRENZE:
                bloecke.append("")
            bloecke[-1] += zeile
        for i, b in enumerate(bloecke):
            with open(os.path.join(DATEN, "%s_%d.luau" % (name, i + 1)), "w") as d:
                d.write("-- Erzeugt von modelle/bauen.py, nicht von Hand aendern.\nreturn {\n%s}\n" % b)
        for t, netz in netze.items():
            objekt("%s_%s" % (name, t), netz, material_fuer(t), bpy.context.scene.collection)
        bpy.ops.export_scene.fbx(filepath=os.path.join(FBX, name + ".fbx"), object_types={"MESH"}, colors_type="SRGB", mesh_smooth_type="OFF", bake_anim=False, axis_forward="-Z", axis_up="Y")
        print("FIGUR %-10s %5d Dreiecke %5d Ecken %2d Teile %d Module %4d KB" % (name, drei, eck, len(netze), len(bloecke), sum(map(len, bloecke)) // 1024), flush=True)


main(sys.argv[1:])
