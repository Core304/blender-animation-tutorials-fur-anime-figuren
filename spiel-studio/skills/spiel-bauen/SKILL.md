---
name: spiel-bauen
description: Wegweiser fuer die Spielentwicklung mit Unity, Unreal, Godot, Roblox oder im Web. Nutzen, wenn jemand ein Spiel plant oder entwickelt, fragt was ein Spiel alles braucht, freie Assets, Sounds, Schriften oder Werkzeuge sucht, wissen will ob er ein Asset verkaufen darf, oder Themen wie Gegner-KI, Speichern, Kamera, Steuerung, Leveldesign, Leistung oder Veroeffentlichung anspricht.
---
# Spiel bauen: Wegweiser

Wissen steht unter `${CLAUDE_PLUGIN_ROOT}/references/fremd/`. Nur lesen, was die Aufgabe braucht. Die meisten Quellen sind Englisch, antworte in der Sprache des Nutzers.

Zuerst klaeren, falls unbekannt: Engine und Version, 2D oder 3D, Zielgeraet, Einzel- oder Mehrspieler. Versionsangaben in den Quellen gegen die aktuelle Doku pruefen.

| Thema | Datei |
|---|---|
| Effekte, Shader, Treffergefuehl | Skill `spiel-effekte` |
| Menues, HUD, Inventar | Skill `spiel-ui-hud` |
| Mehrspieler, Server, MMO | Skill `spiel-mmo` |
| Gegner-KI | `spielwissen/disciplines/game-ai/`, `ai-behavior-trees-utility-ai/` |
| Sound und Musik | `spielwissen/disciplines/audio-design/` |
| Steuerung, Kamera | `spielwissen/disciplines/input-systems/`, `camera-systems/` |
| Level, Zufallswelten, Dialoge | `spielwissen/disciplines/level-design/`, `procedural-gen/`, `dialogue-systems/` |
| Physikgefuehl, Speichern, Leistung | `spielwissen/disciplines/physics-tuning/`, `save-systems/`, `performance-optimization/` |
| Genres (RPG, Survival, Shooter ...) | `spielwissen/genres/` |
| Engine-Wissen | `spielwissen/unity/`, `unreal/`, `godot/`, `web-engines/`, `other-engines/roblox-*` |
| Steam, itch.io, Prototyp, Doku | `spielwissen/workflows/` |

In jedem Ordner zuerst `uebersicht.md` lesen, danach bei Bedarf `references/`.

## Freie Assets

`katalog/` listet rund 475 Quellen mit Lizenz: `2d.md`, `3d.md`, `audio.md`, `fonts.md`, `shaders-vfx.md`, `animation.md`, `characters.md`, `environment.md`, `tools.md`, `video.md`. Die Dateien sind gross, also mit Grep nach Stichwort suchen.
Vor einer Empfehlung `katalog/docs/high-risk.md` pruefen und die Lizenz an der Quelle nachlesen. Die Eintraege sind Momentaufnahmen.

Schon im Plugin (Kenney, CC0): `assets/icons`, `assets/tasten`, `assets/partikel`, `assets/rahmen`. Mehr holt `python scripts/holen.py liste [suchwort]` und `python scripts/holen.py hole "PAKET" ZIEL`.
