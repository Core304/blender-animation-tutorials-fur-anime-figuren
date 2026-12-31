--!strict
-- HUD im Stil des Konzeptbilds: dunkles Milchglas, Lila-Blau, klare Vektorformen.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Konfig = require(ReplicatedStorage.Titanback.Konfig)
local Texte = require(ReplicatedStorage.Titanback.Texte)

local Hud = {}
local TEXT = Font.fromEnum(Enum.Font.GothamBold)
local FETT = Font.fromEnum(Enum.Font.GothamBlack)
local WUCHT = Font.fromEnum(Enum.Font.LuckiestGuy)

local GLAS = Color3.fromRGB(42, 26, 84)
local GLAS_HELL = Color3.fromRGB(92, 62, 168)
local LILA = Color3.fromRGB(178, 108, 255)
local BLAU = Color3.fromRGB(70, 176, 255)
local CYAN = Color3.fromRGB(84, 216, 255)
local ORANGE = Color3.fromRGB(255, 138, 92)
local ROT = Color3.fromRGB(255, 84, 84)
local GOLD = Color3.fromRGB(255, 204, 92)
local WEISS = Color3.fromRGB(248, 244, 255)
local MATT = Color3.fromRGB(202, 188, 240)

local gui: ScreenGui
local el: { [string]: any } = {}

type Eig = { [string]: any }
local function neu(klasse: string, eltern: Instance?, eig: Eig): any
	local i = Instance.new(klasse :: any) :: any
	for k, v in eig do
		i[k] = v
	end
	if eltern then
		i.Parent = eltern
	end
	return i
end

local function rund(eltern: Instance, r: UDim)
	neu("UICorner", eltern, { CornerRadius = r })
end

-- Glasflaeche mit abgeschraegtem Lichtrand
local function glas(eltern: Instance, eig: Eig, radius: number, farbe: Color3?): Frame
	local f = neu("Frame", nil, { BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = 0.18, BorderSizePixel = 0 })
	for k, v in eig do
		f[k] = v
	end
	rund(f, UDim.new(0, radius))
	neu("UIGradient", f, {
		Rotation = 90,
		Color = ColorSequence.new(farbe or GLAS_HELL, (farbe or GLAS):Lerp(GLAS, 0.7)),
		Transparency = NumberSequence.new(0.25, 0),
	})
	local rand = neu("UIStroke", f, { Thickness = 2, Color = Color3.new(1, 1, 1), Transparency = 0.1 })
	neu("UIGradient", rand, {
		Rotation = 90,
		Color = ColorSequence.new(Color3.fromRGB(206, 178, 255), Color3.fromRGB(96, 70, 176)),
	})
	f.Parent = eltern
	return f
end

local function text(eltern: Instance, inhalt: string, gross: number, eig: Eig): TextLabel
	local t = neu("TextLabel", nil, {
		BackgroundTransparency = 1,
		FontFace = TEXT,
		TextSize = gross,
		TextColor3 = WEISS,
		Text = inhalt,
		TextXAlignment = Enum.TextXAlignment.Left,
		TextYAlignment = Enum.TextYAlignment.Center,
	})
	for k, v in eig do
		t[k] = v
	end
	t.Parent = eltern
	return t
end

local function balken(eltern: Instance, eig: Eig, a: Color3, b: Color3): Frame
	local grund = neu("Frame", nil, { BackgroundColor3 = Color3.fromRGB(20, 12, 44), BackgroundTransparency = 0.2, BorderSizePixel = 0 })
	for k, v in eig do
		grund[k] = v
	end
	rund(grund, UDim.new(0.5, 0))
	local f = neu("Frame", grund, { Name = "Fuell", BackgroundColor3 = Color3.new(1, 1, 1), BorderSizePixel = 0, Size = UDim2.fromScale(1, 1) })
	rund(f, UDim.new(0.5, 0))
	neu("UIGradient", f, { Color = ColorSequence.new(a, b) })
	grund.Parent = eltern
	return f
end

