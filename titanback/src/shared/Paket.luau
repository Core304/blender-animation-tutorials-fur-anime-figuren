--!strict
-- Positionen aller Wesen in einem Puffer: 8 Byte Zeit + 12 Byte je Wesen.
-- 26 Wesen = 320 Byte, weit unter der Grenze fuer UnreliableRemoteEvents.
export type Bild = { id: number, nr: number, zustand: number, pos: Vector3, gier: number, panzer: number }

local Paket = {}
local KOPF, SATZ = 8, 12
local FEIN = 64 -- 1/64 Stud, reicht bis +-512 Studs

local function kurz(n: number): number
	return math.clamp(math.floor(n * FEIN + 0.5), -32768, 32767)
end

function Paket.packe(zeit: number, liste: { Bild }): buffer
	local b = buffer.create(KOPF + #liste * SATZ)
	buffer.writef64(b, 0, zeit)
	for i, w in liste do
		local o = KOPF + (i - 1) * SATZ
		buffer.writeu16(b, o, w.id)
		buffer.writeu8(b, o + 2, w.nr * 16 + w.zustand)
		buffer.writei16(b, o + 3, kurz(w.pos.X))
		buffer.writei16(b, o + 5, kurz(w.pos.Y))
		buffer.writei16(b, o + 7, kurz(w.pos.Z))
		buffer.writeu8(b, o + 9, math.floor(w.gier / (2 * math.pi) * 256 + 0.5) % 256)
		buffer.writeu8(b, o + 10, math.clamp(math.ceil(w.panzer * 255), 0, 255))
	end
	return b
end

function Paket.lies(b: buffer): (number, { Bild })
	local zeit = buffer.readf64(b, 0)
	local liste = {}
	for i = 1, (buffer.len(b) - KOPF) // SATZ do
		local o = KOPF + (i - 1) * SATZ
		local kennung = buffer.readu8(b, o + 2)
		liste[i] = {
			id = buffer.readu16(b, o),
			nr = kennung // 16,
			zustand = kennung % 16,
			pos = Vector3.new(
				buffer.readi16(b, o + 3) / FEIN,
				buffer.readi16(b, o + 5) / FEIN,
				buffer.readi16(b, o + 7) / FEIN
			),
			gier = buffer.readu8(b, o + 9) / 256 * 2 * math.pi,
			panzer = buffer.readu8(b, o + 10) / 255,
		}
	end
	return zeit, liste
end

return Paket
