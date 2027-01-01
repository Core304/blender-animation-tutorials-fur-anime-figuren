--!strict
-- Ein Knopf fuer alles: tippen = Tritt, halten = Volltritt, Rettung oder Festhalten.
local ContextActionService = game:GetService("ContextActionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Treffer = require(ReplicatedStorage.Titanback.Treffer)
local Schub = require(script.Parent.Schub)
local Wesenbild = require(script.Parent.Wesenbild)

local Eingabe = {
	gedrueckt = nil :: number?,
	ladeFaktor = 1,
	reichweite = 1,
	beiDruck = function() end,
	beiLos = function(_ladung: number, _richtung: Vector3) end,
}

local kanal = ReplicatedStorage:WaitForChild("TitanbackNetz"):WaitForChild("Eingabe") :: RemoteEvent
local TASTEN = { Enum.KeyCode.F, Enum.KeyCode.E, Enum.KeyCode.ButtonX, Enum.KeyCode.ButtonR2 }

function Eingabe.ladung(): number
	local seit = Eingabe.gedrueckt
	return if seit then Treffer.ladung(os.clock() - seit, Eingabe.ladeFaktor) else 0
end

-- Tipp: Zielhilfe rundum. Volltritt: der Spieler zielt selbst, mit etwas Hilfe nach vorn.
function Eingabe.richtung(voll: boolean): Vector3
	local w, h = Schub.figur()
	if not w or not h then
		return Vector3.xAxis
	end
	local wunsch = if h.MoveDirection.Magnitude > 0.2 then h.MoveDirection else w.CFrame.LookVector
	local grund = Treffer.richtung(wunsch) or Vector3.xAxis
	local reichweite = Konfig.TRITT_REICHWEITE * Eingabe.reichweite
	local bestes, bestePunkte = nil, math.huge
	for _, z in Wesenbild.ziele() do
		local d = z.pos - w.Position
		local r = Treffer.richtung(d)
		if r and math.abs(d.Y) < Konfig.TRITT_HOEHE then
			local abstand = Vector3.new(d.X, 0, d.Z).Magnitude - z.radius
			local dot = r:Dot(grund)
			if abstand < reichweite and dot > (if voll then 0.45 else -0.6) then
				local punkte = abstand - dot * 5
				if punkte < bestePunkte then
					bestes, bestePunkte = r, punkte
				end
			end
		end
	end
	if bestes then
		return if voll then (Treffer.richtung(grund + bestes) or grund) else bestes
	end
	return grund
end

function Eingabe.ab()
	if Eingabe.gedrueckt then
		return
	end
	Eingabe.gedrueckt = os.clock()
	Schub.setzeHalt(true)
	kanal:FireServer("ab")
	Eingabe.beiDruck()
end

function Eingabe.auf()
	if not Eingabe.gedrueckt then
		return
	end
	local ladung = Eingabe.ladung()
	local r = Eingabe.richtung(Treffer.istVoll(ladung))
	Eingabe.gedrueckt = nil
	Schub.setzeHalt(false)
	kanal:FireServer("auf", r, Wesenbild.anzeigeZeit())
	Eingabe.beiLos(ladung, r)
end

function Eingabe.starte()
	ContextActionService:BindAction("TitanTritt", function(_, zustand: Enum.UserInputState)
		if zustand == Enum.UserInputState.Begin then
			Eingabe.ab()
		else
			Eingabe.auf()
		end
		return Enum.ContextActionResult.Sink
	end, false, table.unpack(TASTEN))
	UserInputService.InputBegan:Connect(function(eingabe: InputObject, verarbeitet: boolean)
		if not verarbeitet and eingabe.UserInputType == Enum.UserInputType.MouseButton1 then
			Eingabe.ab()
		end
	end)
	UserInputService.InputEnded:Connect(function(eingabe: InputObject)
		if eingabe.UserInputType == Enum.UserInputType.MouseButton1 then
			Eingabe.auf()
		end
	end)
	-- Fenster verloren: Knopf nicht haengen lassen
	UserInputService.WindowFocusReleased:Connect(Eingabe.auf)
end

return Eingabe
