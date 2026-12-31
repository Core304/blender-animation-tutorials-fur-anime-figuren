--!strict
-- Der eine Knopf. Der Client schickt nur "gedrueckt" und "losgelassen in Richtung X".
-- Was getroffen wird und wie weit es fliegt, entscheidet allein der Server.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Geteilt = ReplicatedStorage.Titanback
local Konfig = require(Geteilt.Konfig)
local Treffer = require(Geteilt.Treffer)
local Wesen = require(Geteilt.Wesen)
local Lage = require(script.Parent.Lage)
local SpielerDienst = require(script.Parent.SpielerDienst)
local WesenDienst = require(script.Parent.WesenDienst)

local Z = Wesen.zustand
local TrittDienst = {}

type Flug = { id: number, w: number, v: number } -- Wesen, Weite in Metern, Verzoegerung

function TrittDienst.ab(st: SpielerDienst.Stand)
	if st.zustand == "haengt" then
		SpielerDienst.tippeHoch(st)
	elseif st.zustand == "frei" then
		st.gedrueckt = Lage.jetzt()
		st.verbraucht = Lage.schuettelt
	end
end

function TrittDienst.auf(st: SpielerDienst.Stand, rohRichtung: unknown, rohZeit: unknown)
	local seit = st.gedrueckt
	st.gedrueckt = nil
	if not seit or st.zustand ~= "frei" or st.verbraucht or Lage.schuettelt then
		return
	end
	if typeof(rohRichtung) ~= "Vector3" or type(rohZeit) ~= "number" or rohZeit ~= rohZeit then
		return
	end
	local richtung = Treffer.richtung(rohRichtung)
	local wurzel = SpielerDienst.wurzel(st.spieler)
	if not richtung or not wurzel then
		return
	end
	local jetzt = Lage.jetzt()
	if jetzt - st.letzterTritt < Konfig.TRITT_PAUSE then
		return
	end
	st.letzterTritt = jetzt
	st.tritte += 1

	-- 0.06 s Nachsicht fuer schwankende Laufzeit
	local dauer = jetzt - seit
	local ladung = Treffer.ladung(if dauer > Konfig.TIPP_GRENZE then dauer + 0.06 else dauer, Lage.mods.ladeZeit)
	local voll = Treffer.istVoll(ladung)
	local titan = voll and Lage.wut >= Konfig.WUT_VOLL
	local echo = Lage.mods.echoJeder > 0 and st.tritte % Lage.mods.echoJeder == 0

	local zeit = math.clamp(rohZeit, jetzt - Konfig.RUECKSPUL_MAX, jetzt)
	local pos = wurzel.Position
	local reichweite = Konfig.TRITT_REICHWEITE * Lage.mods.reichweite * (if voll then 1.15 else 1) + 1.2
	local ziele = WesenDienst.ziele(zeit)

	local getroffen: { Treffer.Ziel }
	if titan or echo then
		getroffen = {}
		local radius = if titan then 45 else 13
		for _, z in ziele do
			local d = z.pos - pos
			if Vector3.new(d.X, 0, d.Z).Magnitude <= radius and (titan or math.abs(d.Y) < 9) then
				table.insert(getroffen, z)
			end
		end
	else
		getroffen = Treffer.waehle(pos, richtung, reichweite, ziele)
		-- Tipp trifft einen, Volltritt bis zu drei
		for i = #getroffen, (if voll then 3 else 1) + 1, -1 do
			table.remove(getroffen, i)
		end
	end
	if titan then
		Lage.wut = 0
		Lage.setze("Wut", 0)
	end

	local fluege: { Flug } = {}
	local weg: { [number]: boolean } = {}
	local konter = false
	local besteWeite, summe = 0, 0
	local alle = WesenDienst.alle()
	local wuerfel = (jetzt * 7.13) % 1

	-- Wind im Ruecken traegt weiter, Gegenwind bremst
	local windBonus = 1
	if Lage.wind.Magnitude > 0 then
		windBonus = 1 + 0.6 * Lage.wind.Unit:Dot(richtung)
	end

	local function flieg(w: WesenDienst.W, bonus: number, verzug: number)
		if weg[w.id] then
			return
		end
		weg[w.id] = true
		local weite = Treffer.weite(ladung, w.art.weite, bonus * Lage.mods.weite * windBonus * Lage.meterFaktor, Lage.kombo, (wuerfel + w.id * 0.37) % 1)
		table.insert(fluege, { id = w.id, w = weite, v = verzug })
		besteWeite = math.max(besteWeite, weite)
		summe += weite
		Lage.gibWut(if titan then 0 else w.art.wut)
		if w.typ == "dieb" then
			Lage.heile(if w.beute then 5 else 3)
		end
		WesenDienst.entferne(w)
		if w.beimFlug then
			w.beimFlug(w, st)
		end
	end

	local abpraller = {}
	for _, z in getroffen do
		local w = alle[z.id]
		if not w or weg[w.id] then
			continue
		end
		if w.nurVoll and not voll then
			table.insert(abpraller, w.id)
			continue
		end
		-- Konter: genau in die Ausholbewegung getreten
		local istKonter = (w.zustand == Z.ausholen and w.typ ~= "dieb") or w.zustand == Z.sturzflug
		local wucht = if titan then 6 elseif voll then 4 else 1
		if istKonter then
			konter = true
			wucht *= if w.typ == "koenig" then 1.5 else 3
		end
		local flugRichtung = richtung
		if not WesenDienst.treffe(w, wucht, flugRichtung) then
			table.insert(abpraller, w.id)
			continue
		end
		flieg(w, if istKonter then Lage.mods.konter else 1, 0)

		-- Bowling: was fliegt, reisst andere mit
		local kegel = w.typ == "fels" or w.typ == "koenig"
		local laenge = if kegel then 46 elseif voll then 26 else 13
		local breite = (if kegel then 4.5 else 2.2) * Lage.mods.kettenBreite
		local bahn = Treffer.kette(w.pos, richtung, laenge, breite, WesenDienst.ziele())
		if w.typ == "zuender" then
			local ort = if bahn[1] then bahn[1].pos else w.pos + richtung * 24
			for _, o in WesenDienst.explosion(Vector3.new(ort.X, w.pos.Y, ort.Z), 14 * Lage.mods.kettenBreite, 0, true) do
				flieg(o, 1.2, 0.25)
			end
		else
			for _, k in bahn do
				local o = alle[k.id]
				if o and not o.art.fest and (o.typ ~= "brocken" or kegel) then
					flieg(o, 0.8, (k.pos - w.pos).Magnitude / 110)
				end
			end
		end
	end

	if #fluege > 0 then
		Lage.zaehleKombo(#fluege)
		Lage.meter += summe
		Lage.setze("Meter", Lage.meter)
		if besteWeite > Lage.weitester then
			Lage.weitester = besteWeite
			Lage.weitesterVon = st.spieler.DisplayName
		end
		SpielerDienst.zaehle(st, besteWeite)
	elseif #abpraller > 0 then
		Lage.gibWut(1)
	end
	Lage.sende("tritt", {
		u = st.spieler.UserId,
		p = pos,
		r = richtung,
		l = ladung,
		f = fluege,
		a = abpraller,
		k = konter,
		t = titan,
		e = echo,
	})
end

function TrittDienst.starte()
	local eingabe = ReplicatedStorage:WaitForChild("TitanbackNetz"):WaitForChild("Eingabe") :: RemoteEvent
	eingabe.OnServerEvent:Connect(function(spieler: Player, was: unknown, richtung: unknown, zeit: unknown)
		local st = SpielerDienst.stand(spieler)
		if not st or not SpielerDienst.darfSenden(st) then
			return
		end
		if was == "ab" then
			TrittDienst.ab(st)
		elseif was == "auf" then
			TrittDienst.auf(st, richtung, zeit)
		end
	end)
end

return TrittDienst
