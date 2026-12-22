---
name: blender-animieren
description: Figuren und Objekte in Blender gut animieren - Timing, Laufzyklus, Blinzeln, Lippen, Winken, Anime-Timing auf Zweier/Dreier, Schleifen, Fussrutschen beheben. Immer nutzen, wenn in Blender etwas bewegt, animiert oder in Pose gesetzt werden soll oder wenn eine Animation steif, rutschend oder zu glatt wirkt.
---

# Animieren in Blender 5.x

Gute Animation entsteht aus klaren Posen und Timing. Kurven polieren rettet keine schwache Pose.

## Ablauf

1. **Absicht in einem Satz**: Was tut die Figur, und wie fuehlt sie sich dabei?
2. **Keyposen (Blocking)** mit Interpolation `CONSTANT`. Nur 3-6 Posen; jede muss als Silhouette lesbar sein.
3. **Timing** pruefen: wie lange steht jede Pose? Halten ist genauso wichtig wie bewegen.
4. **Zwischenposen**: Vorbereitung (Anticipation) vor schnellen Aktionen, Ueberschwingen danach, Boegen statt gerader Wege.
5. **Overlap**: Teile versetzen. Hand 1-3 Bilder nach Unterarm, Haare 2-4 Bilder nach Kopf.
6. **Stil waehlen**: fluessig (`step=1`, Bezier) oder Anime (`step=2/3`, gehalten).
7. **Kontrolle**: `contact_sheet()` erzeugen und ansehen, dann das Video mehrfach in Schleife.

## Anime-Timing

- 24 fps, Figuren meist **auf Zweier** (jede Pose 2 Bilder), ruhige Szenen auf Dreier. Schnelle Schlaege und Kamerafahrten duerfen auf Einser laufen.
- Starke Pose lang halten, dann in 1-3 Bildern zur naechsten.
- In gehaltenen Szenen bewegen sich nur Mund, Lider, Haarspitzen.
- **Vorwaertsbewegung im selben Raster wie die Posen.** Gleitet der Root weich, waehrend die Pose steht, rutschen die Fuesse.
- Fertige weiche Animation umstellen, ohne Keys zu zerstoeren: `on_twos(rig, step=2)` (Stepped-Modifier je Kurve). Von Hand bequemer: Action in einen NLA-Streifen schieben und den Stepped-Modifier dort einmal setzen.
- **Smear** fuer sehr schnelle Bewegungen: Shape Key, der das Teil in Bewegungsrichtung zieht, mit `CONSTANT` nur 1-2 Bilder lang auf 1.

## Laufzyklus

`anime_kit.walk(rig, cycle=24, step=2, stride=0.34, travel=False, energy=1.0)`; zwei Schritte in 24 Bildern:

| Bild | Pose | Becken | Merkmal |
|---|---|---|---|
| 1 | Contact | mittel | groesster Schritt, Ferse setzt auf |
| 4 | Down | tiefster Punkt | vorderes Knie nimmt Gewicht auf |
| 7 | Passing | steigt | Schwungbein am Standbein vorbei |
| 10 | Up | hoechster Punkt | Abdruck ueber den Ballen |
| 13 | Contact gespiegelt | | |

- Arm schwingt **gegen** das gleichseitige Bein. Becken dreht **mit** dem vorderen Bein, Brust dagegen, Kopf bleibt ruhig.
- Bild 25 gleicht Bild 1, gerendert wird nur bis 24, sonst stockt die Schleife.
- Schrittlaenge passt zur Beinlaenge: Erreicht der Knoechel bei Contact den Boden nicht, Becken senken oder `stride` verkleinern.
- Messen mit `foot_slide()`: liefert Rutsch **und** Zahl der Bodenbilder. Ein Rutsch von 0 bei wenigen Bodenbildern heisst, dass der Fuss schwebt.

## Gesicht

- Blinzeln: zu in 2 Bildern, 2 halten, auf in 4 (`blink()`). Alle 2-6 s, gern bei Kopfdrehung.
- Lippen im Anime: 3 Formen reichen (zu, klein, weit), je 2-4 Bilder, austauschen statt ueberblenden.
- Augen bewegen sich zuerst, dann Kopf, dann Koerper.

## Code-Regeln fuer 5.x

- `action.fcurves` gibt es nicht mehr. Kurven kommen aus dem Channelbag: `anime_kit.fcurves(obj)`.
- `pose_rot(rig, knochen, (x, y, z))` dreht in Figur-Achsen (X nicken, Y kippen, Z drehen); damit ist der Bone Roll egal.
- Quaternion-Vorzeichen stetig halten, sonst dreht ein Gelenk den langen Weg.
- Bei gehaltenen Posen `render_frames(..., hold=2)`: halbe Renderzeit.
- Fuer Mixamo/BVH-Mocap: importieren, uebertragen, danach Posen uebertreiben und auf Zweier setzen. Rohe Mocap wirkt auf Anime-Figuren fremd.

## Fehler schnell finden

| Symptom | Ursache |
|---|---|
| Wirkt schwimmend | keine Haltephasen, alles gleich schnell; Keys enger an die Posen ruecken |
| Wirkt roboterhaft | alles beginnt und endet gleichzeitig; Overlap einbauen |
| Fuesse rutschen | Root und Pose in verschiedenem Raster oder falsche Geschwindigkeit |
| Knie knallt durch | Bein ganz gestreckt; Becken etwas tiefer |
| Kein Gewicht | Down-Pose zu flach oder zu kurz |

Skripte: `../../scripts/anime_kit.py`. Lernvideos: `../../references/quellen.md`.

## Smear Frames

Ein Smear verbindet zwei weit entfernte Posen, damit das Auge eine Bewegung sieht statt zweier Bilder.
- Nur wenn Luecken entstehen: Ueberlappt die Silhouette von Bild zu Bild nicht mehr, braucht es einen Smear.
- 1-2 Bilder lang, danach sofort zurueck zur sauberen Form. Bei jedem Bild verschmiert wirkt die Figur nur verformt.
- Immer entlang des Bewegungsbogens, stark uebertreiben. Vor dem Aufprall strecken, beim Aufprall stauchen.
- Drei Arten: **gestreckt** (Glied oder Waffe wird lang), **mehrfach** (2-4 Kopien, hinten einfacher), **gezackt** (Farbflaeche laeuft hinter der Form aus).
- In 3D: Knochen fuer 1-2 Bilder entlang der Bewegung skalieren (Stretch), Kopien per Array mit Transparenz, oder eine Sichelflaeche wie `effekte.slash`. Bewegungsunschaerfe der Kamera dabei aus.

## Rig pruefen, bevor animiert wird

Fuenf Testposen ansehen: Arme hoch, Ellbogen gebeugt, Knie hoch, Hocke, Rumpf und Kopf gedreht. Schulter faellt ein: Gewicht zwischen Schluesselbein und Oberarm breiter verteilen, oder Hilfsknochen mit halber Oberarmdrehung (Copy Rotation 0.5). Ellbogen und Knie in Ruhe leicht beugen, sonst klappt IK in die falsche Richtung. Hoechstens 4 Knochen je Punkt, Summe 1.
