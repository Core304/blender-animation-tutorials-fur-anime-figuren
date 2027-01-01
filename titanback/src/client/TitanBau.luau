--!strict
-- SKARN und MORGRUND aus einfachen Teilen. Ein Bauplan, zwei Farben.
-- Spaeter ersetzbar durch ein Blender-Mesh: Gruppen und Drehpunkte bleiben gleich.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Zufall = require(ReplicatedStorage.Titanback.Zufall)
local Bau = require(script.Parent.Bau)

export type Aussehen = {
	name: string,
	stein: { Color3 },
	moos: Color3,
	ader: Color3,
	auge: Color3,
	kristalle: { Color3 },
	hornSpitze: Color3,
	stacheln: boolean,
	saat: number,
}

local TitanBau = {}
TitanBau.__index = TitanBau

TitanBau.SKARN = {
	name = "Skarn",
	stein = { Color3.fromRGB(98, 94, 136), Color3.fromRGB(80, 78, 118), Color3.fromRGB(122, 116, 158) },
	moos = Color3.fromRGB(52, 124, 116),
	ader = Color3.fromRGB(214, 104, 255),
	auge = Color3.fromRGB(120, 226, 255),
	kristalle = { Color3.fromRGB(80, 226, 255), Color3.fromRGB(255, 112, 226) },
	hornSpitze = Color3.fromRGB(96, 232, 255),
	stacheln = false,
	saat = 77,
} :: Aussehen

TitanBau.MORGRUND = {
	name = "Morgrund",
	stein = { Color3.fromRGB(72, 40, 62), Color3.fromRGB(56, 32, 54), Color3.fromRGB(92, 50, 68) },
	moos = Color3.fromRGB(44, 26, 48),
	ader = Color3.fromRGB(255, 92, 62),
	auge = Color3.fromRGB(255, 196, 74),
	kristalle = { Color3.fromRGB(255, 120, 60), Color3.fromRGB(255, 70, 90) },
	hornSpitze = Color3.fromRGB(255, 206, 110),
	stacheln = true,
	saat = 31,
} :: Aussehen

local KOERPER = Vector3.new(0, 38, 0)
local RADIEN = Vector3.new(46, 17, 22)
local BEINE = { Vector3.new(27, 0, 17), Vector3.new(27, 0, -17), Vector3.new(-28, 0, 17), Vector3.new(-28, 0, -17) }
local KOPF = Vector3.new(46, 38, 0) -- Halsgelenk

export type Titan = typeof(setmetatable({} :: {
	modell: Model,
	koerper: Bau.Gruppe,
	beine: { Bau.Gruppe },
	kopf: Bau.Gruppe,
	schwanz: Bau.Gruppe,
	adern: { BasePart },
	gang: number,
	schritte: { boolean },
}, TitanBau))

