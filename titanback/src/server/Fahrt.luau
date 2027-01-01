--!strict
-- Hauptablauf: Reise -> Gabelungen -> Koenig -> Reise -> Gegner-Titan -> Ergebnis -> neue Fahrt.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Geteilt = ReplicatedStorage.Titanback
local Konfig = require(Geteilt.Konfig)
local Regie = require(Geteilt.Regie)
local Segen = require(Geteilt.Segen)
local Situationen = require(Geteilt.Situationen)
local Zufall = require(Geteilt.Zufall)
local Ablauf = require(script.Parent.Ablauf)
local GegnerTitan = require(script.Parent.GegnerTitan)
local Lage = require(script.Parent.Lage)
local SpielerDienst = require(script.Parent.SpielerDienst)
local Spielfeld = require(script.Parent.Spielfeld)
local WesenDienst = require(script.Parent.WesenDienst)

local Fahrt = {}

local phase = "warten"
local regie: Regie.Regie? = nil
local speicherKm = 0
local endeUhr = 0
local abstimmung: { a: Regie.Weg, b: Regie.Weg, rest: number }? = nil
local fahrtNr = 0
local gewonnenZuletzt = false
local niederlagen = 0 -- seit dem letzten Fortschritt

local function gibSegen(name: string)
	local heilung = Segen.liste[name](Lage.mods)
	if heilung > 0 then
		Lage.heile(heilung)
	end
	Lage.setze("LadeZeit", Lage.mods.ladeZeit)
	Lage.setze("Reichweite", Lage.mods.reichweite)
end

-- Neustart am Rastplatz: zwei Segen als Ersatz fuer die verlorene erste Haelfte,
-- dazu einer je Niederlage. So wird der naechste Versuch immer etwas leichter.
local function starthilfe(abKm: number): boolean
	local anzahl = math.min(5, (if abKm >= Konfig.RAST_KM then 2 else 0) + niederlagen)
	if anzahl == 0 then
		return false
	end
	local namen: { string } = {}
	for name in Segen.liste do
		-- Heilung bringt bei vollem Herz nichts
		if name ~= "burgwall" then
			table.insert(namen, name :: string)
		end
	end
	table.sort(namen)
	namen = Zufall.neu(os.time() + fahrtNr * 31):mische(namen)
	for i = 1, anzahl do
		gibSegen(namen[i])
	end
	return niederlagen > 0
end

local function setzePhase(neu: string)
	phase = neu
	Lage.setze("Phase", neu)
end

local function starte(abKm: number)
	fahrtNr += 1
	Ablauf.leeren()
	GegnerTitan.leeren()
	WesenDienst.leeren()
	Lage.neueFahrt(abKm)
	SpielerDienst.neueFahrt()
	abstimmung = nil
	regie = Regie.neu(os.time() + fahrtNr * 7919, abKm)
	setzePhase("reise")
	if starthilfe(abKm) then
		Ablauf.nach(3.5, function()
			Lage.sende("banner", { t = "starthilfe" })
		end)
	end
end

local function beende(gewonnen: boolean)
	setzePhase("ende")
	gewonnenZuletzt = gewonnen
	endeUhr = 12
	Lage.verwundbar = false
	Ablauf.leeren()
	WesenDienst.alleFliehen()
	if gewonnen then
		niederlagen = 0
		speicherKm = 0 -- Prototyp hat nur die erste Etappe
	else
		niederlagen += 1
		GegnerTitan.leeren()
	end
	Lage.sende("ende", {
		gewonnen = gewonnen,
		km = Lage.km,
		ab = speicherKm,
		weit = Lage.weitester,
		von = Lage.weitesterVon,
		meter = Lage.meter,
		kombo = Lage.besteKombo,
		rettungen = Lage.rettungen,
		dauer = endeUhr,
	})
end

local function waehleWeg()
	local ab = abstimmung
	local r = regie
	if not ab or not r then
		return
	end
	abstimmung = nil
	local stimmen = { 0, 0 }
	for _, f in SpielerDienst.freie() do
		for i, p in Spielfeld.PLATTEN do
			if Vector3.new(f.pos.X - p.X, 0, f.pos.Z - p.Z).Magnitude <= Spielfeld.PLATTEN_RADIUS then
				stimmen[i] += 1
			end
		end
	end
	local nr
	if stimmen[1] == stimmen[2] then
		-- Gleichstand: der gefaehrlichere Weg gewinnt
		nr = if Situationen[ab.a.situation].gefahr >= Situationen[ab.b.situation].gefahr then 1 else 2
	else
		nr = if stimmen[1] > stimmen[2] then 1 else 2
	end
	local weg, befehle = r:gewaehlt(nr)
	if weg then
		gibSegen(weg.segen)
		Lage.sende("gewaehlt", { nr = nr, situation = weg.situation, segen = weg.segen })
	end
	Fahrt.fuehreAus(befehle)
