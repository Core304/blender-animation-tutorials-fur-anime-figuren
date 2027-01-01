--!strict
-- Deck, Burg, Kanten und Kletterwege. SKARN steht still, deshalb ist hier alles fest verankert.
-- Laufrichtung ist +X. Die Burg steht hinten, der Kampfplatz ist vorne.
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)

local Y = Konfig.DECK_Y

export type Feld = { x0: number, x1: number, z0: number, z1: number }

local Spielfeld = {
	HERZ = Vector3.new(-12, Y, 0),
	HERZ_RADIUS = 4.5,
	-- Flaeche, auf der Monster laufen
	felder = {
		skarn = { x0 = -19, x1 = 39, z0 = -25, z1 = 25 } :: Feld,
		feind = { x0 = -14, x1 = 38, z0 = 44, z1 = 88 } :: Feld,
	} :: { [string]: Feld },
	-- Flaeche, auf der Spieler stehen
	decks = {
		skarn = { x0 = -44, x1 = 40, z0 = -26, z1 = 26 } :: Feld,
		feind = { x0 = -16, x1 = 40, z0 = 42, z1 = 90 } :: Feld,
	} :: { [string]: Feld },
	BRUECKEN_X = { 2, 26 },
	PLATTEN = { Vector3.new(20, Y, -14), Vector3.new(20, Y, 14) },
	PLATTEN_RADIUS = 9,
	START = Vector3.new(4, Y + 4, 0),
	feindOffen = false,
}

local wege: { [string]: { { Vector3 } } } = { links = {}, rechts = {}, bug = {}, feind = {}, bruecke = {} }
for _, x in { -8, 10, 30 } do
	table.insert(wege.links, {
		Vector3.new(x, 3, -34),
		Vector3.new(x, 26, -31),
		Vector3.new(x, 48, -30),
		Vector3.new(x, Y - 2, -28),
		Vector3.new(x, Y, -23),
	})
end
for _, x in { -8, 14, 35 } do
	table.insert(wege.rechts, {
		Vector3.new(x, 3, 34),
		Vector3.new(x, 26, 31),
		Vector3.new(x, 48, 30),
		Vector3.new(x, Y - 2, 28),
		Vector3.new(x, Y, 23),
	})
end
for _, z in { -15, 0, 15 } do
	table.insert(wege.bug, {
		Vector3.new(84, 22, z * 0.5),
		Vector3.new(68, 48, z * 0.5),
		Vector3.new(52, 55, z * 0.8),
		Vector3.new(42, Y - 1, z),
		Vector3.new(36, Y, z),
	})
end
for _, x in { -6, 12, 30 } do
	table.insert(wege.feind, { Vector3.new(x, 30, 96), Vector3.new(x, Y - 2, 93), Vector3.new(x, Y, 86) })
end
for _, x in Spielfeld.BRUECKEN_X do
	table.insert(wege.bruecke, { Vector3.new(x, 30, 96), Vector3.new(x, Y, 88), Vector3.new(x, Y, 44), Vector3.new(x, Y, 23) })
end
Spielfeld.wege = wege

local function in_(f: Feld, p: Vector3): boolean
	return p.X >= f.x0 and p.X <= f.x1 and p.Z >= f.z0 and p.Z <= f.z1
end
Spielfeld.istIn = in_

function Spielfeld.klemme(f: Feld, p: Vector3): Vector3
	return Vector3.new(math.clamp(p.X, f.x0, f.x1), p.Y, math.clamp(p.Z, f.z0, f.z1))
end

