---
name: blender-modellieren
description: Sauber modellieren in Blender - Figuren, Koerper, Gesicht, Haende, Haare, Kleidung, Waffen, Requisiten und Umgebung, Topologie, Modifier, Sculpting, Retopologie, UVs. Immer nutzen, wenn in Blender etwas modelliert, geformt, gebaut oder ein unsauberes, kantiges oder beim Animieren einknickendes Modell verbessert werden soll.
---

# Modellieren in Blender 5.x

Von gross nach klein: Silhouette, dann Hauptformen, dann Details. Details retten keine falsche Grundform.

## Ablauf

1. **Vorlage**: Vorder- und Seitenansicht in gleicher Hoehe, dazu die echte Groesse in Metern.
2. **Blockout** aus einfachen Koerpern. Als schwarze Silhouette ansehen und Proportionen jetzt korrigieren.
3. **Hauptformen** mit so wenigen Punkten wie moeglich. Erst wenn die Form mit wenigen Punkten stimmt, unterteilen.
4. **Topologie** fuer den Zweck (siehe unten).
5. **Details**: Naehte, Kanten, Falten, nur wo die Kamera sie sieht.
6. **Pruefen**: graues Material, vier Ansichten rendern und ansehen, danach Farbe.

## Methode waehlen

| Objekt | Methode |
|---|---|
| Anime-Kopf, Koerper | Polygon-Modellierung mit Mirror + Subdivision |
| Organisch, realistisch, Kreaturen | Sculpting (Voxel Remesh), danach Retopologie |
| Schwert, Ruestung, Technik | Grundkoerper, Boolean, Bevel, Weighted Normal |
| Haare im Anime-Stil | Kurven mit spitz zulaufendem Profil |
| Stoff | Netz aus dem Koerper duplizieren, Solidify, Falten von Hand oder Cloth |
| Vasen, Griffe, Raeder | Profil um eine Achse drehen (Screw/Lathe) |
| Viele gleiche Teile | Array oder Geometry Nodes mit Instanzen |

## Topologie

- Ueberwiegend Vierecke. Dreiecke und N-Gons nur auf flachen Stellen, die sich nicht biegen.
- **Gelenke**: mindestens drei Kantenringe an Ellbogen, Knie, Fingern; an der Aussenseite etwas mehr Abstand.
- **Gesicht**: geschlossene Ringe um Augen und Mund, sie gehen in Wange und Nasolabialbereich ueber.
- Pole mit 5 oder mehr Kanten weg von Gelenken und sichtbaren Rundungen.
- Kanten gleichmaessig verteilen. Enge Kanten machen eine Stelle scharf, weite machen sie weich.

## Koerperteile

- **Kopf**: Augenlinie etwa auf halber Kopfhoehe, bei Anime knapp darunter. Von der Seite: Stirn, Nase, Lippen, Kinn auf einer sanften Kurve; Hinterkopf nicht zu flach.
- **Rumpf**: Brustkorb und Becken als zwei leicht gegeneinander gekippte Formen, dazwischen die Taille.
- **Arme/Beine**: keine geraden Roehren, sondern versetzte Schwellungen innen und aussen.
- **Haende**: Handflaeche als Block, Finger faecherfoermig, Mittelfinger am laengsten, Daumen etwa 45 Grad gedreht. Erst einen Finger fertig bauen, dann kopieren.
- **Ruhepose**: A-Pose (Arme rund 45 Grad), Ellbogen und Knie leicht gebeugt; Schultern verformen sich so besser als in T-Pose.

## Harte Objekte

- Reihenfolge der Modifier: Mirror, Boolean, Bevel, Weighted Normal. Ein Bevel vor dem Boolean rundet die Schnittkante nicht.
- Jede Kante leicht runden (etwa 0,5-2 % der Teilgroesse); ganz scharfe Kanten fangen kein Licht.
- Teile wie in echt trennen: Klinge, Parierstange, Griff, Wicklung.
- Fuer Anime reichen wenige grosse Flaechen und klare Kanten; zu viel Kleinkram flackert bei Konturlinien.

## Modifier fuer Figuren

Mirror, Armature, Subdivision, dann Outline-Solidify. Mirror mit *Clipping*, damit die Mitte geschlossen bleibt. Kontur immer zuletzt.

## Abschluss

- Scale und Rotation anwenden, bevor geriggt oder abgeschraegt wird; sonst werden Bevel und Kontur ungleich dick.
- Doppelte Punkte zusammenfuehren, Normalen nach aussen.
- Nullpunkt der Figur auf dem Boden zwischen den Fuessen.
- UV-Nahtstellen verstecken: Hinterkopf, Innenseite von Armen und Beinen.
- Fuer Games auf Polygonbudget achten und Details in Normal Maps backen.

## Fehler schnell finden

| Symptom | Ursache |
|---|---|
| Dunkle Flecken, Dellen | Normalen gedreht, N-Gon in einer Rundung oder doppelte Punkte |
| Gelenk knickt ein | zu wenige Kantenringe oder Gewichte zu hart |
| Kontur ungleich dick | Scale nicht angewendet |
| Mittelnaht sichtbar | Mirror ohne Clipping/Merge |
| Figur wirkt steif | alles symmetrisch und gerade; Pose, Haare und Falten brechen |

Per Skript: Bausteine `tube`, `bezier`, `mesh_object` in `../../scripts/anime_kit.py`, `lathe_x` in `../../scripts/effekte.py`. Anime-Kopf, Augen und Shading: Skill `anime-figur-3d`.
