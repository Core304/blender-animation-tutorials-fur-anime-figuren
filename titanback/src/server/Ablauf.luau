--!strict
-- Was waehrend einer Situation auf dem Deck passiert, dazu das Schuetteln.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Zufall = require(ReplicatedStorage.Titanback.Zufall)
local Lage = require(script.Parent.Lage)
local SpielerDienst = require(script.Parent.SpielerDienst)
local Spielfeld = require(script.Parent.Spielfeld)
local WesenDienst = require(script.Parent.WesenDienst)

local Ablauf = {}
local Y = Konfig.DECK_Y
local z = Zufall.neu(os.time() + 7)

type Spaeter = { t: number, tu: () -> () }
local spaeter: { Spaeter } = {}
local uhren: { [string]: number } = {}
local aktiv: { string } = {}
local balken: { x: number, luecke: number, getroffen: { [any]: boolean } }? = nil
local schuettelnBis = 0
local schuettelnRichtung = Vector3.zero

function Ablauf.nach(sekunden: number, tu: () -> ())
	table.insert(spaeter, { t = sekunden, tu = tu })
end

-- Fels faellt mit Vorwarnung. "danach" bekommt den liegenden Fels.
function Ablauf.felsfall(pos: Vector3, warnung: number, danach: ((WesenDienst.W) -> ())?)
	WesenDienst.kreis(pos, 7, warnung)
	Lage.sende("felsfall", { p = pos, d = warnung })
	Ablauf.nach(warnung, function()
		for _, w in WesenDienst.explosion(pos, 6, 62, false) do
			WesenDienst.entferne(w)
			Lage.sende("weg", { id = w.id, grund = "sturz" })
		end
		local fels = WesenDienst.erzeuge("fels", pos)
		if fels then
			fels.ablauf = 8
			if danach then
				danach(fels)
			end
		end
	end)
end

function Ablauf.zielpunkt(feld: string, aufSpieler: number): Vector3
	local f = Spielfeld.felder[feld]
	local freie = SpielerDienst.freie()
	local p: Vector3
	if #freie > 0 and z:zahl() < aufSpieler then
		p = z:aus(freie).pos + Vector3.new(z:von(-5, 5), 0, z:von(-5, 5))
	else
		p = Vector3.new(z:von(f.x0 + 14, f.x1 - 4), 0, z:von(f.z0 + 4, f.z1 - 4))
	end
	local k = Spielfeld.klemme(f, Vector3.new(p.X, Y, p.Z))
	-- nie direkt aufs Burgherz
	return if (k - Spielfeld.HERZ).Magnitude < 12 then k + Vector3.new(14, 0, 0) else k
end

local function windNeu()
	local seiten = { Vector3.zAxis, -Vector3.zAxis, Vector3.new(-0.5, 0, 0.87), Vector3.new(-0.5, 0, -0.87) }
	local r = z:aus(seiten)
	local staerke = 6.5 + 4 * math.min(1, Lage.km / Konfig.ETAPPE_KM)
	Lage.sende("windWarnung", { r = r })
	Ablauf.nach(1.6, function()
		if table.find(aktiv, "sturm") then
			Lage.wind = r * staerke
			Lage.setze("Wind", Lage.wind)
		end
	end)
end

function Ablauf.beginne(namen: { string })
	aktiv = namen
	table.clear(uhren)
	for _, name in namen do
		uhren[name] = 2.5
	end
	Lage.meterFaktor = if table.find(namen, "schwarzmond") then 2 else 1
	Lage.setze("Situation", table.concat(namen, ","))
end

function Ablauf.beende()
	aktiv = {}
	balken = nil
	Lage.wind, Lage.meterFaktor = Vector3.zero, 1
	Lage.setze("Wind", Vector3.zero)
	Lage.setze("Situation", "")
end

function Ablauf.leeren()
	Ablauf.beende()
	table.clear(spaeter)
	schuettelnBis = 0
	Lage.schuettelt = false
	Lage.setze("Schuettelt", false)
	WesenDienst.setzeSchub(Vector3.zero)
end

function Ablauf.schuettle(staerke: number, feld: string?)
	if Lage.schuettelt or schuettelnBis > 0 then
		return
	end
	schuettelnBis = -1
	local richtung = if z:zahl() < 0.5 then Vector3.zAxis else -Vector3.zAxis
	local dauer = 2.6
	Lage.sende("schuetteln", { r = richtung, w = 1.7, d = dauer, s = staerke, feld = feld })
	Ablauf.nach(1.7, function()
		Lage.schuettelt = true
		Lage.setze("Schuettelt", true)
		schuettelnBis = dauer
		schuettelnRichtung = richtung * 17 * staerke
		WesenDienst.abschuetteln(0.75)
	end)
end

function Ablauf.schritt(dt: number)
	local i = 1
	while i <= #spaeter do
		local s = spaeter[i]
		s.t -= dt
		if s.t <= 0 then
			table.remove(spaeter, i)
			s.tu()
		else
			i += 1
		end
	end

	local schub = Lage.wind * 0.5
	if schuettelnBis > 0 then
		schuettelnBis -= dt
		schub += schuettelnRichtung
		if schuettelnBis <= 0 then
			schuettelnBis = 0
			Lage.schuettelt = false
			Lage.setze("Schuettelt", false)
			-- Wer noch haelt, soll nicht aus Versehen treten
			for _, st in SpielerDienst.alle() do
				st.verbraucht = true
			end
		end
	end
	WesenDienst.setzeSchub(schub)

	local tempo = 1 + 0.5 * math.min(1, Lage.km / Konfig.ETAPPE_KM)
	for _, name in aktiv do
		uhren[name] -= dt
		if uhren[name] > 0 then
			continue
		end
		if name == "steinschlag" then
			uhren[name] = z:von(2.2, 3.4) / tempo
			Ablauf.felsfall(Ablauf.zielpunkt("skarn", 0.6), 1.4)
		elseif name == "sturm" then
			uhren[name] = 9
			windNeu()
		elseif name == "astwerk" then
			uhren[name] = 7.5 / tempo
			local luecke = z:von(-17, 17)
			Lage.sende("balken", { z = luecke, w = 1.3 })
			Ablauf.nach(1.3, function()
				balken = { x = 46, luecke = luecke, getroffen = {} }
			end)
		else
			uhren[name] = 60
		end
	end

	local b = balken
	if b then
		local vorher = b.x
		b.x -= 26 * dt
		for _, f in SpielerDienst.freie() do
			if
				not b.getroffen[f.st]
				and f.pos.X <= vorher + 1.5
				and f.pos.X >= b.x - 1.5
				and math.abs(f.pos.Z - b.luecke) > 6.5
				and f.pos.Y < Y + 12
			then
				b.getroffen[f.st] = true
				local seite = if f.pos.Z >= 0 then 0.8 else -0.8
				SpielerDienst.stosse(f.st, Vector3.new(-1, 0, seite).Unit, 66)
			end
		end
		for _, w in WesenDienst.alle() do
			if not w.art.fest and w.pos.Y >= Y - 1 and w.pos.Y < Y + 8 and w.feld == "skarn" and w.weg == nil then
				if w.pos.X <= vorher + 1 and w.pos.X >= b.x - 1 and math.abs(w.pos.Z - b.luecke) > 6.5 then
					WesenDienst.entferne(w)
					Lage.sende("weg", { id = w.id, grund = "sturz" })
				end
			end
		end
		if b.x < -8 then
			balken = nil
		end
	end
end

return Ablauf