function TitanBau.neu(eltern: Instance, aus: Aussehen): Titan
	local z = Zufall.neu(aus.saat)
	local modell = Instance.new("Model")
	modell.Name = aus.name
	local adern: { BasePart } = {}

	local function fels(g: Bau.Gruppe, pos: Vector3, gross: number, moos: number)
		local farbe = if z:zahl() < moos then aus.moos else z:aus(aus.stein)
		local cf = CFrame.new(pos) * CFrame.Angles(z:von(-0.5, 0.5), z:von(0, 6.28), z:von(-0.5, 0.5))
		local g1 = Vector3.new(gross * z:von(0.9, 1.2), gross * z:von(0.75, 1), gross * z:von(0.9, 1.2))
		Bau.dazu(g, Bau.teil(modell, "block", g1, cf, farbe, Enum.Material.Slate), cf)
		-- Schraeg versetzter Zweitblock bricht die Wuerfelform
		local cf2 = cf * CFrame.new(gross * 0.12, gross * 0.1, 0) * CFrame.Angles(0.7, 0.6, 0.5)
		Bau.dazu(g, Bau.teil(modell, "block", g1 * 0.88, cf2, farbe:Lerp(z:aus(aus.stein), 0.5), Enum.Material.Slate), cf2)
	end

	local function ader(g: Bau.Gruppe, a: Vector3, b: Vector3, dick: number)
		local l = (b - a).Magnitude
		if l < 0.1 then
			return
		end
		local cf = CFrame.lookAt((a + b) / 2, b)
		local p = Bau.teil(modell, "block", Vector3.new(dick, dick, l + dick * 0.6), cf, aus.ader, Enum.Material.Neon)
		Bau.dazu(g, p, cf)
		table.insert(adern, p)
	end

	-- Strahl gegen alle Felsbloecke der Gruppe: liefert den Punkt auf der sichtbaren Oberflaeche
	local function aussen(g: Bau.Gruppe, von: Vector3, richtung: Vector3): Vector3?
		local bestes = math.huge
		for i, teil in g.teile do
			if teil.Material == Enum.Material.Neon or not teil:IsA("Part") then
				continue
			end
			local lokal = g.versatz[i]:PointToObjectSpace(von)
			local r = g.versatz[i]:VectorToObjectSpace(richtung)
			local h = teil.Size / 2
			local rein, raus = -math.huge, math.huge
			for _, a in { { lokal.X, r.X, h.X }, { lokal.Y, r.Y, h.Y }, { lokal.Z, r.Z, h.Z } } do
				if math.abs(a[2]) < 1e-6 then
					if math.abs(a[1]) > a[3] then
						raus = -math.huge
					end
				else
					local t1, t2 = (-a[3] - a[1]) / a[2], (a[3] - a[1]) / a[2]
					rein = math.max(rein, math.min(t1, t2))
					raus = math.min(raus, math.max(t1, t2))
				end
			end
			if rein <= raus and rein > 0 and rein < bestes then
				bestes = rein
			end
		end
		return if bestes < math.huge then von + richtung * bestes else nil
	end

	-- Riss von a nach b (Punkte in der Seitenansicht), an die Oberflaeche geschmiegt
	local function riss(g: Bau.Gruppe, a: Vector3, b: Vector3, seite: number, dick: number)
		local n = math.max(1, math.ceil((b - a).Magnitude / 4))
		local function punkt(p: Vector3): Vector3?
			local q = aussen(g, Vector3.new(p.X, p.Y, seite * 60), Vector3.new(0, 0, -seite))
			return if q then q + Vector3.new(0, 0, seite * 0.3) else nil
		end
		-- Liegt zwischen zwei Punkten eine Felskante davor, wird dort geknickt statt verdeckt
		local function strecke(p: Vector3, q: Vector3, tiefe: number)
			local mitte = (p + q) / 2
			local m = punkt(mitte)
			if m and tiefe > 0 and (q - p).Magnitude > 1.6 and math.abs(m.Z - mitte.Z) > 0.45 then
				strecke(p, m, tiefe - 1)
				strecke(m, q, tiefe - 1)
			elseif (q - p).Magnitude < 9 then
				ader(g, p, q, dick * z:von(0.8, 1.15))
			end
		end
		local letzter: Vector3? = nil
		for i = 0, n do
			local p = a:Lerp(b, i / n) + (if i > 0 and i < n then Vector3.new(z:von(-1, 1), z:von(-0.5, 0.5), 0) else Vector3.zero)
			local q = punkt(p)
			if q and letzter then
				strecke(letzter, q, 2)
			end
			letzter = q
		end
	end

	local function kristall(g: Bau.Gruppe, pos: Vector3, richtung: Vector3, gross: number)
		for i = 1, 3 do
			local r = (richtung + Vector3.new(z:von(-0.45, 0.45), z:von(-0.2, 0.3), z:von(-0.45, 0.45))).Unit
			local h = gross * z:von(0.7, 1.25)
			local farbe = aus.kristalle[i % 2 + 1]
			-- Schaft plus Spitze aus zwei Keilen
			local fuss = CFrame.lookAt(pos, pos + r) * CFrame.Angles(-math.pi / 2, 0, 0)
			local d = gross * 0.24
			local schaft = fuss * CFrame.new(0, h * 0.3, 0)
			Bau.dazu(g, Bau.teil(modell, "block", Vector3.new(d, h * 0.6, d), schaft, farbe, Enum.Material.Neon), schaft)
			for k = 0, 1 do
				local s = fuss * CFrame.new(0, h * 0.8, 0) * CFrame.Angles(0, k * math.pi, 0) * CFrame.new(0, 0, d / 4)
				Bau.dazu(g, Bau.teil(modell, "keil", Vector3.new(d, h * 0.4, d / 2), s * CFrame.Angles(0, math.pi, 0), farbe, Enum.Material.Neon), s * CFrame.Angles(0, math.pi, 0))
			end
		end
	end

	local function flaeche(u: number, v: number, dehnung: number): Vector3
		-- u = Winkel um die Laengsachse, v = -1..1 entlang X
		local r = math.sqrt(math.max(0, 1 - v * v))
		return KOERPER + Vector3.new(RADIEN.X * v * dehnung, RADIEN.Y * math.sin(u) * r * dehnung, RADIEN.Z * math.cos(u) * r * dehnung)
	end

	-- Koerper
	local koerper = Bau.gruppe()
	local kern = CFrame.new(KOERPER)
	Bau.dazu(koerper, Bau.teil(modell, "block", Vector3.new(74, 24, 32), kern, aus.stein[2], Enum.Material.Slate), kern)
	local n = 50
	for i = 0, n - 1 do
		local v = 1 - 2 * (i + 0.5) / n
		local u = i * 2.39996
		if flaeche(u, v, 0.86).Y < 44 then -- oben liegt das Deck
			fels(koerper, flaeche(u, v, 0.86), 13, 0.24)
		end
	end
	for _, seite in { 1, -1 } do
		for i = 0, 5 do
			fels(koerper, Vector3.new(-34 + i * 14, 47, seite * 19), 10, 0.4)
		end
		-- Adern: Risse laufen die Flanke hinunter und verzweigen sich
		for i = 0, 3 do
			local p = Vector3.new(-35 + i * 22 + z:von(-3, 3), 54, 0)
			for k = 1, 4 do
				local q = Vector3.new(p.X + z:von(-6, 6), 54 - k * 7.5, 0)
				riss(koerper, p, q, seite, 1)
				if z:zahl() < 0.6 then
					riss(koerper, q, q + Vector3.new(z:von(5, 10) * (if z:zahl() < 0.5 then -1 else 1), z:von(-3, 5), 0), seite, 0.7)
				end
				p = q
			end
		end
	end
	kristall(koerper, Vector3.new(44, 54, 7), Vector3.new(0.5, 1, 0.4), 9)
	kristall(koerper, Vector3.new(44, 54, -9), Vector3.new(0.5, 1, -0.4), 8)
	kristall(koerper, Vector3.new(-44, 48, 6), Vector3.new(-0.9, 0.7, 0.2), 9)
	if aus.stacheln then
		for i = 0, 8 do
			local x = -44 + (i % 3) * 5
			local h = z:von(16, 30)
			for k = 0, 1 do
				local cf = CFrame.new(x, 55 + h / 2, -18 + i * 4.4) * CFrame.Angles(0, 0, z:von(0.1, 0.35)) * CFrame.Angles(0, k * math.pi, 0) * CFrame.new(0, 0, 1)
				Bau.dazu(koerper, Bau.teil(modell, "keil", Vector3.new(3, h, 2), cf, aus.stein[2], Enum.Material.Slate), cf)
			end
		end
		-- Gelaende auf seinem Ruecken: verkohlte Platte
		local platte = CFrame.new(0, 59, 0)
		Bau.dazu(koerper, Bau.teil(modell, "block", Vector3.new(56, 1.96, 48), platte, Color3.fromRGB(58, 36, 52), Enum.Material.Basalt), platte)
		for i = 1, 9 do
			local a = Vector3.new(z:von(-24, 24), 60.02, z:von(-20, 20))
			ader(koerper, a, a + Vector3.new(z:von(-10, 10), 0, z:von(-10, 10)), 0.5)
		end
	end

	-- Beine, Drehpunkt an der Huefte
	local beine = {}
	for i, b in BEINE do
		local g = Bau.gruppe()
		local seite = math.sign(b.Z)
		for k = 0, 4 do
			local y = -2 - k * 7
			local breit = 13 + math.abs(k - 1.4) * 1.6
			fels(g, Vector3.new(z:von(-1, 1), y, seite * z:von(0, 2)), breit, 0.15)
			fels(g, Vector3.new(z:von(-4, 4), y - 3, seite * 4), breit * 0.7, 0.2)
		end
		for bahn = 0, 0 do -- eine Bahn je Bein reicht, spart Teile
			local p = Vector3.new(z:von(-3, 3), 0, 0)
			for k = 1, 5 do
				local q = Vector3.new(z:von(-6, 6), -k * 5.8, 0)
				riss(g, p, q, seite, 0.95)
				if (k + bahn) % 2 == 0 then
					riss(g, q, q + Vector3.new(z:von(4, 7) * (if q.X < 0 then 1 else -1), 2.5, 0), seite, 0.7)
				end
				p = q
			end
		end
		for _, x in { -5, 0, 5 } do -- Zehen
			local cf = CFrame.new(x + 3, -31.5, seite * 3 + x * 0.4) * CFrame.Angles(0, 0.2, 0)
			Bau.dazu(g, Bau.teil(modell, "block", Vector3.new(8, 5, 6), cf, aus.stein[1], Enum.Material.Slate), cf)
		end
		beine[i] = g
	end

	-- Kopf, Drehpunkt am Hals. Tief getragen wie bei einem Bison.
	local kopf = Bau.gruppe()
	for _, t in {
		{ 2, 2, 0, 20 }, { 10, 3, 6, 15 }, { 10, 3, -6, 15 }, { 12, -4, 0, 18 }, { 20, 0, 5, 14 }, { 20, 0, -5, 14 },
		{ 22, -7, 0, 15 }, { 29, -3, 3.5, 11 }, { 29, -3, -3.5, 11 }, { 31, -9, 0, 11 }, { 14, 9, 0, 12 },
	} do
		fels(kopf, Vector3.new(t[1], t[2], t[3]), t[4], 0.22)
	end
	for _, s in { 1, -1 } do
		-- Augen mit Brauenwulst
		local auge = CFrame.new(27, 1.5, s * 11.8) * CFrame.Angles(0, s * -0.25, 0)
		local p = Bau.teil(modell, "block", Vector3.new(5, 2.4, 1.6), auge, aus.auge, Enum.Material.Neon)
		p.Name = "Auge"
		Bau.dazu(kopf, p, auge)
		local licht = Instance.new("PointLight")
		licht.Color = aus.auge
		licht.Range = 22
		licht.Brightness = 3
		licht.Parent = p
		local braue = CFrame.new(27, 4, s * 9.8) * CFrame.Angles(0, s * -0.25, -0.22)
		Bau.dazu(kopf, Bau.teil(modell, "block", Vector3.new(10, 3, 4.5), braue, aus.stein[2], Enum.Material.Slate), braue)
		-- Hoerner: Segmente auf einem Bogen, Spitze leuchtet
		local cf = CFrame.new(12, 9, s * 9) * CFrame.Angles(s * 0.75, 0, -0.15)
		for k = 0, 6 do
			local d = 6.6 - k * 0.82
			local mitte = cf * CFrame.new(0, 2, 0)
			local spitze = k >= 5
			Bau.dazu(
				kopf,
				Bau.teil(modell, "block", Vector3.new(d, 5, d), mitte, if spitze then aus.hornSpitze else aus.stein[3]:Lerp(Color3.fromRGB(150, 136, 160), k / 9), if spitze then Enum.Material.Neon else Enum.Material.Slate),
				mitte
			)
			cf = cf * CFrame.new(0, 4, 0) * CFrame.Angles(-s * 0.14, 0, -0.1)
		end
		-- Hauer
		local h = CFrame.new(31, -11, s * 7) * CFrame.Angles(s * 0.2, 0, -0.7)
		for k = 0, 4 do
			local d = 3.4 - k * 0.5
			local m = h * CFrame.new(0, 1.4, 0)
			Bau.dazu(kopf, Bau.teil(modell, "block", Vector3.new(d, 3.4, d), m, Color3.fromRGB(196, 178, 176), Enum.Material.SmoothPlastic), m)
			h = h * CFrame.new(0, 2.8, 0) * CFrame.Angles(0, 0, 0.3)
		end
		local a = Vector3.new(4, 8, 0)
		for _, q in { Vector3.new(11, 5, 0), Vector3.new(16, 8, 0), Vector3.new(20, -1, 0), Vector3.new(19, -8, 0), Vector3.new(28, -9, 0) } do
			riss(kopf, a, q, s, 0.85)
			a = q
		end
		riss(kopf, Vector3.new(11, 5, 0), Vector3.new(8, -5, 0), s, 0.7)
	end
	kristall(kopf, Vector3.new(6, 11, 0), Vector3.new(0.3, 1, 0), 9)

	-- Schwanz
	local schwanz = Bau.gruppe()
	for k = 0, 5 do
		fels(schwanz, Vector3.new(-4 - k * 6, -k * 2.6, 0), 12 - k * 1.5, 0.3)
	end
	kristall(schwanz, Vector3.new(-36, -12, 0), Vector3.new(-1, 0.5, 0), 9)

	modell.Parent = eltern
	return setmetatable({
		modell = modell,
		koerper = koerper,
		beine = beine,
		kopf = kopf,
		schwanz = schwanz,
		adern = adern,
		gang = 0,
		schritte = { false, false, false, false },
	}, TitanBau)
