---
name: anime-film-pipeline
description: Aus Blender-Figuren einen fertigen Anime-Clip machen - Storyboard, Kamera, Licht, Hintergrund, Effekte, Rendern, Compositing, DaVinci Resolve, Ton und Export fuer YouTube/Shorts. Nutzen, wenn jemand eine Anime-Szene, einen Kurzfilm, ein Intro, ein Musikvideo oder Reels/Shorts mit Blender plant oder fertigstellt.
---

# Vom Modell zum Anime-Clip

1. **Idee**: ein Satz, eine Stimmung, eine Laenge. Fuer den ersten Clip 5-15 Sekunden mit 2-4 Einstellungen.
2. **Storyboard**: je Einstellung ein grobes Bild, Dauer, Kamerabewegung.
3. **Animatic**: Standbilder mit Ton im Schnittprogramm. Erst wenn das Timing stimmt, wird animiert.
4. **Layout**: Kamera zuerst, dann Figur in die Kamera stellen. Brennweite 70-100 mm fuer Gesichter, 20-30 mm nur fuer Dynamik.
5. **Figur und Animation**: Skills `anime-figur-3d`, `anime-figur-2d`, `blender-animieren`; Attacken und Magie: `anime-effekte`.
6. **Licht je Einstellung**: Die Sonne so drehen, dass der Schatten im Gesicht gut aussieht. Physikalisch richtig ist zweitrangig; im Zweifel eigene Lampe nur fuer die Figur (Light Linking).
7. **Hintergrund**: gemalter Look, weniger Kontrast und Saettigung als die Figur, keine harte Kontur. Vorder-, Mittel-, Hintergrund trennen.
8. **Rendern** in Ebenen: Figur, Hintergrund, Effekte. Bildsequenz statt Video, damit ein Absturz nichts kostet.
9. **Compositing und Farbe**: leichter Glow auf Lichtern, Farbverlauf ueber das Bild, etwas Tiefenunschaerfe hinten, ganz wenig Korn. Jeder Effekt so schwach, dass man ihn erst beim Ausschalten bemerkt.
10. **Ton**: Schritte, Stoff, Atmo, Musik. Ton traegt die Haelfte der Wirkung.

## Ausgabe

| Zweck | Blender |
|---|---|
| Weiter nach DaVinci Resolve | EXR 16 bit Half (Multilayer) oder PNG 16 bit RGBA mit Film > Transparent |
| Direkt fertig | PNG-Folge, dann `anime_kit.make_mp4()` |

- 24 fps in Blender **und** im Resolve-Projekt. Die Projekt-Bildrate in Resolve vor dem ersten Import setzen.
- PNG aus View Transform *Standard* ist sRGB. EXR ist linear und muss in Resolve umgewandelt werden (Color Space Transform: linear/Rec.709 nach Rec.709).
- Formate: 1920x1080 fuer YouTube, 1080x1920 fuer Shorts/Reels.
- Mit transparentem Hintergrund braucht die Figur einen Rand ohne Halo: Alpha-Modus (premultiplied/straight) im Schnittprogramm pruefen.

## Vor dem langen Rendern

Jedes 10. Bild klein rendern und als Uebersicht ansehen. Pruefen: Flackern der Linien, Clipping bei Haaren und Rock, Fuesse am Boden, Schleifennaht. Dann einen Testclip von 1 Sekunde in voller Groesse.

Quellen und Werkzeuge: `../../references/quellen.md`.
