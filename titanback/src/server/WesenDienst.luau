--!strict
-- Monster sind auf dem Server nur Zahlen, keine Modelle. Das spart Physik und Netz.
-- Der Client baut die Koerper und bewegt sie weich zwischen den Paketen.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Geteilt = ReplicatedStorage.Titanback
local Konfig = require(Geteilt.Konfig)
local Paket = require(Geteilt.Paket)
local Treffer = require(Geteilt.Treffer)
local Wesen = require(Geteilt.Wesen)
local Zufall = require(Geteilt.Zufall)
local Lage = require(script.Parent.Lage)
local SpielerDienst = require(script.Parent.SpielerDienst)
local Spielfeld = require(script.Parent.Spielfeld)

local lageKanal = ReplicatedStorage:WaitForChild("TitanbackNetz"):WaitForChild("Lage") :: UnreliableRemoteEvent
local Z = Wesen.zustand
local TAU = 2 * math.pi

export type W = {
	id: number,
	typ: string,
	art: Wesen.Art,
	pos: Vector3,
	gier: number,
	zustand: number,
	seit: number, -- Zeit im aktuellen Zustand
	feld: string,
	weg: { Vector3 }?,
	wegNr: number,
	leben: number, -- Rest-Panzer
	lebenMax: number,
	will: string,
	willBis: number,
	ziel: Vector3,
	zielStand: SpielerDienst.Stand?,
	ruck: Vector3, -- abklingender Rueckstoss
	ablauf: number, -- Zeit bis zum Ablaufen (Fels, Lunte), sonst unendlich
	beute: boolean,
	verlauf: { { t: number, pos: Vector3 } },
	beimFlug: ((W, SpielerDienst.Stand?) -> ())?,
	beimAblauf: ((W) -> ())?,
	-- true = dieser Treffer zaehlt nur bei Volltritt
	nurVoll: boolean,
}

type Freie = { { st: SpielerDienst.Stand, pos: Vector3 } }

local WesenDienst = {}
local alle: { [number]: W } = {}
local anzahl = 0
local naechsteId = 0
local zufall = Zufall.neu(os.time())

