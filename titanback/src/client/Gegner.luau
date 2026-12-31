--!strict
-- Wo MORGRUND steht: erst Schatten in der Ferne, dann neben uns, am Ende liegt er.
local Workspace = game:GetService("Workspace")
local Effekte = require(script.Parent.Effekte)
local Kamera = require(script.Parent.Kamera)
local TitanBau = require(script.Parent.TitanBau)

local Gegner = {}
local titan: TitanBau.Titan? = nil
local lage = CFrame.new(620, -6, 330) * CFrame.Angles(0, math.pi, 0)
local FERN = Vector3.new(620, -6, 330)
local NAH = Vector3.new(12, 0, 66)
local BESCHUSS = Vector3.new(30, 0, 150)
local pos = FERN
local dreh = math.pi * 0.86
local kipp = 0
local phase, km = "", 0
local weg = false

function Gegner.setze(neuePhase: string)
	phase = neuePhase
	if phase == "" then
		weg = false
		kipp = 0
	end
end

function Gegner.setzeKm(k: number)
	km = k
end

-- Von hier kommen seine Felsen
function Gegner.hand(): Vector3
	return pos + Vector3.new(20, 74, -10)
end

function Gegner.schritt(dt: number)
	local sichtbar = (km >= 14.2 or phase ~= "") and not weg
	local t = titan
	if not sichtbar then
		if t then
			t.modell.Parent = nil
			if phase == "" then
				pos, dreh = FERN, math.pi * 0.86
			end
		end
		return
	end
	if not t then
		-- Erst bauen, wenn man ihn sieht: spart 700 Teile auf dem ersten Stueck
		t = TitanBau.neu(Workspace, TitanBau.MORGRUND)
		titan = t
	end
	assert(t)
	if t.modell.Parent == nil then
		t.modell.Parent = Workspace
	end

	local ziel, zielDreh, tempo = pos, dreh, 0.35
	if phase == "beschuss" then
		ziel, zielDreh, tempo = BESCHUSS, 0, 0.7
	elseif phase == "entern" or phase == "einsturz" then
		ziel, zielDreh, tempo = NAH, 0, 1.9
	elseif phase == "gefallen" then
		kipp = math.min(1, kipp + dt * 0.4)
		ziel = NAH + Vector3.new(0, -70 * kipp * kipp, 40 * kipp)
		tempo = 6
		if kipp >= 1 then
			weg = true
			Effekte.explosion(Vector3.new(12, 8, 90), 40)
			Kamera.wackle(1.6)
		end
	else
		-- Kommt mit jedem Kilometer naeher
		ziel = FERN:Lerp(BESCHUSS + Vector3.new(90, 0, 70), math.clamp((km - 14.2) / 5.8, 0, 1))
		zielDreh = math.pi * 0.86
	end
	local a = 1 - math.exp(-dt * tempo)
	pos = pos:Lerp(ziel, a)
	dreh += (zielDreh - dreh) * a
	if phase == "entern" and (pos - NAH).Magnitude < 1.5 then
		pos = NAH -- fest andocken, damit Bild und Boden zusammenpassen
		dreh = 0
	end
	local beben = if phase == "einsturz" then Vector3.new(math.noise(os.clock() * 18) * 1.2, 0, math.noise(os.clock() * 18, 5) * 1.2) else Vector3.zero
	lage = CFrame.new(pos + beben) * CFrame.Angles(kipp * 0.7, dreh, 0)
	local steht = phase == "entern" and pos == NAH or phase == "einsturz" or phase == "gefallen"
	t:bewege(lage, dt, if steht then 0.4 else 2.6, true)
	for i, p in t.adern do
		if phase == "einsturz" and i % 3 == 0 then
			p.Transparency = if math.noise(os.clock() * 9, i) > 0 then 0 else 0.8
		end
	end
end

return Gegner
