# DIE WERKSTATT WULFF – Staffel 1

**Roter Faden:** An der Werkstatttür steht „Wulff“, aber niemand heißt so. Lars weiß sonst alles. Darüber redet er nicht.

| Folge | Titel | Worum es geht |
|---|---|---|
| 1 | Maschine 7 | Eine seit ’97 stillgelegte Maschine läuft ohne Strom. Kühl drückt den roten Knopf. |
| 2 | Der dritte Mann | Ein Unbekannter spielt bei Eitel Skat mit. Sein Name: Wulff. |
| 3 | Zack, zack, abgeschlossen | Kuzey muss zum ersten Mal selbst abschließen. |
| 4 | Ich mache das selbst | Eingeschlossen mit dem zehnten Mann: Müser. Kühl will die Tür selbst öffnen, dreimal. |
| 5 | Null Volt | Finn misst etwas, das es nicht geben kann. |
| 6 | Leergut | Ginos Pfandflaschen verschwinden. Erste Folge in der Kantine. |
| 7 | Muruck | Erhan hat einen ganzen Tag lang recht. |
| 8 | Eitels letzter Stich | Eitels letzte Schicht und Wulffs letzte Karte. |

## Immer gleich
- **Kleidung:** Techniker graues T-Shirt und dunkelblaue Hose, Lars mit dunkelblauer Weste. Erhan und Kuzey türkises T-Shirt. Kühl dunkler Anzug, blaue Krawatte, weißer Helm.
- **Müser** (ab Folge 4, Nachtschicht): richtig dick, dunkle Hornbrille, dunkelblaue Kappe und Latzhose über grauem T-Shirt. Er redet nicht, er rülpst. Nur Eitel versteht ihn, denn Müser ist **Horst**, sein Skatpartner vom Handy.
- **Stimmen:** die Vorlagen in `ton/stimmen/`, nie neu entwerfen.
- **Ton:** keine Musik, nur Stimmen und Geräusche aus `ton/klang.py`.
- **Alter** wird nie gesagt oder gezeigt. Witze kommen aus den Macken der Figuren.

## Stand der Geschichte
- **Ende Folge 1:** In Maschine 7 hängt ein Arbeitshemd mit dem Schild „WULFF“. Es klopft von innen.
- **Ende Folge 2:** Wulff gewinnt die Skatrunde, also muss einer abschließen: Kuzey. Das Licht geht aus, Kuzey und Wulffs Schlüssel sind weg, die Tür wird von außen abgeschlossen. Auf dem Handy: „KUZEY IST DEM TISCH BEIGETRETEN.“
- **Anfang Folge 3:** Kuzey ist draußen und hat den Schlüssel. Alle anderen sitzen in der Werkstatt fest.
- **Ende Folge 3:** Kuzey schließt um Mitternacht Maschine 7 ab, das Hemd ist da schon weg, und Wulff verlässt den Skattisch. Die Werkstatttür war die ganze Zeit offen, Erhan hatte es gesagt (zweimal geklackt). Kuzey zählt durch und kommt auf zehn, sie sind aber neun. Licht aus, einmal Klacken, diesmal ist wirklich zu. Der Schlüssel hängt nicht mehr am Haken, sondern ganz hinten im Raum in einer Hand, die man nicht sieht.
- **Anfang Folge 4:** Alle neun sind eingeschlossen, zusammen mit jemand Zehntem. Die Türklinke hat Kühl abgerissen („So. Jetzt ist sie lose.“).
- **Aus Folge 3:** An Kuzeys erstem Tag hat er Kühl von Freitag bis Montag eingeschlossen. Kühl nennt das „eine Inventur“, die Zimmerpflanze war danach weg. Wulff schreibt: „Sonst mache ich das selbst.“
- **Ende Folge 4:** Müser hatte die ganze Zeit den Schlüssel, Erhan hat es dreimal gesagt. Kühl hat das Stromkabel „für alles“ durchgeschnitten, ist auf dem Bürostuhl mit dem Feuerlöscher rückwärts durch die Werkstatt geflogen, und am Ende hat Müsers Rülpser (nach Ginos Bier) die Tür aus der Wand geblasen. Kühl: „Selbst gemacht.“ Den Schlüssel hat Müser „von Wulff“, dabei fasst sich Lars an die Brille. Maschine 7 läuft wieder, obwohl kein Strom da ist. Müser rülpst sie an, und sie rülpst zurück. Kuzey: „Elf.“
- **Anfang Folge 5:** Der Strom ist überall aus, die Werkstatttür liegt vor Maschine 7, alle haben noch Löschschaum auf dem Kopf. Es ist 00:36 Uhr.
- **Läuft weiter:** Lars fasst sich an die Brille, wenn er etwas verschweigt. Erhan hatte recht (der Bube). Eitels Mitspieler heißt Horst.

## Eine Folge bauen
Vorher `export FOLGE=folgeN`.
1. Drehbuch und Regie in `film/folgeN.js` schreiben (Vorbild: `folge2.js`), mit `titel` und `naechste` für Titelbild und Abspann.
2. Figuren formen: `modell/alle.sh` (nur nötig, wenn `build/` leer ist).
3. Sätze sprechen: `ton/sprich.py folgeN 0 1`. Braucht 10 GB Speicher, also nie neben dem Rendern.
4. Sätze prüfen: zwei Hälften gleichzeitig mit `TEIL=0/2` und `TEIL=1/2 ton/pruefe.py folgeN`, danach einmal ohne `TEIL`. Einen bestimmten Take wählt man mit `id=take`.
   Folge 2: `m7=1 g1=1 g6=1 m17=1 k10=1 k4=3 k9=1`. Folge 3: `n6=2 n3=1`. Folge 4: `a7=2`.
   Rülpser: Zeilen mit `laut: <Größe der Schrift>`. Vorher `ton/ruelps.py folgeN` laufen lassen, die Aufnahmen liegen in `ton/ruelps/` (gemeinfrei). Im Bild werden sie zu großen, wackelnden Buchstaben.
5. Rückblick aus der letzten Folge: `film/archiv.py folgeN folgeM`.
6. Zeitplan: `node film/stills.cjs build/st 270 plan`, Ton: `ton/mische.py folgeN build/plan_folgeN.json build/ton/folgeN.wav`.
7. Prüfbilder: `film/blatt.sh <name> <breite> <einstellung:stelle> …` und `film/spruenge.sh` (findet Figuren, die im Bild springen), dann rendern: `python3 film/alles.py folgeN 4`.
8. Zusammensetzen: `film/fertig.sh folgeN out/werkstatt-wulff-folgeN.mp4 2600`, dann `ton/endpruefung.py folgeN <film>` (zwei Hälften gleichzeitig mit `TEIL`).