-- Kreisfortschritt aus zwei Haelften, deren Verlauf sich dreht
local function ringBauen(eltern: Instance, dick: number, farbe: Color3): (number, Color3?) -> ()
	local halb = {}
	for i = 1, 2 do
		local rahmen = neu("Frame", eltern, {
			BackgroundTransparency = 1,
			ClipsDescendants = true,
			Size = UDim2.new(0.5, 12, 1, 24),
			Position = if i == 1 then UDim2.new(0.5, 0, 0, -12) else UDim2.new(0, -12, 0, -12),
		})
		local kreis = neu("Frame", rahmen, {
			BackgroundTransparency = 1,
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = if i == 1 then UDim2.fromScale(0, 0.5) else UDim2.fromScale(1, 0.5),
			Size = UDim2.new(2, -24, 1, -24),
		})
		rund(kreis, UDim.new(0.5, 0))
		local strich = neu("UIStroke", kreis, { Thickness = dick, Color = farbe })
		local verlauf = neu("UIGradient", strich, {
			Transparency = NumberSequence.new({
				NumberSequenceKeypoint.new(0, 0),
				NumberSequenceKeypoint.new(0.5, 0),
				NumberSequenceKeypoint.new(0.501, 1),
				NumberSequenceKeypoint.new(1, 1),
			}),
		})
		halb[i] = { strich = strich, verlauf = verlauf }
	end
	return function(a: number, neueFarbe: Color3?)
		a = math.clamp(a, 0, 1)
		-- rechts: 0..50 %, links: 50..100 %
		halb[1].verlauf.Rotation = math.clamp(a * 360, 0, 180)
		halb[2].verlauf.Rotation = math.clamp(a * 360, 180, 360)
		halb[1].strich.Enabled = a > 0.002
		halb[2].strich.Enabled = a > 0.5
		if neueFarbe then
			halb[1].strich.Color, halb[2].strich.Color = neueFarbe, neueFarbe
		end
	end
end

local function sanft(i: Instance, dauer: number, ziel: Eig, stil: Enum.EasingStyle?)
	local t = TweenService:Create(i, TweenInfo.new(dauer, stil or Enum.EasingStyle.Quint, Enum.EasingDirection.Out), ziel)
	t:Play()
	return t
end

-- Stiefel aus einfachen Formen (keine Bilddatei noetig)
local function stiefel(eltern: Instance): Frame
	local f = neu("Frame", eltern, { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.53, 0.42), Size = UDim2.fromScale(0.44, 0.4) })
	local function stueck(x: number, y: number, b: number, h: number, farbe: Color3, r: number)
		local s = neu("Frame", f, { BackgroundColor3 = farbe, BorderSizePixel = 0, Position = UDim2.fromScale(x, y), Size = UDim2.fromScale(b, h) })
		rund(s, UDim.new(r, 0))
	end
	stueck(0.24, 0, 0.38, 0.62, WEISS, 0.14)
	stueck(0.24, 0.4, 0.76, 0.42, WEISS, 0.4)
	stueck(0.24, 0.5, 0.4, 0.32, WEISS, 0.12)
	stueck(0.24, 0.88, 0.76, 0.12, LILA, 0.5)
	stueck(-0.1, 0.12, 0.24, 0.08, CYAN, 0.5)
	stueck(-0.04, 0.34, 0.18, 0.08, CYAN, 0.5)
	stueck(-0.1, 0.56, 0.24, 0.08, CYAN, 0.5)
	return f
end

