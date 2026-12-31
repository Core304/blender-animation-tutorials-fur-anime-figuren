--!strict
-- MORGRUND: Beschuss -> Entern -> Einsturz.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Zufall = require(ReplicatedStorage.Titanback.Zufall)
local Ablauf = require(script.Parent.Ablauf)
local Lage = require(script.Parent.Lage)
local SpielerDienst = require(script.Parent.SpielerDienst)
local Spielfeld = require(script.Parent.Spielfeld)
local WesenDienst = require(script.Parent.WesenDienst)

local GegnerTitan = {}
local Y = Konfig.DECK_Y
local z = Zufall.neu(os.time() + 99)

local phase = ""
local zeit = 0
local wurfUhr, spawnUhr = 0, 0
local rueck, rueckZiel = 0, 3
local herzen = 0

local function setze(neu: string)
	phase = neu
	zeit = 0
	Lage.setze("BossPhase", neu)
	Lage.setze("BossEnde", 0)
end

function GegnerTitan.beginne()
	local n = SpielerDienst.anzahl()
	rueck, rueckZiel = 0, 3 + math.min(4, n)
	wurfUhr, spawnUhr = 4, 8
	Lage.setze("BossSchild", 1)
	Lage.setze("BossHerzen", 3)
	setze("beschuss")
	Lage.sende("banner", { t = "boss_beschuss", gross = true })
end

function GegnerTitan.leeren()
	phase = ""
	Spielfeld.oeffneFeind(false)
end

local function entern()
	setze("entern")
	herzen = 3
	spawnUhr = 3
	Lage.sende("banner", { t = "boss_entern", gross = true })
	-- Der Titan braucht einen Moment, bis er neben uns steht
	Ablauf.nach(3, function()
		if phase ~= "entern" then
			return
		end
		Spielfeld.oeffneFeind(true)
		local n = SpielerDienst.anzahl()
		for _, p in { Vector3.new(-6, Y, 80), Vector3.new(12, Y, 62), Vector3.new(31, Y, 80) } do
			local h = WesenDienst.erzeuge("glutherz", p, "feind")
			if h then
				h.leben = h.art.panzer * (0.6 + 0.4 * n)
				h.lebenMax = h.leben
				h.beimFlug = function()
					herzen -= 1
					Lage.setze("BossHerzen", herzen)
					Lage.heile(8)
					if herzen > 0 then
						Lage.sende("banner", { t = "boss_herz", w = herzen })
						Ablauf.schuettle(0.9 + (3 - herzen) * 0.2, "feind")
					else
						setze("einsturz")
						Lage.setze("BossEnde", Lage.jetzt() + 13)
						Lage.sende("banner", { t = "boss_einsturz", gross = true })
					end
				end
			end
		end
	end)
end

-- Rueckgabe: true, sobald der Titan liegt
function GegnerTitan.schritt(dt: number): boolean
	zeit += dt
	local n = SpielerDienst.anzahl()
	wurfUhr -= dt
	spawnUhr -= dt

	if phase == "beschuss" then
		if wurfUhr <= 0 then
			wurfUhr = 3.6 - math.min(1.2, zeit * 0.03)
			Lage.sende("wurf")
			Ablauf.felsfall(Ablauf.zielpunkt("skarn", 0.5), 1.8, function(fels)
				fels.ablauf = 6
				fels.beimFlug = function(w)
					rueck += 1
					Lage.setze("BossSchild", 1 - rueck / rueckZiel)
					Lage.sende("rueckwurf", { p = w.pos })
				end
				fels.beimAblauf = function(w)
					WesenDienst.explosion(w.pos, 10, 70, false)
					Lage.schaden(4)
				end
			end)
		end
		if spawnUhr <= 0 then
			spawnUhr = 2.8
			if WesenDienst.lebende() < 3 + n then
				WesenDienst.erzeuge(if z:zahl() < 0.7 then "kraxler" else "flatterer", z:aus({ "links", "rechts" }))
			end
		end
		-- Spaetestens nach 50 s kommt er trotzdem, sonst haengen schwache Teams fest
		if rueck >= rueckZiel or zeit > 60 then
			entern()
		end
	elseif phase == "entern" then
		if spawnUhr <= 0 and zeit > 4 then
			local wut = 3 - herzen
			spawnUhr = (2.1 - wut * 0.3) / (0.7 + 0.3 * n)
			if WesenDienst.lebende() < 5 + 2 * n + wut then
				-- Haelfte verteidigt drueben, Haelfte greift unser Herz an: das Team muss sich teilen
				local wurf = z:zahl()
				if wurf < 0.4 then
					WesenDienst.erzeuge(if wut >= 1 and z:zahl() < 0.35 then "zuender" else "kraxler", "bruecke", "feind")
				elseif wurf < 0.85 then
					WesenDienst.erzeuge(if wut >= 2 and z:zahl() < 0.3 then "brocken" else "kraxler", "feind", "feind")
				else
					WesenDienst.erzeuge("flatterer", "feind", "feind")
				end
			end
		end
	elseif phase == "einsturz" then
		if zeit >= 13 then
			phase = ""
			WesenDienst.alleFliehen()
			Spielfeld.oeffneFeind(false)
			Lage.setze("BossPhase", "gefallen")
			return true
		end
	end
	return false
end

return GegnerTitan
