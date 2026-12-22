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
- **Schulter**: ein Ring um den Deltamuskel herum, kein gerader Schnitt durch den Arm.
- **Gesicht**, in dieser Reihenfolge: Ringe um die Augen, Ringe um den Mund, Verbindung ueber die Nasolabialfalte, dann der Rest.
  - Auge 3-4 Ringe (mobil 2), eigener Ring fuer die Lidfalte. Grosse Anime-Augen brauchen eher mehr.
  - Mund 2-3 Ringe, fuer viel Mimik 4-5, dazu mindestens einer nach innen, sonst faellt die offene Lippe zusammen.
  - Von der Nase nach unten zum Mund fuehren, nicht quer in die Wange. Ein Ring vom Kinn zum Ohr traegt den Kiefer.
  - Ohr getrennt bauen und annaehen.
- **Pole**: 5er-Pole lenken Ringe um (Wangenknochen, neben dem Mundwinkel, Kinn-Kiefer), 3er-Pole beenden sie (Nasenfluegel, Ohr). 6er-Pole nur unter den Haaren. Ein 5er-Pol nahe dem Mundwinkel ist normal, nur nicht genau in der Faltzone.
- Fruehtest: einfaches Rig anlegen und Laecheln, Stirnrunzeln, offener Mund, Zusammenkneifen, Staunen pruefen, bevor Details kommen.
- Kanten gleichmaessig verteilen. Enge Kanten machen eine Stelle scharf, weite machen sie weich.

## Koerperteile

- **Kopf**: Augenlinie realistisch auf halber Kopfhoehe, bei Anime tiefer (etwa 0.37 vom Kinn aus). Fertige Masse und Netzplan: `../../references/anime-kopf-masse.md`. Von der Seite: Stirn, Nase, Lippen, Kinn auf einer sanften Kurve; Hinterkopf nicht zu flach.
- **Rumpf**: Brustkorb und Becken als zwei leicht gegeneinander gekippte Formen, dazwischen die Taille.
- **Arme/Beine**: keine geraden Roehren, sondern versetzte Schwellungen innen und aussen.
- **Proportionen in Koepfen**: realistisch 7.5, Held 8-8.5, Anime-Teenager 6.5-7, stilisiert 5-7, Chibi 2-4. Schritt etwa auf halber Hoehe, Ellbogen auf Taille, Handgelenk auf Schritthoehe, Hand so lang wie das Gesicht, Fuss wie der Unterarm.
- **Haende**: Handflaeche als Block, Finger faecherfoermig, Mittelfinger am laengsten, Daumen etwa 45 Grad gedreht. Erst einen Finger fertig bauen, dann kopieren.
- **Ruhepose**: A-Pose (Arme rund 45 Grad), Ellbogen und Knie leicht gebeugt; Schultern verformen sich so besser als in T-Pose.

## Anime-Haare

1. Skizze aus vier Richtungen: Umriss, Haaransatz, Straehnen, Fluss, Spitzen, was liegt ueber was.
2. Kurven auf dem Kopf entlang der Wuchsrichtung, Wirbel und Scheitel zuerst.
3. Oben grosse geschlossene Bueschel, unten in Straehnen teilen (Y-Verzweigung aus Vierecken). Wenige breite Straehnen mit geteilter Spitze wirken besser als viele duenne.
4. Reihenfolge: Hinterkopf, Seiten, Pony, zuletzt einzelne Ausreisser fuer die Silhouette.
5. Wurzeln linsenfoermig flach und am Wirbel gebuendelt; Querschnitt nie ganz platt, damit die Kontur greift.
6. Pruefen: Kopfhaut sichtbar? Straehnen ineinander? Schattenkante unter mehreren Lichtrichtungen ruhig?

Werkzeug: das freie Add-on HairMesh (GPL, ab Blender 5.1) spannt Waende zwischen Kurven und macht daraus ein sauberes Viereck-Netz. Bewegung: wenige Knochen je Bueschel, Spitze 2-4 Bilder verzoegert.

## Kleidung

- Eng: Flaechen des Koerpers duplizieren, wenige Millimeter nach aussen (Richtwert 8 mm), 3 mm Dicke, Gewichte vom Koerper uebertragen.
- Weit (Mantel, Rock): eigene Form oder Cloth-Simulation, danach retopologisieren.
- Verdeckte Haut mit Mask ausblenden, einen Ring am Rand stehen lassen.
- Falten entstehen an Zug- und Stauchpunkten (Achsel, Ellbogen, Schritt, Knie). Fuer Anime 2-4 klare Falten je Stelle.
- In Bewegung pruefen: Arme hoch, Ellbogen gebeugt, Hocke, Rumpfdrehung. Sticht Haut schon in Ruhe durch, ist der Abstand falsch; nur beim Beugen, sind es die Gewichte.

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

## Selbst nachmessen

Wellen in einer Flaeche sieht man schlecht, misst sie aber leicht: Kantenring abgehen, Knickwinkel je Punkt berechnen. Wechselt er staendig das Vorzeichen, Punkte ausgleichen. Vorher und nachher mit derselben Kamera rendern, Rand und Mittellinie dabei festhalten.

Aenderungen der Python-Schnittstelle: `../../references/blender-5-api.md`.

Per Skript: Bausteine `tube`, `bezier`, `mesh_object` in `../../scripts/anime_kit.py`, `lathe_x` in `../../scripts/effekte.py`. Anime-Kopf, Augen und Shading: Skill `anime-figur-3d`.
