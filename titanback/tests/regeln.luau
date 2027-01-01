-- lune run tests/regeln.luau : Regeln der Regie, Trefferrechnung, Netzpakete, Texte, Schummelschutz
local fs = require("@lune/fs")
local process = require("@lune/process")
local U = require("./umgebung")
local Bots = require("./bots")
U.neu(process.cwd)
local G = "ReplicatedStorage.Titanback."
local V = U.umgebung.Vector3
local Regie, Situationen, Segen, Texte = U.fuehreAus(G .. "Regie"), U.fuehreAus(G .. "Situationen"), U.fuehreAus(G .. "Segen"), U.fuehreAus(G .. "Texte")
local Treffer, Paket, Wesen = U.fuehreAus(G .. "Treffer"), U.fuehreAus(G .. "Paket"), U.fuehreAus(G .. "Wesen")
local ok, schlecht = 0, 0
local function pruefe(name, bedingung, info)
	if bedingung then
		ok += 1
	else
		schlecht += 1
		print("FEHLT:", name, info or "")
	end
end

-- Regie: 200 verschiedene Fahrten
local folgen = {}
for saat = 1, 200 do
	local r = Regie.neu(saat * 7919, 0)
	local km, gesehen, bekannt, vorn, hinten, folge = 0, {}, {}, 0, 0, {}
	local boss, neue, situationLaeuft = false, 0, false
	local letzteNeuheit, groessteLuecke = 0, 0
	while km < 20.01 and not boss do
		km += 0.038 / 10
		for _, b in r:schritt(0.1, { km = km, spieler = 1, frei = 1, lebende = 3, herz = 0.8, koenigLebt = false }) do
			if b.art == "spawn" then
				pruefe("erst vorstellen, dann mischen", bekannt[b.typ] or b.typ == "dieb" or situationLaeuft, b.typ)
				if km < 5 then vorn += Wesen.arten[b.typ].kosten elseif km > 14 and km < 19 then hinten += Wesen.arten[b.typ].kosten end
			elseif b.art == "neu" then
				bekannt[b.typ] = true
				neue += 1
			elseif b.art == "gabelung" then
				pruefe("zwei verschiedene Wege", b.a.situation ~= b.b.situation and b.a.segen ~= b.b.segen)
				local _, folgeBefehle = r:gewaehlt(saat % 2 + 1)
				for _, n in folgeBefehle[1].namen do
					pruefe("Situation nur einmal je Fahrt", not gesehen[n], n)
					gesehen[n] = true
					table.insert(folge, n)
				end
				situationLaeuft = true
			elseif b.art == "boss" then
				boss = true
			end
			if b.art == "neu" or b.art == "gabelung" or b.art == "schuetteln" or b.art == "koenig" or b.art == "situationEnde" or b.art == "stille" or b.art == "boss" then
				groessteLuecke = math.max(groessteLuecke, km - letzteNeuheit)
				letzteNeuheit = km
			end
		end
	end
	pruefe("Boss kommt", boss)
	pruefe("4 Monsterarten", neue == 4, neue)
	pruefe("5 Situationen je Fahrt", #folge == 5, #folge)
	pruefe("hinten haerter als vorn", hinten > vorn * 1.3, vorn .. " / " .. hinten)
	pruefe("spaetestens alle 3,2 km etwas Neues", groessteLuecke < 3.2, groessteLuecke)
	folgen[table.concat(folge, ">")] = true
end
local n = 0
for _ in folgen do
	n += 1
end
pruefe("viele verschiedene Fahrten", n > 80, n)
print("verschiedene Situationsfolgen in 200 Fahrten:", n)

-- Treffer
pruefe("NaN abgelehnt", Treffer.richtung(V.new(0 / 0, 0, 1)) == nil)
pruefe("unendlich abgelehnt", Treffer.richtung(V.new(math.huge, 0, 1)) == nil)
pruefe("Null abgelehnt", Treffer.richtung(V.new(0, 5, 0)) == nil)
local z = { { id = 1, pos = V.new(6, 0, 0), radius = 2 }, { id = 2, pos = V.new(-6, 0, 0), radius = 2 }, { id = 3, pos = V.new(40, 0, 0), radius = 2 } }
local t = Treffer.waehle(V.zero, V.new(1, 0, 0), 8, z)
pruefe("nur vorne und nah", #t == 1 and t[1].id == 1)
pruefe("Kette trifft in der Bahn", #Treffer.kette(V.zero, V.new(1, 0, 0), 50, 2, z) == 2)
pruefe("Volltritt weiter als Tipp", Treffer.weite(1, 1, 1, 0, 0.5) > 2.5 * Treffer.weite(0, 1, 1, 0, 0.5))

-- Paket
local _, zurueck = Paket.lies(Paket.packe(12.5, { { id = 65535, nr = 8, zustand = 11, pos = V.new(-84.25, 60, 33.5), gier = 3, panzer = 0.5 } }))
local w = zurueck[1]
pruefe("Paket unveraendert", w.id == 65535 and w.nr == 8 and w.zustand == 11 and (w.pos - V.new(-84.25, 60, 33.5)).Magnitude < 0.05 and math.abs(w.gier - 3) < 0.03)

-- Texte: alles, was angezeigt werden kann, gibt es in beiden Sprachen
for name in Situationen do
	pruefe("Text", Texte.alle[name] and Texte.alle[name .. "_info"], name)
end
for name in Segen.liste do
	pruefe("Text", Texte.alle[name], name)
end
for _, ordner in { "client", "server" } do
	for _, datei in fs.readDir("src/" .. ordner) do
		if fs.isDir("src/" .. ordner .. "/" .. datei) then
			continue
		end
		local s = fs.readFile("src/" .. ordner .. "/" .. datei)
		for k in s:gmatch('Texte%.hole%("([%w_]+)"') do
			pruefe("Text", Texte.alle[k], k)
		end
		for k in s:gmatch('sende%("banner", { t = "([%w_]+)"[ ,]') do
			pruefe("Text", k == "neu_" or Texte.alle[k], k)
		end
	end
end
for _, typ in { "kraxler", "flatterer", "brocken", "zuender" } do
	pruefe("Text", Texte.alle["neu_" .. typ], typ)
end

-- Schummelschutz: Unsinn und Dauerfeuer an den Server
local b = Bots.neu(U, "Schummler", 1, 1)
local tritte, letzter, zuSchnell = 0, 0, false
function U.gesendet(name)
	if name == "tritt" then
		tritte += 1
		zuSchnell = zuSchnell or U.zeit - letzter < 0.379
		letzter = U.zeit
	end
end
U.fuehreAus("ServerScriptService.Titanback.Start")
for _ = 1, 10 do
	U.tick(1 / 30)
end
for _, muell in { { "auf", V.new(0 / 0, 0, 0), 1 }, { "auf", "text", {} }, { "auf", V.new(1, 0, 0), 0 / 0 }, { "auf", nil, nil }, { nil }, { 5, 5, 5 }, { "auf", V.new(1e30, 0, 1e30), 1e30 } } do
	Bots.sende(U, b, "ab")
	U.tick(0.5)
	Bots.sende(U, b, table.unpack(muell, 1, 3))
end
pruefe("Unsinn loest keinen Tritt aus", tritte == 0, tritte)
letzter = 0
for _ = 1, 300 do
	for _ = 1, 10 do
		Bots.sende(U, b, "ab")
		Bots.sende(U, b, "auf", V.new(1, 0, 0), U.zeit)
	end
	U.tick(1 / 60)
end
pruefe("Pause zwischen Tritten haelt", not zuSchnell and tritte <= 14, tritte)
pruefe("keine Serverfehler", #U.fehler == 0, U.fehler[1])
print(ok .. " bestanden, " .. schlecht .. " fehlgeschlagen")
if schlecht > 0 then
	process.exit(1)
end