function Hud.starte(ab: () -> (), auf: () -> ())
	local spieler = Players.LocalPlayer
	gui = neu("ScreenGui", spieler:WaitForChild("PlayerGui"), { Name = "Titanback", ResetOnSpawn = false, IgnoreGuiInset = false, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, DisplayOrder = 5 })
	local skala = neu("UIScale", gui, { Scale = 1 })
	local flaeche = neu("Frame", gui, { Name = "Flaeche", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) })
	local beruehrt = UserInputService.TouchEnabled

	-- Strecke, unten links
	local strecke = glas(flaeche, { Name = "Strecke", AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 24, 1, -22), Size = UDim2.fromOffset(352, 68) }, 18)
	el.km = text(strecke, "0 km", 20, { Position = UDim2.fromOffset(20, 9), Size = UDim2.fromOffset(120, 24), FontFace = FETT })
	el.ziel = text(strecke, "", 17, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -20, 0, 9), Size = UDim2.fromOffset(170, 24), TextXAlignment = Enum.TextXAlignment.Right, TextColor3 = MATT })
	el.strecke = balken(strecke, { Position = UDim2.fromOffset(20, 42), Size = UDim2.new(1, -40, 0, 11) }, BLAU, LILA)
	for _, a in { 0.5, 1 } do
		local m = neu("Frame", el.strecke.Parent, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(a, 0.5), Size = UDim2.fromOffset(6, 19), BackgroundColor3 = if a == 1 then ROT else ORANGE, BorderSizePixel = 0, ZIndex = 3 })
		rund(m, UDim.new(0.5, 0))
	end

	-- Burgherz, oben Mitte
	local herz = glas(flaeche, { Name = "Herz", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 12), Size = UDim2.fromOffset(330, 44) }, 16)
	local raute = neu("Frame", herz, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(26, 22), Size = UDim2.fromOffset(17, 17), Rotation = 45, BackgroundColor3 = CYAN, BorderSizePixel = 0 })
	rund(raute, UDim.new(0, 4))
	el.raute = raute
	text(herz, Texte.hole("burgherz"), 11, { Position = UDim2.fromOffset(50, 5), Size = UDim2.fromOffset(180, 14), TextColor3 = MATT })
	el.herzZahl = text(herz, "100", 14, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -16, 0, 4), Size = UDim2.fromOffset(60, 16), TextXAlignment = Enum.TextXAlignment.Right, FontFace = FETT })
	el.herz = balken(herz, { Position = UDim2.fromOffset(50, 24), Size = UDim2.new(1, -66, 0, 9) }, BLAU, CYAN)
	el.herzGlas = herz

	-- Gegner-Pille ueber der Strecke (oben rechts liegt die Roblox-Spielerliste)
	local gegner = glas(flaeche, { Name = "Gegner", AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 24, 1, -102), Size = UDim2.fromOffset(256, 40), Visible = false }, 20, Color3.fromRGB(168, 54, 110))
	local punkt = neu("Frame", gegner, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0, 24, 0.5, 0), Size = UDim2.fromOffset(13, 13), BackgroundColor3 = ROT, BorderSizePixel = 0 })
	rund(punkt, UDim.new(0.5, 0))
	el.gegnerText = text(gegner, "", 16, { Position = UDim2.fromOffset(42, 0), Size = UDim2.new(1, -50, 1, 0) })
	el.gegner = gegner

	-- Situation, unter dem Herz
	el.situation = glas(flaeche, { Name = "Situation", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 64), Size = UDim2.fromOffset(300, 30), Visible = false }, 15)
	el.situationText = text(el.situation, "", 14, { Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = GOLD })

	-- Grosse Meldung
	local banner = neu("Frame", flaeche, { Name = "Banner", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.27), Size = UDim2.fromOffset(820, 110), Visible = false })
	el.bannerGross = text(banner, "", 46, { Size = UDim2.new(1, 0, 0, 58), TextXAlignment = Enum.TextXAlignment.Center, FontFace = FETT })
	neu("UIStroke", el.bannerGross, { Thickness = 4, Color = Color3.fromRGB(40, 18, 92) })
	neu("UIGradient", el.bannerGross, { Rotation = 90, Color = ColorSequence.new(Color3.new(1, 1, 1), Color3.fromRGB(196, 150, 255)) })
	el.bannerKlein = text(banner, "", 22, { Position = UDim2.fromOffset(0, 62), Size = UDim2.new(1, 0, 0, 30), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = WEISS })
	neu("UIStroke", el.bannerKlein, { Thickness = 2.5, Color = Color3.fromRGB(40, 18, 92) })
	el.bannerSkala = neu("UIScale", banner, { Scale = 1 })
	el.banner = banner

	-- Kombo, rechts
	local kombo = neu("Frame", flaeche, { Name = "Kombo", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -34, 0.52, 0), Size = UDim2.fromOffset(170, 96), Visible = false })
	el.komboZahl = text(kombo, "x0", 60, { FontFace = WUCHT, Size = UDim2.new(1, 0, 0, 62), TextXAlignment = Enum.TextXAlignment.Right, Rotation = -5 })
	neu("UIStroke", el.komboZahl, { Thickness = 4, Color = Color3.fromRGB(58, 24, 120) })
	text(kombo, Texte.hole("kombo"), 16, { Position = UDim2.fromOffset(0, 60), Size = UDim2.new(1, 0, 0, 18), TextXAlignment = Enum.TextXAlignment.Right, TextColor3 = MATT, FontFace = FETT })
	el.komboZeit = balken(kombo, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 82), Size = UDim2.fromOffset(110, 6) }, LILA, CYAN)
	el.komboSkala = neu("UIScale", kombo, { Scale = 1 })
	el.kombo = kombo

	-- Rettungspille
	local pille = glas(flaeche, { Name = "Rettung", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.64), Size = UDim2.fromOffset(330, 52), Visible = false }, 26)
	local uhr = neu("Frame", pille, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0, 28, 0.5, 0), Size = UDim2.fromOffset(32, 32), BackgroundColor3 = Color3.fromRGB(24, 14, 52), BorderSizePixel = 0 })
	rund(uhr, UDim.new(0.5, 0))
	el.uhrRing = ringBauen(uhr, 4, ORANGE)
	el.uhrZahl = text(uhr, "5", 17, { Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, FontFace = FETT, ZIndex = 3 })
	el.pilleText = text(pille, "", 17, { Position = UDim2.fromOffset(58, 0), Size = UDim2.new(1, -72, 1, -8) })
	el.pilleBalken = balken(pille, { Position = UDim2.new(0, 58, 1, -14), Size = UDim2.new(1, -84, 0, 5) }, CYAN, LILA)
	el.pille = pille

	-- Der eine Knopf. Auf Touch links neben dem Roblox-Sprungknopf.
	local gross = if beruehrt then 132 else 124
	local knopf = neu("TextButton", flaeche, {
		Name = "Tritt",
		Text = "",
		AutoButtonColor = false,
		AnchorPoint = Vector2.new(1, 1),
		Position = UDim2.new(1, -34, 1, -30),
		Size = UDim2.fromOffset(gross, gross),
		BackgroundColor3 = Color3.new(1, 1, 1),
		BackgroundTransparency = 0.1,
		BorderSizePixel = 0,
	})
	rund(knopf, UDim.new(0.5, 0))
	el.knopfVerlauf = neu("UIGradient", knopf, { Rotation = 90, Color = ColorSequence.new(Color3.fromRGB(84, 56, 164), Color3.fromRGB(34, 20, 74)) })
	neu("UIStroke", knopf, { ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Thickness = 3, Color = Color3.fromRGB(120, 92, 200), Transparency = 0.35 })
	el.stiefel = stiefel(knopf)
	el.knopfText = text(knopf, Texte.hole("tritt"), 17, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.76), Size = UDim2.fromScale(0.9, 0.2), TextXAlignment = Enum.TextXAlignment.Center, FontFace = FETT })
	local ringFeld = neu("Frame", knopf, { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 8, 1, 8) })
	el.wutRing = ringBauen(ringFeld, 6, BLAU)
	local ladeFeld = neu("Frame", knopf, { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, -14, 1, -14) })
	el.ladeRing = ringBauen(ladeFeld, 6, GOLD)
	el.ladeRing(0)
	el.knopfSkala = neu("UIScale", knopf, { Scale = 1 })
	el.knopf = knopf
	knopf.InputBegan:Connect(function(e: InputObject)
		if e.UserInputType == Enum.UserInputType.Touch or e.UserInputType == Enum.UserInputType.MouseButton1 then
			ab()
		end
	end)
	knopf.InputEnded:Connect(function(e: InputObject)
		if e.UserInputType == Enum.UserInputType.Touch or e.UserInputType == Enum.UserInputType.MouseButton1 then
			auf()
		end
	end)

	-- Gefahr am Bildrand
	local vignette = neu("Frame", flaeche, { Name = "Gefahr", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 0 })
	el.vignette = neu("UIStroke", neu("Frame", vignette, { BackgroundTransparency = 1, Position = UDim2.fromOffset(4, 4), Size = UDim2.new(1, -8, 1, -8) }), { Thickness = 8, Color = ROT, Transparency = 1 })

	-- Ergebnis
	local ende = glas(flaeche, { Name = "Ende", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(520, 336), Visible = false, BackgroundTransparency = 0.04, ZIndex = 20 }, 26)
	el.endeTitel = text(ende, "", 34, { Position = UDim2.fromOffset(0, 24), Size = UDim2.new(1, 0, 0, 42), TextXAlignment = Enum.TextXAlignment.Center, FontFace = FETT })
	el.endeZeilen = {}
	for i = 1, 4 do
		local y = 86 + (i - 1) * 42
		el.endeZeilen[i] = {
			text(ende, "", 18, { Position = UDim2.fromOffset(44, y), Size = UDim2.fromOffset(250, 32), TextColor3 = MATT }),
			text(ende, "", 24, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -44, 0, y), Size = UDim2.fromOffset(230, 32), TextXAlignment = Enum.TextXAlignment.Right, FontFace = FETT }),
		}
	end
	el.endeZeit = balken(ende, { Position = UDim2.new(0, 44, 1, -34), Size = UDim2.new(1, -88, 0, 8) }, BLAU, LILA)
	el.endeWeiter = text(ende, "", 16, { Position = UDim2.new(0, 0, 1, -68), Size = UDim2.new(1, 0, 0, 24), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = CYAN })
	el.ende = ende

	-- Groesse an den Bildschirm anpassen
	local function passe()
		local k = Workspace.CurrentCamera
		if not k then
			return
		end
		local v = k.ViewportSize
		local s = math.clamp(math.min(v.X / 1280, v.Y / 720), 0.62, 1.5)
		skala.Scale = s
		flaeche.Size = UDim2.fromScale(1 / s, 1 / s)
		if beruehrt then
			-- Masse des Roblox-Sprungknopfs: 70 px auf kleinen, 120 px auf grossen Bildschirmen
			local klein = math.min(v.X, v.Y) <= 500
			local platz = if klein then 105 else 185
			knopf.Position = UDim2.new(1, -platz / s, 1, -20 / s)
		end
	end
	passe()
	local k = Workspace.CurrentCamera
	if k then
		k:GetPropertyChangedSignal("ViewportSize"):Connect(passe)
	end
