-- lune run tests/fahrt.luau [spieler] [koennen] [fahrten] [startKm]
local process = require("@lune/process")
local U = require("./umgebung")
local Bots = require("./bots")
local n = tonumber(process.args[1]) or 1
local koennen = tonumber(process.args[2]) or 0.6
local fahrten = tonumber(process.args[3]) or 1
local startKm = tonumber(process.args[4])

math.randomseed(4711)
U.saat = 4242
U.neu(process.cwd)
if startKm then
	U.game:GetService("Workspace"):SetAttribute("StartKm", startKm)
end
local bots, ende, abschnitt, S = {}, nil, {}, {}
local folge = {}
function U.gesendet(name, d)
	Bots.ereignis(U, bots, name, d)
	local km = math.floor((S.Lage and S.Lage.km or 0) / 2) * 2
	abschnitt[km] = abschnitt[km] or { t = 0, druck = 0, max = 0, gefallen = 0, haengt = 0, stoss = 0, tritte = 0, treffer = 0, kette = 0, konter = 0 }
	local a = abschnitt[km]
	if name == "ende" then
		ende = d
	elseif name == "gefallen" then
		a.gefallen += 1
	elseif name == "geschubst" then
		a.stoss += 1
	elseif name == "tritt" then
		a.tritte += 1
		a.treffer += #d.f
		a.kette = math.max(a.kette, #d.f)
		if d.k then
			a.konter += 1
		end
	elseif name == "gewaehlt" then
		table.insert(folge, d.situation .. "+" .. d.segen)
	elseif name == "banner" and process.args[5] then
		print(string.format("  %.0fs km %.1f %s herz %d", U.zeit - 1000, S.Lage.km, d.t, S.Lage.herz))
	end
end
function U.anClient(p, name, d)
	for _, b in bots do
		if b.p == p and name == "stoss" then
			Bots.stoss(b, d)
		end
	end
end
for i = 1, n do
	table.insert(bots, Bots.neu(U, "Bot" .. i, i, koennen))
end
U.fuehreAus("ServerScriptService.Titanback.Start")
for _, m in { "Lage", "SpielerDienst", "WesenDienst", "Spielfeld" } do
	S[m] = U.fuehreAus("ServerScriptService.Titanback." .. m)
end

local siege = 0
local verloren = {}
for lauf = 1, fahrten do
	ende = nil
	local start = U.zeit
	local dt = 1 / 30
	local meisteWesen = 0
	while not ende and U.zeit - start < 2400 do
		U.tick(dt)
		for _, b in bots do
			Bots.schritt(U, S, b, dt)
		end
		local a = abschnitt[math.floor(S.Lage.km / 2) * 2]
		if a then
			local l = S.WesenDienst.lebende()
			a.t += dt
			a.druck += l * dt
			a.max = math.max(a.max, l)
			meisteWesen = math.max(meisteWesen, l)
		end
	end
	if not ende then
		print("HAENGT: Fahrt endet nicht, km", S.Lage.km)
		break
	end
	siege += if ende.gewonnen then 1 else 0
	if not ende.gewonnen then
		local k = if ende.km >= 20 then "Boss" elseif ende.km >= 10 then "nach Koenig" elseif ende.km > 9.9 then "Koenig" else "vor Koenig"
		verloren[k] = (verloren[k] or 0) + 1
	end
	if fahrten <= 6 then print(string.format("Fahrt %d: %s bei km %.1f nach %.0f s | Herz %d | weitester %d m | Kombo %d | Rettungen %d | max Wesen %d | %s",
		lauf, if ende.gewonnen then "SIEG" else "NIEDERLAGE", ende.km, U.zeit - start, S.Lage.herz, ende.weit, ende.kombo, ende.rettungen, meisteWesen, table.concat(folge, ", "))) end
	table.clear(folge)
	while ende and S.Lage.herz <= 0 or U.zeit - start < 5 or not S.Lage.verwundbar do
		U.tick(dt)
	end
end
local kms = {}
for km in abschnitt do
	table.insert(kms, km)
end
table.sort(kms)
print("km   Sek  Wesen(o/max) geschubst gefallen Tritte Treffer Kette Konter")
for _, km in kms do
	local a = abschnitt[km]
	print(string.format("%2d %5.0f   %4.1f/%2d      %3d      %3d     %4d   %4d    %2d    %3d", km, a.t / fahrten, a.druck / math.max(a.t, 1), a.max, a.stoss, a.gefallen, a.tritte, a.treffer, a.kette, a.konter))
end
for k, v in verloren do
	print("verloren", k, v)
end
print("Siege", siege, "von", fahrten, "| groesstes Paket", U.paketGroesse, "Byte")
if #U.fehler > 0 then
	print("FEHLER:", #U.fehler)
	for i = 1, math.min(5, #U.fehler) do
		print(U.fehler[U.fehler[i]] .. "x", U.fehler[i])
	end
	process.exit(1)
end
