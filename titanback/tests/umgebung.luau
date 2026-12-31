-- Laesst den echten Spielcode ohne Roblox Studio laufen (mit Lune).
-- Virtuelle Uhr, Signale, Remotes und Figuren sind nachgebaut. Physik gibt es nicht:
-- Figuren bewegen sich nur, wenn ein Test sie bewegt.
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local roblox = require("@lune/roblox")

local U = { zeit = 1000, fehler = {}, inst = {} }
local Vector3 = roblox.Vector3

-- Signale ---------------------------------------------------------------------
local Signal = {}
Signal.__index = Signal
function Signal.neu()
	return setmetatable({ h = {} }, Signal)
end
function Signal:Connect(f)
	local v = { f = f, an = true, Connected = true }
	table.insert(self.h, v)
	function v.Disconnect()
		v.an = false
		v.Connected = false
	end
	return v
end
function Signal:Once(f)
	local v
	v = self:Connect(function(...)
		v:Disconnect()
		f(...)
	end)
	return v
end
function Signal:Wait()
	local faden = coroutine.running()
	self:Once(function(...)
		U.wecke(faden, ...)
	end)
	return coroutine.yield()
end
function Signal:feuere(...)
	for _, v in table.clone(self.h) do
		if v.an then
			U.wecke(coroutine.create(v.f), ...)
		end
	end
end
U.Signal = Signal

function U.wecke(faden, ...)
	local ok, f = coroutine.resume(faden, ...)
	if not ok then
		local text = tostring(f) .. "\n" .. debug.traceback(faden)
		if not U.fehler[text] then
			U.fehler[text] = 0
			table.insert(U.fehler, text)
		end
		U.fehler[text] += 1
	end
end

-- task ------------------------------------------------------------------------
local wartend = {}
local function faden(f)
	return if type(f) == "thread" then f else coroutine.create(f)
end
local task_ = {}
function task_.spawn(f, ...)
	local t = faden(f)
	U.wecke(t, ...)
	return t
end
function task_.defer(f, ...)
	local t = faden(f)
	table.insert(wartend, { t = U.zeit, f = t, a = { ... } })
	return t
end
function task_.delay(s, f, ...)
	local t = faden(f)
	table.insert(wartend, { t = U.zeit + s, f = t, a = { ... } })
	return t
end
function task_.wait(s)
	local dauer = math.max(s or 0, 1 / 60)
	table.insert(wartend, { t = U.zeit + dauer, f = coroutine.running(), a = { dauer } })
	return coroutine.yield()
end
function task_.cancel(t)
	for i, w in wartend do
		if w.f == t then
			table.remove(wartend, i)
			return
		end
	end
end

-- Instanzen -------------------------------------------------------------------
local signale = setmetatable({}, { __mode = "k" })
local kennung = 0
local function nr(inst)
	local n = inst:GetAttribute("__nr")
	if not n then
		kennung += 1
		n = kennung
		inst:SetAttribute("__nr", n)
	end
	return n
end
local werte = {}
local function signal(inst, name)
	local n = nr(inst)
	signale[n] = signale[n] or {}
	U.inst[n] = inst
	signale[n][name] = signale[n][name] or Signal.neu()
	return signale[n][name]
end
U.signal = signal

for klasse, liste in {
	RunService = { "Heartbeat", "RenderStepped", "PreSimulation", "PreRender", "PostSimulation" },
	Players = { "PlayerAdded", "PlayerRemoving" },
	Player = { "CharacterAdded", "CharacterRemoving", "CharacterAppearanceLoaded" },
	RemoteEvent = { "OnServerEvent", "OnClientEvent" },
	UnreliableRemoteEvent = { "OnServerEvent", "OnClientEvent" },
	Instance = { "DescendantAdded", "AttributeChanged", "ChildAdded", "ChildRemoved", "Changed", "Destroying" },
	UserInputService = { "InputBegan", "InputEnded", "InputChanged", "LastInputTypeChanged", "WindowFocusReleased" },
	GuiButton = { "Activated", "MouseButton1Down", "MouseButton1Up" },
	GuiObject = { "InputBegan", "InputEnded", "InputChanged" },
	Humanoid = { "StateChanged", "Died", "Jumping" },
	Tween = { "Completed" },
	Sound = { "Ended", "Loaded" },
} do
	for _, name in liste do
		roblox.implementProperty(klasse, name, function(inst)
			return signal(inst, name)
		end)
	end
