--!strict
-- Trittbewegung fuer alle Spielerfiguren, ohne hochgeladene Animation.
-- Setzt nach dem Animator die Gelenke von Bein und Rumpf. Klappt mit R15 und R6.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Figuren = {}
type Tritt = { t: number, voll: boolean }
local tritte: { [number]: Tritt } = {}
local laden: { [number]: boolean } = {}

function Figuren.tritt(userId: number, voll: boolean)
	tritte[userId] = { t = 0, voll = voll }
	laden[userId] = nil
end

function Figuren.laedt(userId: number, an: boolean)
	laden[userId] = if an then true else nil
end

local function drehe(figur: Model, name: string, cf: CFrame)
	local gelenk = figur:FindFirstChild(name, true)
	-- Neuere Avatare nutzen AnimationConstraint statt Motor6D, beide haben Transform
	if gelenk and (gelenk:IsA("Motor6D") or gelenk:IsA("AnimationConstraint")) then
		(gelenk :: any).Transform = cf
	end
end

function Figuren.starte()
	RunService.PreSimulation:Connect(function(dt: number)
		for _, sp in Players:GetPlayers() do
			local id, figur = sp.UserId, sp.Character
			local tr = tritte[id]
			if not figur then
				continue
			end
			if tr then
				tr.t += dt
				local dauer = if tr.voll then 0.42 else 0.26
				local a = tr.t / dauer
				if a >= 1 then
					tritte[id] = nil
				else
					-- schnell hoch, langsam zurueck
					local hoch = if a < 0.25 then a / 0.25 else 1 - (a - 0.25) / 0.75
					hoch = math.sin(hoch * math.pi / 2)
					drehe(figur, "RightHip", CFrame.Angles(hoch * (if tr.voll then 1.9 else 1.5), 0, 0))
					drehe(figur, "RightKnee", CFrame.Angles(-(1 - hoch) * 0.8, 0, 0))
					drehe(figur, "Waist", CFrame.Angles(hoch * 0.35, 0, 0))
					drehe(figur, "LeftShoulder", CFrame.Angles(hoch * 1.1, 0, -hoch * 0.4))
					drehe(figur, "RightShoulder", CFrame.Angles(-hoch * 0.9, 0, hoch * 0.5))
				end
			elseif laden[id] then
				drehe(figur, "RightHip", CFrame.Angles(-0.8, 0, 0))
				drehe(figur, "RightKnee", CFrame.Angles(-1.1, 0, 0))
				drehe(figur, "Waist", CFrame.Angles(-0.12, 0, 0))
			elseif sp:GetAttribute("Zustand") == "haengt" then
				local zappeln = math.sin(os.clock() * 9 + id) * 0.4
				drehe(figur, "LeftShoulder", CFrame.Angles(3, 0, -0.15))
				drehe(figur, "RightShoulder", CFrame.Angles(3, 0, 0.15))
				drehe(figur, "RightHip", CFrame.Angles(zappeln, 0, 0))
				drehe(figur, "LeftHip", CFrame.Angles(-zappeln, 0, 0))
			end
		end
	end)
end

return Figuren
