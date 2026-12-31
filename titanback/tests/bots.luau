-- Bots spielen ueber dieselben Remotes wie echte Spieler. "koennen" geht von 0 bis 1.
local roblox = require("@lune/roblox")
local Vector3, CFrame = roblox.Vector3, roblox.CFrame
local Bots = {}

function Bots.neu(U, name, id, koennen)
	local p, hrp = U.spieler(name, id)
	local b = { p = p, hrp = hrp, k = koennen, v = Vector3.zero, vy = 0, naechste = 0, gedrueckt = nil, halten = 0, statistik = { stoss = 0, haengt = 0, gefallen = 0 }, meiden = {} }
	return b
end

function Bots.sende(U, b, ...)
	local r = U.game:GetService("ReplicatedStorage").TitanbackNetz.Eingabe
	U.signal(r, "OnServerEvent"):feuere(b.p, ...)
end

-- ein Schritt eines Bots; "S" sind die Servermodule
function Bots.schritt(U, S, b, dt)
	local hrp = b.hrp
	local zustand = b.p:GetAttribute("Zustand")
	local jetzt = U.zeit
	if zustand == "haengt" then
		b.v, b.vy = Vector3.zero, 0
		if jetzt > b.naechste then
			b.naechste = jetzt + 0.42 - 0.2 * b.k
			Bots.sende(U, b, "ab")
			Bots.sende(U, b, "auf", Vector3.xAxis, jetzt)
		end
		return
	end
	if zustand ~= "frei" then
		return
	end
	local pos = hrp.CFrame.Position
	local Feld = S.Spielfeld
	local flach = Vector3.new(pos.X, 0, pos.Z)
	local lauf = Vector3.zero

	-- Ziel suchen
	local ziel, abstand
	for _, w in S.WesenDienst.alle() do
		local d = Vector3.new(w.pos.X, 0, w.pos.Z) - flach
		local hoch = w.pos.Y - 60
		if hoch > -6 and hoch < 7 and not (w.typ == "fels" and S.Lage.km < 20) then
			local m = d.Magnitude + (if w.typ == "glutherz" then 6 else 0)
			local gleich = Feld.istIn(Feld.decks[w.feld], pos)
			if not gleich then
				m += 30
			end
			if not abstand or m < abstand then
				ziel, abstand = w, m
			end
		end
	end

	local gefahr = nil
	for i = #b.meiden, 1, -1 do
		local m = b.meiden[i]
		if m.bis < jetzt then
			table.remove(b.meiden, i)
		elseif (m.p * Vector3.new(1, 0, 1) - flach).Magnitude < m.r + 2 then
			gefahr = m
		end
	end

	if S.Lage.schuettelt then
		if not b.haelt then
			b.haelt = math.random() < 0.35 + 0.65 * b.k and 1 or 2
		end
	else
		b.haelt = nil
	end

	local bossPhase = U.game:GetService("ReplicatedStorage").TitanbackNetz.Fahrt:GetAttribute("BossPhase")
	if gefahr then
		local d = flach - gefahr.p * Vector3.new(1, 0, 1)
		lauf = if d.Magnitude > 0.1 then d.Unit else Vector3.xAxis
	elseif bossPhase == "einsturz" and pos.Z > 24 then
		lauf = Vector3.new(if math.abs(pos.X - 26) < math.abs(pos.X - 2) then (26 - pos.X) * 0.1 else (2 - pos.X) * 0.1, 0, -1)
	elseif b.abstimmen and b.abstimmen.bis > jetzt then
		local d = Feld.PLATTEN[b.abstimmen.nr] - pos
		lauf = Vector3.new(d.X, 0, d.Z)
	elseif ziel then
		local d = Vector3.new(ziel.pos.X, 0, ziel.pos.Z) - flach
		if not Feld.istIn(Feld.decks[ziel.feld], pos) then
			-- ueber die Bruecke
			local bx = if math.abs(pos.X - 26) < math.abs(pos.X - 2) then 26 else 2
			d = if math.abs(pos.X - bx) > 3 and pos.Z < 25 then Vector3.new(bx - pos.X, 0, 20 - pos.Z) else Vector3.new(bx - pos.X, 0, if ziel.feld == "feind" then 20 else -20)
			lauf = d
		else
			lauf = if d.Magnitude > ziel.art.radius + 4 then d else Vector3.zero
		end
		-- treten
		local reich = (d.Magnitude - ziel.art.radius) < 7
		if not b.gedrueckt and reich and jetzt > b.naechste then
			b.gedrueckt = jetzt
			local braucht = ziel.leben > 1.5 or ziel.nurVoll or math.random() < 0.3
			b.halten = if braucht then 0.95 else 0.08
			Bots.sende(U, b, "ab")
		end
		if b.gedrueckt and jetzt - b.gedrueckt >= b.halten then
			b.gedrueckt = nil
			b.naechste = jetzt + 0.45 + (1 - b.k) * 0.9 * math.random()
			local fehl = (1 - b.k) * 1.3 * (math.random() - 0.5) * 2
			local r = CFrame.Angles(0, fehl, 0) * (if d.Magnitude > 0.1 then d.Unit else Vector3.xAxis)
			Bots.sende(U, b, "auf", r, jetzt - 0.1)
		end
	else
		lauf = Vector3.new(6 - pos.X, 0, -pos.Z)
	end

	-- Retten: zum naechsten Haengenden laufen und halten
	for _, o in S.SpielerDienst.alle() do
		if o.zustand == "haengt" and o.spieler ~= b.p and math.random() < 0.02 + 0.2 * b.k then
			local d = o.kante - pos
			lauf = Vector3.new(d.X, 0, d.Z)
			if d.Magnitude < 9 then
				lauf = Vector3.zero
				if not b.gedrueckt then
					b.gedrueckt = jetzt
					b.halten = 1.2
					Bots.sende(U, b, "ab")
				end
			end
		end
	end

	if lauf.Magnitude > 1 then
		lauf = lauf.Unit
	end
	local neu = pos + lauf * 16 * dt * (if b.haelt == 1 then 0 else 1)
	neu += S.Lage.wind * dt
	if b.haelt == 2 then
		neu += (b.schieb or Vector3.zero) * dt
	end
	neu += b.v * dt
	b.v *= if b.vy == 0 and neu.Y <= 63.01 then math.max(0, 1 - 8 * dt) else 1
	-- Boden
	local function traegt(p)
		for name, f in Feld.decks do
			if (name == "skarn" or Feld.feindOffen) and Feld.istIn(f, p) then
				return true
			end
		end
		return Feld.feindOffen and p.Z > 26 and p.Z < 42 and (math.abs(p.X - 2) < 4 or math.abs(p.X - 26) < 4)
	end
	local aufDeck = traegt(neu)
	-- Bots mit Verstand laufen nicht von selbst ueber die Kante
	if not aufDeck and b.v.Magnitude < 3 and b.haelt ~= 2 and pos.Y > 62.5 and traegt(pos) then
		neu = pos
		aufDeck = true
	end
	b.vy -= 150 * dt
	local y = neu.Y + b.vy * dt
	if aufDeck and y < 63 and pos.Y > 59 then
		y, b.vy = 63, 0
	end
	hrp.CFrame = CFrame.new(neu.X, y, neu.Z)
end

-- Ereignisse, auf die ein Mensch reagieren wuerde
function Bots.ereignis(U, bots, name, d)
	for _, b in bots do
		if name == "kreis" and math.random() < 0.25 + 0.7 * b.k then
			table.insert(b.meiden, { p = d.p, r = d.r, bis = U.zeit + d.d + 0.1 })
		elseif name == "bahn" and math.random() < 0.3 + 0.65 * b.k then
			table.insert(b.meiden, { p = b.hrp.CFrame.Position + (d.p - b.hrp.CFrame.Position) * 0.05, r = 12, bis = U.zeit + 1.3 })
		elseif name == "schuetteln" then
			b.schieb = d.r * 17 * d.s
		elseif name == "gabelung" then
			b.abstimmen = { nr = math.random(1, 2), bis = d.bis }
		end
	end
end

function Bots.stoss(b, d)
	b.v = d.r * d.k
	b.vy = 28
	b.statistik.stoss += 1
	b.gedrueckt = nil
end

return Bots
