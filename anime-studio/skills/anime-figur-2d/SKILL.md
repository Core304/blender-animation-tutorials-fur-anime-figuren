---
name: anime-figur-2d
description: 2D-Anime-Figuren und Zeichentrick bauen und animieren, auch Attacken-Videos aus einem fertigen Figurenbild oder mit Blender Grease Pencil - Legetrick-Rig, ausgetauschte Augen- und Mundzeichnungen, Haare, Winken, Bild-fuer-Bild. Immer nutzen bei 2D-Figur, 2D-Animation, Zeichentrick, Manga-Look, Cut-out-Animation oder Grease Pencil.
---

# Anime-Figur in 2D

## Zuerst: welcher Weg?

Wer "2D, wie im echten Anime" will, meint kein 3D-Modell mit Cel-Shading. Auch ein abgepaustes 3D-Modell faellt als 3D auf.

| Ausgangslage | Weg | Qualitaet |
|---|---|---|
| Fertiges Figurenbild vorhanden | **Bild in Ebenen zerlegen und animieren** (`ebenen.py`, `effekte2d.py`, `angriff_film.py`, `ton.py`) | am besten, Look bleibt genau der des Bildes |
| Kein Bild | Figur aus Kurven zeichnen (`folie.py`, Beispiel `kaito.py`) | klarer Cartoon-Look, einfacher als gemalte Bilder |
| Winken, Sprechen in Blender | Grease Pencil (`figur2d.py`, unten) | einfach |

Falten, Haende und Schuhe auf dem Niveau moderner Key Visuals gelingen mit Kurven aus Code nicht. Das ehrlich sagen und nach einem Bild der Figur fragen: ganze Figur, einfarbiger Hintergrund, mindestens ein Arm frei vom Koerper.

### Aus einem Bild ein Attacken-Video machen

```bash
pip install numpy opencv-python-headless
python ebenen_beispiel.py bild.png held.npz          # Vorlage: Koordinaten fuer jedes Bild neu ablesen
python angriff_film.py held.npz test 0 0 1 10,70,90  # erst einzelne Bilder ansehen
python angriff_film.py held.npz voll 0 240           # dann alle, auf mehrere Prozesse verteilt
python ton.py ton.wav                                # Klang, dann mit ffmpeg zusammenfuegen
```

1. **Freistellen:** Fuellung vom Rand her, nicht nach Farbe im ganzen Bild (weisse Kleidung!). Eingeschlossene Reste zwischen Beinen und Straehnen einzeln entfernen. Am Rand den alten Hintergrund aus den Pixeln herausrechnen.
2. **Ebenen:** freier Unterarm extra, Schnitt genau an der Aermelkante. Fuer Nahaufnahmen Kopf und Faust 4-fach vergroessern (`gross`).
3. **Bewegung ohne neue Zeichnungen:** Haar und Baender mit `welle`, Kamerafahrt, Ruetteln, `randlicht` in der Farbe des Effekts. Das Randlicht verbindet Figur und Szene.
4. **Verwandlung:** Haar ueber seinen Tonwert umfaerben, wenige harte Stufen, dunkler Umriss. Sonst verschwimmt es vor dem Feuer.
5. **Schnittfolge fuer 10 Sekunden:** Stand, Blick, Aufladen, Faust, Gesicht, Schlag mit Schwarz-Weiss-Einschlag, Strahl, Explosion, Schlussbild. Figur und Effekte auf Zweiern, Kamera auf Einern.
6. **Pruefen:** kein abgeschnittener Kopf, kein schwebendes Gliedmass, Effekte reichen nicht unter die Fuesse, Blitze laufen an beiden Enden spitz aus.

Bilder anderer nicht ungefragt veroeffentlichen: Figurenbild und Film nur auf Wunsch ins Repo legen.

## Grease Pencil in Blender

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
