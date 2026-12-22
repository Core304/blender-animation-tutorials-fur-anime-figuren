---
name: anime-figur-3d
description: 3D-Anime-Figuren in Blender bauen - Kopf, grosse Augen, Haarstraehnen, Kleidung, Rig, Toon-/Cel-Shading, Konturlinien. Immer nutzen, wenn jemand eine Anime-Figur, Manga-, Chibi- oder VTuber-Figur, einen stilisierten 3D-Charakter oder einen Anime-Look bzw. Toon-Shader in Blender moechte, auch wenn nur "mach mir eine Figur" gesagt wird.
---

# Anime-Figur in 3D

Ein Anime-Look entsteht aus Silhouette, Augen und kontrolliertem Schatten, nicht aus vielen Polygonen.

## Schnellstart

Skripte liegen in `../../scripts/` (relativ zu dieser Datei):

```bash
bash ../../scripts/setup.sh                      # einmal pro Container
~/blender-venv/bin/python ../../scripts/figur3d.py --out ./ausgabe            # 4 Ansichten + .blend
~/blender-venv/bin/python ../../scripts/figur3d.py --out ./ausgabe --anim walk --step 2
```

`figur3d.py` ist die Vorlage: Farben in `LOOK`, Kopfform in `head_point`, Frisur in den `lock(...)`-Zeilen, Proportionen in `bones()`. Fuer eine neue Figur kopieren und anpassen. `anime_kit.py` enthaelt die Bausteine. Erster EEVEE-Start ohne Grafikkarte dauert rund 30 s (Shader), danach wenige Sekunden je Bild.

## Hochwertige Figur: mit Grundmodell beginnen

Gesicht, Haare und Haende aus Grundformen per Skript sehen schnell nach Bastelarbeit aus. Fuer eine Figur, die gut aussehen soll, ein fertiges VRM-Grundmodell nehmen und Kleidung, Farben, Waffe, Pose und Effekte selbst bauen:

```bash
~/blender-venv/bin/python ../../scripts/blitzkrieger.py --out ./ausgabe --bild held heldnah --blend
~/blender-venv/bin/python ../../scripts/blitzkrieger.py --out ./ausgabe --bild vorne hinten gesicht --basis eigenes.vrm
```

`blitzkrieger.py` ist die Vorlage (Schwertkaempfer mit Blitzen), `vrm_figur.py` die Bausteine:

- `Figur(pfad)` laedt eine VRM-Datei ohne Add-on, dreht sie nach -Y; `ausdruck(Angry=.8, E=.2)` mischt Gesichter.
- `lizenz(pfad)` **vor der Benutzung** lesen. Frei (CC0) sind die VRoid-Beispiele HairSample_Male, Sakurada_Fumiriya, Sendagaya_Shibu, Darkness_Shibu (Repo madjin/vrm-samples). AvatarSample_A/B/C haben eigene Bedingungen. Dem Nutzer sagen, worauf die Figur aufbaut.
- `toon(mat, schatten, verlauf=...)` faerbt die Textur um und behaelt Falten und Straehnen; `spitze=` laesst Haarspitzen leuchten.
- `Poser` posiert nach Zielen: `aim('forearm.R', richtung)`, `reach('thigh.L', 'shin.L', punkt, knierichtung)`. Eltern vor Kindern; `move('hips', ...)` zuerst, weil es alle Kinder zuruecksetzt. `faust(p, 'R')` schliesst die Finger um einen Griff.

Was beim Bauen den Unterschied machte:

- **Gesichtsschatten aus Ruhe-Normalen** (`gesicht_ruhig`, `toon(kugel=...)`, `gesichtslicht`). Echte Schlagschatten und verformte Normalen geben Flecken an Nase und Mundwinkel.
- **Kleidung unter Guertel, Schienen und Stiefeln schmaler ziehen**, dann die Huelle darauf messen. Sonst wird alles klobig. Beim Bein nur die Flaechen dieses Beins messen.
- **Zusatzstraehnen** breit, flach und in Windrichtung; gerade Stacheln sehen aus wie eine Krone.
- **Klinge zeigt die flache Seite zur Kamera**, Blitze an der Klinge duenn halten, sonst verschwindet das Schwert im Licht.
- **Hintergrund** in wenigen, nahe beieinander liegenden Farbstufen, der hellste Fleck hinter der Figur.
- Kleinteile auf Stoff (Embleme) bekommen die Gewichte des naechsten Stoffpunkts, sonst tauchen sie beim Beugen ein.

