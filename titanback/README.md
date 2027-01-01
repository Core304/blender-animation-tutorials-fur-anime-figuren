# TITANBACK – Prototyp, Etappe 1 (20 km)

1–6 Spieler verteidigen eine Burg auf dem Rücken des laufenden Titans SKARN. Ein Knopf für alles.

## Starten

- **Mit Datei:** `TITANBACK.rbxl` in Roblox Studio öffnen, F5.
- **Mit Rojo:** in diesem Ordner `rojo serve`, in Studio verbinden. Datei bauen: `rojo build -o TITANBACK.rbxl`
- **Mitten rein springen:** in Studio auf `Workspace` das Attribut `StartKm` (Zahl) anlegen, z. B. `9.5` für den König oder `19.5` für den Boss.
- Vor dem Veröffentlichen im Creator Dashboard die Servergröße auf 6 stellen.

## Steuerung

Klick, `F`, `E`, Gamepad `X` oder der große Knopf auf dem Handy.

| Lage | Tippen | Halten |
|---|---|---|
| normal | schneller Tritt mit Zielhilfe | Volltritt (trifft bis zu drei, man zielt selbst) |
| Mitspieler hängt an der Kante | – | hochziehen |
| man hängt selbst | hochklettern | – |
| SKARN schüttelt sich | – | festhalten |

Tritt in die Ausholbewegung = **Konter** (weiter, bricht Panzer). Volle Wut + Volltritt = **Titan-Tritt**.

## Warum es nicht eintönig wird

Die Regie (`src/shared/Regie.luau`) führt durch die Fahrt:

| km | Was passiert |
|---|---|
| 0 | Kraxler, erstes Schütteln |
| 2,4 | Flatterer |
| 3,4 / 7,2 | Weggabelung: Team stellt sich auf eine Platte und wählt Situation + Segen |
| 6,3 | Brocken |
| 10 | Rammbock-König, danach Speicherpunkt |
| 10,6 | Zünder |
| 11,6 | Weggabelung |
| 14,3 | MORGRUND taucht am Horizont auf |
| 15 | Weggabelung, ab jetzt **zwei** Situationen gleichzeitig |
| 18,1 | Finale ohne Pausen |
| 19,6 | Stille |
| 20 | Boss: Felsen zurücktreten → entern → drei Glutherzen → Flucht vor dem Einsturz |

Situationen: Steinschlag, Sturmpass, Schwarzmond, Astwerk, Beutezug, Zünderjagd. Keine kommt in einer Fahrt doppelt.
Dazwischen misst die Regie, wie eng es steht, und wechselt zwischen Aufbau, Höhepunkt und Atempause.
Nach einer Niederlage startet das Team mit mehr Segen.

## Figuren

Sechs Helden: KAI (Kicker), RUBY (Brecherin), TARO (Späher), MIRA (Baumeisterin), NOX (Nachtwache), ARIK (Burgherr).
Jeder Spieler bekommt zufällig einen freien Helden. Alle spielen sich genau gleich, der Unterschied ist nur das Aussehen.
Dazu sechs Monster: Kraxler, Flatterer, Brocken, Zünder, Dieb, Rammbock-König.

Die Figuren sind in `modelle/` als Blender-Python gebaut. Ändern und neu ausgeben (Python 3.13, `pip install bpy==5.3.1`):

```
python modelle/bauen.py kai             # Meshdaten fürs Spiel und modelle/fbx/kai.fbx
python modelle/bild.py kai.png 1300 1300 40 kai:-22p
```

So kommen sie ins Spiel, der erste passende Weg gilt:

1. **Hochgeladen (für die Veröffentlichung am sichersten):** `modelle/fbx/*.fbx` mit dem 3D-Importer in Studio laden und je Figur als Ordner in `ReplicatedStorage.TitanbackModelle.<figur>` ablegen. Die Teile heißen `<figur>_<teil>`, z. B. `kai_Head`.
2. **Beim Start gebaut (EditableMesh):** geht ohne Hochladen. Im veröffentlichten Spiel muss dafür die Freigabe für Mesh/Image in den Spieleinstellungen an sein.
3. **Klappt beides nicht:** einfache Block-Monster und der eigene Avatar.

## Technik

- Monster sind auf dem Server nur Zahlen. Positionen gehen 10-mal pro Sekunde in einem Puffer raus (höchstens 320 Byte).
- Der Client schickt nur „gedrückt“ und „losgelassen in Richtung X“. Treffer, Weite und Belohnung rechnet der Server.
- Höchstens 8 Ragdolls, nur auf dem eigenen Gerät. Landschaft, Titanen und Effekte sind rein lokal.
- Zahlen zum Einstellen: `Konfig.luau`, `Wesen.luau`, `Situationen.luau`. Texte (Deutsch/Englisch): `Texte.luau`. Klänge: `Ton.luau`.

## Tests ohne Studio

Braucht [Lune](https://github.com/lune-org/lune) 0.10.

```
lune run tests/regeln.luau              # Regie, Treffer, Netz, Texte, Schummelschutz
lune run tests/fahrt.luau 4 0.6 8       # 4 Bots, Können 0.6, 8 Fahrten: Balance
lune run tests/client.luau 19.5 120     # Client und Server zusammen ab km 19,5
OHNE_MESH=1 lune run tests/client.luau  # dasselbe ohne Mesh-Freigabe
```

Bilder der Welt: `client.luau` mit einem JSON-Pfad als drittem Wert, dann `tests/hud.mjs` und `tests/vorschau.mjs`.
Der Testaufbau kennt keine Physik. Laufgefühl, Stöße und Bildrate lassen sich nur in Studio und auf dem Handy prüfen.
