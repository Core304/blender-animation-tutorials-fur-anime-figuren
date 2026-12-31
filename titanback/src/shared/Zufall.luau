--!strict
-- Kleiner Zufallsgenerator mit festem Startwert: gleiche Saat = gleiche Fahrt. Gut fuer Tests.
local Zufall = {}
Zufall.__index = Zufall

export type Zufall = typeof(setmetatable({} :: { s: number }, Zufall))

function Zufall.neu(saat: number): Zufall
	local s = bit32.band(math.floor(saat), 0x7fffffff)
	return setmetatable({ s = if s == 0 then 1 else s }, Zufall)
end

-- 0 <= x < 1
function Zufall.zahl(self: Zufall): number
	local s = self.s
	s = bit32.bxor(s, bit32.lshift(s, 13))
	s = bit32.bxor(s, bit32.rshift(s, 17))
	s = bit32.bxor(s, bit32.lshift(s, 5))
	self.s = s
	return s / 4294967296
end

function Zufall.von(self: Zufall, a: number, b: number): number
	return a + (b - a) * self:zahl()
end

function Zufall.ganz(self: Zufall, a: number, b: number): number
	return a + math.floor(self:zahl() * (b - a + 1))
end

function Zufall.aus<T>(self: Zufall, liste: { T }): T
	return liste[self:ganz(1, #liste)]
end

function Zufall.mische<T>(self: Zufall, liste: { T }): { T }
	local l = table.clone(liste)
	for i = #l, 2, -1 do
		local j = self:ganz(1, i)
		l[i], l[j] = l[j], l[i]
	end
	return l
end

return Zufall
