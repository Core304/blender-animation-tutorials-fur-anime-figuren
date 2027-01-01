--!strict
-- Setzt auf die normale Roblox-Kamera auf: Wackeln, Neigung, Blickwinkel-Stoss.
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Kamera = {}
local wackeln = 0
local neigung, neigungZiel = 0, 0
local stoss = 0
local grundFov = 72

function Kamera.wackle(staerke: number)
	wackeln = math.min(1.6, math.max(wackeln, staerke))
end

function Kamera.neige(grad: number)
	neigungZiel = math.rad(grad)
end

function Kamera.stoss(grad: number)
	stoss = math.max(stoss, grad)
end

function Kamera.starte()
	-- Die Roblox-Kamera liest ihre eigene letzte Lage wieder ein. Ohne Zuruecksetzen
	-- wuerde sich das Wackeln aufsummieren und die Sicht wegdrehen.
	local ruhig: CFrame? = nil
	RunService:BindToRenderStep("TitanbackKameraVorher", Enum.RenderPriority.Camera.Value - 1, function()
		local k = Workspace.CurrentCamera
		if k and ruhig then
			k.CFrame = ruhig
		end
	end)
	RunService:BindToRenderStep("TitanbackKamera", Enum.RenderPriority.Camera.Value + 1, function(dt: number)
		local k = Workspace.CurrentCamera
		if not k then
			return
		end
		local t = os.clock() * 24
		wackeln *= math.exp(-dt * 5.5)
		neigung += (neigungZiel - neigung) * (1 - math.exp(-dt * 4))
		stoss *= math.exp(-dt * 9)
		local w = wackeln * wackeln
		ruhig = k.CFrame
		k.CFrame *= CFrame.new(math.noise(t, 1) * w * 1.6, math.noise(t, 7) * w * 1.6, 0)
			* CFrame.Angles(math.noise(t, 13) * w * 0.05, math.noise(t, 19) * w * 0.05, neigung + math.noise(t, 23) * w * 0.07)
		k.FieldOfView = grundFov + stoss
	end)
end

return Kamera