end

local function merke(klasse, name, standard, danach)
	roblox.implementProperty(klasse, name, function(inst)
		local w = werte[nr(inst)]
		local v = w and w[name]
		if v == nil then
			return if type(standard) == "function" then standard(inst) else standard
		end
		return v
	end, function(inst, wert)
		local n = nr(inst)
		werte[n] = werte[n] or {}
		werte[n][name] = wert
		if danach then
			danach(inst, wert)
		end
	end)
end
merke("BasePart", "AssemblyLinearVelocity", Vector3.zero)
merke("BasePart", "AssemblyAngularVelocity", Vector3.zero)
merke("BasePart", "AssemblyMass", 10)
merke("Player", "Character", nil)
merke("Players", "LocalPlayer", nil)
merke("Workspace", "CurrentCamera", nil)
merke("Camera", "ViewportSize", roblox.Vector2.new(1280, 720))
merke("UserInputService", "TouchEnabled", false)
merke("UserInputService", "KeyboardEnabled", true)
merke("UserInputService", "GamepadEnabled", false)
merke("LocalizationService", "RobloxLocaleId", "de-de")
merke("Humanoid", "MoveDirection", Vector3.zero)
merke("GuiObject", "AbsoluteSize", roblox.Vector2.new(200, 200))
merke("GuiObject", "AbsolutePosition", roblox.Vector2.zero)
merke("Sound", "IsLoaded", true)
merke("Sound", "TimeLength", 1)
roblox.implementProperty("BasePart", "Position", function(i)
	return i.CFrame.Position
end, function(i, v)
	i.CFrame = (i.CFrame - i.CFrame.Position) + v
end)
roblox.implementProperty("BasePart", "Orientation", function()
	return Vector3.zero
end)

local function tu(klasse, name, f)
	roblox.implementMethod(klasse, name, f)
