--!strict
--[[
	Die Regie sorgt dafuer, dass keine zwei Minuten gleich sind.

	1. Drehbuch: feste Beats auf der Strecke. Alle ein bis drei Kilometer kommt etwas NEUES.
	2. Weggabelungen: das Team waehlt aus zwei Situationen. Keine kommt in einer Fahrt doppelt.
	3. Atem: Aufbau -> Hoehepunkt -> Atempause. Misst, wie eng es fuer das Team ist, und passt
	   das Tempo an. Mit jedem Kilometer liegt die Spannung hoeher.
	4. Formationen: Wellen kommen jedes Mal anders ueber die Kante.

	Reine Logik ohne Roblox-Dienste, damit sie sich testen laesst.
]]
local Konfig = require(script.Parent.Konfig)
local Segen = require(script.Parent.Segen)
local Situationen = require(script.Parent.Situationen)
local Wesen = require(script.Parent.Wesen)
local Zufall = require(script.Parent.Zufall)

local Regie = {}
Regie.__index = Regie

export type Weg = { situation: string, segen: string }
export type Befehl =
	{ art: "spawn", typ: string, seite: string }
	| { art: "banner", text: string }
	| { art: "neu", typ: string }
	| { art: "schuetteln", staerke: number }
	| { art: "gabelung", a: Weg, b: Weg, dauer: number }
	| { art: "situation", namen: { string } }
	| { art: "situationEnde" }
	| { art: "koenig" }
	| { art: "stille" }
	| { art: "boss" }

export type Lage = {
	km: number,
	spieler: number, -- im Spiel
	frei: number, -- davon handlungsfaehig
	lebende: number, -- Wesen gerade unterwegs
	herz: number, -- 0..1
	koenigLebt: boolean,
}

type Beat = { km: number, tu: string, wert: any? }

export type Regie = typeof(setmetatable(
	{} :: {
		z: Zufall.Zufall,
		beats: { Beat },
		naechster: number,
		bekannt: { [string]: boolean },
		vorrat: { string },
		segenVorrat: { string },
		wege: { Weg }?,
		aktiv: { string },
		atem: string,
		atemZeit: number,
		druck: number,
		budget: number,
		letzteForm: string,
		schuettelnIn: number,
		ruhig: boolean,
		finale: boolean,
		gesperrtBis: number,
		zeit: number,
		schlange: { { ab: number, b: Befehl } },
	},
	Regie
))

-- Das Drehbuch der ersten Etappe (20 km)
local DREHBUCH: { Beat } = {
	{ km = 0, tu = "banner", wert = "aufbruch" },
	{ km = 0.15, tu = "neu", wert = "kraxler" },
	{ km = 1.5, tu = "schuetteln", wert = 0.8 },
	{ km = 2.4, tu = "neu", wert = "flatterer" },
	{ km = 3.4, tu = "gabelung" },
	{ km = 6.2, tu = "situationEnde" },
	{ km = 6.3, tu = "neu", wert = "brocken" },
	{ km = 7.2, tu = "gabelung" },
	{ km = 9.7, tu = "situationEnde" },
	{ km = 9.95, tu = "koenig" },
	{ km = 10.6, tu = "neu", wert = "zuender" },
	{ km = 11.6, tu = "gabelung" },
	{ km = 14.2, tu = "situationEnde" },
	{ km = 14.3, tu = "banner", wert = "titanInSicht" },
	{ km = 15.0, tu = "gabelung", wert = 2 }, -- ab hier zwei Situationen gleichzeitig
	{ km = 18.0, tu = "situationEnde" },
	{ km = 18.1, tu = "finale" },
	{ km = 18.6, tu = "schuetteln", wert = 1.3 },
	{ km = 19.6, tu = "stille" },
	{ km = 20, tu = "boss" },
}

local FORMEN = { "zange", "rudel", "rinnsal", "bug", "ring" }

function Regie.neu(saat: number, abKm: number): Regie
	local z = Zufall.neu(saat)
	local situationen: { string } = {}
	local segen: { string } = {}
	for name in Situationen do
		table.insert(situationen, name :: string)
	end
	for name in Segen.liste do
		table.insert(segen, name :: string)
	end
	table.sort(situationen)
	table.sort(segen)

	local bekannt: { [string]: boolean } = {}
	local naechster = 1
	while DREHBUCH[naechster] and DREHBUCH[naechster].km < abKm do
		local beat = DREHBUCH[naechster]
		if beat.tu == "neu" then
			bekannt[beat.wert :: string] = true
		end
		naechster += 1
	end

	return setmetatable({
		z = z,
		beats = DREHBUCH,
		naechster = naechster,
		bekannt = bekannt,
		vorrat = z:mische(situationen),
		segenVorrat = z:mische(segen),
		wege = nil,
		aktiv = {},
		atem = "aufbau",
		atemZeit = 0,
		druck = 0,
		budget = 0,
		letzteForm = "",
		schuettelnIn = 60,
		ruhig = false,
		finale = false,
		gesperrtBis = 0,
		zeit = 0,
		schlange = {},
	}, Regie)
