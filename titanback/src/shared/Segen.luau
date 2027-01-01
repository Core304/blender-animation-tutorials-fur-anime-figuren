--!strict
-- Belohnung einer Weggabelung. Gilt fuer das ganze Team und nur fuer diese Fahrt.
-- Nichts davon ist kaufbar.
export type Mods = {
	ladeZeit: number,
	kettenBreite: number,
	weite: number,
	kanteZeit: number,
	komboFenster: number,
	reichweite: number,
	echoJeder: number,
	wutTempo: number,
	konter: number,
}

local Segen = {}

function Segen.grundwerte(): Mods
	return {
		ladeZeit = 1,
		kettenBreite = 1,
		weite = 1,
		kanteZeit = 0,
		komboFenster = 0,
		reichweite = 1,
		echoJeder = 0,
		wutTempo = 1,
		konter = 1.5,
	}
end

-- Rueckgabe: sofortige Heilung fuer das Burgherz
Segen.liste = {
	donnerstiefel = function(m: Mods)
		m.ladeZeit *= 0.65
		return 0
	end,
	kettenbrecher = function(m: Mods)
		m.kettenBreite *= 1.7
		return 0
	end,
	rueckenwind = function(m: Mods)
		m.weite *= 1.3
		return 0
	end,
	eisenhand = function(m: Mods)
		m.kanteZeit += 4
		return 0
	end,
	burgwall = function(_: Mods)
		return 35
	end,
	zweiteratem = function(m: Mods)
		m.komboFenster += 2.5
		return 0
	end,
	langesbein = function(m: Mods)
		m.reichweite *= 1.25
		return 0
	end,
	echotritt = function(m: Mods)
		m.echoJeder = 5
		return 0
	end,
	titanenblut = function(m: Mods)
		m.wutTempo *= 1.5
		return 0
	end,
	meisterkonter = function(m: Mods)
		m.konter = 2.2
		return 0
	end,
} :: { [string]: (Mods) -> number }

return Segen