end

function Fahrt.fuehreAus(befehle: { Regie.Befehl })
	for _, b in befehle do
		if b.art == "spawn" then
			WesenDienst.erzeuge(b.typ, b.seite)
		elseif b.art == "banner" then
			Lage.sende("banner", { t = b.text })
		elseif b.art == "neu" then
			Lage.sende("banner", { t = "neu_" .. b.typ, typ = b.typ })
		elseif b.art == "schuetteln" then
			Ablauf.schuettle(b.staerke)
		elseif b.art == "gabelung" then
			abstimmung = { a = b.a, b = b.b, rest = b.dauer }
			Lage.sende("gabelung", { a = b.a, b = b.b, bis = Lage.jetzt() + b.dauer })
		elseif b.art == "situation" then
			Ablauf.beginne(b.namen)
		elseif b.art == "situationEnde" then
			Ablauf.beende()
		elseif b.art == "koenig" then
			local n = SpielerDienst.anzahl()
			local k = WesenDienst.erzeuge("koenig", "bug")
			if k then
				k.leben = k.art.panzer * (0.6 + 0.4 * n)
				k.lebenMax = k.leben
				k.beimFlug = function()
					speicherKm = Konfig.RAST_KM
					niederlagen = 0
					Lage.heile(30)
					Lage.sende("koenigWeg")
					Ablauf.nach(3, function()
						Lage.sende("banner", { t = "rast" })
					end)
				end
				Lage.sende("banner", { t = "koenig", gross = true, typ = "koenig" })
			end
		elseif b.art == "stille" then
			WesenDienst.alleFliehen()
			Lage.sende("banner", { t = "stille" })
		elseif b.art == "boss" then
			setzePhase("boss")
			GegnerTitan.beginne()
		end
	end
end

local function simuliere(dt: number)
	local spieler, frei = SpielerDienst.anzahl()
	if phase == "warten" then
		if spieler > 0 then
			-- Zum Testen in Studio: Attribut "StartKm" auf Workspace setzen, z. B. 19
			local start = if RunService:IsStudio() then Workspace:GetAttribute("StartKm") else nil
			starte(if type(start) == "number" then start else speicherKm)
		end
		return
	end
	if spieler == 0 then
		Ablauf.leeren()
		GegnerTitan.leeren()
		WesenDienst.leeren()
		speicherKm, niederlagen = 0, 0
		setzePhase("warten")
		return
	end

	Lage.teamSchutz = 0.7 + 0.3 * spieler
	Lage.schritt()
	SpielerDienst.schritt(dt)
	Ablauf.schritt(dt)
	WesenDienst.schritt(dt)

	if phase == "reise" then
		local koenigLebt = WesenDienst.gibtEs("koenig")
		if not koenigLebt then
			-- Gute Kombos treiben SKARN an
			local tempo = 1 + math.min(Lage.kombo, 20) * 0.01
			Lage.km = math.min(Konfig.ETAPPE_KM, Lage.km + Konfig.KM_PRO_SEKUNDE * tempo * dt)
			Lage.setze("Km", math.floor(Lage.km * 100) / 100)
		end
		local ab = abstimmung
		if ab then
			ab.rest -= dt
			if ab.rest <= 0 then
				waehleWeg()
			end
		end
		local r = regie
		if r then
			Fahrt.fuehreAus(r:schritt(dt, {
				km = Lage.km,
				spieler = spieler,
				frei = frei,
				lebende = WesenDienst.lebende(),
				herz = Lage.herz / Lage.herzMax,
				koenigLebt = koenigLebt,
			}))
		end
	elseif phase == "boss" then
		if GegnerTitan.schritt(dt) then
			beende(true)
			return
		end
	elseif phase == "ende" then
		endeUhr -= dt
		if endeUhr <= 0 then
			starte(if gewonnenZuletzt then 0 else speicherKm)
		end
		return
	end

	if Lage.herz <= 0 then
		beende(false)
	end
end

function Fahrt.starte()
	Lage.neueFahrt(0)
	setzePhase("warten")
	local simRest, sendeRest = 0, 0
	RunService.Heartbeat:Connect(function(dt: number)
		-- Nach einem Ruckler nicht minutenlang nachrechnen
		simRest = math.min(simRest + dt, 0.25)
		while simRest >= Konfig.SIM_TAKT do
			simRest -= Konfig.SIM_TAKT
			simuliere(Konfig.SIM_TAKT)
		end
		sendeRest += dt
		if sendeRest >= Konfig.SENDE_TAKT then
			sendeRest %= Konfig.SENDE_TAKT
			WesenDienst.sende()
		end
	end)
end

return Fahrt
