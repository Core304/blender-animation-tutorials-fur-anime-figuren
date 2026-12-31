--!strict
-- Zustand jedes Spielers: frei -> haengt an der Kante -> gerettet oder gefallen.
-- Es gibt keine Lebenspunkte fuer Spieler. Man wird geschubst, nie verletzt.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Helden = require(ReplicatedStorage.Titanback.Helden)
local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Lage = require(script.Parent.Lage)
local Spielfeld = require(script.Parent.Spielfeld)

export type Stand = {
	spieler: Player,
	zustand: string,
	bis: number,
	hoch: number,
	stuerze: number,
	gedrueckt: number?, -- Serverzeit des Druecken
	verbraucht: boolean, -- dieser Druck war Rettung oder Festhalten, kein Tritt
	letzterTritt: number,
	letzterStoss: number,
	tritte: number,
	weitester: number,
	kante: Vector3,
	innen: Vector3,
	eimer: number,
	eimerZeit: number,
}

local SpielerDienst = {}
local staende: { [Player]: Stand } = {}

local function wurzel(spieler: Player): BasePart?
	local figur = spieler.Character
	local teil = figur and figur:FindFirstChild("HumanoidRootPart")
	return if teil and teil:IsA("BasePart") then teil else nil
end
SpielerDienst.wurzel = wurzel

local function setze(st: Stand, zustand: string)
	st.zustand = zustand
	st.spieler:SetAttribute("Zustand", zustand)
end

local function insDeck(st: Stand, pos: Vector3, blick: Vector3)
	local w = wurzel(st.spieler)
	if w then
		w.Anchored = false
		w.AssemblyLinearVelocity = Vector3.zero
		w.CFrame = CFrame.lookAt(pos, pos + blick)
	end
end

-- Alle Avatare auf dieselben Standardmasse bringen, sonst sitzt der Held bei grossen oder
-- schmalen Avataren schief. Kleidung und Haare bleiben, falls die Heldenmeshes nicht laden.
local MASSE: { [string]: number } = { HeightScale = 1, WidthScale = 1, DepthScale = 1, HeadScale = 1, BodyTypeScale = 0, ProportionScale = 0, Head = 0, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 }
function SpielerDienst.vereinheitliche(figur: Model)
	local mensch = figur:FindFirstChildOfClass("Humanoid")
	if not mensch or mensch.RigType ~= Enum.HumanoidRigType.R15 then
		return
	end
	local ok, grund = pcall(function()
		local d = mensch:GetAppliedDescription()
		for name, wert in MASSE do
			(d :: any)[name] = wert
		end
		mensch:ApplyDescriptionAsync(d)
	end)
	if not ok then
		warn("TITANBACK: Avatar-Masse nicht gesetzt: " .. tostring(grund))
	end
end

function SpielerDienst.dazu(spieler: Player)
	if staende[spieler] then
		return
	end
	staende[spieler] = {
		spieler = spieler,
		zustand = "frei",
		bis = 0,
		hoch = 0,
		stuerze = 0,
		gedrueckt = nil,
		verbraucht = false,
		letzterTritt = 0,
		letzterStoss = 0,
		tritte = 0,
		weitester = 0,
		kante = Vector3.zero,
		innen = Vector3.xAxis,
		eimer = 20,
		eimerZeit = 0,
	}
	spieler:SetAttribute("Zustand", "frei")
	spieler:SetAttribute("Hoch", 0)
	local vergeben = {}
	for anderer in staende do
		local h = anderer:GetAttribute("Held")
		if type(h) == "string" then
			vergeben[h] = true
		end
	end
	spieler:SetAttribute("Held", Helden.freier(vergeben))
	spieler.CharacterAppearanceLoaded:Connect(SpielerDienst.vereinheitliche)
	if spieler.Character and spieler:HasAppearanceLoaded() then
		task.spawn(SpielerDienst.vereinheitliche, spieler.Character)
	end

	local tafel = Instance.new("Folder")
	tafel.Name = "leaderstats"
	for _, name in { "Rekord", "Meter" } do
		local wert = Instance.new("IntValue")
		wert.Name = name
		wert.Parent = tafel
	end
	tafel.Parent = spieler

	spieler.CharacterAdded:Connect(function()
		local st = staende[spieler]
		if st then
			st.gedrueckt = nil
			setze(st, "frei")
		end
	end)
