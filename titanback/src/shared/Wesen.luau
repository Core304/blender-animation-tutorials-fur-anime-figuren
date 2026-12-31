--!strict
-- Alles, was man treten kann. "nr" geht uebers Netz, darum nie umsortieren.
export type Art = {
	nr: number,
	kosten: number, -- so viel Regie-Budget kostet ein Spawn
	radius: number,
	tempo: number,
	klettern: number,
	panzer: number, -- 1 = fliegt beim ersten Tritt
	weite: number, -- Faktor auf die Flugweite
	stoss: number, -- wie hart es Spieler schubst
	herz: number, -- Schaden am Burgherz pro Schlag
	wut: number,
	fest: boolean?, -- wird nicht geschoben, rutscht nicht
}

local Wesen = {}

Wesen.arten = {
	kraxler = { nr = 1, kosten = 1, radius = 2.2, tempo = 10, klettern = 13, panzer = 1, weite = 1, stoss = 46, herz = 1.5, wut = 4 },
	flatterer = { nr = 2, kosten = 1.6, radius = 2.4, tempo = 20, klettern = 0, panzer = 1, weite = 1.35, stoss = 58, herz = 0, wut = 6 },
	brocken = { nr = 3, kosten = 3.5, radius = 4, tempo = 6, klettern = 8, panzer = 4, weite = 0.6, stoss = 74, herz = 5, wut = 14 },
	zuender = { nr = 4, kosten = 2, radius = 2.2, tempo = 13, klettern = 15, panzer = 1, weite = 1.1, stoss = 80, herz = 9, wut = 7 },
	dieb = { nr = 5, kosten = 1.2, radius = 2, tempo = 17, klettern = 18, panzer = 1, weite = 1.5, stoss = 0, herz = 0, wut = 9 },
	fels = { nr = 6, kosten = 0, radius = 3.2, tempo = 0, klettern = 0, panzer = 1, weite = 0.8, stoss = 0, herz = 0, wut = 5, fest = true },
	koenig = { nr = 7, kosten = 0, radius = 6, tempo = 7, klettern = 14, panzer = 16, weite = 2.2, stoss = 95, herz = 8, wut = 40, fest = true },
	glutherz = { nr = 8, kosten = 0, radius = 4, tempo = 0, klettern = 0, panzer = 14, weite = 0, stoss = 0, herz = 0, wut = 15, fest = true },
} :: { [string]: Art }

Wesen.zustand = table.freeze({
	klettern = 1,
	laufen = 2,
	ausholen = 3,
	betaeubt = 4,
	ruhen = 5,
	kreisen = 6,
	sturzflug = 7,
	fliehen = 8,
	scharf = 9,
	rammen = 10,
	erschoepft = 11,
})

local nachNr: { [number]: string } = {}
for name, art in Wesen.arten do
	nachNr[art.nr] = name
end
Wesen.nachNr = nachNr

return Wesen
