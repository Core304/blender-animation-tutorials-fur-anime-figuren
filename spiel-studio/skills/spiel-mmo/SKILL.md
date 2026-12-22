---
name: spiel-mmo
description: Wissen zu Mehrspieler- und MMO-Technik, also Server-Autoritaet, Tickrate, Vorhersage, Interpolation, Sichtbereiche (Interest Management), Effekte ueber das Netz, Schutz vor Cheatern und Wahl der Server-Software samt Lizenz. Nutzen, wenn jemand ein MMO, Koop- oder Online-Spiel entwickelt, Lag oder Rubberbanding hat, einen Spielserver sucht oder Skills und Effekte synchronisieren will.
---
# MMO und Mehrspieler

Quellen unter `${CLAUDE_PLUGIN_ROOT}/references/fremd/`:

- Effekte und Vorhersage im Netz (Unreal GAS, das Prinzip gilt ueberall): `gas-unreal/cues-vorhersage-optimierung.md`
- Godot: `spielwissen/godot/godot-multiplayer/`; Roblox: `spielwissen/other-engines/roblox-networking/` und `roblox-datastores/`
- Rollenspiel-Werte, Kampf, Quests: `spielwissen/genres/rpg/`

## Grundregeln

1. Der Client schickt Absichten ("Feuerball auf Ziel 17"). Der Server prueft Abklingzeit, Kosten, Reichweite und Ziel und entscheidet.
2. Nur die eigene Figur wird vorhergesagt. Alle anderen laufen leicht verzoegert und werden zwischen Serverstaenden interpoliert.
3. Schaden, Tod und Beute zeigt der Client erst nach Bestaetigung. Die eigene Zauber-Animation darf sofort starten.
4. Jeder bekommt nur, was in seiner Naehe ist: Gitter, mit groesserer Grenze beim Verlassen als beim Betreten, sonst flackern Figuren.
5. Nur Aenderungen senden, Werte verkleinern. Bei zu wenig Bandbreite Wichtiges zuerst: Ziel, Gruppe, Boss, dann Nahes.

Startwerte aus Suchtreffern, nicht selbst gemessen: Kampf-Tick 15-30 Hz, Anzeigeverzoegerung anderer Spieler um 150 ms. Mit eigenen Lasttests anpassen.

## Effekte ueber das Netz

- Einmalige Effekte (Treffer): kleine unzuverlaessige Nachricht mit Effekt-Nummer, Ort oder Ziel, Zufalls-Startwert, Zeit. Der Client baut die Partikel selbst.
- Dauer-Effekte (Aura, Brennen): als Zustand der Figur, damit auch Spieler sie sehen, die spaeter dazukommen.
- Nie Spiellogik an einen Effekt haengen, er kann verloren gehen.
- Mehrere gleichzeitige Effekte in einer Nachricht buendeln.

## Server-Software (Lizenzen geprueft Dezember 2026)

| Software | Passt zu | Lizenz |
|---|---|---|
| Nakama | Konten, Chat, Gilden, Matchmaking | Apache-2.0 |
| Mirror | Unity | MIT |
| FishNet | Unity | Apache-2.0 |
| Colyseus | Web, raumbasiert | MIT |
| SpacetimeDB | Datenbank und Server in einem | BSL 1.1: nicht Open Source, kostenlos nur eine Instanz im Livebetrieb |

Lizenz vor der Entscheidung noch einmal beim Projekt nachlesen.

Reihenfolge fuer ein kleines Team: erst 2 Spieler in einer Zone, dann Kampf auf dem Server, dann Speichern, dann Lasttest mit Bots, erst danach mehr Zonen und Inhalte.