end

function Hud.setzeKm(km: number, boss: boolean)
	el.km.Text = math.floor(km) .. " km"
	el.ziel.Text = Texte.hole("ziel", Konfig.ETAPPE_KM)
	el.strecke.Size = UDim2.fromScale(math.clamp(km / Konfig.ETAPPE_KM, 0.02, 1), 1)
	local rest = Konfig.ETAPPE_KM - km
	el.gegner.Visible = rest <= 6 and rest > 0.05 and not boss
	el.gegnerText.Text = Texte.hole("gegner", math.max(1, math.ceil(rest)))
end

function Hud.setzeHerz(herz: number, max: number)
	local a = math.clamp(herz / math.max(1, max), 0, 1)
	el.herzZahl.Text = tostring(math.ceil(herz))
	sanft(el.herz, 0.25, { Size = UDim2.fromScale(math.max(0.02, a), 1) })
	el.raute.BackgroundColor3 = ROT:Lerp(CYAN, math.clamp(a * 1.3 - 0.15, 0, 1))
	el.gefahr = if a < 0.35 and a > 0 then 1 - a / 0.35 else 0
end

function Hud.herzschlag()
	el.herzGlas.Position = UDim2.new(0.5, math.random(-6, 6), 0, 16)
	sanft(el.herzGlas, 0.3, { Position = UDim2.new(0.5, 0, 0, 12) })
