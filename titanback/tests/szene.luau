-- Baut die Welt mit dem echten Code und schreibt alle Teile als JSON (fuer tests/vorschau.mjs).
local fs = require("@lune/fs")
local process = require("@lune/process")
local serde = require("@lune/serde")
local U = require("./umgebung")
local M = {}
function M.schreibe(U, datei)
	local teile, benutzt = {}, {}
	-- Ohne Roblox-Physik zieht niemand die Schweissnaehte nach: Glieder hier in Pose stellen
	local CF = require("@lune/roblox").CFrame
	local gelenke = {
		LowerTorso = { nil, 0, 2.2 }, UpperTorso = { "LowerTorso", 0, 2.4 }, Head = { "UpperTorso", 0, 4 },
		RightUpperArm = { "UpperTorso", 1.25, 3.72 }, LeftUpperArm = { "UpperTorso", -1.25, 3.72 }, RightLowerArm = { "RightUpperArm", 1.42, 2.98 }, LeftLowerArm = { "LeftUpperArm", -1.42, 2.98 },
		RightUpperLeg = { "LowerTorso", 0.5, 1.98 }, LeftUpperLeg = { "LowerTorso", -0.5, 1.98 }, RightLowerLeg = { "RightUpperLeg", 0.5, 1.15 }, LeftLowerLeg = { "LeftUpperLeg", -0.5, 1.15 },
	}
	local posen = {
		{ UpperTorso = { 10, -10, 0 }, RightUpperLeg = { 95, 0, 0 }, LeftUpperLeg = { -10, 0, 0 }, LeftLowerLeg = { -12, 0, 0 }, RightUpperArm = { -46, 0, 40 }, RightLowerArm = { 50, 0, 0 }, LeftUpperArm = { 40, 0, -50 }, LeftLowerArm = { 50, 0, 0 } },
		{ UpperTorso = { -10, 8, 0 }, RightUpperLeg = { -34, 0, 0 }, RightLowerLeg = { -40, 0, 0 }, LeftUpperLeg = { 38, 0, 0 }, LeftLowerLeg = { -20, 0, 0 }, RightUpperArm = { 50, 0, 10 }, RightLowerArm = { 60, 0, 0 }, LeftUpperArm = { -40, 0, -14 }, LeftLowerArm = { 40, 0, 0 } },
	}
	local function lage(glied, pose)
		local g = gelenke[glied]
		local w = pose[glied] or { 0, 0, 0 }
		local m = CF.new(g[2], g[3], 0) * CF.Angles(math.rad(w[1]), math.rad(w[2]), math.rad(w[3])) * CF.new(-g[2], -g[3], 0)
		return if g[1] then lage(g[1], pose) * m else m
	end
	for _, p in U.game:GetService("Workspace"):GetDescendants() do
		if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then
			local t = p.Transparency
			if t < 0.98 then
				local form = p.ClassName
				local cf = p.CFrame
				for i, sp in U.alleSpieler do
					if p:IsDescendantOf(sp.Character) then
						local naht = p:FindFirstChildOfClass("Weld")
						local glied = if naht then p.Name:gsub("Held_", ""):gsub("_%a+%d*$", "") else p.Name
						if gelenke[glied] then
							-- zurueck in die Ruhelage relativ zum Boden, dann Pose
							local ruhe = sp.Character.HumanoidRootPart.CFrame * CF.new(0, -3, 0)
							local grund = sp.Character[glied]
							local alt = (grund:GetAttribute("ruhe") :: any)
							cf = ruhe * lage(glied, posen[(i - 1) % #posen + 1]) * alt * (if naht then naht.C0 else CF.new())
						end
					end
				end
				local netz = p:GetAttribute("__netz")
				if netz then
					form = "Mesh"
					benutzt[netz] = true
				end
				if form == "Part" then
					form = p.Shape.Name
				end
				table.insert(teile, { netz = netz, f = form, s = { p.Size.X, p.Size.Y, p.Size.Z }, c = { cf:GetComponents() }, r = { p.Color.R, p.Color.G, p.Color.B }, m = p.Material.Name, t = t, n = p.Name })
			end
		end
	end
	local netze = {}
	for i, em in U.netze do
		if not benutzt[i] then
			continue
		end
		local v, n, f = {}, {}, {}
		for _, d in em.d do
			for k = 1, 3 do
				local p, q = em.v[d.v[k]], em.n[d.n[k]]
				table.insert(v, math.round(p.X * 1e4) / 1e4)
				table.insert(v, math.round(p.Y * 1e4) / 1e4)
				table.insert(v, math.round(p.Z * 1e4) / 1e4)
				table.insert(n, math.round(q.X * 1e3) / 1e3)
				table.insert(n, math.round(q.Y * 1e3) / 1e3)
				table.insert(n, math.round(q.Z * 1e3) / 1e3)
				if d.f then
					local c = em.f[d.f[k]]
					table.insert(f, math.round(c.R * 255))
					table.insert(f, math.round(c.G * 255))
					table.insert(f, math.round(c.B * 255))
				end
			end
		end
		netze[tostring(i)] = { v = v, n = n, f = f }
	end
	fs.writeFile((datei:gsub("%.json$", "_netze.json")), serde.encode("json", netze))
	fs.writeFile(datei, serde.encode("json", teile))
	return #teile
end
-- HUD-Baum fuer die HTML-Vorschau
function M.hud(wurzel)
	local function farbe(c)
		return { math.floor(c.R * 255), math.floor(c.G * 255), math.floor(c.B * 255) }
	end
	local function u2(u)
		return { u.X.Scale, u.X.Offset, u.Y.Scale, u.Y.Offset }
	end
	local function verlauf(i)
		local v = i:FindFirstChildOfClass("UIGradient")
		if not v then
			return nil
		end
		local f, t = {}, {}
		for _, k in v.Color.Keypoints do
			table.insert(f, { k.Time, farbe(k.Value) })
		end
		for _, k in v.Transparency.Keypoints do
			table.insert(t, { k.Time, k.Value })
		end
		return { r = v.Rotation, f = f, t = t }
	end
	local function lies(i)
		local e = { n = i.Name, k = {}, z = 1 }
		if i:IsA("GuiObject") then
			if not i.Visible then
				return nil
			end
			e.g, e.p, e.a = u2(i.Size), u2(i.Position), { i.AnchorPoint.X, i.AnchorPoint.Y }
			e.b, e.bt, e.d, e.z, e.clip = farbe(i.BackgroundColor3), i.BackgroundTransparency, i.Rotation, i.ZIndex, i.ClipsDescendants
			e.v = verlauf(i)
			local r = i:FindFirstChildOfClass("UICorner")
			e.r = if r then { r.CornerRadius.Scale, r.CornerRadius.Offset } else nil
			local s = i:FindFirstChildOfClass("UIStroke")
			if s and s.Enabled then
				e.s = { d = s.Thickness, f = farbe(s.Color), t = s.Transparency, v = verlauf(s) }
			end
			local k = i:FindFirstChildOfClass("UIScale")
			e.sk = if k then k.Scale else 1
			if i:IsA("TextLabel") then
				e.t = { s = i.Text, g = i.TextSize, f = farbe(i.TextColor3), x = i.TextXAlignment.Name, w = if tostring(i.FontFace):find("Luckiest") then "LuckiestGuy" else "Gotham", fett = tostring(i.FontFace):find("Heavy") ~= nil }
			end
		end
		for _, c in i:GetChildren() do
			if c:IsA("GuiObject") or c:IsA("ScreenGui") then
				local x = lies(c)
				if x then
					table.insert(e.k, x)
				end
			end
		end
		return e
	end
	return lies(wurzel)
end
return M
