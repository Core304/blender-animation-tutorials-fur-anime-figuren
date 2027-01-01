---
name: team
description: Eine große Aufgabe mit dem Agenten-Team erledigen (Recherche, Konzept, Schnitt, Grafik, Prüfung). Nutzen bei /team sowie bei jedem neuen Spiel, neuer Figur, neuem Film oder neuem System. Nicht für kleine Änderungen oder Fragen.
argument-hint: <was gebaut werden soll>
---
# Team

Auftrag: $ARGUMENTS

Du leitest das Team und baust den Code selbst, weil du den ganzen Zusammenhang kennst. Die Agenten sehen diesen Chat nicht: Gib jedem den Auftrag, die Wünsche des Nutzers im Wortlaut, die nötigen Dateipfade und das Ergebnis der Vorgänger mit.

1. **`recherche`**: Was gibt es schon, was fehlt? Bei zwei unabhängigen Themen zwei gleichzeitig starten.
2. **`konzept`**: Entwurf mit Bauliste.
3. **`schnitt`**: Bauliste kürzen.
4. Dem Nutzer den gekürzten Plan in höchstens acht Zeilen zeigen und weiterbauen. Nur anhalten, wenn eine Entscheidung wirklich bei ihm liegt.
5. **Bauen**: Code selbst. Abgegrenzte Grafikpakete an **`grafik`**, mehrere gleichzeitig nur mit getrennten Ordnern.
6. **`pruefung`**: bekommt Auftrag und Ergebnis, aber nicht deine eigene Einschätzung. Fehler beheben und erneut prüfen lassen, höchstens zwei Runden. Was dann offen ist, ehrlich nennen.

Schritte weglassen, die nichts bringen: Ist der Plan schon fertig, bei 5 anfangen. `pruefung` nie weglassen.

Zum Schluss kurz: was fertig ist, was nicht geprüft wurde, nächster Schritt. Ist eine Projekt-Tafel im Gedächtnis vermerkt, dort die Karte aktualisieren.
