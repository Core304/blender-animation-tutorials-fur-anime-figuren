---
name: spiel-ui-hud
description: Wissen zu Spiel-Oberflaechen, also HUD, Lebensbalken, Aktionsleiste, Abklingzeiten, Minikarte, Inventar, Gruppenrahmen, Chat, Questliste, Menues, Einstellungen und Schadenszahlen. Nutzen, wenn jemand eine Spiel-UI entwirft, umsetzt oder verbessert, Icons oder Tasten-Symbole braucht oder nach Bedienbarkeit auf PC, Konsole oder Handy fragt.
---
# Spiel-UI und HUD

Quellen unter `${CLAUDE_PLUGIN_ROOT}/references/fremd/`:

- Grundlagen: `spielwissen/disciplines/game-ui-ux/uebersicht.md` und `references/layout-and-flow.md`
- Look: `spielwissen/disciplines/game-visuals/`
- Godot: `spielwissen/godot/godot-ui-control/`; Roblox: `spielwissen/other-engines/roblox-ui/`; Unity: vorhandenen Unity-Skill nutzen
- Freie UI-Pakete und Schriften: `katalog/2d.md`, `katalog/fonts.md`
- Im Plugin (CC0): `assets/icons` (134 Icons), `assets/tasten` (Tastatur, Xbox, PlayStation, Touch), `assets/rahmen`

## Regeln

- Bezugsgroesse 1920x1080, Rand (Safe Area) frei lassen, alles an Ecken und Kanten verankern.
- Text bei 1080p mindestens etwa 18 px am PC und 26 px an der Konsole, bis 200 % vergroesserbar.
- Kontrast 4,5:1, bei grosser Schrift 3:1. Bedeutung nie nur ueber Farbe.
- Touch-Flaechen mindestens 44 pt (iOS) oder 48 dp (Android), etwa 8 dp Abstand.
- HUD nur bei Aenderung aktualisieren, nicht in jedem Bild.
- Jedes Menue mit Gamepad und Tastatur bedienbar, beim Oeffnen liegt der Fokus auf einem Element.
- Deutscher Text ist oft rund 30 % laenger als englischer: Platz lassen.

## Was ein MMO-HUD braucht

Eigener Rahmen (Leben, Ressource, Buffs), Zielrahmen mit Zauberbalken, Gruppen- und Raidrahmen, Aktionsleiste mit Abklingzeit und Taste, eigener Zauberbalken, Namensschilder, Schadenszahlen, Minikarte, Questliste, Chat mit Kanaelen, Inventar, Erfahrungsleiste, Meldungen. Spieler sollten Elemente verschieben und vergroessern koennen. Namen und Chat sind fremde Eingaben: nie als HTML oder Rich Text ausfuehren.
