--!strict
-- Jede Situation aendert, WIE man spielt, nicht nur wie viele Gegner kommen.
export type Situation = { gefahr: number, misch: { [string]: number }, dichte: number }

local Situationen = {
	-- Felsen fallen; liegengebliebene Felsen sind Bowlingkugeln
	steinschlag = { gefahr = 2, misch = { kraxler = 3, brocken = 1 }, dichte = 0.9 },
	-- Wind schiebt alle; Tritte mit dem Wind fliegen viel weiter
	sturm = { gefahr = 2, misch = { kraxler = 3, flatterer = 2 }, dichte = 0.9 },
	-- Fast dunkel, nur Augen leuchten; dafuer zaehlen Meter doppelt
	schwarzmond = { gefahr = 3, misch = { kraxler = 4, zuender = 1 }, dichte = 1.1 },
	-- Aeste fegen uebers Deck, nur in der Luecke ist man sicher (gilt auch fuer Monster)
	astwerk = { gefahr = 3, misch = { kraxler = 4, brocken = 1 }, dichte = 0.8 },
	-- Diebe wollen Splitter vom Burgherz; jeder erwischte Dieb heilt es
	beutezug = { gefahr = 1, misch = { dieb = 4, kraxler = 1 }, dichte = 1.15 },
	-- Nur Zuender: wer sie in die Gruppe tritt, raeumt alles ab
	zuenderjagd = { gefahr = 3, misch = { zuender = 4, kraxler = 3 }, dichte = 1 },
} :: { [string]: Situation }

return Situationen