end

-- Grundspannung der Strecke, 0..1. Steigt immer, mit Sprung nach dem Koenig.
function Regie.grundspannung(km: number): number
	local a = math.clamp(km / Konfig.ETAPPE_KM, 0, 1)
	return math.clamp(0.2 + 0.62 * a + (if km > Konfig.RAST_KM then 0.14 else 0), 0, 1)
end

function Regie.spanne(self: Regie, lage: Lage)
	local haengend = lage.spieler - lage.frei
	local grenze = 5 + 2 * lage.spieler
	return math.clamp(
		0.55 * math.min(1, lage.lebende / grenze) + 0.5 * (haengend / math.max(1, lage.spieler)) + 0.35 * (1 - lage.herz),
		0,
		1
	)
end

function Regie.welle(self: Regie, menge: number)
	local formen: { string } = {}
	for _, f in FORMEN do
		if f ~= self.letzteForm then
			table.insert(formen, f)
		end
	end
	local form = self.z:aus(formen)
	self.letzteForm = form
	local seiten = { "links", "rechts", "bug" }
	local fest = self.z:aus(seiten)
	local i = 0
	while menge > 0 and i < 14 do
		local typ = self:waehleArt(menge)
		local seite
		if form == "zange" then
			seite = if i % 2 == 0 then "links" else "rechts"
		elseif form == "rudel" then
			seite = fest
		elseif form == "bug" then
			seite = "bug"
		elseif form == "ring" then
			seite = seiten[i % 3 + 1]
		else
			seite = self.z:aus(seiten)
		end
		local takt = if form == "rinnsal" then 1.3 elseif form == "rudel" then 0.35 else 0.6
		table.insert(self.schlange, { ab = self.zeit + i * takt, b = { art = "spawn", typ = typ, seite = seite } :: Befehl })
		menge -= Wesen.arten[typ].kosten
		i += 1
	end
end

