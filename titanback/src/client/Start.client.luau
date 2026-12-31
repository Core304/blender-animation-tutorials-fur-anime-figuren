--!strict
local LocalizationService = game:GetService("LocalizationService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local Workspace = game:GetService("Workspace")

local Geteilt = ReplicatedStorage:WaitForChild("Titanback")
local Konfig = require(Geteilt.Konfig)
local Texte = require(Geteilt.Texte)
local Treffer = require(Geteilt.Treffer)
local Bau = require(script.Parent.Bau)
local Effekte = require(script.Parent.Effekte)
local Eingabe = require(script.Parent.Eingabe)
local Figuren = require(script.Parent.Figuren)
local Heldenbild = require(script.Parent.Heldenbild)
local Flug = require(script.Parent.Flug)
local Gabelung = require(script.Parent.Gabelung)
local Gegner = require(script.Parent.Gegner)
local Herz = require(script.Parent.Herz)
local Hud = require(script.Parent.Hud)
local Kamera = require(script.Parent.Kamera)
local Landschaft = require(script.Parent.Landschaft)
local Schub = require(script.Parent.Schub)
local Stimmung = require(script.Parent.Stimmung)
local TitanBau = require(script.Parent.TitanBau)
local Ton = require(script.Parent.Ton)
local WesenBau = require(script.Parent.WesenBau)
local Wesenbild = require(script.Parent.Wesenbild)

local ich = Players.LocalPlayer
local netz = ReplicatedStorage:WaitForChild("TitanbackNetz")
local fahrt = netz:WaitForChild("Fahrt") :: Configuration

-- Lebensbalken und Rucksack braucht das Spiel nicht
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Health, false)
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)
Texte.setzeSprache(LocalizationService.RobloxLocaleId)
Ton.starte()
Stimmung.starte()
Effekte.starte()
Wesenbild.starte()
Landschaft.baue(Workspace)
Herz.baue(Effekte.ordner())
local skarn = TitanBau.neu(Workspace, TitanBau.SKARN)
skarn:bewege(CFrame.identity, 0, 1, true)
Hud.starte(Eingabe.ab, Eingabe.auf)
Eingabe.starte()
Schub.starte()
Figuren.starte()
WesenBau.vorladen()
Heldenbild.starte()
Kamera.starte()

-- Zustand aus Attributen ------------------------------------------------------
local function wert(name: string, sonst: any): any
	local v = fahrt:GetAttribute(name)
	return if v == nil then sonst else v
end

local function beobachte(name: string, tu: () -> ())
	fahrt:GetAttributeChangedSignal(name):Connect(tu)
	task.spawn(tu)
end

local schuettelRichtung = Vector3.zero

local function stimmungNeu()
	local s: string = wert("Situation", "")
	local km: number = wert("Km", 0)
	local boss: string = wert("BossPhase", "")
	local name
	if boss ~= "" then
		name = "glut"
	elseif km >= 19.6 then
		name = "stille"
	elseif string.find(s, "schwarzmond") then
		name = "schwarzmond"
	elseif string.find(s, "sturm") then
		name = "sturm"
	elseif km >= 14.3 then
		name = "glut"
	elseif km >= Konfig.RAST_KM then
		name = "tiefe"
	else
		name = "reise"
	end
	Stimmung.setze(name)
	Landschaft.setzeSchlucht(string.find(s, "steinschlag") ~= nil)
end

