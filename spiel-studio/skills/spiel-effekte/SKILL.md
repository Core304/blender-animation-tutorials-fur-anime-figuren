---
name: spiel-effekte
description: Wissen zum Erstellen und Bearbeiten von Spiel-Effekten (VFX) wie Explosionen, Treffer, Schwerthiebe, Feuer, Eis, Blitz, Auren, Heilung, Portale, Warnflaechen, Beute-Strahlen, dazu Shader, Partikel, Flipbooks, Screenshake und Hitstop. Nutzen bei jeder Frage nach Effekten, Partikeln, Niagara, VFX Graph, Shuriken, Effekseer, Shader oder Treffergefuehl in einem Spiel, auch fuer MMOs mit vielen Spielern gleichzeitig.
---
# Spiel-Effekte

Quellen unter `${CLAUDE_PLUGIN_ROOT}/references/fremd/`:

| Aufgabe | Datei |
|---|---|
| Effekt entwerfen: Form, Schichten, Timing | `effekseer/design.md`, `craft.md`, `layering.md`, `timing.md`, `shapes.md` |
| Fertige Aufbauten je Effektart | `effekseer/skeletons.md`, `cases.md`, `examples.md` |
| Anime- und Zeichentrick-Look | `effekseer/stylized.md` |
| Flipbook aus Video, Texturen | `effekseer/video-flipbook.md`, `textures.md` |
| Kombos, Groesse, Pruefung | `effekseer/sequence.md`, `scale.md`, `review.md` |
| Treffergefuehl (Shake, Hitstop, Blitz) | `juice/references/techniques.md`, `engines.md` und `spielwissen/disciplines/game-feel/` |
| Shader: Aufloesen, Umriss, Verzerrung | `spielwissen/disciplines/shader-programming/` |
| Unity-Shader (MIT, frei nutzbar) | `unity-shader/*/README.md` |
| Unreal Niagara | `spielwissen/unreal/unreal-niagara/` |
| Godot-Shader | `spielwissen/godot/godot-shaders/` |
| Freie Effekt-Texturen | `katalog/shaders-vfx.md`, dazu `assets/partikel` |

## Grundaufbau

Ein Effekt hat drei Phasen: Ankuendigung, Schlag, Ausklang. Der Schlag ist kurz und am hellsten, der Ausklang laenger und dunkler. Erst muss die Silhouette stimmen, dann Farbe und Partikel. Beim Anime-Look: wenige harte Farbstufen, klare Formen, kein weicher Nebel.

Startwerte, am eigenen Spiel anpassen: Hitstop mittel 40-90 ms, schwer 120-200 ms. Bei mehreren Treffern den groessten Wert nehmen, nicht addieren. Bildschirmblitze hoechstens 3 pro Sekunde (Epilepsie). Shake und Blitze abschaltbar machen.

## Viele Spieler gleichzeitig

- Bodenwarnungen der Gegner liegen immer oben und werden nie ausgeblendet.
- Eigene Effekte voll zeigen, Gruppe schwaecher, Fremde stark reduziert. Dafuer einen Regler anbieten.
- Je Rolle eine Obergrenze. Ist sie voll, faellt der aelteste Effekt derselben Rolle weg, nie eine Warnung.
- Effekte wiederverwenden (Pooling) statt neu zu erzeugen, Texturen in Atlanten buendeln, in der Ferne einfachere Varianten.
- Freund und Feind auch an Form oder Rand erkennbar machen, nicht nur an der Farbe.
- Ueber das Netz geht nur das Ereignis, nicht die Partikel: siehe Skill `spiel-mmo`.
