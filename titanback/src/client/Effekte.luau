--!strict
-- Kurze Bildeffekte. Teile werden wiederverwendet, nichts blockiert.
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Bau = require(script.Parent.Bau)

local Effekte = {}
local Y = Konfig.DECK_Y
local WARN = Color3.fromRGB(255, 96, 84)
local WEISS = Color3.fromRGB(255, 250, 255)
local LILA = Color3.fromRGB(196, 110, 255)
local CYAN = Color3.fromRGB(96, 226, 255)
local NEON = Enum.Material.Neon

type Lauf = { t: number, dauer: number, tu: (number) -> (), ende: (() -> ())? }
local laeufe: { Lauf } = {}
local ordner: Folder
local staub: ParticleEmitter
local funken: ParticleEmitter
local quelle: Attachment
local vorrat: { [string]: { BasePart } } = {}

function Effekte.lauf(dauer: number, tu: (number) -> (), ende: (() -> ())?)
	table.insert(laeufe, { t = 0, dauer = dauer, tu = tu, ende = ende })
	tu(0)
end

local function nimm(form: string, farbe: Color3): BasePart
	local v = vorrat[form]
	local p = if v and #v > 0 then table.remove(v) :: BasePart else Bau.teil(ordner, form, Vector3.one, CFrame.new(0, -500, 0), farbe, NEON)
	p.Color = farbe
	p.Material = NEON
	p.Transparency = 0
	return p
end

local function gib(form: string, p: BasePart)
	p.CFrame = CFrame.new(0, -500, 0)
	vorrat[form] = vorrat[form] or {}
	table.insert(vorrat[form], p)
end

function Effekte.starte()
	ordner = Instance.new("Folder")
	ordner.Name = "Effekte"
	ordner.Parent = Workspace
	local traeger = Bau.teil(ordner, "block", Vector3.one, CFrame.new(0, Y, 0), WEISS, NEON)
	traeger.Transparency = 1
	quelle = Instance.new("Attachment")
	quelle.Parent = traeger

	staub = Instance.new("ParticleEmitter")
	staub.Texture = "rbxasset://textures/particles/smoke_main.dds"
	staub.Color = ColorSequence.new(Color3.fromRGB(190, 170, 232))
	staub.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.4), NumberSequenceKeypoint.new(1, 5) })
	staub.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.45), NumberSequenceKeypoint.new(1, 1) })
	staub.Lifetime = NumberRange.new(0.5, 0.9)
	staub.Speed = NumberRange.new(8, 20)
	staub.SpreadAngle = Vector2.new(80, 80)
	staub.Drag = 4
	staub.Rotation = NumberRange.new(0, 360)
	staub.Enabled = false
	staub.Parent = quelle

	funken = Instance.new("ParticleEmitter")
	funken.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	funken.Color = ColorSequence.new(WEISS, LILA)
	funken.LightEmission = 1
	funken.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.3), NumberSequenceKeypoint.new(1, 0) })
	funken.Lifetime = NumberRange.new(0.25, 0.55)
	funken.Speed = NumberRange.new(24, 52)
	funken.SpreadAngle = Vector2.new(180, 180)
	funken.Drag = 5
	funken.Enabled = false
	funken.Parent = quelle
end

function Effekte.schritt(dt: number)
	local i = 1
	while i <= #laeufe do
		local l = laeufe[i]
		l.t += dt
		local a = math.min(1, l.t / l.dauer)
		l.tu(a)
		if a >= 1 then
			table.remove(laeufe, i)
			if l.ende then
				l.ende()
			end
		else
			i += 1
		end
	end
end

function Effekte.staub(pos: Vector3, menge: number)
	quelle.WorldPosition = pos
	staub:Emit(menge)
end

-- Weisser Zackenstern am Trittpunkt wie im Konzeptbild
function Effekte.stern(pos: Vector3, gross: number, farbe: Color3?)
	quelle.WorldPosition = pos
	funken:Emit(math.floor(6 + gross * 5))
	local zacken: { BasePart } = {}
	for i = 1, 5 do
		zacken[i] = nimm("block", farbe or WEISS)
	end
	local dreh = CFrame.new(pos) * CFrame.Angles(math.random() * 6, math.random() * 6, 0)
	Effekte.lauf(0.17, function(a)
		local l = gross * (2.5 + 5 * a) * (1 - a * a)
		for i, p in zacken do
			p.Size = Vector3.new(0.32 * gross * (1 - a), 0.32 * gross * (1 - a), math.max(0.05, l))
			p.CFrame = dreh * CFrame.Angles(i * 1.26, i * 0.63, 0)
		end
	end, function()
		for _, p in zacken do
			gib("block", p)
		end
	end)
end

-- Warnkreis am Boden: fuellt sich, bis es kracht
function Effekte.kreis(pos: Vector3, radius: number, dauer: number)
	local rand, innen = nimm("walze", WARN), nimm("walze", WARN)
	local lage = CFrame.new(pos.X, Y + 0.12, pos.Z) * CFrame.Angles(0, 0, math.pi / 2)
	rand.Size = Vector3.new(0.12, radius * 2, radius * 2)
	rand.CFrame = lage
	innen.CFrame = lage * CFrame.new(0.08, 0, 0)
	Effekte.lauf(dauer, function(a)
		innen.Size = Vector3.new(0.12, radius * 2 * a, radius * 2 * a)
		innen.Transparency = 0.45
		rand.Transparency = 0.72 + 0.12 * math.sin(a * dauer * 22)
	end, function()
		gib("walze", rand)
		gib("walze", innen)
	end)