beobachte("Km", function()
	local km: number = wert("Km", 0)
	Hud.setzeKm(km, wert("Phase", "") == "boss")
	Gegner.setzeKm(km)
	stimmungNeu()
end)
beobachte("Herz", function()
	local h, m = wert("Herz", Konfig.HERZ), wert("HerzMax", Konfig.HERZ)
	Hud.setzeHerz(h, m)
	Herz.setze(h / m)
end)
beobachte("Wut", function()
	Hud.setzeWut(wert("Wut", 0) / Konfig.WUT_VOLL)
end)
beobachte("KomboBis", function()
	Hud.setzeKombo(wert("Kombo", 0), wert("KomboBis", 0))
end)
beobachte("Kombo", function()
	Hud.setzeKombo(wert("Kombo", 0), wert("KomboBis", 0))
end)
beobachte("Situation", function()
	Hud.setzeSituation(wert("Situation", ""))
	stimmungNeu()
end)
beobachte("BossPhase", function()
	Gegner.setze(wert("BossPhase", ""))
	stimmungNeu()
end)
beobachte("Wind", function()
	Schub.setzeWind(wert("Wind", Vector3.zero))
end)
beobachte("LadeZeit", function()
	Eingabe.ladeFaktor = wert("LadeZeit", 1)
end)
beobachte("Reichweite", function()
	Eingabe.reichweite = wert("Reichweite", 1)
end)
beobachte("Schuettelt", function()
	local an = wert("Schuettelt", false)
	Schub.setzeRutsch(if an then schuettelRichtung else Vector3.zero)
	if not an then
		Kamera.neige(0)
	end
end)
beobachte("Phase", function()
	if wert("Phase", "") == "reise" then
		Hud.neueFahrt()
	elseif wert("Phase", "") == "warten" then
		Hud.banner("warte")
	end
end)

-- Ereignisse ------------------------------------------------------------------
local tu: { [string]: (any) -> () } = {}

local function abstand(p: Vector3): number
	local w = Schub.figur()
	return if w then (w.Position - p).Magnitude else 60
end

-- Kleiner Bildstopp ueber den Blickwinkel statt echtem Anhalten: fuehlt sich gleich an, ruckelt nie
local function wucht(staerke: number)
	Kamera.stoss(-6 * staerke)
	Kamera.wackle(0.35 + 0.5 * staerke)
end

