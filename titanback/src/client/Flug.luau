--!strict
-- Weggetretene Monster. Bis zu 8 echte Ragdolls (nur auf diesem Geraet), der Rest fliegt berechnet.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local WesenBau = require(script.Parent.WesenBau)

local Flug = {}

type F = {
	k: WesenBau.Koerper,
	t: number,
	dauer: number,
	physik: boolean,
	pos: Vector3,
	v: Vector3,
	dreh: Vector3,
	schild: { text: TextLabel, weite: number, gui: BillboardGui }?,
	spur: Instance?,
}
local fluege: { F } = {}
local ragdolls = 0

local function schild(k: WesenBau.Koerper, weite: number, gross: boolean): any
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromOffset(if gross then 220 else 150, if gross then 74 else 50)
	gui.StudsOffsetWorldSpace = Vector3.new(0, -5, 0)
	gui.AlwaysOnTop = true
	gui.LightInfluence = 0
	gui.Adornee = k.rumpf
	local text = Instance.new("TextLabel")
	text.Size = UDim2.fromScale(1, 1)
	text.BackgroundTransparency = 1
	text.Font = Enum.Font.LuckiestGuy
	text.TextScaled = true
	text.TextColor3 = if gross then Color3.fromRGB(255, 244, 196) else Color3.new(1, 1, 1)
	text.Text = "+0 m"
	text.Rotation = -6
	text.Parent = gui
	local rand = Instance.new("UIStroke")
	rand.Thickness = if gross then 4 else 3
	rand.Color = Color3.fromRGB(58, 24, 120)
	rand.Parent = text
	gui.Parent = k.modell
	return { text = text, weite = weite, gui = gui }
end

function Flug.starte(k: WesenBau.Koerper, von: Vector3, richtung: Vector3, weite: number, zeigen: boolean)
	local tempo = 55 + math.min(weite, 700) * 0.26
	local v = richtung * tempo + Vector3.new(0, 48 + math.min(weite, 700) * 0.1, 0)
	local dreh = Vector3.new(math.random(-9, 9), math.random(-6, 6), math.random(-9, 9))
	local physik = ragdolls < Konfig.MAX_RAGDOLLS
	local f: F = { k = k, t = 0, dauer = 3.2, physik = physik, pos = von, v = v, dreh = dreh, schild = nil, spur = nil }
	if zeigen then
		f.schild = schild(k, weite, weite >= 300)
	end

	-- Schweif
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Position = Vector3.new(0, 1.1, 0)
	a1.Position = Vector3.new(0, -1.1, 0)
	a0.Parent, a1.Parent = k.rumpf, k.rumpf
	local spur = Instance.new("Trail")
	spur.Attachment0, spur.Attachment1 = a0, a1
	spur.Lifetime = 0.45
	spur.LightEmission = 1
	spur.Color = ColorSequence.new(Color3.new(1, 1, 1), Color3.fromRGB(190, 120, 255))
	spur.Transparency = NumberSequence.new(0.25, 1)
	spur.WidthScale = NumberSequence.new(1, 0)
	spur.FaceCamera = true
	spur.Parent = k.rumpf

	if physik then
		ragdolls += 1
		local rumpf = k.rumpf
		-- Arme und Beine haengen an Kugelgelenken, alles andere ist fest am Rumpf
		for _, g in k.glieder do
			local p = g.p
			if p == rumpf then
				continue
			end
			local lose = string.sub(g.art, 1, 3) == "arm" or string.sub(g.art, 1, 4) == "bein" or string.sub(g.art, 1, 7) == "fluegel"
			if g.an then
				local naht = Instance.new("WeldConstraint")
				naht.Part0, naht.Part1 = g.an, p
				naht.Parent = p
			elseif lose and p.Size.Y > 1 then
				local ar, ap = Instance.new("Attachment"), Instance.new("Attachment")
				local welt = (rumpf.CFrame * (k.glieder[1].cf:Inverse() * CFrame.new(g.gelenk))).Position
				ar.Position = rumpf.CFrame:PointToObjectSpace(welt)
				ap.Position = (g.cf:Inverse() * CFrame.new(g.gelenk)).Position
				ar.Parent, ap.Parent = rumpf, p
				local gelenk = Instance.new("BallSocketConstraint")
				gelenk.Attachment0, gelenk.Attachment1 = ar, ap
				gelenk.LimitsEnabled = true
				gelenk.UpperAngle = 75
				gelenk.Parent = p
			else
				local naht = Instance.new("WeldConstraint")
				naht.Part0, naht.Part1 = rumpf, p
				naht.Parent = p
			end
			p.Massless = p.Size.Y <= 1
		end
		for _, g in k.glieder do
			g.p.Anchored = false
		end
		rumpf.AssemblyLinearVelocity = v
		rumpf.AssemblyAngularVelocity = dreh
	end
	table.insert(fluege, f)
end

function Flug.schritt(dt: number)
	local g = Workspace.Gravity
	local i = 1
	while i <= #fluege do
		local f = fluege[i]
		f.t += dt
		if not f.physik then
			f.v -= Vector3.new(0, g * dt, 0)
			f.pos += f.v * dt
			local w = CFrame.new(f.pos) * CFrame.Angles(f.dreh.X * f.t, f.dreh.Y * f.t, f.dreh.Z * f.t)
			for _, glied in f.k.glieder do
				glied.p.CFrame = w * glied.cf
			end
		end
		local s = f.schild
		if s then
			-- Zaehlt in 0.7 s hoch, bleibt kurz stehen, verblasst
			local a = math.min(1, f.t / 0.7)
			s.text.Text = "+" .. math.floor(s.weite * (1 - (1 - a) ^ 2)) .. " m"
			s.text.TextTransparency = math.clamp((f.t - 1.5) * 2, 0, 1)
			local rand = s.text:FindFirstChildOfClass("UIStroke")
			if rand then
				rand.Transparency = s.text.TextTransparency
			end
		end
		if f.t >= f.dauer or f.k.rumpf.Position.Y < -30 then
			if f.physik then
				ragdolls -= 1
			end
			f.k.modell:Destroy()
			table.remove(fluege, i)
		else
			i += 1
		end
	end
end

function Flug.anzahl(): number
	return ragdolls
end

return Flug
