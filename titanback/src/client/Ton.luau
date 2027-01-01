--!strict
-- Platzhalter aus den Klaengen, die jeder Roblox-Client mitbringt.
-- Eigene Sounds: hier nur die Kennung austauschen (rbxassetid://...).
local SoundService = game:GetService("SoundService")

local LISTE: { [string]: { id: string, laut: number, hoehe: number } } = {
	tritt = { id = "rbxasset://sounds/swordlunge.wav", laut = 0.5, hoehe = 1.3 },
	treffer = { id = "rbxasset://sounds/swordslash.wav", laut = 0.8, hoehe = 0.7 },
	voll = { id = "rbxasset://sounds/Rocket shot.wav", laut = 0.6, hoehe = 1.5 },
	geladen = { id = "rbxasset://sounds/electronicpingshort.wav", laut = 0.5, hoehe = 1.4 },
	abprall = { id = "rbxasset://sounds/metal.ogg", laut = 0.5, hoehe = 1.1 },
	knall = { id = "rbxasset://sounds/collide.wav", laut = 1, hoehe = 0.6 },
	schritt = { id = "rbxasset://sounds/collide.wav", laut = 0.22, hoehe = 0.35 },
	stoss = { id = "rbxasset://sounds/swoosh.wav", laut = 0.8, hoehe = 0.9 },
	rettung = { id = "rbxasset://sounds/electronicpingshort.wav", laut = 0.7, hoehe = 0.9 },
	kombo = { id = "rbxasset://sounds/electronicpingshort.wav", laut = 0.35, hoehe = 1 },
	klick = { id = "rbxasset://sounds/clickfast.wav", laut = 0.4, hoehe = 1 },
	sieg = { id = "rbxasset://sounds/victory.wav", laut = 0.8, hoehe = 1 },
}

local Ton = {}
local quellen: { [string]: { Sound } } = {}
local naechste: { [string]: number } = {}

function Ton.starte()
	local ordner = Instance.new("SoundGroup")
	ordner.Name = "Titanback"
	ordner.Volume = 0.8
	ordner.Parent = SoundService
	for name, t in LISTE do
		quellen[name] = {}
		naechste[name] = 1
		for i = 1, 3 do -- drei Stimmen, damit sich schnelle Treffer nicht abschneiden
			local s = Instance.new("Sound")
			s.Name = name .. i
			s.SoundId = t.id
			s.Volume = t.laut
			s.SoundGroup = ordner
			s.Parent = ordner
			quellen[name][i] = s
		end
	end
end

function Ton.spiele(name: string, hoehe: number?, laut: number?)
	local q = quellen[name]
	if not q then
		return
	end
	local s = q[naechste[name]]
	naechste[name] = naechste[name] % #q + 1
	s.PlaybackSpeed = LISTE[name].hoehe * (hoehe or 1) * (0.95 + math.random() * 0.1)
	s.Volume = LISTE[name].laut * (laut or 1)
	s:Play()
end

return Ton
