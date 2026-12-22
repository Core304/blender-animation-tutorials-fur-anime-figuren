# Anime-Kopf: Masse und Netzplan

Quelle: Yuuki.Y, "A Record of Attempting to Create a Base Character Model for Games with AI x Blender" (zenn.dev, Stand 29.09.2026). Das sind die Entwurfswerte **eines** Modells, kein Gesetz: als Startpunkt nehmen und an die Vorlage anpassen.

**H** = Kopfhoehe von Kinnspitze bis Oberkante Kopfhaut, dort 0.2302 m. Hoehen vom Kinn aus, x von der Mitte.

## Proportionen

| Merkmal | Wert |
|---|---|
| Kopftiefe (vorn-hinten) | 0.886 H |
| Tiefe in der Mittellinie auf 0.35 / 0.50 / 0.60 H | 0.738 / 0.820 / 0.862 H |
| Augenoeffnung | breit 0.229 H, hoch 0.127 H |
| Innerer Augenwinkel | x 0.097 H, Hoehe 0.374 H |
| Aeusserer Augenwinkel | x 0.326 H, Hoehe 0.380 H, liegt 0.061 H weiter hinten |
| Augapfel (Kugel) | Radius 0.116 H, Mitte x 0.199 H, Hoehe 0.366 H |
| Iris | breit 0.129 H, hoch 0.143 H |
| Nasenspitze | Hoehe 0.241 H, steht 0.156 H vor |
| Hals, Tiefe | 0.306 H |
| Unterkinn / Halsvorderseite | 17.2 Grad / 5.6 Grad geneigt, Innenwinkel 78.4 Grad |

## Flaechenplan (2518 Vierecke, davon 518 Ohren, 106 Mundinnenraum)

Augen 360, Mund 252, Hinterkopf 242, Oberkopf 200, Nase 190, Kinn 154, Wangen 140, Seiten 136, Hals 126, Stirn 80, Schlaefen 14.
Dicht, wo sich etwas bewegt. Grob, wo Haare liegen.

- **Augenringe**: 7 Ringe mit je 30 Punkten; Abstand zum Lidrand 1 / 2.2 / 4 / 6.5 / 9.5 / 13 mm.
- **Mundringe**: 8 Ringe, 36 Punkte am Lippenrand, 0.6 bis 9 mm Abstand; dazu eine Mundtasche nach innen.
- **Nase**: Band entlang des Rueckens, 3 Ringe an der Spitze.
- **Pole** nur an: vier Ecken der Augenringe, Mundwinkeln, Kinnecken, Ecken des Oberkopfgitters, Ohransatz, Nasenringen.
- Ein reines Viereckgitter ueber das ganze Gesicht ist dort gescheitert: Es reisst beim Blinzeln und kann nicht laecheln.

## Lehren aus dem Projekt

- **Wimpern als eigenes Netz.** In die Haut eingebaut entstehen Stufen. Sie muessen der Lidflaeche samt Drehung folgen, nicht nur der Position.
- **Blinzeln**: Punkte direkt am Lidrand gleich weit mitbewegen, sonst zieht der erste Ring lang. Zwischenstufen pruefen und noetigenfalls eine Korrekturform bei halb geschlossenem Lid ergaenzen, sonst sticht der Augapfel durch.
- Aenderungen an der Grundform auf **alle** Shape Keys mit uebertragen.
- **UV-Naht am Haaransatz**, sonst verzerren die Schlaefen.
- Beim Glaetten Kinnspitze, Mittellinie, Lid- und Lippenrand festhalten; sonst wandert das Kinn nach unten.
- **Schnittkurven statt Bauchgefuehl**: Kantenring abgehen und den Knickwinkel je Punkt messen. Springt er abwechselnd plus/minus, ist die Flaeche wellig. Ziel dort: senkrecht hoechstens 5, waagerecht hoechstens 8 Grad (RMS).
- Vorher/nachher immer mit gleicher Kamera, auf H normiert, vergleichen. Bricht dieselbe Stelle zweimal, Methode wechseln.
