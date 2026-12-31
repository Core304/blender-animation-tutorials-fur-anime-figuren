--!strict
-- Teile bauen und in Gruppen bewegen. Alles hier ist rein lokal und ohne Kollision.
local Workspace = game:GetService("Workspace")

local Bau = {}

export type Gruppe = { teile: { BasePart }, versatz: { CFrame } }

function Bau.teil(eltern: Instance, form: string, groesse: Vector3, cf: CFrame, farbe: Color3, material: Enum.Material): BasePart
	local p: BasePart
	if form == "keil" then
		p = Instance.new("WedgePart")
	elseif form == "ecke" then
		p = Instance.new("CornerWedgePart")
	else
		local b = Instance.new("Part")
		if form == "kugel" then
			b.Shape = Enum.PartType.Ball
		elseif form == "walze" then
			b.Shape = Enum.PartType.Cylinder
		end
		b.TopSurface = Enum.SurfaceType.Smooth
		b.BottomSurface = Enum.SurfaceType.Smooth
		p = b
	end
	p.Anchored = true
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.CastShadow = material ~= Enum.Material.Neon
	p.Size = groesse
	p.CFrame = cf
	p.Color = farbe
	p.Material = material
	p.Parent = eltern
	return p
end

function Bau.gruppe(): Gruppe
	return { teile = {}, versatz = {} }
end

function Bau.dazu(g: Gruppe, p: BasePart, versatz: CFrame)
	table.insert(g.teile, p)
	table.insert(g.versatz, versatz)
end

-- Eine Bewegungsliste pro Bild: BulkMoveTo ist viel schneller als einzelne CFrame-Zuweisungen
local teile: { BasePart } = {}
local ziele: { CFrame } = {}

function Bau.bewege(g: Gruppe, wurzel: CFrame)
	for i, p in g.teile do
		table.insert(teile, p)
		table.insert(ziele, wurzel * g.versatz[i])
	end
end

function Bau.bewegeTeil(p: BasePart, cf: CFrame)
	table.insert(teile, p)
	table.insert(ziele, cf)
end

function Bau.abschicken()
	if #teile > 0 then
		Workspace:BulkMoveTo(teile, ziele, Enum.BulkMoveMode.FireCFrameChanged)
		table.clear(teile)
		table.clear(ziele)
	end
end

return Bau
