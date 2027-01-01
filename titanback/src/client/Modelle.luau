--!strict
-- Stellt die in Blender gebauten Figuren als MeshParts bereit. Drei Wege, der erste passende gilt:
-- 1. Hochgeladene Meshes in ReplicatedStorage.TitanbackModelle.<figur> (Teile heissen "<figur>_<teil>")
-- 2. Beim Start aus den Modelldaten gebaut (EditableMesh, braucht die Mesh-Freigabe in den Spieleinstellungen)
-- 3. Klappt beides nicht, meldet bereit() nie true, und das Spiel nimmt die einfachen Block-Figuren
local AssetService = game:GetService("AssetService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Roh = { mitte: Vector3, groesse: Vector3, gelenk: Vector3?, licht: Color3?, metall: boolean?, netz: string }
export type Teil = { vorlage: MeshPart, name: string, mitte: Vector3, gelenk: Vector3?, licht: boolean }

local Modelle = {}
local fertig: { [string]: { Teil } } = {}
local dran: { [string]: boolean } = {}
local geht = true

local ziffer: { [number]: number } = {}
for i = 1, 64 do
	ziffer[string.byte("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", i)] = i - 1
end

local function entpacke(s: string): buffer
	local n = #s
	local laenge = n // 4 * 3 - (if string.sub(s, -2) == "==" then 2 elseif string.sub(s, -1) == "=" then 1 else 0)
	local b = buffer.create(n // 4 * 3)
	local o = 0
	for i = 1, n, 4 do
		local a, c, d, e = string.byte(s, i, i + 3)
		local w = ziffer[a] * 262144 + ziffer[c] * 4096 + (ziffer[d] or 0) * 64 + (ziffer[e] or 0)
		buffer.writeu8(b, o, w // 65536)
		buffer.writeu8(b, o + 1, w // 256 % 256)
		buffer.writeu8(b, o + 2, w % 256)
		o += 3
	end
	local raus = buffer.create(laenge)
	buffer.copy(raus, 0, b, 0, laenge)
	return raus
end

-- Normalen liegen als Oktaeder-Koordinaten in zwei Bytes
local function normale(a: number, b: number): Vector3
	local x, y = (a - 127) / 127, (b - 127) / 127
	local z = 1 - math.abs(x) - math.abs(y)
	if z < 0 then
		x, y = (1 - math.abs(y)) * (if x >= 0 then 1 else -1), (1 - math.abs(x)) * (if y >= 0 then 1 else -1)
	end
	return Vector3.new(x, y, z).Unit
end

local function baueNetz(roh: Roh): MeshPart
	local b = entpacke(roh.netz)
	local ecken, dreiecke = buffer.readu32(b, 0), buffer.readu32(b, 4)
	local g = roh.groesse
	local em = AssetService:CreateEditableMesh({ FixedSize = false })
	assert(em, "kein Speicher fuer EditableMesh frei")
	local v = table.create(ecken) :: { number }
	local n = table.create(ecken) :: { number }
	local f = table.create(ecken) :: { number }
	local oN = 8 + ecken * 6
	local oF = oN + ecken * 2
	local farbig = roh.licht == nil
	local farbNr: { [number]: number } = {}
	local normNr: { [number]: number } = {}
	for i = 0, ecken - 1 do
		local o = 8 + i * 6
		v[i + 1] = em:AddVertex(Vector3.new((buffer.readu16(b, o) / 65535 - 0.5) * g.X, (buffer.readu16(b, o + 2) / 65535 - 0.5) * g.Y, (buffer.readu16(b, o + 4) / 65535 - 0.5) * g.Z))
		local kn = buffer.readu16(b, oN + i * 2)
		local id = normNr[kn]
		if not id then
			id = em:AddNormal(normale(kn % 256, kn // 256))
			normNr[kn] = id
		end
		n[i + 1] = id
		if farbig then
			local p = oF + i * 3
			local r, gr, bl = buffer.readu8(b, p), buffer.readu8(b, p + 1), buffer.readu8(b, p + 2)
			local kf = r * 65536 + gr * 256 + bl
			local fid = farbNr[kf]
			if not fid then
				fid = em:AddColor(Color3.fromRGB(r, gr, bl), 1)
				farbNr[kf] = fid
			end
			f[i + 1] = fid
		end
	end
	local o = if farbig then oF + ecken * 3 else oF
	for _ = 1, dreiecke do
		local x, y, z = buffer.readu16(b, o) + 1, buffer.readu16(b, o + 2) + 1, buffer.readu16(b, o + 4) + 1
		o += 6
		local id = em:AddTriangle(v[x], v[y], v[z])
		em:SetFaceNormals(id, { n[x], n[y], n[z] })
		if farbig then
			em:SetFaceColors(id, { f[x], f[y], f[z] })
		end
	end
	-- Festschreiben: danach zaehlt das Mesh nicht mehr gegen das knappe EditableMesh-Budget
	local inhalt = Content.fromObject(em)
	local ok, _, fest = pcall(function()
		return AssetService:CreateDataModelContentAsync(inhalt)
	end)
	if ok and typeof(fest) == "Content" then
		local p = AssetService:CreateMeshPartAsync(fest)
		em:Destroy()
		return p
	end
	return AssetService:CreateMeshPartAsync(inhalt)
end

local function richte(p: MeshPart, name: string, roh: Roh)
	p.Name = name
	p.Size = roh.groesse
	p.Anchored = true
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.CastShadow = roh.licht == nil
	-- Farbe steckt in den Ecken und wird mit der Teilfarbe malgenommen
	p.Color = roh.licht or Color3.new(1, 1, 1)
	p.Material = if roh.licht then Enum.Material.Neon else Enum.Material.SmoothPlastic
	p.Reflectance = if roh.metall then 0.12 else 0
end

local function daten(figur: string): { [string]: Roh }
	local alle: { [string]: Roh } = {}
	for _, m in script.Parent.Modelldaten:GetChildren() do
		if string.match(m.Name, "^(%a+)_%d+$") == figur then
			for name, roh in (require :: any)(m) do
				alle[name] = roh
			end
		end
	end
	return alle
end

function Modelle.lade(figur: string)
	if fertig[figur] or dran[figur] or not geht then
		return
	end
	dran[figur] = true
	task.spawn(function()
		local ordner = ReplicatedStorage:FindFirstChild("TitanbackModelle")
		local hoch = ordner and ordner:FindFirstChild(figur)
		local liste: { Teil } = {}
		for name, roh in daten(figur) do
			local p: MeshPart?
			local fund = hoch and hoch:FindFirstChild(figur .. "_" .. name, true)
			if fund and fund:IsA("MeshPart") then
				p = fund:Clone()
			else
				local ok, was = pcall(baueNetz, roh)
				if not ok then
					geht = false
					warn("TITANBACK: Figuren-Meshes nicht verfuegbar, nutze Block-Figuren. Grund: " .. tostring(was))
					return
				end
				p = was
				-- Ein Teil je Bild, damit der Start nicht ruckelt
				task.wait()
			end
			if p then
				richte(p, name, roh)
				table.insert(liste, { vorlage = p, name = name, mitte = roh.mitte, gelenk = roh.gelenk, licht = roh.licht ~= nil })
			end
		end
		fertig[figur] = liste
	end)
end

function Modelle.bereit(figur: string): { Teil }?
	return fertig[figur]
end

return Modelle