end

TitanBau.BEINE = BEINE

-- Rueckgabe: Bein-Nummern, die in diesem Bild aufgesetzt haben
function TitanBau.bewege(self: Titan, wurzel: CFrame, dt: number, tempo: number, ganz: boolean): { number }
	self.gang += dt * tempo
	local aufgesetzt = {}
	if ganz then
		Bau.bewege(self.koerper, wurzel)
	end
	for i, b in BEINE do
		-- Diagonale Beine laufen zusammen
		local phase = self.gang + (if i == 1 or i == 4 then 0 else math.pi)
		local hub = math.max(0, math.sin(phase))
		local schwung = -math.cos(phase) * 0.3
		Bau.bewege(self.beine[i], wurzel * CFrame.new(b.X, 34 + hub * 3.5, b.Z) * CFrame.Angles(0, 0, schwung))
		local inDerLuft = hub > 0.02
		if self.schritte[i] and not inDerLuft then
			table.insert(aufgesetzt, i)
		end
		self.schritte[i] = inDerLuft
	end
	local nick = math.sin(self.gang * 2) * 0.03
	Bau.bewege(self.kopf, wurzel * CFrame.new(KOPF + Vector3.new(0, math.sin(self.gang * 2) * 0.8, 0)) * CFrame.Angles(0, math.sin(self.gang * 0.5) * 0.06, nick - 0.12))
	Bau.bewege(self.schwanz, wurzel * CFrame.new(-44, 40, 0) * CFrame.Angles(0, math.sin(self.gang) * 0.22, 0.1))
	return aufgesetzt
end

return TitanBau
