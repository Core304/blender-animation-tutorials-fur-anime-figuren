---
name: anime-effekte
description: Stilisierte Anime-Effekte (VFX) in Blender bauen - Energiestrahl/Kamehameha, Blitz, Feuerball, Druckwelle, Funken, Aura, Leuchten. Immer nutzen, wenn jemand Effekte, Attacken, Magie, Feuer, Blitze, Explosionen, Energie oder "VFX" fuer eine Anime- oder Game-Szene moechte, auch wenn eine Vorlage nur als Video gezeigt wird.
---

# Anime-Effekte in Blender 5.x

Alles entsteht aus einfachen Netzen und animierten Shadern. Keine Simulation, kein Baken.

## Schnellstart

```bash
~/blender-venv/bin/python ../../scripts/effekte.py --effekt strahl --out ./ausgabe --still 4 7 10   # erst pruefen
~/blender-venv/bin/python ../../scripts/effekte.py --effekt blitz --out ./ausgabe                   # feuerball, hieb, explosion, treffer
```

In einer eigenen Szene:

```python
import effekte
s = effekte.beam(length=6, radius=.13, c=effekte.BLUE); s.location = (0, -.3, 1.0)   # zeigt nach +X
effekte.lightning(start, end, bolts=2, c=effekte.RED)
effekte.fireball(radius=.42, tail=3.2)
effekte.slash(radius=1.6, start=12, dur=8)             # Schwerthieb, Sichel in der XZ-Ebene
effekte.explosion(radius=1.0, start=20, life=30)       # braucht eine Sonne fuer den Rauch
effekte.focus_lines(cam, 20, 30); effekte.shake(cam, 20)
effekte.bloom()        # einmal pro Szene, sonst fehlt das Leuchten
```

## Das Grundrezept

1. **Netz**: Kugel, Zylinder, Kreis oder Trichter.
2. **Muster**: Voronoi, Noise oder Wave, in Flugrichtung stark gestreckt.
3. **Harte Kante**: Color Ramp auf *Constant* oder "Groesser als". Das macht den 2D-Look; weiche Verlaeufe wirken wie Rauch aus einem Realfilm.
4. **Mix Shader**: Transparent und Emission, das Muster ist der Faktor.
5. **Bewegung**: Mapping-Location oder Phase mit Treiber, z. B. `#frame/2`.
6. **Bloom** im Compositor.

Erst Kern, dann Huelle, dann Druckwelle, dann Funken. Ein Effekt wirkt erst mit den Nebenlagen fertig.

## Energiestrahl

| Lage | Aufbau |
|---|---|
| Quelle | UV-Kugel; Layer Weight (Facing, 0.5) > Color Ramp hell nach blau > Emission 3.0 |
| Kern | langer Zylinder, gleiches Material, Rampe leicht verschoben |
| Huelle | Kern verdoppeln, dicker, viele Schnitte; Displace mit Voronoi ueber ein bewegtes Empty (0.06); Simple Deform Twist 180 Grad; Voronoi *Manhattan*, F1, Scale 5.1, harte Rampe |
| Druckwelle | Kreis, UV als Rechteck ausgelegt; Wave Texture (Bands X, Scale 0.31, Distortion 1, Detail 2), Phase Offset `frame/2`; Noise in die Mapping-Skalierung fuer Zacken |
| Funken | Trichter; Voronoi sehr klein und gestreckt, Location animiert |

Die Werte stammen aus dem Referenzvideo. Das Skript weicht bewusst ab: `polar`-Attribut statt UV (keine Naht), Druckwelle alle 12 Bilder (Schleife geht auf), Schwelle 0.80.

## Blitz

Hauptlinie zwischen Start und Ende immer wieder halbieren und seitlich versetzen, dann Aeste (35 %) und Nebenaeste (45 %). Alle 2 Bilder eine neue Form, 6 Varianten im Wechsel. Kern leicht einfaerben, sonst leuchtet er grau. Zum Einschlag: 1-2 Bilder weisser Blitz auf dem ganzen Bild und kurzes Kamerawackeln.

## Feuerball

