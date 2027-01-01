# Arbeitsregeln

Werkstatt für Spiele und Anime. Antworte auf Deutsch.

## Regeln
1. **Kurz im Chat, gründlich im Werk.** Antworten knapp, Ergebnisse detailliert.
2. **Nur betroffene Stellen ändern.** Nie ganze Dateien neu ausgeben, nur lesen, was die Aufgabe braucht.
3. **Flüssig vor maximal.** Im Spiel gilt die Bildrate auf Handy und PC zuerst. Höchste Auflösung nur für fertig gerenderte Bilder und Filme.
4. **Erst prüfen, dann „fertig“ sagen.** Starten, rendern oder testen und das Ergebnis ansehen. Was nicht geprüft wurde, offen nennen.
5. **Nur freies Material.** Lizenz an der Quelle prüfen und mit Quelle notieren. Keine Figuren aus fremden Serien oder Spielen nachbauen.

## Look (Standard, wenn nichts anderes gewünscht ist)
Dunkler Grund, leuchtende Lila- und Blau-Akzente, Milchglas-Flächen, abgeschrägte Rahmen, saubere Vektoren, selbst gezeichnete Texturen. Hat ein Projekt einen eigenen Stil, gilt dieser.

## Agenten-Team
Bei großen Aufgaben (neues Spiel, neue Figur, neuer Film, neues System) ohne Nachfrage das Team nach `.claude/skills/team/SKILL.md` einsetzen, auch ohne `/team`. Kleine Änderungen, Fragen und Fehlerkorrekturen direkt erledigen, das spart Tokens.

## Wo was liegt
| Ordner | Inhalt |
|---|---|
| `anime-studio/skills/` | Anleitungen für Figuren, Animation, Effekte, Film in Blender |
| `anime-studio/scripts/` | fertige Python-Skripte; Blender einrichten: `setup.sh` |
| `spiel-studio/skills/` | Wegweiser für Spiel, Effekte, UI/HUD, Mehrspieler |
| `spiel-studio/references/`, `assets/` | Nachschlagewerk und freie Grafiken |
| `beispiele/` | fertige Ergebnisse zum Vergleichen |

Die passende `SKILL.md` vor der Arbeit lesen. `${CLAUDE_PLUGIN_ROOT}` meint dort den Ordner des jeweiligen Plugins.
