--!strict
-- Licht und Farbe der Fahrt. Jede Lage hat ein eigenes Bild, Uebergaenge laufen weich.
local Lighting = game:GetService("Lighting")

type Bild = { umgebung: Color3, aussen: Color3, hell: number, luft: Color3, abfall: Color3, dichte: number, dunst: number, saettigung: number, kontrast: number, toenung: Color3 }

local function rgb(r: number, g: number, b: number): Color3
	return Color3.fromRGB(r, g, b)
end

local BILDER: { [string]: Bild } = {
	reise = { umgebung = rgb(104, 88, 160), aussen = rgb(122, 100, 184), hell = 2.4, luft = rgb(136, 98, 224), abfall = rgb(70, 44, 150), dichte = 0.3, dunst = 1.8, saettigung = 0.12, kontrast = 0.1, toenung = rgb(255, 250, 255) },
	tiefe = { umgebung = rgb(76, 88, 168), aussen = rgb(92, 108, 190), hell = 2.2, luft = rgb(84, 112, 226), abfall = rgb(38, 44, 140), dichte = 0.33, dunst = 2, saettigung = 0.14, kontrast = 0.14, toenung = rgb(246, 250, 255) },
	glut = { umgebung = rgb(136, 78, 120), aussen = rgb(156, 86, 132), hell = 2.1, luft = rgb(206, 82, 128), abfall = rgb(120, 34, 80), dichte = 0.34, dunst = 2.2, saettigung = 0.16, kontrast = 0.18, toenung = rgb(255, 240, 240) },
	schwarzmond = { umgebung = rgb(26, 22, 52), aussen = rgb(30, 26, 60), hell = 0.35, luft = rgb(26, 20, 58), abfall = rgb(10, 8, 30), dichte = 0.42, dunst = 2.6, saettigung = 0.05, kontrast = 0.22, toenung = rgb(226, 226, 255) },
	sturm = { umgebung = rgb(96, 104, 150), aussen = rgb(108, 116, 164), hell = 1.5, luft = rgb(108, 116, 178), abfall = rgb(56, 60, 116), dichte = 0.42, dunst = 3, saettigung = -0.08, kontrast = 0.12, toenung = rgb(240, 246, 255) },
	stille = { umgebung = rgb(64, 52, 96), aussen = rgb(72, 58, 108), hell = 1, luft = rgb(70, 44, 110), abfall = rgb(34, 18, 66), dichte = 0.4, dunst = 2.8, saettigung = -0.35, kontrast = 0.2, toenung = rgb(244, 236, 255) },
}

local Stimmung = {}
local ziel = BILDER.reise
local luft: Atmosphere
local farbe: ColorCorrectionEffect
local blitz = 0

local function hole<T>(klasse: string, name: string): any
	local i = Lighting:FindFirstChild(name)
	if not i then
		i = Instance.new(klasse :: any)
		i.Name = name
		i.Parent = Lighting
	end
	return i
end

function Stimmung.starte()
	luft = hole("Atmosphere", "TitanLuft")
	luft.Offset = 0.12
	luft.Glare = 0
	farbe = hole("ColorCorrectionEffect", "TitanFarbe")
	local bloom = hole("BloomEffect", "TitanBloom")
	bloom.Intensity = 0.7
	bloom.Size = 26
	bloom.Threshold = 1.4
	Stimmung.setze("reise", true)
end

function Stimmung.setze(name: string, sofort: boolean?)
	ziel = BILDER[name] or BILDER.reise
	if sofort then
		Stimmung.schritt(1e3)
	end
end

-- Kurzer Lichtblitz bei grossen Treffern
function Stimmung.blitz(staerke: number)
	blitz = math.min(0.35, math.max(blitz, staerke))
end

function Stimmung.schritt(dt: number)
	local a = 1 - math.exp(-dt * 1.1)
	local z = ziel
	Lighting.Ambient = Lighting.Ambient:Lerp(z.umgebung, a)
	Lighting.OutdoorAmbient = Lighting.OutdoorAmbient:Lerp(z.aussen, a)
	Lighting.Brightness += (z.hell - Lighting.Brightness) * a
	luft.Color = luft.Color:Lerp(z.luft, a)
	luft.Decay = luft.Decay:Lerp(z.abfall, a)
	luft.Density += (z.dichte - luft.Density) * a
	luft.Haze += (z.dunst - luft.Haze) * a
	farbe.Saturation += (z.saettigung - farbe.Saturation) * a
	farbe.Contrast += (z.kontrast - farbe.Contrast) * a
	farbe.TintColor = farbe.TintColor:Lerp(z.toenung, a)
	blitz = math.max(0, blitz - dt * 2.4)
	farbe.Brightness = blitz
end

return Stimmung
