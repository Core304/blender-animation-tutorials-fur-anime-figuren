--!strict
-- Zieht jeder Spielerfigur ihren Helden an. Der eigene Roblox-Koerper bleibt fuer Bewegung und
-- Animation da, wird aber unsichtbar; die Heldenteile haengen an seinen Gliedern.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Helden = require(ReplicatedStorage.Titanback.Helden)
local Modelle = require(script.Parent.Modelle)

local Heldenbild = {}

-- Mitte der Koerperteile in der Ruhehaltung, in der die Helden modelliert sind (Boden = 0)
local R15: { [string]: Vector3 } = {
	Head = Vector3.new(0, 4.6, 0),
	UpperTorso = Vector3.new(0, 3.2, 0),
	LowerTorso = Vector3.new(0, 2.2, 0),
	RightUpperArm = Vector3.new(1.5, 3.37, 0),
	LeftUpperArm = Vector3.new(-1.5, 3.37, 0),
	RightLowerArm = Vector3.new(1.5, 2.78, 0),
	LeftLowerArm = Vector3.new(-1.5, 2.78, 0),
	RightUpperLeg = Vector3.new(0.5, 1.58, 0),
	LeftUpperLeg = Vector3.new(-0.5, 1.58, 0),
	RightLowerLeg = Vector3.new(0.5, 0.8, 0),
	LeftLowerLeg = Vector3.new(-0.5, 0.8, 0),
}
local function r6(teil: string): (string, Vector3)
	if teil == "Head" then
		return "Head", Vector3.new(0, 4.5, 0)
	elseif string.find(teil, "Torso") then
		return "Torso", Vector3.new(0, 3, 0)
	end
	local s = if string.sub(teil, 1, 5) == "Right" then 1 else -1
	local seite = if s > 0 then "Right" else "Left"
	if string.find(teil, "Arm") then
		return seite .. " Arm", Vector3.new(1.5 * s, 3, 0)
	end
	return seite .. " Leg", Vector3.new(0.5 * s, 1, 0)
end

local angezogen: { [Model]: string } = {}

local function verstecke(figur: Model, d: Instance)
	local held = figur:FindFirstChild("Held")
	if held and (d == held or d:IsDescendantOf(held)) then
		return
	end
	if d:IsA("BasePart") or d:IsA("Decal") then
		(d :: any).Transparency = 1
	end
end

local function ziehAn(figur: Model, held: string, teile: { Modelle.Teil }): boolean
	local istR15 = figur:FindFirstChild("UpperTorso") ~= nil
	-- Erst wenn alle Glieder da sind, sonst fehlt etwas
	local plan: { { t: Modelle.Teil, an: BasePart, mitte: Vector3 } } = {}
	for _, t in teile do
		local glied = string.gsub(t.name, "_%a+%d*$", "")
		local name, mitte = glied, R15[glied]
		if not istR15 then
			name, mitte = r6(glied)
		end
		local an = figur:FindFirstChild(name)
		if not (an and an:IsA("BasePart") and mitte) then
			return false
		end
		table.insert(plan, { t = t, an = an, mitte = mitte })
	end
	local alt = figur:FindFirstChild("Held")
	if alt then
		alt:Destroy()
	end
	local ordner = Instance.new("Folder")
	ordner.Name = "Held"
	for _, e in plan do
		local p = e.t.vorlage:Clone()
		p.Name = "Held_" .. e.t.name
		p.Anchored = false
		p.Massless = true
		p.CFrame = e.an.CFrame * CFrame.new(e.t.mitte - e.mitte)
		local naht = Instance.new("Weld")
		naht.Part0 = e.an
		naht.Part1 = p
		naht.C0 = CFrame.new(e.t.mitte - e.mitte)
		naht.Parent = p
		p.Parent = ordner
	end
	ordner.Parent = figur
	for _, d in figur:GetDescendants() do
		verstecke(figur, d)
	end
	if not angezogen[figur] then
		-- Haare und Kleidung laden oft spaeter nach
		figur.DescendantAdded:Connect(function(d: Instance)
			verstecke(figur, d)
		end)
		figur.Destroying:Once(function()
			angezogen[figur] = nil
		end)
	end
	angezogen[figur] = held
	return true
end

function Heldenbild.starte()
	local seit = 1
	RunService.Heartbeat:Connect(function(dt: number)
		seit += dt
		if seit < 0.4 then
			return
		end
		seit = 0
		for _, sp in Players:GetPlayers() do
			local held = sp:GetAttribute("Held")
			local figur = sp.Character
			if type(held) == "string" and Helden.liste[held] and figur and angezogen[figur] ~= held then
				local teile = Modelle.bereit(held)
				if teile then
					ziehAn(figur, held, teile)
				else
					Modelle.lade(held)
				end
			end
		end
	end)
end

return Heldenbild