end

function SpielerDienst.weg(spieler: Player)
	staende[spieler] = nil
end

function SpielerDienst.stand(spieler: Player): Stand?
	return staende[spieler]
end

function SpielerDienst.alle(): { [Player]: Stand }
	return staende
end

-- Handlungsfaehige Spieler mit Position
function SpielerDienst.freie(): { { st: Stand, pos: Vector3 } }
	local liste = {}
	for spieler, st in staende do
		local w = wurzel(spieler)
		if st.zustand == "frei" and w then
			table.insert(liste, { st = st, pos = w.Position })
		end
	end
	return liste
end

function SpielerDienst.anzahl(): (number, number)
	local n, frei = 0, 0
	for _, st in staende do
		n += 1
		if st.zustand == "frei" then
			frei += 1
		end
	end
	return n, frei
end

function SpielerDienst.zaehle(st: Stand, meter: number)
	st.weitester = math.max(st.weitester, meter)
	local tafel = st.spieler:FindFirstChild("leaderstats")
	local rekord = tafel and tafel:FindFirstChild("Rekord")
	local summe = tafel and tafel:FindFirstChild("Meter")
	if rekord and rekord:IsA("IntValue") then
		rekord.Value = math.max(rekord.Value, meter)
	end
	if summe and summe:IsA("IntValue") then
		summe.Value += meter
	end
end

-- Schubs: der Client bewegt seine eigene Figur, deshalb bekommt er die Kraft geschickt
function SpielerDienst.stosse(st: Stand, richtung: Vector3, kraft: number)
	local jetzt = Lage.jetzt()
	-- Kurze Schonzeit, sonst wird man von einer Gruppe hin und her geworfen
	if st.zustand ~= "frei" or jetzt - st.letzterStoss < 1.1 then
		return
	end
	st.letzterStoss = jetzt
	st.gedrueckt = nil
	Lage.sendeAn(st.spieler, "stoss", { r = richtung, k = kraft })
	Lage.sende("geschubst", { u = st.spieler.UserId })
end

function SpielerDienst.druckwelle(mitte: Vector3, radius: number, kraft: number)
	for _, f in SpielerDienst.freie() do
		local d = f.pos - mitte
		local flach = Vector3.new(d.X, 0, d.Z)
		if flach.Magnitude <= radius and math.abs(d.Y) < 12 then
			local r = if flach.Magnitude > 0.1 then flach.Unit else Vector3.xAxis
			SpielerDienst.stosse(f.st, r, kraft)
		end
	end
end

local function haengen(st: Stand, pos: Vector3)
	local w = wurzel(st.spieler)
	if not w then
		return
	end
	st.kante, st.innen = Spielfeld.kante(pos)
	st.hoch = 0
	st.gedrueckt = nil
	st.bis = Lage.jetzt() + Konfig.KANTE_ZEIT + Lage.mods.kanteZeit
	st.spieler:SetAttribute("Hoch", 0)
	st.spieler:SetAttribute("HaengtBis", st.bis)
	st.spieler:SetAttribute("Kante", st.kante)
	local p = st.kante - st.innen * 1.6 - Vector3.new(0, 3.4, 0)
	w.AssemblyLinearVelocity = Vector3.zero
	w.Anchored = true
	w.CFrame = CFrame.lookAt(p, p + st.innen)
	setze(st, "haengt")
end

