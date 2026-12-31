-- Baut die Welt mit dem echten Code und schreibt alle Teile als JSON (fuer tests/vorschau.mjs).
local fs = require("@lune/fs")
local process = require("@lune/process")
local serde = require("@lune/serde")
local U = require("./umgebung")
local M = {}
function M.schreibe(U, datei)
	local teile = {}
	for _, p in U.game:GetService("Workspace"):GetDescendants() do
		if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then
			local t = p.Transparency
			if t < 0.98 then
				local form = p.ClassName
				local skala = nil
				if form == "Part" then
					form = p.Shape.Name
				end
				table.insert(teile, { f = form, s = { p.Size.X, p.Size.Y, p.Size.Z }, c = { p.CFrame:GetComponents() }, r = { p.Color.R, p.Color.G, p.Color.B }, m = p.Material.Name, t = t, n = p.Name })
			end
		end
	end
	-- Spielerfiguren andeuten (der Test kennt nur den Wurzelteil)
	local CF, V = require("@lune/roblox").CFrame, require("@lune/roblox").Vector3
	local farben = { { 0.2, 0.55, 0.95 }, { 1, 0.42, 0.68 }, { 0.5, 0.85, 0.35 }, { 1, 0.62, 0.25 } }
	for i, sp in U.alleSpieler do
		local w = sp.Character.HumanoidRootPart.CFrame
		for _, t in {
			{ 0, 0.2, 0, 2, 2, 1, farben[i] }, { 0, 1.85, 0, 1.3, 1.2, 1.2, { 0.95, 0.82, 0.72 } }, { 0, 2.45, 0.1, 1.5, 0.5, 1.4, { 0.16, 0.12, 0.2 } },
			{ -1.5, 0.2, 0, 1, 2, 1, farben[i] }, { 1.5, 0.2, 0, 1, 2, 1, farben[i] }, { -0.5, -1.8, 0, 0.95, 2, 1, { 0.16, 0.16, 0.26 } }, { 0.5, -1.8, 0, 0.95, 2, 1, { 0.16, 0.16, 0.26 } },
		} do
			local c = w * CF.new(t[1], t[2], t[3])
			table.insert(teile, { f = "Block", s = { t[4], t[5], t[6] }, c = { c:GetComponents() }, r = t[7], m = "SmoothPlastic", t = 0, n = "Figur" })
		end
	end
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
