--!strict
-- Koerper der Monster: kantig, dunkelrot, leuchtende Augen, lange Arme.
-- Blickrichtung ist -Z, Ursprung liegt zwischen den Fuessen.
local Bau = require(script.Parent.Bau)
local Modelle = require(script.Parent.Modelle)

export type Glied = { p: BasePart, cf: CFrame, art: string, gelenk: Vector3, an: BasePart? }
export type Koerper = { modell: Model, glieder: { Glied }, rumpf: BasePart, licht: { BasePart } }

local WesenBau = {}

local HAUT = Color3.fromRGB(116, 34, 58)
local HAUT_HELL = Color3.fromRGB(150, 48, 72)
local HORN = Color3.fromRGB(222, 202, 190)
local AUGE = Color3.fromRGB(255, 214, 72)
local PLASTIK = Enum.Material.SmoothPlastic
local NEON = Enum.Material.Neon

-- Fassung aus Blender. "_licht"-Teile haengen am gleichnamigen Koerperteil.
local function ausModell(typ: string, eltern: Instance, teile: { Modelle.Teil }): Koerper
	local modell = Instance.new("Model")
	modell.Name = typ
	local glieder: { Glied } = {}
	local licht: { BasePart } = {}
	local nach: { [string]: BasePart } = {}
	for _, t in teile do
		local p = t.vorlage:Clone()
		local art = string.gsub(t.name, "_%a+%d*$", "")
		p.CFrame = CFrame.new(t.mitte)
		p.Parent = modell
		if art == "beute" then
			p.Transparency = 1
		end
		if t.licht then
			table.insert(licht, p)
		elseif t.name == art then
			nach[art] = p
		end
		-- Der Rumpf muss vorn stehen, daran richtet sich alles aus
		table.insert(glieder, if t.name == "rumpf" then 1 else #glieder + 1, { p = p, cf = CFrame.new(t.mitte), art = art, gelenk = t.gelenk or t.mitte })
	end
	for _, g in glieder do
		local an = nach[g.art]
		if an and an ~= g.p then
			g.an = an
		end
	end
	local rumpf = nach.rumpf
	modell.PrimaryPart = rumpf
	modell.Parent = eltern
	return { modell = modell, glieder = glieder, rumpf = rumpf, licht = licht }
end

function WesenBau.vorladen()
	for _, typ in { "kraxler", "flatterer", "zuender", "dieb", "brocken", "koenig" } do
		Modelle.lade(typ)
	end
end

function WesenBau.baue(typ: string, eltern: Instance): Koerper
	local fertig = Modelle.bereit(typ)
	if fertig then
		return ausModell(typ, eltern, fertig)
	end
	local modell = Instance.new("Model")
	modell.Name = typ
	local glieder: { Glied } = {}
	local licht: { BasePart } = {}

	local function g(art: string, form: string, x: number, y: number, z: number, sx: number, sy: number, sz: number, farbe: Color3, material: Enum.Material?, dreh: CFrame?, gelenk: Vector3?): BasePart
		local cf = CFrame.new(x, y, z) * (dreh or CFrame.identity)
		local m = material or PLASTIK
		local p = Bau.teil(modell, form, Vector3.new(sx, sy, sz), cf, farbe, m)
		table.insert(glieder, { p = p, cf = cf, art = art, gelenk = gelenk or Vector3.new(x, y + sy / 2, z) })
		if m == NEON then
			table.insert(licht, p)
		end
		return p
	end

	local function gesicht(y: number, z: number, breit: number, farbe: Color3)
		g("rumpf", "block", -breit * 0.27, y, z, breit * 0.2, breit * 0.16, 0.2, farbe, NEON, CFrame.Angles(0, 0, -0.25))
		g("rumpf", "block", breit * 0.27, y, z, breit * 0.2, breit * 0.16, 0.2, farbe, NEON, CFrame.Angles(0, 0, 0.25))
		g("rumpf", "block", 0, y - breit * 0.3, z, breit * 0.62, breit * 0.1, 0.2, Color3.fromRGB(40, 10, 26))
		for i = -1, 1 do
			g("rumpf", "block", i * breit * 0.2, y - breit * 0.27, z - 0.05, breit * 0.07, breit * 0.09, 0.2, HORN)
		end
	end
	local function hoerner(y: number, x: number, gross: number, farbe: Color3)
		for _, s in { -1, 1 } do
			g("rumpf", "block", s * x, y, 0, gross * 0.36, gross, gross * 0.36, farbe, nil, CFrame.Angles(0, 0, -s * 0.4))
			g("rumpf", "block", s * (x + gross * 0.28), y + gross * 0.75, 0, gross * 0.22, gross * 0.7, gross * 0.22, farbe, nil, CFrame.Angles(0, 0, s * 0.1))
		end
	end
	local function beine(x: number, h: number, dick: number, farbe: Color3)
		g("beinL", "block", -x, h / 2, 0, dick, h, dick * 1.1, farbe)
		g("beinR", "block", x, h / 2, 0, dick, h, dick * 1.1, farbe)
	end
	local function arme(x: number, y: number, l: number, dick: number, farbe: Color3, klaue: Color3)
		for _, s in { -1, 1 } do
			local art = if s < 0 then "armL" else "armR"
			local gelenk = Vector3.new(s * x, y, 0)
			g(art, "block", s * x, y - l / 2, 0, dick, l, dick, farbe, nil, nil, gelenk)
			for k = -1, 1 do
				g(art, "block", s * x + k * dick * 0.32, y - l - 0.3, -0.1, dick * 0.18, 0.8, dick * 0.22, klaue, nil, nil, gelenk)
			end
		end
	end

	local rumpf: BasePart
	if typ == "flatterer" then
		local f = Color3.fromRGB(92, 44, 128)
		rumpf = g("rumpf", "block", 0, 1.8, 0, 2.4, 2.2, 2.6, f)
		gesicht(2.1, -1.35, 2.4, Color3.fromRGB(255, 120, 230))
		hoerner(3.2, 0.7, 0.9, HORN)
		for _, s in { -1, 1 } do
			local art = if s < 0 then "fluegelL" else "fluegelR"
			local gelenk = Vector3.new(s * 1.2, 2.4, 0)
			g(art, "block", s * 3, 2.4, 0.2, 3.6, 0.3, 2.4, f:Lerp(Color3.new(1, 1, 1), 0.12), nil, nil, gelenk)
			g(art, "keil", s * 5.6, 2.4, 0.4, 0.3, 2.2, 2.2, Color3.fromRGB(210, 110, 255), nil, CFrame.Angles(0, 0, s * math.pi / 2), gelenk)
		end
		beine(0.6, 0.8, 0.5, HORN)
	elseif typ == "brocken" then
		local f = Color3.fromRGB(88, 60, 92)
		rumpf = g("rumpf", "block", 0, 4.6, 0, 6, 5.4, 4.6, HAUT)
		g("rumpf", "block", 0, 6.8, 0.8, 6.8, 2.6, 4.6, f, Enum.Material.Slate, CFrame.Angles(0.12, 0.1, 0))
		g("rumpf", "block", 1.4, 5.6, 2.2, 3.6, 3.4, 1.8, f, Enum.Material.Slate, CFrame.Angles(0, 0.2, 0.2))
		g("panzer", "block", 0, 3.6, -2.5, 4.4, 2.2, 0.5, f, Enum.Material.Slate)
		gesicht(5.4, -2.4, 4, AUGE)
		hoerner(8.4, 2.4, 2, HORN)
		beine(1.6, 2, 2, HAUT)
		arme(4, 6.4, 4.8, 2, HAUT_HELL, HORN)
	elseif typ == "zuender" then
		rumpf = g("rumpf", "kugel", 0, 2.6, 0, 3.8, 3.8, 3.8, Color3.fromRGB(58, 34, 62))
		g("rumpf", "walze", 0, 4.6, 0, 0.8, 1.4, 1.4, HORN, nil, CFrame.Angles(0, 0, math.pi / 2))
		g("rumpf", "block", 0, 5.4, 0, 0.3, 1.2, 0.3, Color3.fromRGB(190, 150, 120), nil, CFrame.Angles(0, 0, 0.3))
		g("lunte", "kugel", -0.2, 6.1, 0, 0.8, 0.8, 0.8, Color3.fromRGB(255, 150, 50), NEON)
		gesicht(2.9, -1.8, 2.6, Color3.fromRGB(255, 150, 60))
		beine(0.9, 1, 0.8, HAUT)
		arme(2.1, 3.2, 1.6, 0.6, HAUT, HORN)
	elseif typ == "dieb" then
		local f = Color3.fromRGB(44, 110, 112)
		rumpf = g("rumpf", "block", 0, 2.4, 0, 2.2, 2.4, 1.8, f)
		g("rumpf", "block", 0, 3, 0, 2.4, 0.7, 2, Color3.fromRGB(30, 26, 48))
		gesicht(3, -1.02, 2.2, Color3.fromRGB(150, 255, 210))
		g("sack", "kugel", 0, 2.8, 1.8, 2.4, 2.4, 2.4, Color3.fromRGB(150, 110, 84), Enum.Material.Fabric)
		g("beute", "block", 0, 4.4, 1.6, 0.9, 1.6, 0.9, Color3.fromRGB(110, 230, 255), NEON, CFrame.Angles(0.3, 0.7, 0.2)).Transparency = 1
		beine(0.6, 1.3, 0.7, f)
		arme(1.4, 3.2, 1.8, 0.6, f, HORN)
	elseif typ == "fels" then
		local f = Color3.fromRGB(104, 88, 140)
		rumpf = g("rumpf", "block", 0, 3, 0, 5.4, 5, 5.2, f, Enum.Material.Slate, CFrame.Angles(0.2, 0.3, 0.1))
		g("rumpf", "block", 0.2, 3.1, 0.1, 4.8, 5.2, 4.8, f, Enum.Material.Slate, CFrame.Angles(0.8, 0.9, 0.5))
		g("rumpf", "block", 0, 3, 0, 5.9, 0.4, 0.4, Color3.fromRGB(255, 130, 70), NEON, CFrame.Angles(0.2, 0.3, 0.5))
		g("rumpf", "block", 0, 3.4, 0, 0.4, 0.4, 5.8, Color3.fromRGB(255, 130, 70), NEON, CFrame.Angles(0.4, 0.3, 0.1))
	elseif typ == "koenig" then
		rumpf = g("rumpf", "block", 0, 7, 0.5, 9.5, 8.5, 8, HAUT)
		g("rumpf", "block", 0, 10.6, 1.4, 11, 3.6, 8, Color3.fromRGB(88, 60, 92), Enum.Material.Slate, CFrame.Angles(0.1, 0, 0))
		gesicht(8, -3.6, 7, AUGE)
		-- Rammschild und Krone
		g("rumpf", "block", 0, 4.6, -4.4, 8, 4, 1.4, HORN)
		g("rumpf", "block", 0, 4.6, -5.3, 3, 2.6, 1, HORN)
		hoerner(12.6, 4.4, 4, HORN)
		for i = -2, 2 do
			g("rumpf", "block", i * 1.7, 13.2 + (if i % 2 == 0 then 0.6 else 0), -0.4, 1.2, 2.6, 1.2, Color3.fromRGB(255, 190, 70), NEON)
		end
		beine(2.8, 3, 3, HAUT)
		arme(6.2, 9.4, 6.4, 2.8, HAUT_HELL, HORN)
	elseif typ == "glutherz" then
		local f = Color3.fromRGB(255, 96, 60)
		rumpf = g("schweben", "block", 0, 6.4, 0, 4, 4, 4, f, NEON, CFrame.Angles(math.pi / 4, 0, math.atan(1 / math.sqrt(2))))
		g("schweben", "block", 0, 6.4, 0, 2.6, 7.4, 2.6, Color3.fromRGB(255, 170, 90), NEON, CFrame.Angles(0, math.pi / 4, 0))
		for i = 0, 3 do
			local w = i * math.pi / 2 + 0.4
			g("rumpf", "block", math.cos(w) * 3.4, 2, math.sin(w) * 3.4, 1.8, 4.6, 1.8, Color3.fromRGB(58, 34, 54), Enum.Material.Basalt, CFrame.Angles(math.sin(w) * -0.35, 0, math.cos(w) * 0.35))
		end
	else -- kraxler
		rumpf = g("rumpf", "block", 0, 2.9, 0, 3.2, 3.4, 2.4, HAUT)
		g("rumpf", "block", 0, 4.3, 0.3, 3.5, 1, 2.6, HAUT_HELL)
		gesicht(3.6, -1.3, 3, AUGE)
		hoerner(5, 1, 1.1, HORN)
		beine(0.8, 1.4, 1, HAUT)
		arme(2.1, 4, 3.2, 0.9, HAUT_HELL, HORN)
	end
	modell.PrimaryPart = rumpf
	modell.Parent = eltern
	return { modell = modell, glieder = glieder, rumpf = rumpf, licht = licht }
end

return WesenBau
