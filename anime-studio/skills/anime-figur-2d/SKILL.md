---
name: anime-figur-2d
description: 2D-Anime-Figuren und Zeichentrick mit Blender Grease Pencil bauen und animieren - Legetrick-Rig, ausgetauschte Augen- und Mundzeichnungen, Haare, Winken, Bild-fuer-Bild. Immer nutzen bei 2D-Figur, 2D-Animation, Zeichentrick, Manga-Look, Cut-out-Animation oder Grease Pencil.
---

# Anime-Figur in 2D (Grease Pencil)

## Schnellstart

```bash
bash ../../scripts/setup.sh
~/blender-venv/bin/python ../../scripts/figur2d.py --out ./ausgabe --still   # erst ein Bild pruefen
~/blender-venv/bin/python ../../scripts/figur2d.py --out ./ausgabe           # winkt, spricht, blinzelt
```

`figur2d.py` als Vorlage kopieren. Formen sind Punktlisten `(x, z)`; ein dritter Wert `1` macht eine scharfe Ecke (Haarspitzen, Kragen).

## Methode waehlen

| Methode | Wofuer |
|---|---|
| **Legetrick**: Ebenen an Knochen | Sprechen, Winken, Atmen, wiederverwendbare Figur |
| **Zeichnung austauschen**: neue Zeichnung je Bild | Augen, Mund, Handformen |
| **Bild fuer Bild** | Drehungen, Kampf, Effekte |
| **3D als Vorlage** | schwierige Perspektive; Figur aus `anime-figur-3d` abzeichnen oder Line Art nutzen |

Am besten mischen: Koerper als Legetrick, Gesicht ausgetauscht, Hoehepunkte gezeichnet.

## Aufbau

Ebenen von hinten nach vorn: Hinterhaar, hinterer Arm, Koerper, Kopf, Augen, Mund, Pony, vorderer Arm, Hand, Unterarm.

- Teile an Gelenken **ueberlappen lassen** und rund enden, sonst reissen sie beim Beugen auf.
- Zuerst die Flaeche mit Linie, darueber Schatten ohne Linie, dann Details.
- Striche an den Enden duenner (`taper`). Aussenlinie kraeftiger als Innenlinien.
- Lichtseite einmal festlegen. Schatten: unter Pony, unter Kinn, an der lichtfernen Koerperseite.
- Kamera orthografisch.

## Animieren

Posen auf Zweier mit `CONSTANT`. Reihenfolge der Verzoegerung beim Winken: Oberarm, Unterarm, Hand. Haare schwingen gegen den Kopf und spaeter. Kleines Atmen (4 mm) haelt die Figur lebendig. Grundlagen im Skill `blender-animieren`.

## Fallen in Blender 5.3 (selbst getestet)

- `layer.matrix_parent_inverse` ist schreibgeschuetzt. Die Ruhelage des Knochens ueber `layer.translation`/`rotation` herausrechnen (`Drawing2D.layer`).
- `show_stroke=False` am Material blendet Linien nicht zuverlaessig aus: `stroke.hide_stroke=True` setzen.
- Fuellung braucht `stroke.fill_id` ungleich 0 und eine eigene Nummer je Form.
- `stroke_depth_order='2D'` setzen, damit die Ebenen die Reihenfolge bestimmen.
- Nach dem Setzen von Punkten `drawing.tag_positions_changed()` aufrufen.
- API: `bpy.data.grease_pencils`, `layer.frames.new(n).drawing`, `drawing.add_strokes([punktzahl])`. Alte `gpencil`-Beispiele aus 2.x-4.2 passen nicht.

Lernvideos: `../../references/quellen.md`.
