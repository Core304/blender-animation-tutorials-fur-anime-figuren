--!strict
-- Gemeinsamer Spielstand des Servers. Attribute auf "Fahrt" replizieren von allein,
-- auch an Spieler, die spaeter dazukommen.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Segen = require(ReplicatedStorage.Titanback.Segen)

local netz = ReplicatedStorage:WaitForChild("TitanbackNetz")
local ereignis = netz:WaitForChild("Ereignis") :: RemoteEvent
local fahrt = netz:WaitForChild("Fahrt") :: Configuration

local Lage = {
	km = 0,
	herz = Konfig.HERZ,
	herzMax = Konfig.HERZ,
	wut = 0,
	kombo = 0,
	komboBis = 0,
	besteKombo = 0,
	meter = 0,
	weitester = 0,
	weitesterVon = "",
	rettungen = 0,
	mods = Segen.grundwerte(),
	wind = Vector3.zero,
	meterFaktor = 1,
	teamSchutz = 1,
	schuettelt = false, -- waehrenddessen heisst der Knopf "festhalten"
	verwundbar = true, -- Herz nimmt Schaden
}

function Lage.jetzt(): number
	return Workspace:GetServerTimeNow()
end

function Lage.setze(name: string, wert: any)
	if fahrt:GetAttribute(name) ~= wert then
		fahrt:SetAttribute(name, wert)
	end
end

function Lage.sende(name: string, daten: any?)
	ereignis:FireAllClients(name, daten)
end

function Lage.sendeAn(spieler: Player, name: string, daten: any?)
	ereignis:FireClient(spieler, name, daten)
end

function Lage.schaden(menge: number)
	if not Lage.verwundbar or Lage.herz <= 0 then
		return
	end
	-- Mehr Spieler ziehen mehr Monster an, darum haelt das Herz im Team mehr aus
	Lage.herz = math.max(0, Lage.herz - menge / Lage.teamSchutz)
	Lage.setze("Herz", Lage.herz)
end

function Lage.heile(menge: number)
	if Lage.herz <= 0 then
		return
	end
	Lage.herz = math.min(Lage.herzMax, Lage.herz + menge)
	Lage.setze("Herz", Lage.herz)
end

function Lage.gibWut(menge: number)
	Lage.wut = math.clamp(Lage.wut + menge * Lage.mods.wutTempo, 0, Konfig.WUT_VOLL)
	Lage.setze("Wut", Lage.wut)
end

function Lage.zaehleKombo(anzahl: number)
	Lage.kombo += anzahl
	Lage.komboBis = Lage.jetzt() + Konfig.KOMBO_FENSTER + Lage.mods.komboFenster
	Lage.besteKombo = math.max(Lage.besteKombo, Lage.kombo)
	Lage.setze("Kombo", Lage.kombo)
	Lage.setze("KomboBis", Lage.komboBis)
end

function Lage.schritt()
	if Lage.kombo > 0 and Lage.jetzt() > Lage.komboBis then
		Lage.kombo = 0
		Lage.setze("Kombo", 0)
	end
end

function Lage.neueFahrt(abKm: number)
	Lage.km = abKm
	Lage.herz, Lage.herzMax = Konfig.HERZ, Konfig.HERZ
	Lage.wut, Lage.kombo, Lage.besteKombo, Lage.meter = 0, 0, 0, 0
	Lage.weitester, Lage.weitesterVon, Lage.rettungen = 0, "", 0
	Lage.mods = Segen.grundwerte()
	Lage.wind, Lage.meterFaktor = Vector3.zero, 1
	Lage.schuettelt, Lage.verwundbar = false, true
	Lage.setze("Km", abKm)
	Lage.setze("Herz", Lage.herz)
	Lage.setze("HerzMax", Lage.herzMax)
	Lage.setze("Wut", 0)
	Lage.setze("Kombo", 0)
	Lage.setze("Meter", 0)
	Lage.setze("Wind", Vector3.zero)
	Lage.setze("Situation", "")
	Lage.setze("BossPhase", "")
	Lage.setze("LadeZeit", 1)
	Lage.setze("Reichweite", 1)
end

return Lage
