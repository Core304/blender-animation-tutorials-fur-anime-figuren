--!strict
local Fahrt = require(script.Parent.Fahrt)
local SpielerDienst = require(script.Parent.SpielerDienst)
local Spielfeld = require(script.Parent.Spielfeld)
local TrittDienst = require(script.Parent.TrittDienst)

Spielfeld.baue()
SpielerDienst.starte()
TrittDienst.starte()
Fahrt.starte()
