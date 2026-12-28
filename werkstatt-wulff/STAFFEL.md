# DIE WERKSTATT WULFF – Staffel 1

**Roter Faden:** An der Werkstatttür steht „Wulff“, aber niemand heißt so. Lars weiß sonst alles. Darüber redet er nicht.

| Folge | Titel | Worum es geht |
|---|---|---|
| 1 | Maschine 7 | Eine seit ’97 stillgelegte Maschine läuft ohne Strom. Kühl drückt den roten Knopf. |
| 2 | Der dritte Mann | Ein Unbekannter spielt bei Eitel Skat mit. Sein Name: Wulff. |
| 3 | Zack, zack, abgeschlossen | Kuzey muss zum ersten Mal selbst abschließen. |
| 4 | Ich mache das selbst | Kühl repariert einen Tag lang alles allein. |
| 5 | Null Volt | Finn misst etwas, das es nicht geben kann. |
| 6 | Leergut | Ginos Pfandflaschen verschwinden. Erste Folge in der Kantine. |
| 7 | Muruck | Erhan hat einen ganzen Tag lang recht. |
| 8 | Eitels letzter Stich | Eitels letzte Schicht und Wulffs letzte Karte. |

## Immer gleich
- **Kleidung:** Techniker graues T-Shirt und dunkelblaue Hose, Lars mit dunkelblauer Weste. Erhan und Kuzey türkises T-Shirt. Kühl dunkler Anzug, blaue Krawatte, weißer Helm.
- **Stimmen:** die Vorlagen in `ton/stimmen/`, nie neu entwerfen.
- **Ton:** keine Musik, nur Stimmen und Geräusche aus `ton/klang.py`.
- **Alter** wird nie gesagt oder gezeigt. Witze kommen aus den Macken der Figuren.

## Eine Folge bauen
1. Drehbuch und Regie in `film/folgeN.js` schreiben (Vorbild: `folge1.js`).
2. Figuren formen: `modell/alle.sh` (nur nötig, wenn `build/` leer ist).
3. Sätze sprechen und prüfen: `ton/sprich.py folgeN 0 1`, dann `ton/pruefe.py folgeN`.
4. Zeitplan: `node film/stills.cjs build/st 270 plan`, Ton: `ton/mische.py`.
5. Prüfbilder: `film/bogen.sh`, dann rendern: `python3 film/alles.py folgeN 4`.
