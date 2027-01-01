local process = require("@lune/process")
local U = require("./umgebung")
local Szene = require("./szene")
U.neu(process.cwd)
local ws = U.game:GetService("Workspace")
local C = "ReplicatedStorage.PlayerScripts.Titanback."
U.fuehreAus("ServerScriptService.Titanback.Spielfeld").baue()
local CF, V = U.umgebung.CFrame, U.umgebung.Vector3
local T, L, W, B = U.fuehreAus(C .. "TitanBau"), U.fuehreAus(C .. "Landschaft"), U.fuehreAus(C .. "WesenBau"), U.fuehreAus(C .. "Bau")
L.baue(ws)
L.schritt(0.1, 10)
local s = T.neu(ws, T.SKARN)
s:bewege(CF.new(), 0.6, 1, true)
local m = T.neu(ws, T.MORGRUND)
m:bewege(CF.new(230, -4, -150) * CF.Angles(0, -2.6, 0), 0.2, 1, true)
W.vorladen()
local M = U.fuehreAus(C .. "Modelle")
local helden = { "kai", "ruby", "taro", "mira", "nox", "arik" }
for _, h in helden do
	M.lade(h)
end
for _ = 1, 200 do
	U.tick(1 / 30)
end
for i, h in helden do
	for _, t in M.bereit(h) do
		local p = t.vorlage:Clone()
		p.CFrame = CF.new(-2 + i * 5.4, 60, 0) * CF.Angles(0, math.pi * 1.1, 0) * CF.new(t.mitte)
		p.Parent = ws
	end
end
local x = 2
for _, typ in { "kraxler", "flatterer", "brocken", "zuender", "dieb", "fels", "koenig", "glutherz" } do
	local k = W.baue(typ, ws)
	for _, g in k.glieder do
		g.p.CFrame = CF.new(x, 60, if typ == "koenig" then -18 else -10) * CF.Angles(0, math.pi * 0.85, 0) * g.cf
	end
	x += 6
end
B.abschicken()
print("Skarn", #s.modell:GetChildren(), "Morgrund", #m.modell:GetChildren(), "Landschaft", #ws.Landschaft:GetChildren(), "Burg", #ws.Burg:GetChildren())
print("Teile:", Szene.schreibe(U, process.args[1]))
for _, f in U.fehler do
	print(f)
end