end

function Hud.setzeWut(a: number)
	el.wut = a
	el.wutRing(a, if a >= 1 then GOLD else BLAU)
end

function Hud.setzeKombo(zahl: number, bis: number)
	if zahl > (el.komboAlt or 0) then
		el.komboSkala.Scale = 1.35
		sanft(el.komboSkala, 0.25, { Scale = 1 }, Enum.EasingStyle.Back)
	end
	el.komboAlt = zahl
	el.komboBis = bis
	el.kombo.Visible = zahl >= 3
	el.komboZahl.Text = "x" .. zahl
	el.komboZahl.TextColor3 = if zahl >= 20 then GOLD elseif zahl >= 10 then CYAN else WEISS
end

local bannerNr = 0
function Hud.banner(schluessel: string, wert: any, gross: boolean?)
	local voll = if wert ~= nil then Texte.hole(schluessel, wert) else Texte.hole(schluessel)
	local teile = string.split(voll, "|")
	bannerNr += 1
	local nr = bannerNr
	el.bannerGross.Text = teile[1]
	el.bannerKlein.Text = teile[2] or ""
	el.banner.Visible = true
	el.bannerSkala.Scale = if gross then 1.5 else 1.2
	sanft(el.bannerSkala, 0.35, { Scale = if gross then 1.15 else 0.92 }, Enum.EasingStyle.Back)
	task.delay(if gross then 3.6 else 2.8, function()
		if nr == bannerNr then
			el.banner.Visible = false
		end
	end)