## Weg waehlen

| Ziel | Weg |
|---|---|
| Figur, die wirklich gut aussehen soll | CC0- oder eigenes VRM + `blitzkrieger.py` als Vorlage |
| Einfache Uebungsfigur, alles selbst per Skript | `figur3d.py` anpassen |
| Eigene Figur gestalten | VRoid Studio (kostenlos) -> VRM -> `--basis datei.vrm` |
| Hochwertige Hauptfigur | Von Hand nach Vorlagenblatt modellieren, danach Shading und Rig aus diesem Skill |
| Aus Bild oder Text generiert | Meshy-Skill, falls vorhanden; danach Retopologie und Toon-Material |

## Reihenfolge

1. **Vorlage klaeren**: Alter/Typ, Kopfzahl, Frisur, Kleidung, 3-5 Farben. Vorder- und Seitenansicht in gleicher Hoehe.
2. **Proportion**: Chibi 2-3 Koepfe, stilisiert 5-6, erwachsen 7-8. Die Vorlage hat etwa 5.
3. **Kopf** (Technik: Skill `blender-modellieren`): runder Schaedel, schmales Kinn. Kinn deutlich vor den Hals ziehen, sonst verschwindet die Kinnlinie von vorn.
4. **Augen**: Mitte knapp unter der Kopfmitte, etwa eine Augenbreite Abstand. Schichten: Weiss, dunkle Iris, helle Iris unten, Pupille, 2 Glanzpunkte (beide Augen gleiche Seite), dicke Oberwimper, feines Unterlid. Als flache Formen auf die Kopfflaeche projizieren.
5. **Haare**: grosse Straehnen, die spitz auslaufen, entlang Bezier-Kurven vom Scheitel. Erst 5-7 Hauptformen, dann 2-3 kleine Ausreisser. Dahinter eine Kappe, damit keine Kopfhaut durchscheint.
6. **Kleidung**: Rock/Jacke als eigene Netze; Falten nur dort, wo Zug entsteht.
7. **Rig**: ein Knochen je Gelenk plus Haarknochen. Rock nur teilweise (ca. 55 %) mit den Beinen verbinden.
8. **Pruefen**: vorne, dreiviertel, Seite, Gesicht rendern und **ansehen**. Auch als schwarze Silhouette muss man die Figur erkennen.

## Shading, das nach Anime aussieht

- Kette: Diffuse BSDF -> **Shader to RGB** -> Color Ramp mit harter Kante -> Emission. Nur in **EEVEE**; Cycles kann Shader to RGB nicht.
- View Transform **Standard**. AgX macht die Farben grau.
- **Schattenfarbe selbst waehlen**: Haut Richtung Rosa/Rot, Weiss Richtung Blauviolett. Nie nur abdunkeln.
- **Umgebungslicht fuer Objekte abschalten** (World ueber `Is Camera Ray`). Ein heller Himmel hebt sonst alles ueber die Schwelle, und es gibt keinen Schatten.
- **Gesicht**: Normalen von einer Kugel uebernehmen (`sphere_normals`), damit die Schattenkante ruhig verlaeuft.
- **Haare werfen keinen Schatten aufs Gesicht** (`visible_shadow=False`). Wer den Ponyschatten will, zeichnet ihn als eigene Form.
- **Kontur**: umgestuelpte Huelle (Solidify, Offset 1, Flip Normals, Backface Culling im Material). Rund 3 mm bei 1,5 m Figur; Haende und Kleinteile duenner. `use_backface_culling_shadow` einschalten. Innenlinien brauchen Line Art (Dicke in Screen Space) oder eigene Striche.
- Farben im Code sind sRGB und muessen in lineare Werte umgerechnet werden (`lin()`), sonst wirken sie ausgewaschen.

## Fallen in Blender 5.3 (selbst getestet)

- Neue Shape Keys koennen mit Wert 1 starten: nach `shape_key_add` immer `value = 0`.
- Armature-Modifier muss **vor** dem Outline-Solidify stehen.
- `BLENDER_EEVEE` ist der Engine-Name.

Mehr Werkzeuge und Videos: `../../references/quellen.md`. Export nach Unity: Skill `blender-unity-3d`, falls vorhanden.
