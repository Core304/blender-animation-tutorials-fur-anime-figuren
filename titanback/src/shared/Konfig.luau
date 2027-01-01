--!strict
-- Alle Stellschrauben an einem Ort. Laengen in Studs, Zeiten in Sekunden, Strecke in Kilometern.
local Konfig = {
	DECK_Y = 60, -- Oberkante des Decks
	ZIEL_KM = 100,
	ETAPPE_KM = 20, -- hier wartet der Gegner-Titan
	RAST_KM = 10, -- Speicherpunkt nach dem Rammbock-Koenig
	KM_PRO_SEKUNDE = 0.038,
	LAND_STUDS_PRO_SEKUNDE = 17, -- sichtbares Tempo der Landschaft

	MAX_SPIELER = 6,
	MAX_WESEN = 26,
	MAX_RAGDOLLS = 8,

	HERZ = 100,
	STURZ_KOSTEN = 10,
	RUECKKEHR_ZEIT = 4,

	KANTE_ZEIT = 5,
	RETTUNG_DAUER = 0.9,
	RETTUNG_REICHWEITE = 10,

	TIPP_GRENZE = 0.22, -- kuerzer gedrueckt = schneller Tritt
	LADE_ZEIT = 0.85, -- bis der Volltritt voll geladen ist
	VOLL_AB = 0.75, -- Ladung, ab der es als Volltritt zaehlt
	TRITT_PAUSE = 0.38,
	TRITT_REICHWEITE = 8.5,
	TRITT_WINKEL = 0.25, -- cos des halben Oeffnungswinkels
	TRITT_HOEHE = 8,
	RUECKSPUL_MAX = 0.35, -- so weit rechnet der Server Lag zurueck

	KOMBO_FENSTER = 4,
	WUT_VOLL = 100,

	SIM_TAKT = 1 / 20,
	SENDE_TAKT = 1 / 10,
	ANZEIGE_VERZUG = 0.15,
}

return table.freeze(Konfig)
