--!strict
-- Reine Trefferrechnung. Client nutzt sie zur Vorhersage, der Server zur Entscheidung.
local Konfig = require(script.Parent.Konfig)

local Treffer = {}

export type Ziel = { id: number, pos: Vector3, radius: number }

local function flach(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

function Treffer.richtung(v: Vector3): Vector3?
	local f = flach(v)
	local laenge = f.Magnitude
	-- NaN ist ungleich sich selbst; unendliche Werte fliegen ueber die Obergrenze raus
	if laenge ~= laenge or laenge < 1e-3 or laenge > 1e6 then
		return nil
	end
	return f / laenge
end

-- Ziele vor dem Spieler, naechstes zuerst
function Treffer.waehle(pos: Vector3, richtung: Vector3, reichweite: number, ziele: { Ziel }): { Ziel }
	local gefunden: { { z: Ziel, d: number } } = {}
	for _, z in ziele do
		local d = z.pos - pos
		if math.abs(d.Y) <= Konfig.TRITT_HOEHE + z.radius * 0.5 then
			local f = flach(d)
			local abstand = f.Magnitude - z.radius
			if abstand <= reichweite then
				local nah = f.Magnitude < z.radius + 1.5
				if nah or f.Unit:Dot(richtung) >= Konfig.TRITT_WINKEL then
					table.insert(gefunden, { z = z, d = abstand })
				end
			end
		end
	end
	table.sort(gefunden, function(a: { z: Ziel, d: number }, b: { z: Ziel, d: number })
		if a.d == b.d then
			return a.z.id < b.z.id
		end
		return a.d < b.d
	end)
	local ergebnis = {}
	for i, g in gefunden do
		ergebnis[i] = g.z
	end
	return ergebnis
end

-- Alles, was in der Flugbahn steht (Bowling)
function Treffer.kette(pos: Vector3, richtung: Vector3, laenge: number, breite: number, ziele: { Ziel }): { Ziel }
	local ergebnis = {}
	for _, z in ziele do
		local f = flach(z.pos - pos)
		local vor = f:Dot(richtung)
		if vor > 0 and vor <= laenge and math.abs(z.pos.Y - pos.Y) < 14 then
			local seite = (f - richtung * vor).Magnitude
			if seite <= breite + z.radius then
				table.insert(ergebnis, z)
			end
		end
	end
	return ergebnis
end

function Treffer.ladung(dauer: number, ladeFaktor: number): number
	local voll = Konfig.LADE_ZEIT * ladeFaktor
	return math.clamp((dauer - Konfig.TIPP_GRENZE) / math.max(0.05, voll - Konfig.TIPP_GRENZE), 0, 1)
end

function Treffer.istVoll(ladung: number): boolean
	return ladung >= Konfig.VOLL_AB
end

-- Flugweite in Metern: Tipp rund 60, Volltritt rund 200, mit Konter, Wind und Kombo auch 500+
function Treffer.weite(ladung: number, artFaktor: number, bonus: number, kombo: number, wuerfel: number): number
	local grund = 55 + 145 * ladung
	local komboBonus = 1 + math.min(kombo, 30) * 0.015
	return math.floor(grund * artFaktor * bonus * komboBonus * (0.9 + 0.2 * wuerfel) + 0.5)
end

return Treffer
