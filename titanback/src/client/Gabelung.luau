--!strict
-- Zwei Platten auf dem Deck. Abgestimmt wird, indem man sich draufstellt.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Situationen = require(ReplicatedStorage.Titanback.Situationen)
local Texte = require(ReplicatedStorage.Titanback.Texte)
local Bau = require(script.Parent.Bau)
local Effekte = require(script.Parent.Effekte)

local Gabelung = {}
local FARBE = { Color3.fromRGB(96, 206, 255), Color3.fromRGB(226, 112, 255) }
local ORTE = { Vector3.new(20, Konfig.DECK_Y, -14), Vector3.new(20, Konfig.DECK_Y, 14) }
local RADIUS = 9
local platten: { { p: BasePart, schild: BillboardGui, zeit: Frame } } = {}
local bis, dauer = 0, 9

local function zeile(eltern: Instance, y: number, h: number, s: string, farbe: Color3, schrift: Enum.Font)
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromScale(0.05, y)
	t.Size = UDim2.fromScale(0.9, h)
	t.Text = s
	t.TextColor3 = farbe
	t.Font = schrift
	t.TextScaled = true
	t.Parent = eltern
end

function Gabelung.zeige(a: any, b: any, ende: number)
	Gabelung.weg()
	bis = ende
	dauer = math.max(1, ende - Workspace:GetServerTimeNow())
	for i, w in { a, b } do
		local p = Bau.teil(Effekte.ordner(), "walze", Vector3.new(0.3, RADIUS * 2, RADIUS * 2), CFrame.new(ORTE[i] + Vector3.new(0, 0.12, 0)) * CFrame.Angles(0, 0, math.pi / 2), FARBE[i], Enum.Material.Neon)
		p.Transparency = 0.5
		local gui = Instance.new("BillboardGui")
		gui.Size = UDim2.fromScale(17, 7.4)
		gui.StudsOffsetWorldSpace = Vector3.new(0, 11, 0)
		gui.LightInfluence = 0
		gui.AlwaysOnTop = true
		gui.Adornee = p
		local f = Instance.new("Frame")
		f.Size = UDim2.fromScale(1, 1)
		f.BackgroundColor3 = Color3.fromRGB(38, 24, 78)
		f.BackgroundTransparency = 0.12
		f.Parent = gui
		local rund = Instance.new("UICorner")
		rund.CornerRadius = UDim.new(0.12, 0)
		rund.Parent = f
		local rand = Instance.new("UIStroke")
		rand.Thickness = 3
		rand.Color = FARBE[i]
		rand.Parent = f
		-- Gefahr als Rauten statt Zahl: auf einen Blick lesbar
		local gefahr = Situationen[w.situation].gefahr
		for k = 1, 3 do
			local r = Instance.new("Frame")
			r.AnchorPoint = Vector2.new(0.5, 0.5)
			r.Position = UDim2.fromScale(0.42 + k * 0.04, 0.1)
			r.Size = UDim2.fromScale(0.035, 0.035)
			r.SizeConstraint = Enum.SizeConstraint.RelativeXX
			r.Rotation = 45
			r.BorderSizePixel = 0
			r.BackgroundColor3 = if k <= gefahr then Color3.fromRGB(255, 112, 88) else Color3.fromRGB(84, 64, 140)
			r.Parent = f
		end
		zeile(f, 0.18, 0.28, Texte.hole(w.situation), Color3.new(1, 1, 1), Enum.Font.LuckiestGuy)
		zeile(f, 0.47, 0.15, Texte.hole(w.situation .. "_info"), Color3.fromRGB(206, 192, 244), Enum.Font.GothamMedium)
		zeile(f, 0.66, 0.16, Texte.hole(w.segen), Color3.fromRGB(255, 210, 108), Enum.Font.GothamBold)
		local zeit = Instance.new("Frame")
		zeit.Position = UDim2.fromScale(0.06, 0.88)
		zeit.Size = UDim2.fromScale(0.88, 0.05)
		zeit.BackgroundColor3 = FARBE[i]
		zeit.BorderSizePixel = 0
		zeit.Parent = f
		gui.Parent = p
		platten[i] = { p = p, schild = gui, zeit = zeit }
	end
end

function Gabelung.weg()
	for _, x in platten do
		x.p:Destroy()
	end
	table.clear(platten)
end

function Gabelung.schritt()
	if #platten == 0 then
		return
	end
	local rest = bis - Workspace:GetServerTimeNow()
	if rest < -2 then
		Gabelung.weg()
		return
	end
	for i, x in platten do
		x.zeit.Size = UDim2.fromScale(0.88 * math.clamp(rest / dauer, 0, 1), 0.05)
		x.p.Transparency = 0.5 + 0.15 * math.sin(os.clock() * 6 + i)
	end
end

return Gabelung
