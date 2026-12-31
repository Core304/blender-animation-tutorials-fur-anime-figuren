--!strict
-- Der Titan steht, die Welt zieht vorbei. Abschnitte werden im Kreis wiederverwendet.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Zufall = require(ReplicatedStorage.Titanback.Zufall)
local Bau = require(script.Parent.Bau)

local Landschaft = {}

local ABSCHNITT = 150
local ANZAHL = 8
local LAENGE = ABSCHNITT * ANZAHL

type Abschnitt = { g: Bau.Gruppe, saeulen: Bau.Gruppe, x: number }
local abschnitte: { Abschnitt } = {}
local berge: { { g: Bau.Gruppe, x: number, z: number } } = {}
local ordner: Folder
local mond: BasePart
local ring: { { p: BasePart, t: number } } = {}
local schlucht = 0
local schluchtZiel = 0
local schluchtUnten = false -- einmal versenken, danach in Ruhe lassen

local BODEN = Color3.fromRGB(44, 32, 92)
local UFER = Color3.fromRGB(78, 54, 134)
local BAUM = { Color3.fromRGB(62, 50, 118), Color3.fromRGB(74, 60, 134), Color3.fromRGB(54, 44, 104) }
local FELS = Color3.fromRGB(70, 56, 116)

function Landschaft.baue(eltern: Instance)
	local z = Zufall.neu(5)
	ordner = Instance.new("Folder")
	ordner.Name = "Landschaft"

	local boden = Bau.teil(ordner, "block", Vector3.new(2000, 4, 2000), CFrame.new(0, -2.2, 0), BODEN, Enum.Material.SmoothPlastic)
	boden.Reflectance = 0.06
	boden.CastShadow = false

	local function baum(g: Bau.Gruppe, x: number, zz: number, h: number, y: number)
		local farbe = z:aus(BAUM)
		local stamm = CFrame.new(x, y + h * 0.1, zz)
		Bau.dazu(g, Bau.teil(ordner, "block", Vector3.new(h * 0.1, h * 0.24, h * 0.1), stamm, Color3.fromRGB(58, 38, 72), Enum.Material.SmoothPlastic), stamm)
		-- Drei gestapelte Kronen, jede doppelt keilfoermig
		for k = 0, 1 do
			local b = h * (0.46 - k * 0.14)
			local hoch = h * 0.5
			for s = 0, 1 do
				local cf = CFrame.new(x, y + h * (0.4 + k * 0.32), zz) * CFrame.Angles(0, s * math.pi + k * 0.8, 0) * CFrame.new(0, 0, -b / 4)
				Bau.dazu(g, Bau.teil(ordner, "keil", Vector3.new(b * (0.8 - k * 0.45), hoch, b / 2), cf, farbe:Lerp(Color3.fromRGB(120, 96, 190), k * 0.12), Enum.Material.SmoothPlastic), cf)
			end
		end
	end

	for i = 1, ANZAHL do
		local g, s = Bau.gruppe(), Bau.gruppe()
		for _, seite in { -1, 1 } do
			-- Ufer als flache, ueberlappende Platten
			for k = 0, 1 do
				local cf = CFrame.new(k * ABSCHNITT / 2 + z:von(-8, 8), 0.5 + k * 0.4, seite * z:von(215, 235)) * CFrame.Angles(0, z:von(-0.12, 0.12), 0)
				Bau.dazu(g, Bau.teil(ordner, "block", Vector3.new(ABSCHNITT * 0.7, 4, 230), cf, UFER:Lerp(BODEN, z:von(0, 0.35)), Enum.Material.SmoothPlastic), cf)
			end
			for _ = 1, 5 do
				baum(g, z:von(0, ABSCHNITT), seite * z:von(118, 260), z:von(16, 34), 2.4)
			end
			local r = z:von(7, 15)
			local cf = CFrame.new(z:von(0, ABSCHNITT), r * 0.2, seite * z:von(80, 105)) * CFrame.Angles(z:von(0, 1), z:von(0, 6), z:von(0, 1))
			Bau.dazu(g, Bau.teil(ordner, "block", Vector3.new(r, r * 0.8, r * 1.2), cf, FELS, Enum.Material.Slate), cf)
			-- Schluchtwaende: nur beim Steinschlag, fahren aus dem Boden
			for k = 0, 2 do
				local h = z:von(80, 140)
				local sc = CFrame.new(k * ABSCHNITT / 3 + z:von(0, 14), h / 2 - 4, seite * z:von(120, 138)) * CFrame.Angles(z:von(-0.06, 0.06), z:von(-0.4, 0.4), z:von(-0.06, 0.06))
				Bau.dazu(s, Bau.teil(ordner, "block", Vector3.new(z:von(38, 56), h, 36), sc, FELS:Lerp(BODEN, z:von(0, 0.4)), Enum.Material.Slate), sc)
			end
		end
		abschnitte[i] = { g = g, saeulen = s, x = (i - 1) * ABSCHNITT - LAENGE * 0.5 }
	end

	-- Ferne Berge, ziehen langsam
	for i = 1, 14 do
		local g = Bau.gruppe()
		local h, b = z:von(110, 230), z:von(150, 260)
		for s = 0, 1 do
			local cf = CFrame.Angles(0, math.pi / 2 + s * math.pi, 0) * CFrame.new(0, h / 2 - 5, -b / 4)
			Bau.dazu(g, Bau.teil(ordner, "keil", Vector3.new(90, h, b / 2), cf, Color3.fromRGB(58, 42, 118), Enum.Material.SmoothPlastic), cf)
		end
		berge[i] = { g = g, x = -900 + i * 128, z = if i % 2 == 0 then z:von(520, 640) else -z:von(520, 640) }
	end

	mond = Bau.teil(ordner, "kugel", Vector3.new(230, 230, 230), CFrame.new(620, 330, -420), Color3.fromRGB(236, 224, 255), Enum.Material.Neon)
	mond.Name = "Mond"

	for i = 1, 6 do
		local p = Bau.teil(ordner, "walze", Vector3.new(0.3, 10, 10), CFrame.new(0, -50, 0), Color3.fromRGB(190, 170, 255), Enum.Material.Neon)
		p.Transparency = 1
		ring[i] = { p = p, t = 1 }
	end
	ordner.Parent = eltern