end

function Hud.setzeSituation(namen: string)
	if namen == "" then
		el.situation.Visible = false
		return
	end
	local t = {}
	for _, n in string.split(namen, ",") do
		table.insert(t, Texte.hole(n))
	end
	el.situation.Visible = true
	el.situationText.Text = table.concat(t, "  +  ")
end

export type KnopfStand = { ladung: number, gedrueckt: boolean, modus: string }

-- modus: "tritt", "retten", "festhalten", "klettern"
function Hud.knopf(s: KnopfStand)
	local bereit = (el.wut or 0) >= 1
	el.ladeRing(if s.modus == "tritt" then s.ladung else 0, if s.ladung >= Konfig.VOLL_AB then GOLD else WEISS)
	local t
	if s.modus == "tritt" then
		t = if s.ladung >= Konfig.VOLL_AB then (if bereit then "titantritt" else "volltritt") else "tritt"
	else
		t = s.modus
	end
	el.knopfText.Text = Texte.hole(t)
	el.knopfText.TextSize = if t == "titantritt" or t == "festhalten" then 13 else 17
	el.knopfSkala.Scale = if s.gedrueckt then 0.93 else (if s.modus ~= "tritt" then 1.04 + math.sin(os.clock() * 10) * 0.05 else 1)
	local warm = s.modus == "festhalten" or s.modus == "klettern"
	el.knopfVerlauf.Color = if warm
		then ColorSequence.new(Color3.fromRGB(226, 96, 84), Color3.fromRGB(94, 26, 66))
		else ColorSequence.new(Color3.fromRGB(84, 56, 164), Color3.fromRGB(34, 20, 74))
end

function Hud.rettung(an: boolean, titel: string?, rest: number?, ganz: number?, hoch: number?)
	el.pille.Visible = an
	if an then
		el.pilleText.Text = titel or ""
		el.uhrZahl.Text = tostring(math.max(0, math.ceil(rest or 0)))
		el.uhrRing((rest or 0) / math.max(0.1, ganz or 5), if (rest or 0) < 2 then ROT else ORANGE)
		el.pilleBalken.Size = UDim2.fromScale(math.clamp(hoch or 0, 0.02, 1), 1)
	end
end

function Hud.ende(d: any)
	el.ende.Visible = true
	el.endeTitel.Text = Texte.hole(if d.gewonnen then "sieg" else "niederlage")
	el.endeTitel.TextColor3 = if d.gewonnen then GOLD else ORANGE
	local zeilen = {
		{ Texte.hole("statWeit"), d.weit .. " m" .. (if d.von ~= "" then "  " .. d.von else "") },
		{ Texte.hole("statMeter"), tostring(d.meter) .. " m" },
		{ Texte.hole("statKombo"), "x" .. d.kombo },
		{ Texte.hole("statRettung"), tostring(d.rettungen) },
	}
	for i, z in zeilen do
		el.endeZeilen[i][1].Text = z[1]
		el.endeZeilen[i][2].Text = z[2]
	end
	el.endeWeiter.Text = Texte.hole("weiterAb", if d.gewonnen then 0 else d.ab)
	el.endeZeit.Size = UDim2.fromScale(1, 1)
	sanft(el.endeZeit, d.dauer, { Size = UDim2.fromScale(0.01, 1) }, Enum.EasingStyle.Linear)
end

function Hud.neueFahrt()
	el.ende.Visible = false
end

function Hud.schritt(_dt: number, serverZeit: number)
	if el.kombo.Visible then
		el.komboZeit.Size = UDim2.fromScale(math.clamp(((el.komboBis or 0) - serverZeit) / Konfig.KOMBO_FENSTER, 0.02, 1), 1)
	end
	local g = el.gefahr or 0
	el.vignette.Transparency = 1 - g * (0.45 + 0.3 * math.sin(os.clock() * 6))
end

return Hud