local function retten(st: Stand, retter: Player?)
	insDeck(st, st.kante + st.innen * 4 + Vector3.new(0, 3.5, 0), st.innen)
	st.letzterStoss = Lage.jetzt() -- kurz sicher
	setze(st, "frei")
	if retter then
		Lage.rettungen += 1
		Lage.gibWut(12)
	end
	Lage.sende("gerettet", { u = st.spieler.UserId, von = if retter then retter.UserId else nil })
end

-- Allein auf dem Deck: schnell tippen zieht einen selbst hoch, jedes Mal etwas zaeher
function SpielerDienst.tippeHoch(st: Stand)
	local _, frei = SpielerDienst.anzahl()
	if st.zustand ~= "haengt" then
		return
	end
	local noetig = math.min(15, 8 + st.stuerze * 2) * (if frei > 0 then 2 else 1)
	st.hoch += 1 / noetig
	st.spieler:SetAttribute("Hoch", math.min(1, st.hoch))
	if st.hoch >= 0.999 then
		st.stuerze += 1
		retten(st, nil)
	end
end

function SpielerDienst.schritt(dt: number)
	local jetzt = Lage.jetzt()
	for spieler, st in staende do
		local w = wurzel(spieler)
		if not w then
			continue
		end
		if st.zustand == "frei" then
			local p = w.Position
			if p.Y < Konfig.DECK_Y - 4 or p.Y > Konfig.DECK_Y + 160 or p.Magnitude > 400 then
				haengen(st, p)
			end
		elseif st.zustand == "haengt" then
			-- Wer in der Naehe den Knopf haelt, zieht hoch
			local retter: Player? = nil
			for _, f in SpielerDienst.freie() do
				if f.st.gedrueckt and not Lage.schuettelt and (f.pos - st.kante).Magnitude <= Konfig.RETTUNG_REICHWEITE then
					retter = f.st.spieler
					f.st.verbraucht = true
				end
			end
			if retter then
				st.hoch += dt / Konfig.RETTUNG_DAUER
				spieler:SetAttribute("Hoch", math.min(1, st.hoch))
			end
			if st.hoch >= 1 then
				retten(st, retter)
			elseif jetzt >= st.bis then
				st.stuerze += 1
				st.bis = jetzt + Konfig.RUECKKEHR_ZEIT
				w.Anchored = false
				setze(st, "gefallen")
				Lage.schaden(Konfig.STURZ_KOSTEN)
				Lage.sende("gefallen", { u = spieler.UserId })
			end
		elseif st.zustand == "gefallen" then
			if jetzt >= st.bis then
				insDeck(st, Spielfeld.START + Vector3.new(0, 22, 0), Vector3.xAxis)
				st.letzterStoss = jetzt + 0.5
				setze(st, "frei")
			elseif w.Position.Y < Konfig.DECK_Y - 90 then
				w.Anchored = true
			end
		end
	end
end

function SpielerDienst.neueFahrt()
	for _, st in staende do
		st.stuerze, st.weitester, st.tritte = 0, 0, 0
		st.gedrueckt = nil
		if st.zustand ~= "frei" then
			insDeck(st, Spielfeld.START, Vector3.xAxis)
			setze(st, "frei")
		end
	end
end

-- Rate-Grenze: 20 Eingaben auf Vorrat, 24 pro Sekunde nachgefuellt (ein Tipp sind zwei)
function SpielerDienst.darfSenden(st: Stand): boolean
	local jetzt = os.clock()
	st.eimer = math.min(20, st.eimer + (jetzt - st.eimerZeit) * 24)
	st.eimerZeit = jetzt
	if st.eimer < 1 then
		return false
	end
	st.eimer -= 1
	return true
end

function SpielerDienst.starte()
	Players.PlayerAdded:Connect(SpielerDienst.dazu)
	Players.PlayerRemoving:Connect(SpielerDienst.weg)
	for _, spieler in Players:GetPlayers() do
		SpielerDienst.dazu(spieler)
	end
end

return SpielerDienst
