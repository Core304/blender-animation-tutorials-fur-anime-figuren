--!strict
-- Zeichnet die Wesen aus den Server-Paketen: weich interpoliert und mit Koerpersprache.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Paket = require(ReplicatedStorage.Titanback.Paket)
local Treffer = require(ReplicatedStorage.Titanback.Treffer)
local Wesen = require(ReplicatedStorage.Titanback.Wesen)
local Bau = require(script.Parent.Bau)
local WesenBau = require(script.Parent.WesenBau)

local Z = Wesen.zustand
local Wesenbild = {}

type Stand = { t: number, pos: Vector3, gier: number }
export type B = {
	id: number,
	typ: string,
	k: WesenBau.Koerper,
	stand: { Stand },
	pos: Vector3,
	gier: number,
	zustand: number,
	seit: number,
	panzer: number,
	zuletzt: number,
	takt: number,
	zucken: number,
	beute: boolean,
	balken: Frame?,
}

local alle: { [number]: B } = {}
local tot: { [number]: number } = {}
local ordner: Folder
local letzteZeit = 0

local function balken(k: WesenBau.Koerper, hoch: number): Frame
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromScale(7, 0.8)
	gui.StudsOffsetWorldSpace = Vector3.new(0, hoch, 0)
	gui.LightInfluence = 0
	gui.MaxDistance = 220
	gui.Adornee = k.rumpf
	local grund = Instance.new("Frame")
	grund.Size = UDim2.fromScale(1, 1)
	grund.BackgroundColor3 = Color3.fromRGB(24, 14, 48)
	grund.BackgroundTransparency = 0.25
	grund.Parent = gui
	local fuell = Instance.new("Frame")
	fuell.Size = UDim2.fromScale(1, 1)
	fuell.BackgroundColor3 = Color3.fromRGB(255, 120, 84)
	fuell.Parent = grund
	for _, f in { grund, fuell } do
		local rund = Instance.new("UICorner")
		rund.CornerRadius = UDim.new(0.5, 0)
		rund.Parent = f
	end
	gui.Parent = k.modell
	return fuell
end

function Wesenbild.starte()
	ordner = Instance.new("Folder")
	ordner.Name = "Wesen"
	ordner.Parent = Workspace
end

function Wesenbild.paket(b: buffer)
	local zeit, liste = Paket.lies(b)
	-- Unzuverlaessiger Kanal: alte Pakete koennen spaeter ankommen
	if zeit <= letzteZeit then
		return
	end
	letzteZeit = zeit
	for _, w in liste do
		if tot[w.id] then
			continue
		end
		local bild = alle[w.id]
		if not bild then
			local typ = Wesen.nachNr[w.nr]
			if not typ then
				continue
			end
			local k = WesenBau.baue(typ, ordner)
			local neu: B = {
				id = w.id,
				typ = typ,
				k = k,
				stand = {},
				pos = w.pos,
				gier = w.gier,
				zustand = w.zustand,
				seit = 0,
				panzer = 1,
				zuletzt = zeit,
				takt = w.id * 0.7,
				zucken = 0,
				beute = false,
				balken = nil,
			}
			if typ == "koenig" or typ == "glutherz" or typ == "brocken" then
				neu.balken = balken(k, if typ == "koenig" then 10 elseif typ == "glutherz" then 6 else 6.5)
			end
			alle[w.id] = neu
			bild = neu
		end
		table.insert(bild.stand, { t = zeit, pos = w.pos, gier = w.gier })
		if #bild.stand > 6 then
			table.remove(bild.stand, 1)
		end
		if bild.zustand ~= w.zustand then
			bild.zustand = w.zustand
			bild.seit = 0
		end
		if w.panzer < bild.panzer then
			bild.zucken = 1
		end
		bild.panzer = w.panzer
		if bild.balken then
			bild.balken.Size = UDim2.fromScale(math.max(0.02, w.panzer), 1)
		end
		bild.zuletzt = zeit
	end
end

local function winkel(a: number, b: number, t: number): number
	local d = (b - a + math.pi) % (2 * math.pi) - math.pi
	return a + d * t
end

local function gliedDrehung(b: B, art: string): CFrame
	local z, t = b.zustand, b.takt
	local L = string.sub(art, -1) == "L"
	local vor = if L then 1 else -1
	local anfang = string.sub(art, 1, 3)
	if anfang == "arm" then
		if z == Z.klettern then
			return CFrame.Angles(2.6 + math.sin(t * 9 + (if L then 0 else math.pi)) * 0.6, 0, 0)
		elseif z == Z.ausholen or z == Z.rammen then
			return CFrame.Angles(math.min(1, b.seit * 4) * 2.8, 0, vor * 0.2)
		elseif z == Z.betaeubt or z == Z.erschoepft then
			return CFrame.Angles(0.2, 0, -vor * (0.5 + math.sin(t * 14) * 0.15))
		elseif z == Z.fliehen or z == Z.scharf then
			return CFrame.Angles(2.7, 0, vor * math.sin(t * 22) * 0.35)
		end
		return CFrame.Angles(1.1 + math.sin(t * 8) * 0.35 * vor, 0, 0)
	elseif anfang == "bei" then
		if z == Z.ausholen or z == Z.betaeubt or z == Z.ruhen or z == Z.erschoepft then
			return CFrame.identity
		end
		return CFrame.Angles(math.sin(t * 11) * 0.75 * vor, 0, 0)
	elseif anfang == "flu" then
		local schlag = if z == Z.sturzflug then -0.9 elseif z == Z.betaeubt then 0.5 else math.sin(t * 15) * 0.7
		return CFrame.Angles(0, 0, vor * -schlag)
	end
	return CFrame.identity