function tu.tritt(d)
	local meins = d.u == ich.UserId
	local voll = Treffer.istVoll(d.l)
	if not meins then
		Figuren.tritt(d.u, voll)
	end
	if d.t then
		Effekte.explosion(d.p - Vector3.new(0, 2, 0), 34)
		Stimmung.blitz(0.3)
		Kamera.wackle(1.5)
		Ton.spiele("knall")
	elseif d.e then
		Effekte.ring(d.p, 14, Color3.fromRGB(120, 226, 255))
	end
	local bester, besteWeite = 0, 0
	for i, f in d.f do
		if f.w > besteWeite then
			bester, besteWeite = i, f.w
		end
	end
	for i, f in d.f do
		task.delay(f.v, function()
			local b = Wesenbild.loese(f.id)
			if not b then
				return
			end
			if b.typ == "glutherz" or (b.typ == "fels" and wert("BossPhase", "") ~= "") then
				-- Glutherzen platzen, Boss-Felsen zeigt "rueckwurf"
				if b.typ == "glutherz" then
					Effekte.explosion(b.pos + Vector3.new(0, 5, 0), 14)
					Stimmung.blitz(0.3)
					Kamera.wackle(1.4)
				end
				Ton.spiele("knall", 0.8)
				b.k.modell:Destroy()
				return
			end
			local r = d.r
			if d.t or d.e then
				r = Treffer.richtung(b.pos - d.p) or d.r
			elseif i > 1 then
				-- Mitgerissene streuen etwas, sonst fliegen alle auf derselben Linie
				r = (d.r + Vector3.new(math.random() - 0.5, 0, math.random() - 0.5) * 0.5).Unit
			end
			local mitte = b.pos + Vector3.new(0, 2.5, 0)
			Effekte.stern(mitte, if voll then 1.5 else 1, if d.k and i == 1 then Color3.fromRGB(255, 214, 92) else nil)
			Flug.starte(b.k, b.pos, r, f.w, i == bester or meins)
			Ton.spiele(if voll then "voll" else "treffer", 1 + math.min(wert("Kombo", 0), 24) * 0.02)
			if meins or abstand(mitte) < 40 then
				wucht((if voll then 0.9 else 0.4) * (if meins then 1 else 0.4))
			end
		end)
	end
	for _, id in d.a do
		local b = Wesenbild.hole(id)
		if b then
			Effekte.stern(b.pos + Vector3.new(0, 3, 0), 0.7, Color3.fromRGB(170, 196, 255))
			Ton.spiele("abprall")
		end
	end
	if #d.f >= 3 then
		Hud.banner("kette", #d.f)
		Stimmung.blitz(0.12)
	elseif d.k and meins then
		Hud.banner("konter")
	end
end

function tu.stoss(d)
	Schub.stoss(d.r, d.k)
	Kamera.wackle(1)
	Ton.spiele("stoss")
end
function tu.kreis(d)
	Effekte.kreis(d.p, d.r, d.d)
end
function tu.bahn(d)
	Effekte.bahn(d.p, d.r, d.b, d.d)
end
function tu.stampfer(d)
	Effekte.ring(d.p, d.r, Color3.fromRGB(255, 150, 110))
	Effekte.staub(d.p + Vector3.new(0, 1, 0), 10)
	Kamera.wackle(if abstand(d.p) < 25 then 0.8 else 0.35)
	Ton.spiele("knall", 0.9, 0.7)
end
function tu.explosion(d)
	Effekte.explosion(d.p, d.r)
	Kamera.wackle(if abstand(d.p) < 30 then 1.1 else 0.5)
	Ton.spiele("knall")
end
function tu.felsfall(d)
	local boss = wert("BossPhase", "") ~= ""
	Effekte.felsfall(d.p, d.d, if boss then Gegner.hand() else nil)
end
function tu.balken(d)
	Effekte.balken(d.z, d.w)
end
function tu.weg(d)
	local b = Wesenbild.loese(d.id)
	if not b then
		return
	end
	if d.grund == "sturz" or d.grund == "flucht" then
		local r = Treffer.richtung(Vector3.new(b.pos.X - 10, 0, b.pos.Z)) or Vector3.xAxis
		Flug.starte(b.k, b.pos, r, if d.grund == "sturz" then 0 else 20, false)
	else
		Effekte.staub(b.pos + Vector3.new(0, 2, 0), 8)
		b.k.modell:Destroy()
	end
end
function tu.leer()
	Wesenbild.leeren()
	Gabelung.weg()
end
function tu.geklaut(d)
	local b = Wesenbild.hole(d.id)
	if b then
		b.beute = true
	end
	Herz.schlag()
end
function tu.herzschlag()
	Herz.schlag()
	Hud.herzschlag()
end
function tu.schuetteln(d)
	schuettelRichtung = d.r * 17 * d.s
	Hud.banner("schuettelt")
	-- Kippt schon in der Warnung leicht an, dann richtig
	local seite = if d.r.Z > 0 then 1 else -1
	Kamera.neige(seite * 3)
	Kamera.wackle(0.5)
	task.delay(d.w, function()
		Kamera.neige(seite * 11 * d.s)
		Kamera.wackle(1.2)
		Ton.spiele("knall", 0.7)
	end)
end
function tu.windWarnung(d)
	Effekte.wind(1, d.r)
	Ton.spiele("stoss", 0.6)
end
function tu.gabelung(d)
	Gabelung.zeige(d.a, d.b, d.bis)
	Hud.banner("gabelung")
	Ton.spiele("rettung")
end
function tu.gewaehlt(d)
	Gabelung.weg()
	Hud.banner(d.situation)
	Ton.spiele("geladen")
	Stimmung.blitz(0.15)
end
function tu.banner(d)
	Hud.banner(d.t, d.w, d.gross)
	if d.gross then
		Kamera.wackle(0.9)
		Ton.spiele("knall", 0.6)
	end
end
function tu.koenigWeg()
	Stimmung.blitz(0.35)
	Kamera.wackle(1.5)
end
function tu.wurf()
	Ton.spiele("stoss", 0.5)
end
function tu.rueckwurf(d)
	-- Der Fels fliegt sichtbar zu ihm zurueck
	Effekte.felsfall(Gegner.hand(), 0.8, d.p)
	task.delay(0.8, function()
		Effekte.explosion(Gegner.hand(), 18)
		Stimmung.blitz(0.2)
		Kamera.wackle(0.8)
	end)
end
function tu.gerettet(d)
	Ton.spiele("rettung")
	if d.von == ich.UserId then
		Stimmung.blitz(0.08)
	end
end
function tu.gefallen(d)
	if d.u == ich.UserId then
		Kamera.wackle(1)
	end
end
function tu.geschubst() end
function tu.ende(d)
	Hud.ende(d)
	if d.gewonnen then
		Ton.spiele("sieg")
		Stimmung.blitz(0.3)
	end
end

(netz:WaitForChild("Ereignis") :: RemoteEvent).OnClientEvent:Connect(function(name: string, daten: any)
	local f = tu[name]
	if f then
		f(daten)
	end
end);
(netz:WaitForChild("Lage") :: UnreliableRemoteEvent).OnClientEvent:Connect(Wesenbild.paket)

-- Knopf -----------------------------------------------------------------------
local modus = "tritt"
local warVoll = false

-- Naechster haengender Mitspieler in Reichweite
local function haengender(): Player?
	local w = Schub.figur()
	if not w then
		return nil
	end
	for _, sp in Players:GetPlayers() do
		if sp ~= ich and sp:GetAttribute("Zustand") == "haengt" then
			local kante = sp:GetAttribute("Kante")
			if typeof(kante) == "Vector3" and (kante - w.Position).Magnitude <= Konfig.RETTUNG_REICHWEITE then
				return sp
			end
		end
	end
	return nil
end

Eingabe.beiDruck = function()
	warVoll = false
	if modus == "tritt" then
		Figuren.laedt(ich.UserId, true)
	else
		Ton.spiele("klick")
	end
end

Eingabe.beiLos = function(ladung: number, richtung: Vector3)
	Figuren.laedt(ich.UserId, false)
	if modus ~= "tritt" then
		return
	end
	-- Sofort reagieren, das Ergebnis kommt vom Server nach
	Figuren.tritt(ich.UserId, Treffer.istVoll(ladung))
	Ton.spiele("tritt", if Treffer.istVoll(ladung) then 0.8 else 1)
	local w = Schub.figur()
	if w and not w.Anchored then
		w.CFrame = CFrame.lookAt(w.Position, w.Position + richtung)
	end
end

local function knopfSchritt()
	local jetzt = Workspace:GetServerTimeNow()
	local zustand = ich:GetAttribute("Zustand")
	local anderer = haengender()
	if zustand == "haengt" then
		modus = "klettern"
	elseif wert("Schuettelt", false) then
		modus = "festhalten"
	elseif anderer then
		modus = "retten"
	else
		modus = "tritt"
	end
	local ladung = if modus == "tritt" then Eingabe.ladung() else 0
	if ladung >= Konfig.VOLL_AB and not warVoll then
		warVoll = true
		Ton.spiele("geladen")
	end
	Hud.knopf({ ladung = ladung, gedrueckt = Eingabe.gedrueckt ~= nil, modus = modus })

	local wer = if zustand == "haengt" then ich else anderer
	if wer then
		local bis = wer:GetAttribute("HaengtBis")
		local rest = (if type(bis) == "number" then bis else jetzt) - jetzt
		local titel
		if wer == ich then
			titel = Texte.hole(if #Players:GetPlayers() > 1 then "haengst" else "haengstSolo")
		else
			titel = Texte.hole("hochziehen")
		end
		Hud.rettung(true, titel, rest, Konfig.KANTE_ZEIT, wer:GetAttribute("Hoch") :: number?)
	else
		Hud.rettung(false)
	end
end

-- Jedes Bild ------------------------------------------------------------------
RunService.PreRender:Connect(function(dt: number)
	dt = math.min(dt, 0.1)
	local phase: string = wert("Phase", "warten")
	local tempo = if phase == "warten" then 0 elseif phase == "boss" then 0.5 else 1
	Landschaft.schritt(dt, Konfig.LAND_STUDS_PRO_SEKUNDE * tempo)
	-- Schrittfrequenz passt zum Bodentempo, sonst rutschen die Fuesse
	for _, bein in skarn:bewege(CFrame.identity, dt, 1.6 * tempo, false) do
		local b = TitanBau.BEINE[bein]
		Landschaft.welle(b + Vector3.new(4, 0, 0))
		Kamera.wackle(0.3)
		Ton.spiele("schritt")
	end
	Gegner.schritt(dt)
	Wesenbild.schritt(dt)
	Herz.schritt(dt)
	Bau.abschicken()
	Flug.schritt(dt)
	Effekte.schritt(dt)
	Effekte.wind(dt, wert("Wind", Vector3.zero))
	Stimmung.schritt(dt)
	Gabelung.schritt()
	knopfSchritt()
	Hud.schritt(dt, Workspace:GetServerTimeNow())
end)