-- Naechster Punkt auf einer Deckkante und die Richtung zurueck aufs Deck
function Spielfeld.kante(p: Vector3): (Vector3, Vector3)
	local bester, besteRichtung, besterAbstand = Vector3.zero, Vector3.xAxis, math.huge
	for name, f in Spielfeld.decks do
		if name == "skarn" or Spielfeld.feindOffen then
			local k = Spielfeld.klemme(f, Vector3.new(p.X, Y, p.Z))
			if in_(f, p) then
				-- unter dem Deck: auf die naechste Seite schieben
				local seiten: { { d: number, k: Vector3 } } = {
					{ d = p.X - f.x0, k = Vector3.new(f.x0, Y, k.Z) },
					{ d = f.x1 - p.X, k = Vector3.new(f.x1, Y, k.Z) },
					{ d = p.Z - f.z0, k = Vector3.new(k.X, Y, f.z0) },
					{ d = f.z1 - p.Z, k = Vector3.new(k.X, Y, f.z1) },
				}
				table.sort(seiten, function(a: { d: number, k: Vector3 }, b: { d: number, k: Vector3 })
					return a.d < b.d
				end)
				k = seiten[1].k
			end
			local d = (Vector3.new(p.X, Y, p.Z) - k).Magnitude
			if d < besterAbstand then
				bester, besterAbstand = k, d
				local innen = Vector3.new(
					if k.X <= f.x0 then 1 elseif k.X >= f.x1 then -1 else 0,
					0,
					if k.Z <= f.z0 then 1 elseif k.Z >= f.z1 then -1 else 0
				)
				besteRichtung = if innen.Magnitude > 0 then innen.Unit else Vector3.xAxis
			end
		end
	end
	return bester, besteRichtung
end

-- Bauen ---------------------------------------------------------------------

local STEIN = Color3.fromRGB(150, 146, 178)
local STEIN_DUNKEL = Color3.fromRGB(112, 108, 146)
local HOLZ = Color3.fromRGB(122, 78, 62)
local HOLZ_DUNKEL = Color3.fromRGB(86, 54, 50)
local DACH = Color3.fromRGB(84, 70, 190)
local LICHT = Color3.fromRGB(255, 214, 150)

local function teil(eltern: Instance, groesse: Vector3, cf: CFrame, farbe: Color3, material: Enum.Material, fest: boolean?): Part
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size = groesse
	p.CFrame = cf
	p.Color = farbe
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.CanCollide = fest ~= false
	p.CanTouch = false
	p.CastShadow = fest ~= false
	p.Parent = eltern
	return p
end

local bruecken: { BasePart } = {}
local feindDeck: { BasePart } = {}

function Spielfeld.oeffneFeind(offen: boolean)
	Spielfeld.feindOffen = offen
	for _, p in bruecken do
		p.CanCollide = offen
		p.Transparency = if offen then 0 else 1
	end
	for _, p in feindDeck do
		p.CanCollide = offen
	end
end

local function turm(eltern: Instance, mitte: Vector3, breite: number, hoehe: number)
	-- Grundblock und zweiter, um 45 Grad gedreht: wirkt achteckig
	for i = 0, 1 do
		teil(eltern, Vector3.new(breite, hoehe, breite), CFrame.new(mitte + Vector3.new(0, hoehe / 2, 0)) * CFrame.Angles(0, i * math.pi / 4, 0), if i == 0 then STEIN else STEIN_DUNKEL, Enum.Material.Brick)
	end
	local kranz = breite * 1.18
	teil(eltern, Vector3.new(kranz, 1.4, kranz), CFrame.new(mitte + Vector3.new(0, hoehe + 0.7, 0)), STEIN, Enum.Material.Slate)
	for i = 0, 7 do
		local w = i * math.pi / 4
		local r = kranz * (if i % 2 == 0 then 0.44 else 0.6)
		teil(eltern, Vector3.new(2.2, 2.4, 2.2), CFrame.new(mitte + Vector3.new(math.cos(w) * r, hoehe + 2.6, math.sin(w) * r)) * CFrame.Angles(0, -w, 0), STEIN, Enum.Material.Slate)
	end
end

local function fenster(eltern: Instance, pos: Vector3, blick: Vector3, gross: number)
	local p = teil(eltern, Vector3.new(1.5 * gross, 2.4 * gross, 0.4), CFrame.lookAt(pos, pos + blick), LICHT, Enum.Material.Neon, false)
	p.Name = "Fenster"
