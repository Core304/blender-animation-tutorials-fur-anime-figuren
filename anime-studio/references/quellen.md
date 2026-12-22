# Quellen (Stand 22.12.2026)

Kennzeichnung: **getestet** = hier ausgefuehrt. **Titel** = Titel und Kanal ueber YouTubes offizielle oEmbed-Schnittstelle bestaetigt, Video aber nicht angesehen; Laenge und Blender-Version vor dem Nachmachen pruefen. **Suche** = Inhalt nur aus Suchzusammenfassungen.

## Ausgangsvideo
- EVERYTHING About Creating Beautiful 3D Anime (Blender + Davinci Resolve): https://www.youtube.com/watch?v=xZWxEoa-Dwk (Kanal: Noggi, Upload laut Suche 11.02.2026)
- **Bild, Ton und Untertitel wurden NICHT ausgewertet**: YouTube verlangt fuer automatische Zugriffe eine Anmeldung. Nichts in diesen Skills als "laut Video" ausgeben. Wenn der Nutzer das Transkript einfuegt, Skills damit ergaenzen.
- Laut Suche verlinkt die Beschreibung eine Notion-Kursseite und eine kostenlose "3D Anime Toolbox"; der Kanal wirbt mit einem kostenlosen Kurs von rund 15 Stunden.

## Mehr von Noggi
- Artikel "Tips to supercharge your 3D anime projects" (Feb. 2024, Suche): https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime
  - Fertige Action in einen NLA-Streifen schieben und **dort** den Stepped-Modifier setzen: eine Stelle fuer alle Kanaele, spaeter aenderbar.
  - Line Art: Occlusion hoeher stellen, um Linien hinter vorderen Schichten zu bekommen; Strichdicke in Screen Space fuer gleichmaessige Konturen; backen und mit Multiframe-Editing mehrere Bilder zugleich aendern.
  - Augentiefe: mehrere Parallax-Ebenen im Shader, Tiefe ueber den Scale-Wert.
- Noggi's 3D Anime Starter Kit (gratis laut Suche; Cel-Shader, Line Art, SDF-Gesichtsschatten): https://noggi3d.gumroad.com/l/starter-kit
- How to Make 3D Animations Look 2D (Titel): https://www.youtube.com/watch?v=5f-8ZAq2L3A
- Smooth 3D Anime Shading For Impatient People (Titel): https://www.youtube.com/watch?v=kU9paK3H374
- 3D Cel Shading Explained For Beginners (Titel, Kanal Noggi Bits): https://www.youtube.com/watch?v=hkuALew38qM

## Videos: 3D-Anime-Figuren (Titel)
- How to make a 3D anime-style character in Blender, Episode 02 (2026): https://www.youtube.com/watch?v=HtXaYBai0Xc
- Master Anime 3D Design in Blender: https://www.youtube.com/watch?v=2z-xHN7cj8I
- How I Model Anime-Styled Heads in Blender!: https://www.youtube.com/watch?v=rrzEsewrDrg
- How to Create an Anime 3D Character in Blender & Vroid Studio: https://www.youtube.com/watch?v=JAuI-lX-QH4
- Blue-Scalez Blender Course (Playlist, ganze Anime-Pipeline): https://www.youtube.com/playlist?list=PLlniAfGo7HHVheB0MTDAe8XrdoNkbh6jb
- How to Model Characters in Blender (Step-by-Step for Beginners): https://www.youtube.com/watch?v=TwkcUYXK3yA

## Videos: Anime-Shading (Titel)
- PERFECT Anime/Toon Shading in Blender 4.0!: https://www.youtube.com/watch?v=SM8ukvOFgKs
- An Advanced Guide to Anime Face Shading in Blender 3D!: https://www.youtube.com/watch?v=0k-xHSvLVi8
- Normal Editing for anime faces 101: https://www.youtube.com/watch?v=79XKQVAS9dI
- 2 Ways to Make High-Quality Face Shadow Maps: https://www.youtube.com/watch?v=5gSBfDsx5qU

## Videos: Animation (Titel)
- Become a PRO at Animation in 25 Minutes: https://www.youtube.com/watch?v=_C2ClFO3FAY
- Blender Walk Cycle Tutorial for Beginners (Complete Step-by-Step): https://www.youtube.com/watch?v=eVkU32PsxyI
- How To Create Walk Cycles in Blender - The Fastest Method: https://www.youtube.com/watch?v=e_COc0ZVHr0
- Perfect Walk Cycle on a Path (No Foot Slipping!): https://www.youtube.com/watch?v=1FhMxRJBr4Y

## Videos: 2D mit Grease Pencil (Titel)
- 3 Ways to Rig 2D Characters in Blender (Beginner Guide): https://www.youtube.com/watch?v=mRFk46G85t0
- 2D Rigging in Blender Grease Pencil Made Easy!: https://www.youtube.com/watch?v=iqKsBtAGN_s
- Grease Pencil: Character Creation Part One: https://www.youtube.com/watch?v=ihp25wQyMMc
- Rigging a Grease Pencil Character using Armatures (Playlist): https://www.youtube.com/playlist?list=PLCvvKqlIn2NJFELHy7mdDCnRtyzkhXB6P

