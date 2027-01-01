-- Client und Server zusammen in einem Prozess: findet Laufzeitfehler in allen Effekten und im HUD.
-- lune run tests/client.luau [startKm] [sekunden] [bild.json]
local fs = require("@lune/fs")
local process = require("@lune/process")
local serde = require("@lune/serde")
local U = require("./umgebung")
local Bots = require("./bots")
local Szene = require("./szene")
local roblox = require("@lune/roblox")
math.randomseed(3)
U.saat = 991
U.neu(process.cwd)
U.ohneMesh = process.env.OHNE_MESH ~= nil -- so, als fehle die Mesh-Freigabe
U.game:GetService("Workspace"):SetAttribute("StartKm", tonumber(process.args[1]) or 0)
local kamera = roblox.Instance.new("Camera")
kamera.ViewportSize = roblox.Vector2.new(1280, 720)
kamera.CFrame = roblox.CFrame.new(0, 80, 40)
kamera.Parent = U.game:GetService("Workspace")
U.game:GetService("Workspace").CurrentCamera = kamera
local bots, namen = {}, {}
for i = 1, 2 do
	bots[i] = Bots.neu(U, "Bot" .. i, i, 0.75)
end
U.lokal = bots[1].p
local pg = roblox.Instance.new("Folder")
pg.Name = "PlayerGui"
pg.Parent = bots[1].p
U.game:GetService("Players").LocalPlayer = bots[1].p
function U.gesendet(name, d)
	namen[name] = (namen[name] or 0) + 1
	Bots.ereignis(U, bots, name, d)
end
function U.anClient(p, name, d)
	for _, b in bots do
		if b.p == p and name == "stoss" then
			Bots.stoss(b, d)
		end
	end
end
U.fuehreAus("ServerScriptService.Titanback.Start")
local S = {}
for _, m in { "Lage", "SpielerDienst", "WesenDienst", "Spielfeld" } do
	S[m] = U.fuehreAus("ServerScriptService.Titanback." .. m)
end
U.fuehreAus("ReplicatedStorage.PlayerScripts.Titanback.Start")
local E = U.fuehreAus("ReplicatedStorage.PlayerScripts.Titanback.Eingabe")
local dauer = tonumber(process.args[2]) or 60
local uhr = os.clock()
if process.args[4] then
	-- bestimmte Situationen erzwingen, z. B. "sturm,beutezug"
	for _ = 1, 6 do
		U.tick(1 / 30)
	end
	U.fuehreAus("ServerScriptService.Titanback.Ablauf").beginne(process.args[4]:split(","))
	local typ = if process.args[4]:find("beutezug") then "dieb" else "kraxler"
	for i = 1, 12 do
		U.umgebung.task.delay(i * 2, function()
			S.WesenDienst.erzeuge(typ, "links")
		end)
	end
end
for i = 1, dauer * 30 do
	U.tick(1 / 30)
	for _, b in bots do
		Bots.schritt(U, S, b, 1 / 30)
	end
	-- auch den echten Eingabeweg benutzen
	if i % 45 == 0 then
		E.ab()
	elseif i % 45 == 30 then
		E.auf()
	end
	if #U.fehler > 5 then
		break
	end
end
local n = 0
for _, p in U.game:GetService("Workspace"):GetDescendants() do
	if p:IsA("BasePart") then
		n += 1
	end
end
local l = {}
for k, v in namen do
	table.insert(l, k .. "=" .. v)
end
table.sort(l)
print(string.format("km %.1f, %d Teile, %.1f ms je Bild (Lune), Ereignisse: %s", S.Lage.km, n, (os.clock() - uhr) * 1000 / (dauer * 30), table.concat(l, " ")))
if process.args[3] then
	Szene.schreibe(U, process.args[3])
	fs.writeFile(process.args[3]:gsub("%.json$", "_hud.json"), serde.encode("json", Szene.hud(pg)))
end
if #U.fehler > 0 then
	print("FEHLER:", #U.fehler)
	for i = 1, math.min(6, #U.fehler) do
		print(U.fehler[U.fehler[i]] .. "x", U.fehler[i]:sub(1, 700))
	end
	process.exit(1)
end
print("keine Laufzeitfehler")