end

local function spitzdach(eltern: Instance, mitte: Vector3, breite: number, hoehe: number)
	-- Vier Eckkeile ergeben eine Pyramide
	for i = 0, 3 do
		local k = Instance.new("CornerWedgePart")
		k.Anchored = true
		k.Size = Vector3.new(breite / 2, hoehe, breite / 2)
		k.Color = DACH
		k.Material = Enum.Material.Slate
		k.CanTouch = false
		-- Die hohe Ecke von CornerWedge liegt bei +X/-Z, sie muss zur Mitte zeigen
		k.CFrame = CFrame.new(mitte + Vector3.new(0, hoehe / 2, 0)) * CFrame.Angles(0, i * math.pi / 2, 0) * CFrame.new(-breite / 4, 0, breite / 4)
		k.Parent = eltern
	end
	local kugel = teil(eltern, Vector3.new(1.1, 1.1, 1.1), CFrame.new(mitte + Vector3.new(0, hoehe + 0.3, 0)), Color3.fromRGB(255, 196, 96), Enum.Material.Metal, false)
	kugel.Shape = Enum.PartType.Ball
end

function Spielfeld.baue()
	local alt = Workspace:FindFirstChild("Burg")
	if alt then
		alt:Destroy()
	end
	local burg = Instance.new("Folder")
	burg.Name = "Burg"

	-- Deck
	local d = Spielfeld.decks.skarn
	teil(burg, Vector3.new(d.x1 - d.x0, 2, d.z1 - d.z0), CFrame.new((d.x0 + d.x1) / 2, Y - 1, 0), HOLZ, Enum.Material.WoodPlanks).Name = "Deck"
	for x = d.x0 + 4, d.x1 - 4, 9 do
		teil(burg, Vector3.new(1.6, 1.6, d.z1 - d.z0 + 3), CFrame.new(x, Y - 2.6, 0), HOLZ_DUNKEL, Enum.Material.Wood, false)
	end

	-- Zinnen mit Luecken dort, wo Monster hochkommen und Bruecken anlegen
	local function mauer(x: number, z: number, laengs: boolean)
		teil(burg, if laengs then Vector3.new(4, 2.6, 1.8) else Vector3.new(1.8, 2.6, 4), CFrame.new(x, Y + 1.3, z), STEIN, Enum.Material.Brick)
		teil(burg, if laengs then Vector3.new(1.8, 1.4, 1.8) else Vector3.new(1.8, 1.4, 1.8), CFrame.new(x, Y + 3.3, z), STEIN_DUNKEL, Enum.Material.Brick)
	end
	for _, x in { -40, -34, -28, -22, -15, -1, 4, 17, 22, 37 } do
		mauer(x, -25, true)
	end
	for _, x in { -40, -34, -28, -22, -15, 8, 20 } do
		mauer(x, 25, true)
	end
	for _, z in { -22, -8, 8, 22 } do
		mauer(39, z, false)
	end

	-- Hauptturm, Seitenturm, Haus
	turm(burg, Vector3.new(-32, Y, 0), 15, 24)
	for _, w in { { 8.0, 8 }, { 8.0, 16 } } do
		for _, z in { -3, 3 } do
			fenster(burg, Vector3.new(-32 + w[1], Y + w[2], z), Vector3.xAxis, 1)
		end
		fenster(burg, Vector3.new(-32, Y + w[2], 8), Vector3.zAxis, 1)
		fenster(burg, Vector3.new(-32, Y + w[2], -8), -Vector3.zAxis, 1)
	end
	turm(burg, Vector3.new(-35, Y, -17), 8, 13)
	spitzdach(burg, Vector3.new(-35, Y + 14.4, -17), 11, 11)
	fenster(burg, Vector3.new(-30.8, Y + 8, -17), Vector3.xAxis, 1)
	teil(burg, Vector3.new(10, 7, 9), CFrame.new(-34, Y + 3.5, 17), HOLZ, Enum.Material.WoodPlanks)
	for i = 0, 1 do
		local keil = Instance.new("WedgePart")
		keil.Anchored = true
		keil.CanTouch = false
		keil.Size = Vector3.new(11, 4.5, 5.2)
		keil.Color = DACH
		keil.Material = Enum.Material.Slate
		keil.CFrame = CFrame.new(-34, Y + 9.25, 17) * CFrame.Angles(0, i * math.pi, 0) * CFrame.new(0, 0, -2.6)
		keil.Parent = burg
	end
	fenster(burg, Vector3.new(-28.9, Y + 3.6, 17), Vector3.xAxis, 1)

	-- Fahne
	teil(burg, Vector3.new(0.5, 13, 0.5), CFrame.new(-32, Y + 31, 0), HOLZ_DUNKEL, Enum.Material.Wood, false)
	local fahne = teil(burg, Vector3.new(8, 4.4, 0.3), CFrame.new(-36.2, Y + 35, 0), Color3.fromRGB(226, 108, 255), Enum.Material.Neon, false)
	fahne.Name = "Fahne"
	fahne.Transparency = 0.15

	-- Laternen
	for _, p in { Vector3.new(37, Y, -24), Vector3.new(37, Y, 21), Vector3.new(-18, Y, -23), Vector3.new(-18, Y, 23) } do
		teil(burg, Vector3.new(0.5, 7, 0.5), CFrame.new(p + Vector3.new(0, 3.5, 0)), HOLZ_DUNKEL, Enum.Material.Wood)
		local lampe = teil(burg, Vector3.new(1.4, 1.4, 1.4), CFrame.new(p + Vector3.new(0, 7.4, 0)), LICHT, Enum.Material.Neon, false)
		local licht = Instance.new("PointLight")
		licht.Color = LICHT
		licht.Range = 26
		licht.Brightness = 1.4
		licht.Parent = lampe
	end

	-- Sockel des Burgherzens; den Kristall zeichnet der Client
	local h = Spielfeld.HERZ
	local sockel = teil(burg, Vector3.new(1.4, 8, 8), CFrame.new(h + Vector3.new(0, 0.7, 0)) * CFrame.Angles(0, 0, math.pi / 2), STEIN_DUNKEL, Enum.Material.Slate)
	sockel.Shape = Enum.PartType.Cylinder

	-- Bruecken und Gegnerdeck: erst beim Entern begehbar
	table.clear(bruecken)
	table.clear(feindDeck)
	for _, x in Spielfeld.BRUECKEN_X do
		for i = 0, 7 do
			local p = teil(burg, Vector3.new(8, 1, 1.9), CFrame.new(x, Y - 0.5, 26 + i * 2 + 1), if i % 2 == 0 then HOLZ else HOLZ_DUNKEL, Enum.Material.WoodPlanks)
			p.Name = "Bruecke"
			table.insert(bruecken, p)
		end
	end
	local f = Spielfeld.decks.feind
	local fd = teil(burg, Vector3.new(f.x1 - f.x0, 2, f.z1 - f.z0), CFrame.new((f.x0 + f.x1) / 2, Y - 1, (f.z0 + f.z1) / 2), HOLZ, Enum.Material.Slate)
	fd.Name = "FeindDeck"
	fd.Transparency = 1
	fd.CastShadow = false
	table.insert(feindDeck, fd)
	Spielfeld.oeffneFeind(false)

	-- Startpunkt
	local start = Instance.new("SpawnLocation")
	start.Anchored = true
	start.Size = Vector3.new(12, 1, 12)
	start.CFrame = CFrame.lookAt(Spielfeld.START - Vector3.new(0, 4.6, 0), Spielfeld.START + Vector3.new(10, -4.6, 0))
	start.Transparency = 1
	start.CanCollide = false
	start.Duration = 0
	start.Neutral = true
	start.Parent = burg

	burg.Parent = Workspace
end

return Spielfeld