## Effekt-Vorlagen (TikTok-Clips vom Nutzer, 22.12.2026, Bild ausgewertet, Ton nicht)
Die Clips selbst liegen nicht im Repository: Sie gehoeren den Erstellern. Nachgebaut ist die Technik, nicht das Material.
- **Energiestrahl in 3 Schritten**, @sambamstudios (YouTube: SamBam Studios, @sambamproductions8883). Node-Werte im Bild lesbar, umgesetzt in `effekte.beam()`.
- **Stilisierter Feuerball**, @sambamstudios. Zeigt nur Lagen und Ergebnis, keine Nodes; `effekte.fireball()` ist ein eigener Nachbau nach Augenmass.
- **Free Addon Part 26: Lightning Arc**, @artinvader_. Stellt das "Dynamic VFX - Elemental Asset Pack" von SouthernShotty vor: laut Video Free Sample Pack 0 $ (Blitz + Circle-Array-Modifier), Essentials 9,99 $, voll 49 $. https://superhivemarket.com/products/blender-dynamic-vfx---elemental-asset-pack
  - Regler im Video: Animation Speed 1.32, Bolt Amount 2, Point Amount 120, Thickness 0.03 m, Branch 1/2 Probability 0.348/0.455, Main Bolt Noise 120/0.06, Overall Noise 8.45/0.63.
  - `effekte.lightning()` ist ein eigener Nachbau ohne das Pack.

## Nachgelesen am 22.12.2026
Gelesen und in eigenen Worten eingearbeitet:
- Yuuki.Y, Anime-Basismodell mit KI und Blender: https://zenn.dev/yy7613/articles/c150ef962ccc1f (Kopfmasse, Netzplan, Haare; beste Quelle fuer Anime-Koepfe)
- VSQUAD, Face Topology Guide: https://vsquad.art/blog/articles/modeling-guide-to-achieving-good-face-topology/ (Ringe, Pole)
- bryn (canmom), Motion blur & smears: https://canmom.art/animation/smears (Smear-Arten, mit Bildern)
- Hazel Stagner, Cartoon/Anime Explosion: https://hazelstagner.gay/2025/03/20/vfx-study-cartoon-anime-explosion/ (Voronoi fuer Form, Farbe und Erosion)
- Yelzkizi, Anime FX Tips: https://yelzkizi.org/anime-fx-blender-after-effects-tutorial/ (Ablauf, Bildanzahlen; Seite verkauft auch eigene Produkte)

Nicht lesbar: learn-blender.org (Seite liefert ohne Browser keinen Text), ArtStation-Tutorial von Eduardo Braz zum Slash (Zugriff verweigert).

Weitere GitHub-Projekte (nur Technik uebernommen, kein Code kopiert):
| Projekt | Lizenz | Wofuer |
|---|---|---|
| https://github.com/Cray5TP/sakuga-fx | MIT | Schockbilder, Fokuslinien, Wackeln fuer fertige Videos, nur CPU |
| https://github.com/riel-gab/hairmesh | GPL-3.0 | Anime-Haare aus Kurven, Blender 5.1+ |
| https://github.com/SpectralVectors/GhibliGenerator | GPL-3.0 | Rauch, Explosion, Energie prozedural; von 2022, laeuft in 5.x vermutlich nicht ohne Anpassung |
| https://github.com/OmooLab/OmooNodes | keine Lizenzdatei gefunden | Geometry-Nodes-Sammlung, vor Nutzung Lizenz klaeren |
| https://github.com/agmmnn/awesome-blender | CC0 | grosse, aktuelle Linkliste (Rigging, NPR, Retopologie) |

## Referenz fuer den Stil
- GDC-Vortrag "GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D": https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The - laut Zusammenfassungen: von Hand bearbeitete Normalen, Kontur als umgestuelpte Huelle, begrenzte Animation ohne weiche Zwischenbilder.

## GitHub (Repo geklont, Lizenzdatei gelesen, Code nicht ausgefuehrt)
| Repo | Nutzen | Lizenz |
|---|---|---|
| ahujasid/blender-mcp (jetzt mcp-for-blender) | Claude steuert ein offenes Blender auf dem eigenen Rechner | GPLv3 (aeltere Versionen MIT) |
| saturday06/VRM-Addon-for-Blender | VRM/VRoid-Figuren importieren, MToon | MIT oder GPL-3.0 |
| EL4CTEO/blender-skills | Umfangreiche Blender-Skills fuer 5.2+ (Toon, Rig, Animation, Haare) | MIT |
| ra100/blender-claude-plugin | 8 Blender-Skills fuer den offiziellen Blender-MCP-Server | MIT |
| YatharthJorwal/Blender101 | Szenenaufbau, Licht, Fertigstellung (eher realistisch) | MIT |
| rotembab/claude-blender-integration | Add-on + MCP + Anleitungen | MIT |
| madjin/vrm-samples | VRoid-Beispielfiguren; Grundkoerper von `blitzkrieger.py` ist HairSample_Male | je Datei; HairSample, Fumiriya, Shibu: CC0; AvatarSample_A/B/C: eigene Bedingungen |
| pouheng/vrm_anime_shader | MToon in Anime-Shader fuer EEVEE umwandeln | MIT |
| utagestudio/CyclesTooner | Toon-Look und Konturen in Cycles | GPL-3.0 |
| bnpr/Malt | eigener NPR-Renderer fuer Blender | MIT |
| cgcookie/retopoflow | Retopologie-Werkzeuge | im Repo pruefen |

Fremde Add-ons und MCP-Server fuehren Code auf dem Rechner aus. Vor der Installation den Nutzer fragen.