local function flach(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

local function wechsel(w: W, zustand: number)
	w.zustand = zustand
	w.seit = 0
end

function WesenDienst.erzeuge(typ: string, wo: string | Vector3, feld: string?): W?
	if anzahl >= Konfig.MAX_WESEN then
		return nil
	end
	local art = Wesen.arten[typ]
	repeat
		naechsteId = naechsteId % 65535 + 1
	until not alle[naechsteId]

	local weg: { Vector3 }? = nil
	local pos: Vector3
	if typeof(wo) == "Vector3" then
		pos = wo
	elseif typ == "flatterer" then
		local w = zufall:von(0, TAU)
		pos = Vector3.new(10 + math.cos(w) * 80, Konfig.DECK_Y + 26, math.sin(w) * 70)
	else
		weg = zufall:aus(Spielfeld.wege[wo :: string])
		pos = (weg :: { Vector3 })[1]
	end

	local w: W = {
		id = naechsteId,
		typ = typ,
		art = art,
		pos = pos,
		gier = zufall:von(0, TAU),
		zustand = if typ == "flatterer" then Z.kreisen elseif weg then Z.klettern elseif art.tempo == 0 then Z.ruhen else Z.laufen,
		seit = 0,
		feld = feld or "skarn",
		weg = weg,
		wegNr = 2,
		leben = art.panzer,
		lebenMax = art.panzer,
		will = "",
		willBis = 0,
		ziel = Spielfeld.HERZ,
		zielStand = nil,
		ruck = Vector3.zero,
		ablauf = math.huge,
		beute = false,
		verlauf = {},
		beimFlug = nil,
		beimAblauf = nil,
		nurVoll = typ == "fels",
	}
	alle[w.id] = w
	anzahl += 1
	return w
end

function WesenDienst.entferne(w: W)
	if alle[w.id] == w then
		alle[w.id] = nil
		anzahl -= 1
	end
end

function WesenDienst.leeren()
	table.clear(alle)
	anzahl = 0
	Lage.sende("leer")
end

-- Nur Gegner, die Druck machen (keine Felsen, keine Glutherzen)
function WesenDienst.lebende(): number
	local n = 0
	for _, w in alle do
		if not w.art.fest or w.typ == "koenig" then
			n += 1
		end
	end
	return n
end

function WesenDienst.alle(): { [number]: W }
	return alle
end

function WesenDienst.gibtEs(typ: string): boolean
	for _, w in alle do
		if w.typ == typ then
			return true
		end
	end
	return false
end

-- Position, die der Spieler zur Zeit t auf dem Schirm hatte
local function frueher(w: W, t: number): Vector3
	local v = w.verlauf
	for i = #v, 2, -1 do
		local a, b = v[i - 1], v[i]
		if a.t <= t then
			local anteil = math.clamp((t - a.t) / math.max(1e-3, b.t - a.t), 0, 1)
			return a.pos:Lerp(b.pos, anteil)
		end
	end
	return if v[1] then v[1].pos else w.pos
end

function WesenDienst.ziele(zeit: number?): { Treffer.Ziel }
	local liste = {}
	for id, w in alle do
		-- Schwebende Flatterer sind ausser Reichweite, die Hoehe regelt das von allein
		local p = if zeit then frueher(w, zeit) else w.pos
		table.insert(liste, { id = id, pos = p + Vector3.new(0, w.art.radius, 0), radius = w.art.radius })
	end
	return liste
end

-- Tritt trifft ein Wesen. Rueckgabe: fliegt es weg?
function WesenDienst.treffe(w: W, wucht: number, richtung: Vector3): boolean
	if w.zustand == Z.erschoepft then
		wucht *= 2
	end
	w.leben -= wucht
	if w.leben <= 0.01 then
		return true
	end
	if not w.art.fest then
		w.ruck = richtung * 26
		wechsel(w, Z.betaeubt)
	elseif w.typ == "koenig" and w.zustand ~= Z.erschoepft and w.zustand ~= Z.rammen then
		w.ruck = richtung * 10
	end
	return false
end

-- Explosion: wirft Monster und schubst Spieler
function WesenDienst.explosion(pos: Vector3, radius: number, kraft: number, vonTeam: boolean): { W }
	local opfer = {}
	for _, w in alle do
		if flach(w.pos - pos).Magnitude <= radius + w.art.radius and math.abs(w.pos.Y - pos.Y) < 14 and w.typ ~= "glutherz" and w.typ ~= "fels" then
			if w.typ == "koenig" then
				w.leben -= 3
				if w.leben > 0 then
					continue
				end
			end
			table.insert(opfer, w)
		end
	end
	if not vonTeam then
		SpielerDienst.druckwelle(pos, radius, kraft)
	end
	Lage.sende("explosion", { p = pos, r = radius })
	return opfer
end

local function kreis(pos: Vector3, radius: number, dauer: number)
	Lage.sende("kreis", { p = pos, r = radius, d = dauer })
end
WesenDienst.kreis = kreis

local function gehe(w: W, ziel: Vector3, tempo: number, dt: number)
	local d = flach(ziel - w.pos)
	local schritt = Vector3.zero
	if d.Magnitude > 0.2 then
		schritt = d.Unit * math.min(tempo * dt, d.Magnitude)
		w.gier = math.atan2(-d.X, -d.Z) % TAU
	end
	-- Abstand zu Nachbarn halten, sonst stehen alle in einem Punkt
	local weg = Vector3.zero
	for _, o in alle do
		if o ~= w and o.feld == w.feld and o.zustand ~= Z.klettern then
			local n = flach(w.pos - o.pos)
			local soll = w.art.radius + o.art.radius
			if n.Magnitude < soll and n.Magnitude > 0.05 then
				weg += n.Unit * (soll - n.Magnitude)
			end
		end
	end
	if not w.art.fest then
		schritt += weg * math.min(1, dt * 5)
	end
	w.pos += schritt
	if w.feld == "skarn" then
		local h = flach(w.pos - Spielfeld.HERZ)
		local soll = Spielfeld.HERZ_RADIUS + w.art.radius * 0.6
		if h.Magnitude < soll then
			w.pos = Spielfeld.HERZ + (if h.Magnitude > 0.1 then h.Unit else Vector3.xAxis) * soll
		end
	end
	w.pos = Spielfeld.klemme(Spielfeld.felder[w.feld], w.pos)
end

local function naechsterSpieler(w: W, freie: Freie): (SpielerDienst.Stand?, Vector3?, number)
	local bester, pos, abstand = nil, nil, math.huge
	for _, f in freie do
		if Spielfeld.istIn(Spielfeld.decks[w.feld], f.pos) then
			local d = flach(f.pos - w.pos).Magnitude
			if d < abstand then
				bester, pos, abstand = f.st, f.pos, d
			end
		end
	end
	return bester, pos, abstand
end

local function kletterSchritt(w: W, dt: number)
	local weg = w.weg :: { Vector3 }
	local rest = w.art.klettern * dt
	while rest > 0 do
		local z = weg[w.wegNr]
		if not z then
			w.weg = nil
			-- Ueber die Bruecke gekommen: gehoert jetzt zu unserem Deck
			w.feld = if w.pos.Z < 40 then "skarn" else "feind"
			w.pos = Vector3.new(w.pos.X, Konfig.DECK_Y, w.pos.Z)
			wechsel(w, if w.typ == "zuender" then Z.scharf else Z.laufen)
			if w.typ == "zuender" then
				w.ablauf = 7
			end
			return
		end
		local d = z - w.pos
		if flach(d).Magnitude > 0.1 then
			w.gier = math.atan2(-d.X, -d.Z) % TAU
		end
		if d.Magnitude <= rest then
			rest -= d.Magnitude
			w.pos = z
			w.wegNr += 1
		else
			w.pos += d.Unit * rest
			rest = 0
		end
	end
end

local function nahkampf(w: W, dt: number, freie: Freie)
	local art = w.art
	local schwer = w.typ == "brocken"
	local jetzt = Lage.jetzt()
	if jetzt > w.willBis then
		w.will = if w.feld == "feind" or zufall:zahl() < (if schwer then 0.35 else 0.55) then "spieler" else "herz"
		w.willBis = jetzt + zufall:von(3, 6)
	end
	local st, sp, abstand = naechsterSpieler(w, freie)

	if w.zustand == Z.laufen then
		-- Wer direkt danebensteht, lenkt jeden ab
		if st and sp and (w.will == "spieler" or abstand < 6 or w.feld == "feind") then
			gehe(w, sp, art.tempo, dt)
			if abstand < art.radius + 3.4 and w.seit > 0.5 then
				w.zielStand, w.ziel = st, sp
				wechsel(w, Z.ausholen)
				if schwer then
					kreis(w.pos, 11, 0.95)
				end
			end
		elseif w.feld == "skarn" then
			gehe(w, Spielfeld.HERZ, art.tempo, dt)
			if flach(w.pos - Spielfeld.HERZ).Magnitude < Spielfeld.HERZ_RADIUS + art.radius + 1 and w.seit > 0.6 then
				w.zielStand = nil
				w.ziel = Spielfeld.HERZ
				wechsel(w, Z.ausholen)
			end
		end
	elseif w.zustand == Z.ausholen then
		local dauer = if schwer then 0.95 else 0.6
		if w.seit >= dauer then
			if schwer then
				SpielerDienst.druckwelle(w.pos, 11, art.stoss)
				Lage.sende("stampfer", { p = w.pos, r = 11 })
			elseif w.zielStand then
				local r = SpielerDienst.wurzel(w.zielStand.spieler)
				if r then
					local d = flach(r.Position - w.pos)
					if d.Magnitude < art.radius + 4.6 and math.abs(r.Position.Y - w.pos.Y) < 7 and d.Magnitude > 0.05 then
						SpielerDienst.stosse(w.zielStand, d.Unit, art.stoss)
					end
				end
			end
			if not w.zielStand and flach(w.pos - Spielfeld.HERZ).Magnitude < 14 and w.feld == "skarn" then
				Lage.schaden(art.herz)
				Lage.sende("herzschlag")
			end
			wechsel(w, Z.laufen)
			w.seit = -0.7 -- Pause nach dem Schlag, Fenster fuer den Tritt
		end
	end
end

local function flatterer(w: W, dt: number, freie: Freie)
	local mitte = Vector3.new(12, 0, if w.feld == "feind" then 66 else 0)
	if w.zustand == Z.kreisen then
		local v = flach(w.pos) - mitte
		local winkel = math.atan2(v.Z, v.X) + dt * 0.55
		local r = math.max(26, v.Magnitude - 16 * dt)
		local ziel = mitte + Vector3.new(math.cos(winkel) * r, Konfig.DECK_Y + 15 + math.sin(w.seit * 2 + w.id) * 2, math.sin(winkel) * r)
		local d = ziel - w.pos
		w.gier = math.atan2(-d.X, -d.Z) % TAU
		w.pos = ziel
		if r < 34 and w.seit > 3 + w.id % 3 then
			local st, sp = naechsterSpieler(w, freie)
			if st and sp then
				w.zielStand = st
				w.ziel = Vector3.new(sp.X, Konfig.DECK_Y, sp.Z)
				kreis(w.ziel, 5, 0.9)
				wechsel(w, Z.ausholen)
			end
		end
	elseif w.zustand == Z.ausholen then
		local d = w.ziel - w.pos
		w.gier = math.atan2(-d.X, -d.Z) % TAU
		if w.seit > 0.55 then
			wechsel(w, Z.sturzflug)
		end
	elseif w.zustand == Z.sturzflug then
		local d = w.ziel - w.pos
		local s = 62 * dt
		if d.Magnitude <= s then
			w.pos = Spielfeld.klemme(Spielfeld.felder[w.feld], w.ziel)
			SpielerDienst.druckwelle(w.pos, 5, w.art.stoss)
			Lage.sende("stampfer", { p = w.pos, r = 5 })
			wechsel(w, Z.betaeubt) -- steckt fest: jetzt treten
		else
			w.pos += d.Unit * s
		end
	end
end

local function zuender(w: W, dt: number, freie: Freie)
	local st, sp, abstand = naechsterSpieler(w, freie)
	if w.zustand ~= Z.scharf then
		return
	end
	-- laeuft zum Herz, aber jagt Spieler, die ihm nahe kommen
	local ziel = if st and sp and (abstand < 12 or w.feld == "feind") then sp else Spielfeld.HERZ
	gehe(w, ziel, w.art.tempo, dt)
	local amHerz = w.feld == "skarn" and flach(w.pos - Spielfeld.HERZ).Magnitude < 9
	if (amHerz or abstand < 5) and w.ablauf > 1.3 then
		w.ablauf = 1.3
		kreis(w.pos, 11, 1.3)
	end
end

local function dieb(w: W, dt: number)
	if w.zustand == Z.laufen then
		gehe(w, Spielfeld.HERZ, w.art.tempo, dt)
		if flach(w.pos - Spielfeld.HERZ).Magnitude < 9 then
			wechsel(w, Z.ausholen)
		end
	elseif w.zustand == Z.ausholen and w.seit > 1.4 then
		w.beute = true
		Lage.sende("geklaut", { id = w.id })
		local rand = Spielfeld.felder.skarn
		w.ziel = Vector3.new(zufall:von(6, 34), 0, if zufall:zahl() < 0.5 then rand.z0 else rand.z1)
		wechsel(w, Z.fliehen)
	elseif w.zustand == Z.fliehen then
		gehe(w, w.ziel, w.art.tempo * 0.85, dt)
		if flach(w.ziel - w.pos).Magnitude < 1.5 then
			if w.beute then
				Lage.schaden(4)
			end
			WesenDienst.entferne(w)
			Lage.sende("weg", { id = w.id, grund = "flucht" })
		end
	end
end

local function koenig(w: W, dt: number, freie: Freie)
	local feld = Spielfeld.felder[w.feld]
	if w.zustand == Z.laufen then
		local st, sp = naechsterSpieler(w, freie)
		gehe(w, sp or Spielfeld.HERZ, w.art.tempo, dt)
		if w.seit > 1.6 then
			w.zielStand = st
			local p = sp or Spielfeld.HERZ
			local r = Treffer.richtung(p - w.pos) or Vector3.xAxis
			w.ziel = r
			w.gier = math.atan2(-r.X, -r.Z) % TAU
			Lage.sende("bahn", { p = w.pos, r = r, d = 1, b = 11 })
			wechsel(w, Z.ausholen)
		end
	elseif w.zustand == Z.ausholen then
		if w.seit > 1 then
			wechsel(w, Z.rammen)
		end
	elseif w.zustand == Z.rammen then
		local neu = w.pos + w.ziel * 58 * dt
		local halt = Spielfeld.klemme(feld, neu)
		w.pos = halt
		for _, f in freie do
			local d = flach(f.pos - w.pos)
			if d.Magnitude < 7 and f.pos.Y < Konfig.DECK_Y + 10 then
				-- schraeg nach vorn aus der Bahn
				local seite = Vector3.new(-w.ziel.Z, 0, w.ziel.X)
				if d:Dot(seite) < 0 then
					seite = -seite
				end
				SpielerDienst.stosse(f.st, (w.ziel + seite * 0.7).Unit, w.art.stoss)
			end
		end
		local h = flach(w.pos - Spielfeld.HERZ)
		if h.Magnitude < Spielfeld.HERZ_RADIUS + 5 then
			Lage.schaden(w.art.herz)
			Lage.sende("herzschlag")
			w.pos = Spielfeld.HERZ + (if h.Magnitude > 0.1 then h.Unit else Vector3.xAxis) * (Spielfeld.HERZ_RADIUS + 6)
			wechsel(w, Z.erschoepft)
		elseif (halt - neu).Magnitude > 0.05 or w.seit > 1.6 then
			Lage.sende("stampfer", { p = w.pos, r = 9 })
			wechsel(w, Z.erschoepft)
		end
	elseif w.zustand == Z.erschoepft then
		if w.seit > 2.8 then
			wechsel(w, Z.laufen)
			-- je schwaecher, desto schneller kommt der naechste Angriff
			w.seit = 1.2 * (1 - w.leben / w.lebenMax)
		end
	end
end

-- Waagrechter Rueckstoss, Wind und Schuetteln
local schub = Vector3.zero
function WesenDienst.setzeSchub(v: Vector3)
	schub = v
end

-- Beim Schuetteln verlieren Kletterer den Halt
function WesenDienst.abschuetteln(anteil: number)
	for _, w in alle do
		if w.zustand == Z.klettern and w.typ ~= "koenig" and zufall:zahl() < anteil then
			WesenDienst.entferne(w)
			Lage.sende("weg", { id = w.id, grund = "sturz" })
		end
	end
end

function WesenDienst.alleFliehen()
	for _, w in alle do
		if w.typ == "koenig" or w.typ == "glutherz" then
			continue
		end
		WesenDienst.entferne(w)
		Lage.sende("weg", { id = w.id, grund = "flucht" })
	end
end

function WesenDienst.schritt(dt: number)
	local freie = SpielerDienst.freie()
	for _, w in alle do
		w.seit += dt
		w.ablauf -= dt
		if w.ablauf <= 0 then
			WesenDienst.entferne(w)
			Lage.sende("weg", { id = w.id, grund = if w.typ == "zuender" then "explosion" else "zerfall" })
			if w.beimAblauf then
				w.beimAblauf(w)
			elseif w.typ == "zuender" then
				for _, o in WesenDienst.explosion(w.pos, 11, w.art.stoss, false) do
					-- auch die eigenen Leute fliegen, aber ohne Punkte
					WesenDienst.entferne(o)
					Lage.sende("weg", { id = o.id, grund = "sturz" })
				end
				if w.feld == "skarn" and flach(w.pos - Spielfeld.HERZ).Magnitude < 16 then
					Lage.schaden(w.art.herz)
					Lage.sende("herzschlag")
				end
			end
			continue
		end

		if w.zustand == Z.klettern then
			kletterSchritt(w, dt)
			continue
		end

		if w.ruck.Magnitude > 0.5 then
			w.pos += w.ruck * dt
			w.ruck *= math.max(0, 1 - dt * 6)
		end
		if schub.Magnitude > 0 and not w.art.fest and w.zustand ~= Z.kreisen then
			local neu = w.pos + schub * dt
			if schub.Magnitude > 12 and not Spielfeld.istIn(Spielfeld.felder[w.feld], neu) then
				WesenDienst.entferne(w)
				Lage.sende("weg", { id = w.id, grund = "sturz" })
				continue
			end
			w.pos = neu
		end
		if w.zustand ~= Z.kreisen and w.zustand ~= Z.sturzflug and w.zustand ~= Z.ausholen then
			w.pos = Spielfeld.klemme(Spielfeld.felder[w.feld], w.pos)
		end

		if w.zustand == Z.betaeubt then
			if w.seit > (if w.typ == "flatterer" then 2.2 else 0.55) then
				if w.typ == "flatterer" then
					wechsel(w, Z.kreisen)
				else
					wechsel(w, if w.typ == "zuender" then Z.scharf else Z.laufen)
				end
			end
		elseif w.typ == "flatterer" then
			flatterer(w, dt, freie)
		elseif w.typ == "zuender" then
			zuender(w, dt, freie)
		elseif w.typ == "dieb" then
			dieb(w, dt)
		elseif w.typ == "koenig" then
			koenig(w, dt, freie)
		elseif w.art.tempo > 0 then
			nahkampf(w, dt, freie)
		end
	end
end

function WesenDienst.sende()
	local jetzt = Lage.jetzt()
	local bilder = {}
	for _, w in alle do
		table.insert(w.verlauf, { t = jetzt, pos = w.pos })
		if #w.verlauf > 8 then
			table.remove(w.verlauf, 1)
		end
		table.insert(bilder, {
			id = w.id,
			nr = w.art.nr,
			zustand = w.zustand,
			pos = w.pos,
			gier = w.gier,
			panzer = math.clamp(w.leben / w.lebenMax, 0, 1),
		})
	end
	lageKanal:FireAllClients(Paket.packe(jetzt, bilder))
end

return WesenDienst