end

function Wesenbild.anzeigeZeit(): number
	return Workspace:GetServerTimeNow() - Konfig.ANZEIGE_VERZUG
end

function Wesenbild.schritt(dt: number)
	local zeit = Wesenbild.anzeigeZeit()
	for id, bis in tot do
		if zeit > bis then
			tot[id] = nil
		end
	end
	for id, b in alle do
		if letzteZeit - b.zuletzt > 0.65 then
			-- Der Server kennt es nicht mehr
			b.k.modell:Destroy()
			alle[id] = nil
			continue
		end
		local s = b.stand
		local p, g = b.pos, b.gier
		for i = #s, 1, -1 do
			if s[i].t <= zeit then
				local n = s[i + 1]
				if n then
					local a = math.clamp((zeit - s[i].t) / math.max(1e-3, n.t - s[i].t), 0, 1)
					p, g = s[i].pos:Lerp(n.pos, a), winkel(s[i].gier, n.gier, a)
				else
					p, g = s[i].pos, s[i].gier
				end
				break
			end
		end
		b.pos, b.gier = p, g
		b.seit += dt
		b.takt += dt * (if b.typ == "brocken" or b.typ == "koenig" then 0.6 else 1)
		b.zucken = math.max(0, b.zucken - dt * 5)

		local z = b.zustand
		local w = CFrame.new(p) * CFrame.Angles(0, g, 0)
		if z == Z.klettern then
			w *= CFrame.Angles(-0.55, 0, math.sin(b.takt * 9) * 0.1)
		elseif z == Z.ausholen then
			-- Lehnt sich zurueck: Zeichen zum Kontern
			w *= CFrame.Angles(math.min(1, b.seit * 5) * 0.32, 0, 0)
		elseif z == Z.sturzflug then
			w *= CFrame.Angles(-0.8, 0, 0)
		elseif z == Z.rammen then
			w *= CFrame.Angles(-0.35, 0, 0)
		elseif z == Z.betaeubt then
			w *= CFrame.Angles(0.25, 0, math.sin(b.takt * 18) * 0.12)
		elseif z == Z.erschoepft then
			w *= CFrame.Angles(-0.2, 0, math.sin(b.takt * 5) * 0.1)
		elseif z == Z.laufen or z == Z.fliehen or z == Z.scharf then
			w *= CFrame.new(0, math.abs(math.sin(b.takt * 11)) * 0.45, 0) * CFrame.Angles(-0.12, 0, math.sin(b.takt * 11) * 0.09)
		end
		if b.zucken > 0 then
			w *= CFrame.new(math.sin(b.zucken * 40) * 0.4 * b.zucken, 0, 0)
		end

		for _, gl in b.k.glieder do
			if gl.art == "rumpf" or gl.art == "panzer" or gl.art == "sack" or gl.art == "beute" or gl.art == "lunte" then
				Bau.bewegeTeil(gl.p, w * gl.cf)
			elseif gl.art == "schweben" then
				Bau.bewegeTeil(gl.p, w * CFrame.new(0, math.sin(b.takt * 2) * 0.5, 0) * CFrame.Angles(0, b.takt, 0) * gl.cf)
			else
				local d = CFrame.new(gl.gelenk) * gliedDrehung(b, gl.art) * CFrame.new(-gl.gelenk)
				Bau.bewegeTeil(gl.p, w * d * gl.cf)
			end
			if gl.art == "lunte" and z == Z.scharf then
				-- Blinkt schneller, je laenger er brennt
				gl.p.Transparency = if math.sin(b.seit * (8 + b.seit * 5)) > 0 then 0 else 0.7
			elseif gl.art == "beute" then
				gl.p.Transparency = if b.beute then 0 else 1
			end
		end
	end
end

-- Aktuelle Ziele fuer die Zielhilfe
function Wesenbild.ziele(): { Treffer.Ziel }
	local l = {}
	for id, b in alle do
		local r = Wesen.arten[b.typ].radius
		table.insert(l, { id = id, pos = b.pos + Vector3.new(0, r, 0), radius = r })
	end
	return l
end

function Wesenbild.hole(id: number): B?
	return alle[id]
end

-- Aus der Anzeige nehmen; der Koerper gehoert danach dem Aufrufer
function Wesenbild.loese(id: number): B?
	tot[id] = Wesenbild.anzeigeZeit() + 1.2
	local b = alle[id]
	alle[id] = nil
	return b
end

function Wesenbild.leeren()
	for id, b in alle do
		b.k.modell:Destroy()
		alle[id] = nil
	end
	table.clear(tot)
end

return Wesenbild