function Regie.waehleArt(self: Regie, budget: number): string
	local topf: { [string]: number } = {}
	if #self.aktiv > 0 then
		for _, name in self.aktiv do
			for typ, gewicht in Situationen[name].misch do
				topf[typ] = (topf[typ] or 0) + gewicht
			end
		end
	else
		topf = { kraxler = 5, flatterer = 2, brocken = 1, zuender = 1.5 }
	end
	local namen, summe = {}, 0
	for typ, gewicht in topf do
		-- Diebe gibt es nur im Beutezug, alles andere erst nach seinem ersten Auftritt
		local erlaubt = typ == "dieb" or self.bekannt[typ] or #self.aktiv > 0
		if erlaubt and Wesen.arten[typ].kosten <= math.max(1.2, budget + 0.5) then
			table.insert(namen, typ)
			summe += gewicht
		end
	end
	if summe <= 0 then
		return "kraxler"
	end
	table.sort(namen)
	local wurf = self.z:zahl() * summe
	for _, typ in namen do
		wurf -= topf[typ]
		if wurf <= 0 then
			return typ
		end
	end
	return namen[#namen]
end

function Regie.ziehe(self: Regie, vorrat: { string }, quelle: { [string]: any }): string
	if #vorrat == 0 then
		for name in quelle do
			table.insert(vorrat, name)
		end
		table.sort(vorrat)
		local gemischt = self.z:mische(vorrat)
		table.move(gemischt, 1, #gemischt, 1, vorrat)
	end
	return table.remove(vorrat) :: string
end

-- Der Server meldet, welchen Weg das Team gewaehlt hat (1 oder 2)
function Regie.gewaehlt(self: Regie, nr: number): (Weg?, { Befehl })
	local wege = self.wege
	if not wege then
		return nil, {}
	end
	self.wege = nil
	local weg, anderer = wege[nr], wege[3 - nr]
	-- Der abgelehnte Weg kommt spaeter wieder dran, ganz unten im Stapel
	table.insert(self.vorrat, 1, anderer.situation)
	table.insert(self.segenVorrat, 1, anderer.segen)
	self.aktiv = { weg.situation }
	if #wege > 2 then
		table.insert(self.aktiv, wege[3].situation)
	end
	self.atem, self.atemZeit, self.budget = "aufbau", 0, 2
	return weg, { { art = "situation", namen = table.clone(self.aktiv) } :: Befehl }
end

local function beatAusfuehren(self: Regie, beat: Beat, befehle: { Befehl })
	if beat.tu == "banner" then
		table.insert(befehle, { art = "banner", text = beat.wert } :: Befehl)
	elseif beat.tu == "neu" then
		-- Neuer Gegner: erst ganz allein zeigen, dann mischen
		self.bekannt[beat.wert] = true
		table.insert(befehle, { art = "neu", typ = beat.wert } :: Befehl)
		table.insert(befehle, { art = "spawn", typ = beat.wert, seite = "bug" } :: Befehl)
		self.gesperrtBis = self.zeit + 4
	elseif beat.tu == "finale" then
		-- Letzter Anstieg vor der Stille: keine Atempausen mehr
		self.finale = true
		self.atem, self.atemZeit, self.budget = "aufbau", 10, 6
		table.insert(befehle, { art = "banner", text = "allesAufEinmal" } :: Befehl)
	elseif beat.tu == "schuetteln" then
		table.insert(befehle, { art = "schuetteln", staerke = beat.wert } :: Befehl)
		self.schuettelnIn = 50
	elseif beat.tu == "gabelung" then
		local wege: { Weg } = {}
		for i = 1, 2 do
			wege[i] = { situation = self:ziehe(self.vorrat, Situationen), segen = self:ziehe(self.segenVorrat, Segen.liste) }
		end
		if beat.wert == 2 then
			-- Doppelt: die zweite Situation liegt auf beiden Wegen
			wege[3] = { situation = self:ziehe(self.vorrat, Situationen), segen = "" }
		end
		self.wege = wege
		self.schlange = {}
		table.insert(befehle, { art = "gabelung", a = wege[1], b = wege[2], dauer = 9 } :: Befehl)
	elseif beat.tu == "situationEnde" then
		self.aktiv = {}
		self.atem, self.atemZeit = "atempause", 0
		table.insert(befehle, { art = "situationEnde" } :: Befehl)
	elseif beat.tu == "koenig" then
		self.schlange = {}
		table.insert(befehle, { art = "koenig" } :: Befehl)
	elseif beat.tu == "stille" then
		self.ruhig = true
		self.schlange = {}
		table.insert(befehle, { art = "stille" } :: Befehl)
	elseif beat.tu == "boss" then
		table.insert(befehle, { art = "boss" } :: Befehl)
	end
end

function Regie.schritt(self: Regie, dt: number, lage: Lage): { Befehl }
	local befehle: { Befehl } = {}
	self.zeit += dt

	while self.beats[self.naechster] and self.beats[self.naechster].km <= lage.km do
		local beat = self.beats[self.naechster]
		self.naechster += 1
		beatAusfuehren(self, beat, befehle)
	end

	-- geglaettet, sonst springt die Regie bei jedem einzelnen Tritt
	local ziel = self:spanne(lage)
	self.druck += (ziel - self.druck) * math.min(1, dt * 0.8)

	if self.wege or self.ruhig then
		return befehle
	end

	local i = 1
	while i <= #self.schlange do
		if self.schlange[i].ab <= self.zeit then
			if lage.lebende + #befehle < Konfig.MAX_WESEN - 4 then
				table.insert(befehle, self.schlange[i].b)
			end
			table.remove(self.schlange, i)
		else
			i += 1
		end
	end

	if self.zeit < self.gesperrtBis then
		return befehle
	end

	local grund = Regie.grundspannung(lage.km)
	local teamFaktor = 0.42 + 0.42 * lage.spieler
	-- Wer untergeht, bekommt Luft. Wer alles im Griff hat, bekommt mehr.
	local gnade = if lage.herz < 0.3 then 0.6 elseif self.druck < 0.25 then 1.25 else 1
	local dichte = 1
	for _, name in self.aktiv do
		dichte *= Situationen[name].dichte
	end
	if lage.koenigLebt then
		dichte *= 0.35
	elseif self.finale then
		dichte *= 1.35
	end

	self.atemZeit += dt
	if self.atem == "aufbau" then
		local rate = (0.28 + 1.05 * grund) * teamFaktor * gnade * dichte * (0.7 + math.min(self.atemZeit / 25, 0.8))
		self.budget += rate * dt
		local portion = 1.5 + 2.5 * grund * teamFaktor
		if self.budget >= portion then
			self:welle(portion)
			self.budget -= portion
		end
		if self.atemZeit > 24 - 6 * grund or (self.druck > 0.75 and self.atemZeit > 8) then
			self.atem, self.atemZeit = "hoehepunkt", 0
			self:welle((4 + 7 * grund) * teamFaktor * gnade * dichte * 0.75)
		end
	elseif self.atem == "hoehepunkt" then
		if self.atemZeit > 9 or (self.atemZeit > 5 and lage.lebende <= 2) then
			self.atem, self.atemZeit = "atempause", 0
		end
	elseif self.finale or self.atemZeit > 8 - 4 * grund then
		self.atem, self.atemZeit, self.budget = "aufbau", 0, 1
	end

	-- Schuetteln als Unterbrechung, nie im Hoehepunkt und nie zweimal kurz hintereinander
	self.schuettelnIn -= dt
	if self.schuettelnIn <= 0 and self.atem == "aufbau" and lage.km > 4 and not lage.koenigLebt then
		self.schuettelnIn = self.z:von(38, 65) * (1.2 - 0.4 * grund)
		table.insert(befehle, { art = "schuetteln", staerke = 0.8 + 0.5 * grund } :: Befehl)
	end
	return befehle
end

return Regie