end

function Landschaft.setzeSchlucht(an: boolean)
	schluchtZiel = if an then 1 else 0
end

-- Welle unter einem aufsetzenden Fuss
function Landschaft.welle(pos: Vector3)
	table.insert(ring, 1, table.remove(ring) :: any)
	ring[1].t = 0
	ring[1].p.CFrame = CFrame.new(pos.X, 0.1, pos.Z) * CFrame.Angles(0, 0, math.pi / 2)
end

function Landschaft.schritt(dt: number, tempo: number)
	schlucht += (schluchtZiel - schlucht) * math.min(1, dt * 0.9)
	for _, a in abschnitte do
		a.x -= tempo * dt
		if a.x < -LAENGE * 0.55 then
			a.x += LAENGE
		end
		Bau.bewege(a.g, CFrame.new(a.x, 0, 0))
		if schlucht > 0.01 or schluchtUnten == false then
			Bau.bewege(a.saeulen, CFrame.new(a.x, -170 * (1 - schlucht), 0))
		end
	end
	schluchtUnten = schlucht <= 0.01
	for _, b in berge do
		b.x -= tempo * 0.12 * dt
		if b.x < -900 then
			b.x += 1792
		end
		Bau.bewege(b.g, CFrame.new(b.x, 0, b.z))
	end
	for _, r in ring do
		if r.t < 1 then
			r.t = math.min(1, r.t + dt * 0.8)
			local d = 16 + r.t * 34
			r.p.Size = Vector3.new(0.3, d, d)
			r.p.Transparency = 0.55 + 0.45 * r.t
		end
	end
end

function Landschaft.mond(): BasePart
	return mond
end

return Landschaft