Tropfenform; Rauschen wandert nach hinten und wird um die Flugachse verdreht. Je weiter hinten, desto hoeher die Schwelle, so reissen Flammenzungen auf. Farbe folgt dem Abstand vom Kopf: Gelb, Orange, Rot, Dunkelrot. Darueber helle Schlieren auf einer groesseren Huelle und langgezogene Glut.

## Schwerthieb

Sichelflaeche mit zwei Koordinaten: entlang des Hiebs und quer dazu. Die Aussenkante eilt voraus, dadurch ist die Spitze scharf. Nach etwa 40 % der Zeit steht die ganze Sichel, dann frisst laengs gestrecktes Rauschen sie von hinten und innen auf (**Alpha-Erosion**: Muster groesser als eine steigende Schwelle). Aussen weiss, innen Effektfarbe. Dauer 6-8 Bilder.

## Explosion und Rauch

Ablauf: heller Blitz (1-2 Bilder), Feuerball waechst schlagartig, dann bremst er stark, Rauch quillt langsam und bekommt Loecher.
- Mehrere Kugeln mit Voronoi-Displace; **negative Staerke** gibt runde Ballen, positive gibt Stacheln.
- Dasselbe Rauschen steuert Form, Hitze und Loecher, dann wirkt alles wie ein Stoff.
- Farbe in harten Stufen nach "Hitze" (Zeit + Rand + Rauschen): Weissgelb, Gelb, Orange, Dunkelrot, Rauch. Rauch als 3-Stufen-Toon mit Licht.
- Dazu Druckwelle am Boden, Truemmer als kleine Wuerfel mit Drehung ("Yutapon-Wuerfel"), Staub, der laenger haengen bleibt. Nebeneffekte 1-3 Bilder nach dem Haupttreffer starten.
- Feuer auf Einser, Rauch auf Zweier oder Vierer: Der Unterschied macht die Explosion schnell und den Rauch schwer.

## Wucht: das Treffer-Rezept

| Mittel | Richtwert |
|---|---|
| Ausholen | deutlich laenger als der Schlag; Schlag selbst 2-4 Bilder |
| Smear | 1-2 Bilder, siehe `blender-animieren` |
| Hit-Stop | Bild 2-3 Bilder einfrieren (Vorgabe in sakuga-fx: 3) |
| Schockbilder | 1 Bild bei normalen, 2-4 bei grossen Treffern; Silhouette und Negativ im Wechsel, Linien je Bild neu. `effekte.impact_frames(bild, n)` nach `bloom()` |
| Kamerawackeln | rund 10 Bilder, 1.7 % der Bildbreite, je Bild mal 0.78, am Ende exakt null |
| Zoomstoss | 1.25-fach, klingt in 12 Bildern ab |
| Fokuslinien | rund 12 Bilder, alle 2 Bilder neu, Mitte frei lassen |

Sparsam einsetzen: Hat jeder Schlag Schockbilder, wirkt keiner. Schnelles Flackern kann bei Lichtempfindlichkeit Anfaelle ausloesen; kurz halten und bei Veroeffentlichung warnen.

## Einbau in eine Szene

- **Vorbereitung**: 6-12 Bilder Aufladen (Quelle waechst, Funken nach innen), dann Schuss in 1-2 Bildern auf volle Laenge.
- **Figur reagiert**: Licht in Effektfarbe auf die Figur, Haare und Kleidung nach hinten, Koerper leicht zurueck.
- Gestreckte Effekte duerfen auf Einser laufen, auch wenn die Figur auf Zweier animiert ist.
- Hintergrund abdunkeln, damit das Leuchten Platz hat.

## Fallen in Blender 5.3 (selbst getestet)

- Transparenz auf **Dithered** lassen, wenn das Alpha nur 0 oder 1 ist. *Blended* sortiert Vorder- und Rueckseite falsch (Kamm-Muster im Feuer).
- Bloom ist keine EEVEE-Option mehr: Compositor > Glare > Type `Bloom`. Der Baum haengt an `scene.compositing_node_group` und braucht einen Group Output.
- Laufende Muster (Huelle, Funken, Feuer) sind nicht nahtlos in Schleife. Fuer Loops zwei Durchlaeufe ueberblenden.

Vorlagen und Quellen: `../../references/quellen.md`.