end

-- Rammbahn des Koenigs
function Effekte.bahn(pos: Vector3, richtung: Vector3, breite: number, dauer: number)
	local p = nimm("block", WARN)
	local lang = 70
	Effekte.lauf(dauer, function(a)
		local l = math.max(1, lang * math.min(1, a * 1.6))
		local m = Vector3.new(pos.X, Y + 0.12, pos.Z) + richtung * l / 2
		p.Size = Vector3.new(breite, 0.1, l)
		p.CFrame = CFrame.lookAt(m, m + richtung)
		p.Transparency = 0.62 + 0.15 * math.sin(a * dauer * 26)
	end, function()
		gib("block", p)
	end)
end

function Effekte.explosion(pos: Vector3, radius: number)
	local kugel, ring = nimm("kugel", Color3.fromRGB(255, 176, 92)), nimm("walze", WEISS)
	Effekte.staub(pos + Vector3.new(0, 1, 0), 18)
	Effekte.lauf(0.32, function(a)
		local auf = 1 - (1 - a) ^ 3
		kugel.Size = Vector3.one * math.max(0.1, radius * 1.5 * auf)
		kugel.CFrame = CFrame.new(pos + Vector3.new(0, 2, 0))
		kugel.Transparency = 0.15 + 0.85 * a
		ring.Size = Vector3.new(0.3, radius * 2.4 * auf, radius * 2.4 * auf)
		ring.CFrame = CFrame.new(pos + Vector3.new(0, 0.6, 0)) * CFrame.Angles(0, 0, math.pi / 2)
		ring.Transparency = 0.4 + 0.6 * a
	end, function()
		gib("kugel", kugel)
		gib("walze", ring)
	end)
end

function Effekte.ring(pos: Vector3, radius: number, farbe: Color3)
	local ring = nimm("walze", farbe)
	Effekte.lauf(0.4, function(a)
		local d = radius * 2 * (1 - (1 - a) ^ 2)
		ring.Size = Vector3.new(0.2, math.max(0.1, d), math.max(0.1, d))
		ring.CFrame = CFrame.new(pos.X, Y + 0.2, pos.Z) * CFrame.Angles(0, 0, math.pi / 2)
		ring.Transparency = 0.35 + 0.65 * a
	end, function()
		gib("walze", ring)
	end)
end

function Effekte.felsfall(pos: Vector3, dauer: number, von: Vector3?)
	local f = nimm("block", Color3.fromRGB(104, 88, 140))
	f.Material = Enum.Material.Slate
	f.Size = Vector3.new(5.4, 5, 5.2)
	local start = von or (pos + Vector3.new(18, 130, 0))
	local mitte = (start + pos) / 2 + Vector3.new(0, if von then 60 else 0, 0)
	Effekte.lauf(dauer, function(a)
		local x = a * a
		local p = start:Lerp(mitte, x):Lerp(mitte:Lerp(pos, x), x)
		f.CFrame = CFrame.new(p + Vector3.new(0, 3, 0)) * CFrame.Angles(a * 9, a * 7, 0)
	end, function()
		gib("block", f)
	end)
end

-- Ast mit Luecke fegt von vorne nach hinten
function Effekte.balken(luecke: number, warnung: number)
	local aeste: { BasePart } = {}
	local kante = 26
	for _, s in { { -kante, luecke - 6.5 }, { luecke + 6.5, kante } } do
		local l = s[2] - s[1]
		if l > 1 then
			local p = nimm("walze", Color3.fromRGB(98, 66, 82))
			p.Material = Enum.Material.Wood
			p.Size = Vector3.new(l, 4, 4)
			p:SetAttribute("Mitte", (s[1] + s[2]) / 2)
			table.insert(aeste, p)
		end
	end
	local pfeil = nimm("block", CYAN)
	pfeil.Size = Vector3.new(56, 0.1, 12)
	Effekte.lauf(warnung, function(a)
		pfeil.CFrame = CFrame.new(11, Y + 0.12, luecke)
		pfeil.Transparency = 0.7 + 0.12 * math.sin(a * 24)
	end)
	local dauer = warnung + 54 / 26
	Effekte.lauf(dauer, function(a)
		local t = a * dauer - warnung
		local x = 46 - 26 * t
		for _, p in aeste do
			p.CFrame = CFrame.new(x, Y + 3.4, p:GetAttribute("Mitte") :: number) * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(t * 5, 0, 0)
		end
	end, function()
		for _, p in aeste do
			gib("walze", p)
		end
		gib("block", pfeil)
	end)
end

function Effekte.ordner(): Folder
	return ordner
end

-- Windstriche ziehen durchs Bild
local windUhr = 0
function Effekte.wind(dt: number, wind: Vector3)
	if wind.Magnitude < 0.1 then
		return
	end
	windUhr -= dt
	if windUhr > 0 then
		return
	end
	windUhr = 0.06
	local r = wind.Unit
	local start = Vector3.new(math.random(-20, 45), Y + math.random(2, 22), 0) - r * 45 + Vector3.new(math.random(-12, 12), 0, 0)
	local p = nimm("block", Color3.fromRGB(214, 226, 255))
	p.Size = Vector3.new(0.12, 0.12, 9)
	Effekte.lauf(0.7, function(a)
		local q = start + r * 90 * a
		p.CFrame = CFrame.lookAt(q, q + r)
		p.Transparency = 0.5 + 0.5 * math.abs(a * 2 - 1)
	end, function()
		gib("block", p)
	end)
end

return Effekte
