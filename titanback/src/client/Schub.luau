--!strict
-- Alles, was die eigene Figur bewegt: Wind, Schuetteln, Stoesse.
-- Der Client besitzt seine Figur, deshalb passiert das hier und nicht auf dem Server.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Schub = {}
local spieler = Players.LocalPlayer
local wind = Vector3.zero
local rutsch = Vector3.zero
local haelt = false
local LAUF = 19
local strahl = RaycastParams.new()
strahl.FilterType = Enum.RaycastFilterType.Exclude

local function figur(): (BasePart?, Humanoid?)
	local f = spieler.Character
	if not f then
		return nil, nil
	end
	local w = f:FindFirstChild("HumanoidRootPart")
	return if w and w:IsA("BasePart") then w else nil, f:FindFirstChildOfClass("Humanoid")
end
Schub.figur = figur

function Schub.setzeWind(v: Vector3)
	wind = v
end

function Schub.setzeRutsch(v: Vector3)
	rutsch = v
end

-- Festhalten beim Schuetteln
function Schub.setzeHalt(an: boolean)
	haelt = an
end

function Schub.stoss(richtung: Vector3, kraft: number)
	local w, h = figur()
	if w and h and not w.Anchored then
		h:ChangeState(Enum.HumanoidStateType.FallingDown)
		w.AssemblyLinearVelocity = richtung * kraft + Vector3.new(0, 28, 0)
		w.AssemblyAngularVelocity = Vector3.new(richtung.Z, 0, -richtung.X) * 6
		task.delay(0.55, function()
			local _, h2 = figur()
			if h2 then
				h2:ChangeState(Enum.HumanoidStateType.GettingUp)
			end
		end)
	end
end

function Schub.starte()
	RunService.PreSimulation:Connect(function(dt: number)
		local w, h = figur()
		if not w or not h then
			return
		end
		h.WalkSpeed = if haelt and rutsch.Magnitude > 0 then 0 else LAUF
		if w.Anchored then
			return
		end
		local v = wind * 0.55 + (if haelt then Vector3.zero else rutsch)
		if v.Magnitude < 0.1 then
			return
		end
		local weg = v * math.min(dt, 0.05)
		strahl.FilterDescendantsInstances = { spieler.Character :: Instance }
		-- Nicht durch Zinnen und Tuerme schieben
		local treffer = Workspace:Raycast(w.Position - Vector3.new(0, 1.8, 0), weg.Unit * (weg.Magnitude + 1.2), strahl)
		if not treffer or not treffer.Instance.CanCollide then
			w.CFrame += weg
		end
	end)
end

return Schub
