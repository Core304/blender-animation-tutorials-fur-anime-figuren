--!strict
-- Spielbare Helden. Nur Aussehen, alle koennen dasselbe.
export type Held = { name: string, farbe: Color3 }

local Helden = {}

Helden.reihe = { "kai", "ruby", "taro", "mira", "nox", "arik" }
Helden.liste = {
	kai = { name = "KAI", farbe = Color3.fromRGB(122, 69, 240) },
	ruby = { name = "RUBY", farbe = Color3.fromRGB(255, 79, 159) },
	taro = { name = "TARO", farbe = Color3.fromRGB(70, 184, 74) },
	mira = { name = "MIRA", farbe = Color3.fromRGB(255, 138, 36) },
	nox = { name = "NOX", farbe = Color3.fromRGB(198, 120, 255) },
	arik = { name = "ARIK", farbe = Color3.fromRGB(255, 190, 60) },
} :: { [string]: Held }

-- Zufaelliger Held, den in dieser Runde noch niemand hat
function Helden.freier(vergeben: { [string]: boolean }): string
	local frei = {}
	for _, h in Helden.reihe do
		if not vergeben[h] then
			table.insert(frei, h)
		end
	end
	local l = if #frei > 0 then frei else Helden.reihe
	return l[math.random(1, #l)]
end

return Helden