end
local function nichts() end
tu("Instance", "WaitForChild", function(i, name)
	local k = i:FindFirstChild(name)
	if not k then
		error("WaitForChild: " .. i:GetFullName() .. " hat kein " .. name)
	end
	return k
end)
tu("Instance", "GetPropertyChangedSignal", function(i, name)
	return signal(i, "prop_" .. name)
end)
tu("Instance", "GetAttributeChangedSignal", function(i, name)
	return signal(i, "attr_" .. name)
end)
tu("RemoteEvent", "FireAllClients", function(i, ...)
	U.gesendet(...)
	signal(i, "OnClientEvent"):feuere(...)
end)
tu("RemoteEvent", "FireClient", function(i, spieler, ...)
	if U.anClient then
		U.anClient(spieler, ...)
	end
	if spieler == U.lokal then
		signal(i, "OnClientEvent"):feuere(...)
	end
end)
tu("RemoteEvent", "FireServer", function(i, ...)
	signal(i, "OnServerEvent"):feuere(U.lokal, ...)
end)
tu("UnreliableRemoteEvent", "FireAllClients", function(i, ...)
	U.paketGroesse = math.max(U.paketGroesse or 0, buffer.len((...)))
	signal(i, "OnClientEvent"):feuere(...)
end)
-- Lune liefert fuer dieselbe Instanz jedes Mal ein neues Objekt. Als Tabellenschluessel
-- taugt nur eines davon, deshalb hier immer dasselbe herausgeben.
U.alleSpieler = {}
tu("Players", "GetPlayers", function()
	return table.clone(U.alleSpieler)
end)
tu("Players", "GetPlayerByUserId", function(_, id)
	for _, p in U.alleSpieler do
		if p.UserId == id then
			return p
		end
	end
	return nil
end)
-- Meshes: gezaehlt und fuer die Vorschau aufgehoben (U.netze), so wie der Spielcode sie baut
U.netze = {}
tu("AssetService", "CreateEditableMesh", function()
	if U.ohneMesh then
		error("Mesh-Freigabe fehlt (Test)")
	end
	local em = { v = {}, n = {}, f = {}, d = {} }
	function em:AddVertex(p)
		table.insert(self.v, p)
		return #self.v
	end
	function em:AddNormal(p)
		table.insert(self.n, p)
		return #self.n
	end
	function em:AddColor(c, a)
		assert(a == 1)
		table.insert(self.f, c)
		return #self.f
	end
	function em:AddTriangle(a, b, c)
		assert(self.v[a] and self.v[b] and self.v[c] and a ~= b and b ~= c, "Dreieck kaputt")
		table.insert(self.d, { v = { a, b, c } })
		return #self.d
	end
	function em:SetFaceNormals(i, l)
		self.d[i].n = l
	end
	function em:SetFaceColors(i, l)
		self.d[i].f = l
	end
	function em:Destroy()
		self.weg = true
	end
	return em
end)
tu("AssetService", "CreateDataModelContentAsync", function(_, inhalt)
	return "Success", inhalt
end)
tu("AssetService", "CreateMeshPartAsync", function(_, inhalt)
	table.insert(U.netze, inhalt.em)
	local p = roblox.Instance.new("MeshPart")
	p.Transparency = 0
	p.Massless = false
	p:SetAttribute("__netz", #U.netze)
	return p
end)
tu("Player", "HasAppearanceLoaded", function()
	return false
end)
tu("Workspace", "GetServerTimeNow", function()
	return U.zeit
end)
tu("Workspace", "BulkMoveTo", function(_, teile, cfs)
	assert(#teile == #cfs, "BulkMoveTo: Listen ungleich lang")
	for i, t in teile do
		t.CFrame = cfs[i]
	end
end)
tu("Workspace", "Raycast", function()
	return nil
end)
tu("RunService", "IsStudio", function()
	return true
end)
tu("RunService", "IsClient", function()
	return true
end)
local render = {}
tu("RunService", "BindToRenderStep", function(_, name, prio, f)
	table.insert(render, { p = prio, f = f, name = name })
	table.sort(render, function(a, b)
		return a.p < b.p
	end)
end)
tu("TweenService", "Create", function(_, inst, info, ziel)
	local t = { Completed = Signal.neu() }
	for k in ziel do
		local _ = inst[k] -- gibt es die Eigenschaft?
	end
	function t:Play()
		task_.delay(info.Time, function()
			if inst.Parent ~= nil then
				for k, v in ziel do
					inst[k] = v
				end
			end
			t.Completed:feuere()
		end)
	end
	function t:Cancel() end
	return t
end)
tu("ParticleEmitter", "Emit", nichts)
tu("ContextActionService", "BindAction", nichts)
tu("Sound", "Play", nichts)
tu("Sound", "Stop", nichts)
tu("SoundService", "PlayLocalSound", nichts)
tu("Humanoid", "ChangeState", nichts)
tu("Humanoid", "GetState", function()
	return roblox.Enum.HumanoidStateType.Running
end)
tu("BasePart", "ApplyImpulse", nichts)
tu("PVInstance", "PivotTo", nichts)
tu("StarterGui", "SetCoreGuiEnabled", nichts)
tu("ContentProvider", "PreloadAsync", nichts)
tu("Camera", "WorldToViewportPoint", function(_, p)
	return Vector3.new(640, 360, 10), true
end)
tu("UserInputService", "GetLastInputType", function()
	return roblox.Enum.UserInputType.MouseButton1
end)
tu("UserInputService", "IsKeyDown", function()
	return false
end)

-- Lune kennt Part.Position nur als eigenen Wert, nicht als Teil von CFrame. Lesezugriffe umleiten.
function U.anpassen(text)
	return (text:gsub("([%a_][%w_%.]*)%.Position(%s*)([^%w_]?=?)", function(x, luft, danach)
		if danach == "=" or danach:sub(1, 1) == "=" and danach ~= "==" then
			return nil
		end
		return "__pos(" .. x .. ")" .. luft .. danach
	end))
end
local function __pos(x)
	if typeof(x) == "Instance" and x:IsA("BasePart") then
		return x.CFrame.Position
	end
	return x.Position
end

-- Spielbaum -------------------------------------------------------------------
local wurzel = ...
function U.neu(pfad)
	local game = roblox.Instance.new("DataModel")
	for _, d in { "Workspace", "Players", "ReplicatedStorage", "ServerScriptService", "RunService", "Lighting", "TweenService", "UserInputService", "SoundService", "StarterGui", "Debris", "LocalizationService", "ContentProvider", "GuiService", "ContextActionService", "AssetService" } do
		game:GetService(d)
	end
	-- Eigenschaften ohne Standardwert muss Lune einmal gesetzt bekommen
	game:GetService("LocalizationService").RobloxLocaleId = "de-de"
	game:GetService("UserInputService").TouchEnabled = U.touch or false
	for name, wert in { Ambient = roblox.Color3.new(), OutdoorAmbient = roblox.Color3.new(), Brightness = 2 } do
		game:GetService("Lighting")[name] = wert
	end
	game:GetService("Workspace").Gravity = 150
	local quelle, module = {}, {}

	local function lade(ordner, eltern)
		for _, datei in fs.readDir(ordner) do
			local ganz = ordner .. "/" .. datei
			if fs.isDir(ganz) then
				local f = roblox.Instance.new("Folder")
				f.Name = datei
				f.Parent = eltern
				lade(ganz, f)
			else
				local name = datei:gsub("%.luau$", "")
				local klasse = "ModuleScript"
				if name:find("%.server$") then
					klasse = "Script"
				elseif name:find("%.client$") then
					klasse = "LocalScript"
				end
				name = name:gsub("%.server$", ""):gsub("%.client$", "")
				local m = roblox.Instance.new(klasse)
				m.Name = name
				m.Parent = eltern
				quelle[m:GetFullName()] = { text = U.anpassen(fs.readFile(ganz)), pfad = ganz }
			end
		end
	end
	local function ordner(name, eltern)
		local f = roblox.Instance.new("Folder")
		f.Name = name
		f.Parent = eltern
		return f
	end
	local rs = game:GetService("ReplicatedStorage")
	lade(pfad .. "/src/shared", ordner("Titanback", rs))
	lade(pfad .. "/src/server", ordner("Titanback", game:GetService("ServerScriptService")))
	local spielerSkripte = ordner("PlayerScripts", game:GetService("ReplicatedStorage"))
	lade(pfad .. "/src/client", ordner("Titanback", spielerSkripte))
	local netz = ordner("TitanbackNetz", rs)
	for name, klasse in { Ereignis = "RemoteEvent", Eingabe = "RemoteEvent", Lage = "UnreliableRemoteEvent", Fahrt = "Configuration" } do
		local r = roblox.Instance.new(klasse)
		r.Name = name
		r.Parent = netz
	end

	local env
	local function fordere(m)
		local voll = m:GetFullName()
		local fertig = module[voll]
		if fertig then
			return fertig.wert
		end
		local q = assert(quelle[voll], "Modul fehlt: " .. voll)
		local umgebung = table.clone(env)
		umgebung.script = m
		local f = luau.load(luau.compile(q.text, { debugLevel = 2 }), { debugName = q.pfad, environment = umgebung, injectGlobals = true })
		local wert = f()
		module[voll] = { wert = wert }
		return wert
	end
	env = {
		game = game,
		workspace = game:GetService("Workspace"),
		require = fordere,
		__pos = __pos,
		task = task_,
		Instance = roblox.Instance,
		Enum = roblox.Enum,
		Vector3 = Vector3,
		Vector2 = roblox.Vector2,
		CFrame = roblox.CFrame,
		Color3 = roblox.Color3,
		UDim2 = roblox.UDim2,
		UDim = roblox.UDim,
		Font = roblox.Font,
		BrickColor = roblox.BrickColor,
		NumberRange = roblox.NumberRange,
		NumberSequence = roblox.NumberSequence,
		NumberSequenceKeypoint = roblox.NumberSequenceKeypoint,
		ColorSequence = {
			-- Lune verdoppelt bei zwei Farben die erste
			new = function(a, b)
				return if typeof(b) == "Color3" then roblox.ColorSequence.new({ roblox.ColorSequenceKeypoint.new(0, a), roblox.ColorSequenceKeypoint.new(1, b) }) else roblox.ColorSequence.new(a)
			end,
		},
		Content = {
			fromObject = function(em)
				return { em = em }
			end,
		},
		ColorSequenceKeypoint = roblox.ColorSequenceKeypoint,
		PhysicalProperties = roblox.PhysicalProperties,
		Rect = roblox.Rect,
		TweenInfo = {
			new = function(t, stil, richtung)
				return { Time = t or 1, EasingStyle = stil, EasingDirection = richtung }
			end,
		},
		RaycastParams = {
			new = function()
				return {}
			end,
		},
		Random = {
			new = function()
				return {
					NextNumber = function(_, a, b)
						return if a then a + (b - a) * math.random() else math.random()
					end,
					NextInteger = function(_, a, b)
						return math.random(a, b)
					end,
				}
			end,
		},
		os = setmetatable({
			clock = function()
				return U.zeit
			end,
			time = function()
				return U.saat or 12345
			end,
		}, { __index = os }),
		typeof = function(x)
			return if type(x) == "table" and x.em then "Content" else typeof(x)
		end,
	}
	U.game, U.env, U.fordere, U.umgebung = game, env, fordere, env
	U.gesendet = U.gesendet or nichts
	return U
end

function U.fuehreAus(voller)
	local m = U.game
	for teil in voller:gmatch("[^%.]+") do
		m = m:FindFirstChild(teil)
	end
	return U.fordere(m)
end

function U.spieler(name, userId)
	local p = roblox.Instance.new("Player")
	p.Name = name
	local r = werte
	r[nr(p)] = { }
	p.DisplayName = name
	p.UserId = userId
	local figur = roblox.Instance.new("Model")
	figur.Name = name
	local hrp = roblox.Instance.new("Part")
	hrp.Name = "HumanoidRootPart"
	hrp.Size = Vector3.new(2, 2, 1)
	hrp.CFrame = roblox.CFrame.new(0, 63, 0)
	hrp.Parent = figur
	for glied, y in { Head = 4.6, UpperTorso = 3.2, LowerTorso = 2.2, RightUpperArm = 3.37, LeftUpperArm = 3.37, RightLowerArm = 2.78, LeftLowerArm = 2.78, RightUpperLeg = 1.58, LeftUpperLeg = 1.58, RightLowerLeg = 0.8, LeftLowerLeg = 0.8 } do
		local p = roblox.Instance.new("Part")
		p.Name = glied
		p.Transparency = 0
		local s = if glied:sub(1, 5) == "Right" then 1 elseif glied:sub(1, 4) == "Left" then -1 else 0
		local ruhe = roblox.CFrame.new(s * (if glied:find("Arm") then 1.5 else 0.5), y, 0)
		p.CFrame = hrp.CFrame * roblox.CFrame.new(0, -3, 0) * ruhe
		p:SetAttribute("ruhe", ruhe)
		p.Parent = figur
	end
	local h = roblox.Instance.new("Humanoid")
	h.MoveDirection = Vector3.zero
	h.Parent = figur
	figur.Parent = U.game:GetService("Workspace")
	p.Character = figur
	p.Parent = U.game:GetService("Players")
	table.insert(U.alleSpieler, p)
	return p, hrp
end

function U.dazu(p)
	signal(U.game:GetService("Players"), "PlayerAdded"):feuere(p)
end

function U.tick(dt)
	U.zeit += dt
	local i = 1
	local faellig = {}
	while i <= #wartend do
		if wartend[i].t <= U.zeit then
			table.insert(faellig, table.remove(wartend, i))
		else
			i += 1
		end
	end
	for _, w in faellig do
		if coroutine.status(w.f) == "suspended" then
			U.wecke(w.f, table.unpack(w.a))
		end
	end
	-- Attribut-Signale: geaenderte Werte nach jedem Schritt melden
	for n, liste in signale do
		for name, sig in liste do
			if name:sub(1, 5) == "attr_" and U.inst[n] then
				local wert = U.inst[n]:GetAttribute(name:sub(6))
				if wert ~= sig.zuletzt then
					sig.zuletzt = wert
					sig:feuere()
				end
			end
		end
	end
	local rs = U.game:GetService("RunService")
	for _, r in render do
		U.wecke(coroutine.create(r.f), dt)
	end
	signal(rs, "RenderStepped"):feuere(dt)
	signal(rs, "PreRender"):feuere(dt)
	signal(rs, "PreSimulation"):feuere(dt)
	signal(rs, "Heartbeat"):feuere(dt)
end

return U
