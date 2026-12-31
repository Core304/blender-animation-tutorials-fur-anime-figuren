--!strict
-- Deutsch und Englisch. Fehlt eine Sprache, gilt Englisch.
local T: { [string]: { de: string, en: string } } = {
	tritt = { de = "TRITT", en = "KICK" },
	volltritt = { de = "VOLL!", en = "FULL!" },
	titantritt = { de = "TITAN-TRITT", en = "TITAN KICK" },
	festhalten = { de = "FESTHALTEN", en = "HOLD ON" },
	hochziehen = { de = "Halten: hochziehen", en = "Hold: pull up" },
	retten = { de = "RETTEN", en = "RESCUE" },
	klettern = { de = "TIPPEN!", en = "TAP!" },
	haengst = { de = "Du hängst! Halt durch", en = "Hanging on! Hold tight" },
	haengstSolo = { de = "Tippe schnell, um hochzuklettern", en = "Tap fast to climb up" },
	ziel = { de = "Ziel: %d km", en = "Goal: %d km" },
	gegner = { de = "Gegner-Titan in %d km", en = "Enemy titan in %d km" },
	burgherz = { de = "BURGHERZ", en = "CASTLE HEART" },
	wut = { de = "TITANEN-WUT", en = "TITAN RAGE" },
	kombo = { de = "KOMBO", en = "COMBO" },
	konter = { de = "KONTER!", en = "COUNTER!" },
	kette = { de = "%dER-KETTE!", en = "%d CHAIN!" },
	rekord = { de = "NEUER REKORD", en = "NEW RECORD" },

	aufbruch = { de = "SKARN erwacht|Haltet das Burgherz am Leuchten", en = "SKARN awakens|Keep the castle heart glowing" },
	titanInSicht = { de = "Da vorne bewegt sich etwas|MORGRUND hat euch gesehen", en = "Something moves ahead|MORGRUND has seen you" },
	allesAufEinmal = { de = "Sie kommen von überall|Haltet durch bis zur Stille", en = "They come from everywhere|Hold out until the silence" },
	stille = { de = "…|Warum fliehen sie alle?", en = "…|Why are they all running?" },
	schuettelt = { de = "SKARN schüttelt sich!|Knopf halten", en = "SKARN is shaking!|Hold the button" },
	gabelung = { de = "Welcher Weg?|Stell dich auf eine Platte", en = "Which way?|Stand on a plate" },
	starthilfe = { de = "SKARN hilft euch|Ihr startet mit mehr Segen", en = "SKARN lends you strength|You start with extra blessings" },
	rast = { de = "Rastplatz erreicht|Ab hier geht es weiter, wenn ihr fallt", en = "Checkpoint reached|You restart here if you fall" },

	neu_kraxler = { de = "KRAXLER|Tippen genügt", en = "CRAWLER|A tap is enough" },
	neu_flatterer = { de = "FLATTERER|Ausweichen, dann treten", en = "FLAPPER|Dodge, then kick" },
	neu_brocken = { de = "BROCKEN|Halten für den Volltritt", en = "BOULDERBACK|Hold for a full kick" },
	neu_zuender = { de = "ZÜNDER|Tritt ihn in die Gruppe", en = "FUSER|Kick it into the crowd" },
	koenig = { de = "RAMMBOCK-KÖNIG|Lass ihn ins Leere rennen", en = "BATTERING KING|Make him miss" },
	koenigBesiegt = { de = "König verbannt|%d m weit", en = "King banished|%d m away" },

	steinschlag = { de = "Steinschlag", en = "Rockfall" },
	steinschlag_info = { de = "Felsen fallen, tritt sie weg", en = "Rocks fall, kick them" },
	sturm = { de = "Sturmpass", en = "Storm pass" },
	sturm_info = { de = "Tritte mit dem Wind fliegen weiter", en = "Kicks with the wind fly further" },
	schwarzmond = { de = "Schwarzmond", en = "Black moon" },
	schwarzmond_info = { de = "Dunkel, aber doppelte Meter", en = "Dark, but double metres" },
	astwerk = { de = "Astwerk", en = "Branches" },
	astwerk_info = { de = "Lauf in die Lücke", en = "Run to the gap" },
	beutezug = { de = "Beutezug", en = "Thieves" },
	beutezug_info = { de = "Erwischte Diebe heilen das Herz", en = "Caught thieves heal the heart" },
	zuenderjagd = { de = "Zünderjagd", en = "Fuse hunt" },
	zuenderjagd_info = { de = "Überall Lunten", en = "Fuses everywhere" },

	donnerstiefel = { de = "Donnerstiefel: lädt schneller", en = "Thunder boots: charge faster" },
	kettenbrecher = { de = "Kettenbrecher: breitere Ketten", en = "Chain breaker: wider chains" },
	rueckenwind = { de = "Rückenwind: +30 % Weite", en = "Tailwind: +30% distance" },
	eisenhand = { de = "Eisenhand: +4 s an der Kante", en = "Iron grip: +4 s on the edge" },
	burgwall = { de = "Burgwall: Herz +35", en = "Rampart: heart +35" },
	zweiteratem = { de = "Zweiter Atem: Kombo hält länger", en = "Second wind: longer combos" },
	langesbein = { de = "Langes Bein: +25 % Reichweite", en = "Long leg: +25% reach" },
	echotritt = { de = "Echo: jeder 5. Tritt trifft rundum", en = "Echo: every 5th kick hits all around" },
	titanenblut = { de = "Titanenblut: Wut steigt schneller", en = "Titan blood: rage fills faster" },
	meisterkonter = { de = "Meisterkonter: Konter noch stärker", en = "Master counter: stronger counters" },

	boss_beschuss = { de = "MORGRUND|Tritt seine Felsen zurück", en = "MORGRUND|Kick his rocks back" },
	boss_entern = { de = "ENTERN!|Zerstört die drei Glutherzen", en = "BOARD!|Destroy the three ember hearts" },
	boss_herz = { de = "Glutherz zerstört|Noch %d", en = "Ember heart destroyed|%d left" },
	boss_einsturz = { de = "ER STÜRZT!|Zurück über die Brücken", en = "HE'S FALLING!|Back over the bridges" },
	sieg = { de = "TITAN GEFALLEN", en = "TITAN DOWN" },
	niederlage = { de = "DAS HERZ ERLISCHT", en = "THE HEART GOES DARK" },
	weiterAb = { de = "Weiter ab km %d", en = "Continue from km %d" },
	statWeit = { de = "Weitester Tritt", en = "Longest kick" },
	statMeter = { de = "Meter zusammen", en = "Total metres" },
	statKombo = { de = "Beste Kombo", en = "Best combo" },
	statRettung = { de = "Rettungen", en = "Rescues" },
	warte = { de = "SKARN schläft noch", en = "SKARN is still asleep" },
}

local Texte = { alle = T, sprache = "de" }

function Texte.setzeSprache(kennung: string)
	Texte.sprache = if string.sub(kennung, 1, 2) == "de" then "de" else "en"
end

function Texte.hole(schluessel: string, ...: any): string
	local eintrag = T[schluessel]
	if not eintrag then
		return schluessel
	end
	local s = if Texte.sprache == "de" then eintrag.de else eintrag.en
	if select("#", ...) > 0 and string.find(s, "%%[ds]") then
		return string.format(s, ...)
	end
	return (string.gsub(s, "%%%%", "%%"))
end

return Texte
