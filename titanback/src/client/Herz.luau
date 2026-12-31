--!strict
-- Das Burgherz: schwebender Kristall vor dem Turm. Seine Farbe zeigt, wie es um euch steht.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Bau = require(script.Parent.Bau)

local Herz = {}
local MITTE = Vector3.new(-12, Konfig.DECK_Y + 7.4, 0)
local GESUND = Color3.fromRGB(98, 226, 255)
local KRANK = Color3.fromRGB(255, 78, 92)
local teile: { { p: BasePart, cf: CFrame } } = {}
local licht: PointLight
local anteil, gezeigt, schlag = 1, 1, 0
local t = 0

function Herz.baue(eltern: Instance)
	local spitz = CFrame.Angles(math.pi / 4, 0, math.atan(1 / math.sqrt(2)))
	for i, s in { Vector3.new(4.4, 4.4, 4.4), Vector3.new(2.6, 8.4, 2.6), Vector3.new(1.4, 4.4, 1.4), Vector3.new(1.4, 4.4, 1.4) } do
		local cf = if i == 1 then spitz elseif i == 2 then CFrame.Angles(0, math.pi / 4, 0) else CFrame.new(if i == 3 then 4 else -4, -1.4, 0) * CFrame.Angles(0, 0.5, 0)
		local p = Bau.teil(eltern, "block", s, CFrame.new(MITTE) * cf, GESUND, Enum.Material.Neon)
		p.Transparency = if i == 1 then 0.25 else 0
		teile[i] = { p = p, cf = cf }
	end
	licht = Instance.new("PointLight")
	licht.Range = 40
	licht.Brightness = 2.4
	licht.Parent = teile[1].p
end

function Herz.setze(a: number)
	anteil = a
end

function Herz.schlag()
	schlag = 1
end

function Herz.schritt(dt: number)
	-- schlaegt schneller, je schlechter es ihm geht
	t += dt * (1.2 + (1 - gezeigt) * 3)
	gezeigt += (anteil - gezeigt) * math.min(1, dt * 5)
	schlag = math.max(0, schlag - dt * 3)
	local farbe = KRANK:Lerp(GESUND, math.clamp(gezeigt * 1.25 - 0.15, 0, 1)):Lerp(Color3.new(1, 1, 1), schlag * 0.8)
	local puls = math.max(0, math.sin(t * math.pi * 2)) ^ 6
	local mitte = CFrame.new(MITTE + Vector3.new(math.sin(schlag * 40) * schlag * 0.8, math.sin(t) * 0.4, 0))
	for i, x in teile do
		x.p.Color = farbe
		Bau.bewegeTeil(x.p, mitte * CFrame.Angles(0, t * (if i <= 2 then 0.5 else -0.9), 0) * x.cf)
	end
	licht.Color = farbe
	licht.Brightness = 1.6 + puls * 2 + schlag * 4
end

return Herz
