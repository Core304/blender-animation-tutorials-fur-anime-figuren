# Katalog: tools

<!-- accurig.md -->
---
id: accurig
name: AccuRig (Reallusion)
url: https://www.reallusion.com/auto-rig/accurig/
license_url: https://actorcore.reallusion.com/learn-and-support/faq/accurig
publisher: Reallusion
category: tools
subcategories: [rigs]
license: custom
commercial: true
attribution_required: false
formats: [FBX, USD]
tags: [auto-rig]
added: 2026-07-19
verified: 2026-10-04
status: active
---

# AccuRig (Reallusion)

Free stand-alone auto-rigger for bipeds (and some creature proportions). Export FBX/USD for Unity, Unreal, Blender, etc. Best when the **mesh is 100% your own**.

## Notes

- Terms: Reallusion's own AccuRIG FAQ says the tool is free for personal and commercial use and points to the Reallusion Software EULA (dated May 25th, 2026), which covers all Reallusion products. The EULA has no credit or attribution clause for your project; it only says Reallusion logos and trademarks need approval
- The EULA lets you sell or distribute models and animation assets "only when embedded within games, applications, interactive projects, or in 3D print format". Rigging a mesh does not change that mesh's own licence: the FAQ says "Any model that is rigged with AccuRIG should follow its own EULA"
- The sample characters bundled in AccuRIG and ActorCore motions/content fall under the separate Reallusion Content EULA. Do not assume free AccuRig implies free ActorCore packs
- Windows only, per the same FAQ

## Evidence

- Live product page title/meta: “Free download now! … auto rig tool makes any mesh come to life…”
- Live product page (2026-08-24): still no public EULA URL. Re-check confirms `needs-review`.
- Live [AccuRIG FAQ](https://actorcore.reallusion.com/learn-and-support/faq/accurig) (2026-10-04), question 7: "AccuRIG is a free software/application by Reallusion, it is free for personal and commercial use. For more details please see Reallusion Software EULA."
- Same FAQ (2026-10-04): "The sample characters embedded in AccuRIG are contents made by ActorCore, for any projects use please review the Reallusion Content EULA." and "Any model that is rigged with AccuRIG should follow its own EULA."
- Live [Reallusion Software EULA](https://www.reallusion.com/Content/EULA/AP/EULA_AP.htm) (2026-10-04), "(May 25 th , 2026)": "You may also sell or distribute models and/or animation assets only when embedded within games, applications, interactive projects, or in 3D print format"
- Same EULA (2026-10-04): "Any use of any Reallusion logos or trademarks must be approved by Reallusion." No credit or attribution requirement found in the EULA text

## Related

- [mixamo](../animation/mixamo.md) — alternate auto-rig + clips
- [makehuman](../characters/makehuman.md) — generate bases then rig elsewhere

<!-- als-community.md -->
---
id: als-community
name: Advanced Locomotion System Community
url: https://github.com/PanicPetal/ALS-Community
category: tools
subcategories: [unreal, animation]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, locomotion, character-movement, replication]
ue_versions: "5.4"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# Advanced Locomotion System Community

Community C++ port of Advanced Locomotion System V4 for Unreal Engine: a third-person character locomotion framework with stances, gaits, rotation modes, mantling, ragdoll and footstep handling, rebuilt as a replicated plugin. The source code is MIT licensed. The maintainer now recommends newer locomotion systems for new projects, so treat this as a reference or a base for existing ALS projects.

## Notes

- Canonical URL: the original address `github.com/dyanikoglu/ALS-Community` now redirects to `github.com/PanicPetal/ALS-Community`, which the GitHub API reports as the repository's current full name; the README still links issues and the wiki under the old path
- The README states: "Advanced Locomotion system is built upon pretty outdated animation programming techniques of pre Unreal Engine 5 era, and I highly recommended to utilize other available locomotion systems, such as Epic's Lyra sample project. This repository will only receive engine compatibility fixes from now."
- Version recorded from the README ("for **Unreal Engine 5.4**") and the `.uplugin`, which declares `"EngineVersion": "5.4.0"`; release v4.26 (2024-07-09) is the 5.4 compatibility update and no later release exists
- Supported platforms per the README are Windows and Linux; console, Mac and mobile are "not tested and supported"
- C++ core with an Animation Blueprint; input uses Enhanced Input; setup instructions are on the repository wiki
- The README scopes the licence to "**Source code** of the plugin"; the LICENSE copyright line credits LongmireLocomotion "as developer of the blueprints used as reference for source code"; the original marketplace ALS V4 content is a separate product under Epic's marketplace terms, so check any animations or meshes you take from the sample before redistributing them outside an Unreal project
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2024-07-10; under three years, so no `maintenance` value is set, but the README limits future work to engine compatibility fixes

## Evidence

- `LICENSE` in the repository, `main` branch (2026-10-13): "MIT License Copyright (c) 2020 Doğa Can Yanıkoğlu & LongmireLocomotion as developer of the blueprints used as reference for source code"
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md`, `main` branch (2026-10-13): "**Source code** of the plugin is licensed under MIT license"

## Related

- [pb-character-movement](pb-character-movement.md)
- [kawaii-physics](kawaii-physics.md)
- [gas-documentation](gas-documentation.md)
- [mixamo](../animation/mixamo.md)

<!-- ardour.md -->
---
id: ardour
name: Ardour
url: https://ardour.org
license_url: https://github.com/Ardour/ardour/blob/master/COPYING
category: tools
subcategories: [music, audio-editing]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [WAV, FLAC]
delivery: [desktop-app]
tags: [daw]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# Ardour

A full digital audio workstation for recording, editing and mixing on Linux, macOS and Windows. The source is free; the project asks for payment for its ready-made binaries.

## Notes

- The GPL covers the program. Audio you record and export with it is yours.
- Official binaries are pay-what-you-want with a free demo build; building from source is free.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub source header, `libs/ardour/session.cc` (2026-11-18): "either version 2 of the License, or (at your option) any later version"
- Live GitHub [COPYING](https://github.com/Ardour/ardour/blob/master/COPYING) (2026-11-18): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

<!-- armorpaint.md -->
---
id: armorpaint
name: ArmorPaint
url: https://armorpaint.org
license_url: https://github.com/armory3d/armortools/blob/main/license.md
publisher: ArmorTools
category: tools
subcategories: [painting, textures]
license: Zlib
license_spdx: Zlib
commercial: true
attribution_required: false
formats: [PNG, FBX, OBJ]
delivery: [desktop-app]
tags: [pbr, texture-work]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# ArmorPaint

A 3D PBR texture painting tool: paint colour, roughness, metalness and normal detail directly onto models, then export the maps.

## Notes

- The source is free under the zlib licence; the project sells ready-made builds. Textures you paint are yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [license.md](https://github.com/armory3d/armortools/blob/main/license.md) (2026-11-18): "The zlib/libpng License This software is provided 'as-is', without any express or implied warranty."

<!-- assimp.md -->
---
id: assimp
name: Open Asset Import Library (assimp)
url: https://github.com/assimp/assimp
publisher: assimp team
category: tools
subcategories: [pipeline, conversion]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: [FBX, glTF, OBJ, DAE]
tags: [importer]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Open Asset Import Library (assimp)

BSD-3-Clause multi-format 3D importer/converter for pipeline glue (FBX→glTF, etc.). Commercial redistribution OK with copyright notice; don’t use “assimp” name to endorse products.

## Notes

- `test/models-nonbsd` samples have **separate** creator licenses — don’t ship those blindly
- Pairs with [gltf-transform](gltf-transform.md) / [meshoptimizer](meshoptimizer.md)

## Evidence

- Live LICENSE (2026-08-24): "Redistribution and use of this software in source and binary forms, with or without modification, are permitted"

## Related

- [gltf-transform](gltf-transform.md)
- [meshoptimizer](meshoptimizer.md)
- [google-draco](google-draco.md)

<!-- audacity.md -->
---
id: audacity
name: Audacity
url: https://www.audacityteam.org
publisher: Muse Group
category: tools
subcategories: [audio-editing]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: false
formats: [WAV, FLAC, OGG, MP3, AUP3]
tags: [audio, editor]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Audacity

Muse Group's audio editor (3.7.8 on 2026-08-24). GitHub `LICENSE.txt`: the app is GPLv3; many files are GPLv2-or-later; docs are CC-BY 3.0. FAQ: it "will always remain free". Windows/macOS installers push MuseHub; "Download without MuseHub" links exist. This catalog already prefers [tenacity](tenacity.md) for the telemetry/terms fork. Use Audacity if you need the Muse build. GPL covers the program. Edits inherit the source clip's license.

## Notes

- License evidence is GitHub `LICENSE.txt`, not the marketing homepage (homepage is MuseHub download copy)
- FAQ (2026-08-24) answers "Is Audacity free?" with "always remain free for everyone". That is price, not a second asset license
- Extra MuseHub / cloud-saving terms were not fetched as a separate legal PDF on 2026-08-24. If you sign into Muse services, read those
- Checklist: GPL text on GitHub, commercial use of the *program* under GPL, docs CC-BY, MuseHub is a storefront not an asset EULA, named company, not blocklisted, tool vs recording ownership split
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The project says "licensed GPLv3"; many files are GPLv2-or-later, but the project makes no "or later" statement for the program as a whole.

## Evidence

- Live GitHub `LICENSE.txt` (2026-08-24): "Audacity is released under the GNU General Public License version 3 (GPLv3)"
- Same file (2026-08-24): "Documentation is distributed under a Creative Commons-Attribution license. (CC-BY 3.0)"
- Live FAQ (2026-08-24): "will always remain free for everyone"

## Related

- [tenacity](tenacity.md)
- [lmms](lmms.md)
- [jsfxr](jsfxr.md)
- [../audio/kenney-impact-sounds](../audio/kenney-impact-sounds.md)

<!-- basis-universal.md -->
---
id: basis-universal
name: Basis Universal
url: https://github.com/BinomialLLC/basis_universal
publisher: Binomial
category: tools
subcategories: [compression, textures]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [basis, ktx2]
tags: [pipeline]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Basis Universal

Apache 2.0 GPU texture transcoder / supercompression (often paired with KTX2). Standard for shipping compressed textures across devices.

## Notes

- Pair with [ktx-software](ktx-software.md) for KTX2 containers

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "Apache License Version 2.0, January 2004"

## Related

- [ktx-software](ktx-software.md)
- [meshoptimizer](meshoptimizer.md)

<!-- beehave.md -->
---
id: beehave
name: Beehave
url: https://github.com/bitbrain/beehave
publisher: bitbrain
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [behavior-tree, ai]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Beehave

Behavior tree addon for Godot 4 that gives enemy and NPC logic a visible structure instead of a growing pile of state booleans. Trees are built as node hierarchies in the scene tree, so composites, decorators, and leaf actions are editable and inspectable with the normal editor tooling. MIT licensed, which means it can ship inside a closed commercial build with no source obligation.

## Notes

- Trees live in the scene tree as real nodes, so the editor debugger shows which branch is ticking, which is the main practical advantage over a hand-rolled state machine
- Ticks are driven by a BeehaveTree node; throttle it on a timer rather than every frame for crowds
- Leaf actions are GDScript classes you write, so the addon is structure, not behavior; budget time for the actions themselves
- MIT requires the copyright notice be included somewhere in your distribution, commonly a third-party credits screen; this is not user-facing attribution in the CC-BY sense
- Overlaps with LimboAI in purpose; Beehave is pure GDScript and installs by copying a folder, LimboAI ships as a compiled extension

## Evidence

- `LICENSE` in the repository, `godot-4.x` branch (2026-08-24): "MIT License Copyright (c) 2023 bitbrain"
- Same file (2026-08-24): "to deal in the Software without restriction"

## Related

- [limboai](limboai.md)
- [phantom-camera](phantom-camera.md)
- [dialogic](dialogic.md)
- [godot-input-helper](godot-input-helper.md)

<!-- beepbox.md -->
---
id: beepbox
name: BeepBox
url: https://www.beepbox.co/
publisher: John Nesky
category: tools
subcategories: [music]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [WAV, MP3, MIDI, JSON]
delivery: [web-app]
tags: [chiptune, browser, sequencer, retro]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# BeepBox

Browser-based chiptune sequencer. A song is stored in the page URL, so sharing a link shares the song. An offline version is offered for download, and the source is MIT.

## Notes

- The MIT licence covers the program and its synth code; the site says you can use the synth code to play BeepBox songs in your own JavaScript projects
- Songs you write are your own; the site does not claim them
- `formats` lists the export options in the editor's export dialog (`editor/ExportPrompt.ts`: .wav, .mp3, .mid, .json, .html); the homepage text quoted below does not name them

## Evidence

- Live homepage (2026-09-26): "You can download and use the source code under the MIT license. In particular, you can use the synth code as demonstrated here to play BeepBox songs in your own JavaScript projects!"
- Live homepage (2026-09-26): "BeepBox is a passion project, and will always be free to use."
- Live GitHub `editor/ExportPrompt.ts` (2026-09-26): export options ".wav", ".mp3", ".mid", ".json (for any BeepBox version)" and ".html (opens BeepBox)"
- Live GitHub `johnnesky/beepbox` `LICENSE.md` (2026-09-26): "MIT License", "Copyright (c) 2012-2024 John Nesky and contributing authors"

## Related

- [bosca-ceoil-blue](bosca-ceoil-blue.md)
- [furnace](furnace.md)
- [jsfxr](jsfxr.md)

<!-- bfxr.md -->
---
id: bfxr
name: Bfxr
url: https://www.bfxr.net
publisher: Stephen Lavelle
category: tools
subcategories: [sfx-generator]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [WAV]
delivery: [web-app]
tags: [sfx, procedural, retro, browser, chiptune]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Bfxr

increpare's browser sfxr descendant (current app is Bfxr2 in JavaScript). More parameters than [jsfxr](jsfxr.md), plus a port of obiwannabe's footstep generator. Use it when ChipTone's CC0 output grant is what you wanted and jsfxr is too thin, knowing this page does **not** CC0 the WAVs. The software is MIT. Homepage About does not discuss output ownership. Sounds you generate are not a redistribution of someone else's pack, but that is inferred, not quoted.

## Notes

- App: [bfxr.net](https://www.bfxr.net). Source: [github.com/increpare/bfxr2](https://github.com/increpare/bfxr2) `LICENSE` (MIT, Stephen Lavelle)
- Export is WAV via Ctrl+E. `.bfxr` / `.bcol` are project files, not engine assets
- Old Flash Bfxr is linked as `/v1`. This entry is the JS rewrite
- Checklist: MIT file on GitHub, commercial use of the *code* allowed, no NC/ND, not a marketplace, named author, not blocklisted, tool vs WAV ownership unquoted (unlike ChipTone)

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "MIT License Copyright (c) 2021 Stephen Lavelle"
- Same file (2026-08-24): "Permission is hereby granted, free of charge"
- Live homepage About (2026-08-24): "Bfxr is an open-source tool based on drpetter's sfxr" (no output license)

## Related

- [jsfxr](jsfxr.md)
- [chiptone](chiptone.md)
- [tenacity](tenacity.md)
- [../audio/kenney-interface-sounds](../audio/kenney-interface-sounds.md)

<!-- blender-cell-fracture.md -->
---
id: blender-cell-fracture
name: Cell Fracture (Blender extension)
url: https://extensions.blender.org/add-ons/cell-fracture/
category: tools
subcategories: [blender-addon, destruction]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [blender-extension]
tags: [blender, fracture, debris, cell-fracture]
added: 2026-09-23
verified: 2026-09-23
status: active
---

# Cell Fracture (Blender extension)

Blender's long-standing fracture tool, now distributed as an official extension. Select a mesh, run Cell Fracture, and it splits the object into convex pieces, which is how most pre-broken debris for games is made. Several Godot destruction add-ons, [godot-destruction-plugin](godot-destruction-plugin.md) among them, expect their fragments to come from here.

## Notes

- Install it from Blender's Extensions panel (Blender 4.2 or newer); it is no longer bundled as a built-in add-on
- **The GPL covers the tool, not what you make with it.** Fragments you export from your own meshes are yours, as with any GPL editor (see [`docs/licenses.md`](../../docs/licenses.md))
- Version 0.2.1, maintained by "Community", with copyright held by ideasman42, phymec and Sergey Sharybin
- Keep the piece count low for real-time physics: tens of rigid bodies, not hundreds. The Godot C# add-on Destructibles suggests 5 to 50

## Evidence

- Live extension package `blender_manifest.toml` (2026-09-23): `license = ["SPDX:GPL-3.0-or-later"]`, `blender_version_min = "4.2.0"`, `version = "0.2.1"`
- Live extension page (2026-09-23): "License GNU General Public License v3.0 or later"

## Related

- [blender](blender.md)
- [godot-destruction-plugin](godot-destruction-plugin.md)
- [voronoishatter](voronoishatter.md)

<!-- blender.md -->
---
id: blender
name: Blender
url: https://www.blender.org
category: tools
subcategories: [modeling, animation]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [Blend, glTF, FBX, OBJ, USD]
tags: [dcc]
added: 2026-08-25
verified: 2026-08-25
status: active
---

# Blender

Free 3D DCC (model, UV, rig, animate, simulate). Listed here because GTA-format add-ons such as [Sollumz](sollumz.md) require Blender 4.0+, and the catalog had no blender.org tool entry. Software is GNU GPL. Artwork you make in it is a separate question, answered on blender.org.

## Notes

- Live FAQ "Can I use Blender commercially?": yes, and creations are the artist's property. That is the output-ownership statement.
- Source at blender.org is GPL Version 2 or later. Binary distributions are GPL Version 3 or later. Add-ons that use the Blender Python API are GPL if published.
- `.blend` files are program output and "the sole copyright of the user," unless you embed Python that pulls in other licensed code.
- Splash, icons, and the Blender logo are not a free asset pack. Do not ship the trademarked logo as game art.
- Blender Studio CC0/CC-BY bundles are separate catalog entries (Human Base Meshes, Ellie poses), not this tool.

## Evidence

- Live FAQ "Can I use Blender commercially?" (2026-08-25): "Any creation you make as an artist with Blender is your sole property"
- Live FAQ "Can I license .blend files myself?" (2026-08-25): "The output of Blender, in the form of .blend files, is considered program output"
- Live `/about/license/` (2026-08-25): "GNU GPL Version 2 or later" (source); binaries "GNU GPL Version 3 or later"

## Related

- [sollumz](sollumz.md)
- [gimp](gimp.md)
- [../characters/blender-human-base-meshes](../characters/blender-human-base-meshes.md)
- [../animation/blender-ellie-poses](../animation/blender-ellie-poses.md)

<!-- blockbench.md -->
---
id: blockbench
name: Blockbench
url: https://www.blockbench.net
publisher: JannisX11
category: tools
subcategories: [modeling, animation]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: false
formats: [glTF, BBMODEL]
tags: [low-poly, editor]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Blockbench

Lightweight low-poly modeling / UV / animation editor. Ideal companion to Kenney/KayKit style pipelines. Homepage: free for any project, open source under GPL. GitHub SPDX is GPL-3.0. Tool license is not the license of models you make.

## Notes

- Source: [github.com/JannisX11/blockbench](https://github.com/JannisX11/blockbench). LICENSE file path 404 as `LICENSE` / `LICENSE.md` on 2026-08-24; SPDX metadata and homepage GPL sentence are the evidence
- Exports glTF and `.bbmodel`. Keep `.bbmodel` as working file; ship glTF
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The repository ships the stock GPLv3 text with no "or later" election of its own.

## Evidence

- Live homepage (2026-08-24): "free to use for any type of project, forever, no strings attached"
- Same page (2026-08-24): "open source under the GPL license"
- Live GitHub SPDX (2026-08-24): "GPL-3.0"

## Related

- [../3d/magicavoxel](../3d/magicavoxel.md)
- [goxel](goxel.md)
- [pixelorama](pixelorama.md)

<!-- bosca-ceoil-blue.md -->
---
id: bosca-ceoil-blue
name: Bosca Ceoil Blue
url: https://yurisizov.itch.io/boscaceoil-blue
publisher: Yuri Sizov
category: tools
subcategories: [music]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [WAV, MIDI]
delivery: [desktop-app]
tags: [sequencer, beginner-friendly, chiptune]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Bosca Ceoil Blue

Beginner-friendly pattern sequencer for writing game music, a Godot-based port of Terry Cavanagh's Bosca Ceoil by Yuri Sizov. This is the maintained line: the original `TerryCavanagh/boscaceoil` repository is archived on GitHub (read 2026-09-26), while Blue runs on Windows, macOS, Linux and in the browser.

## Notes

- **Which Bosca Ceoil:** this entry is the Blue port. The original Adobe AIR program is not listed separately; its repository is archived and Blue reimplements it
- Exports WAV, MIDI and XM per the itch page (XM is not in the catalog's format list, so `formats` leaves it out)
- The MIT licence covers the program. Blue's `LICENSE` also carries the original Bosca Ceoil BSD-style notice for the code it reimplements; keep both if you redistribute the program
- The author, in the itch comments, on music made with it: "The tool is provided under the MIT license. This means that you can use it for both non-commercial and commercial work"

## Evidence

- Live itch page (2026-09-26): "Bosca Ceoil Blue is absolutely free and provided under a permissive open source license" and metadata "Code license MIT License"
- Live itch page (2026-09-26): "Export your creations to WAV, MIDI, and XM. Share them with the world, or use them for your next game or video!"
- Live GitHub `YuriSizov/boscaceoil-blue` `LICENSE` (2026-09-26): "MIT License", "Copyright (c) 2025 Yuri Sizov and contributors", followed by "This application is based on and reimplements code or parts of code from Bosca Ceoil by Terry Cavanagh, distributed under a BSD-2-Clause-Views license"

## Related

- [beepbox](beepbox.md)
- [lmms](lmms.md)
- [furnace](furnace.md)

<!-- cascadeur.md -->
---
id: cascadeur
name: Cascadeur
url: https://cascadeur.com
license_url: https://cascadeur.com/plans
publisher: Nekki
category: tools
subcategories: [animation]
license: custom
commercial: unknown
attribution_required: unknown
formats: [FBX]
delivery: [desktop-app]
tags: [humanoid]
added: 2026-11-18
verified: 2026-11-18
status: needs-review
---

# Cascadeur

A 3D character animation tool built around physics assistance: auto-posing, ballistic trajectories and balance help for keyframe animation. It has a free plan beside paid Indie and Pro plans.

## Notes

- Review: read the Free plan's limits on commercial use and export, which the plans page summary does not state plainly.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live [plans page](https://cascadeur.com/plans) (2026-11-18): "Get Indie Everything on Free, plus: Export to..." (the page lists a Free plan with Indie and Pro above it)

<!-- cheetah-texture-packer.md -->
---
id: cheetah-texture-packer
name: Cheetah Texture Packer
url: https://github.com/scriptum/Cheetah-Texture-Packer
category: tools
subcategories: [atlas, pipeline]
license: LGPL-3.0-only
license_spdx: LGPL-3.0-only
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app, cli]
tags: [spritesheet]
added: 2026-09-30
verified: 2026-10-04
status: active
maintenance: inactive
---

# Cheetah Texture Packer

Qt sprite atlas packer built on an aggressive MaxRects bin-packing heuristic, with a GUI and a command-line mode (crop, merge duplicates, rotate, extrude, square atlases). It writes a PNG atlas plus a plain-text `.atlas` index. The author calls it a research implementation that was never released, so there are no binaries: you build it from source with Qt.

## Notes

- Maintenance: no push to the GitHub repository scriptum/Cheetah-Texture-Packer since 2016-11-05, per the GitHub API on 2026-09-30.
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The repository `LICENSE` is the LGPL version 3 text, and no source file header, `.pro` file or README line says "only" or "or later" (re-checked 2026-10-04 across the `.cpp`, `.h` and `.pro` files in `src/`). Commercial stance and credit are not in doubt
- The LGPL covers the packer. Atlases and `.atlas` files you generate from your own sprites are your output, and the LGPL does not claim them. Redistributing a modified packer is the LGPL event, not shipping a game with its atlases
- The `.atlas` index uses the same layout as the author's UBFG bitmap-font generator. You write the loader yourself
- Source only. Expect to fix Qt 5/6 build details

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "GNU LESSER GENERAL PUBLIC LICENSE Version 3, 29 June 2007"
- Live GitHub README (2026-09-30): "This tool was created as research implementation and never been released."
- GitHub API (2026-09-30): `license.spdx_id` "LGPL-3.0", `pushed_at` 2016-11-05, not archived
- Shallow clone of the default branch (2026-10-04): `LICENSE` still opens "GNU LESSER GENERAL PUBLIC LICENSE Version 3, 29 June 2007"; a grep of every `.cpp`, `.h` and `.pro` file in `src/` and the README for "licen", "GPL" and "later version" found no licence header or version statement

## Related

- [free-tex-packer](free-tex-packer.md)
- [gdx-texture-packer-gui](gdx-texture-packer-gui.md)
- [ezspritesheet](ezspritesheet.md)

<!-- chiptone.md -->
---
id: chiptone
name: ChipTone
url: https://sfbgames.itch.io/chiptone
publisher: SFB Games
category: tools
subcategories: [sfx-generator]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [WAV]
delivery: [web-app]
tags: [sfx, procedural, retro, chiptune, browser]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# ChipTone

SFBGames HTML5 (plus Windows/Mac) sound-effect generator in the sfxr/Bfxr family, with a sampler and sequencer still in development. Use it when jsfxr's one-shot oscillator is too thin. The itch page grants CC0 on **sounds you create**. The application's own source license is not published on that page.

## Notes

- Live LICENCE section: generated sounds are CC0 for any purpose, commercial or otherwise. itch Asset license field matches: Creative Commons Zero v1.0 Universal
- That grant is on output, not on redistributing the ChipTone app. Tool-vs-output split is explicit for sounds and silent for the Haxe/OpenFL source
- Status on itch: In development. Expect UI and sequencer changes
- Descended from as3sfxr / sfxr / Bfxr. jsfxr remains the faster "press Pickup and export WAV" option
- Runs in browser; desktop builds are optional

## Evidence

- Live itch page, LICENCE (2026-08-24): "FREE to use for any purpose, commercial or otherwise, under the CC0 licence"
- Same page, More information table (2026-08-24): Asset license "Creative Commons Zero v1.0 Universal"

## Related

- [jsfxr](jsfxr.md)
- [tenacity](tenacity.md)
- [../audio/kenney-interface-sounds](../audio/kenney-interface-sounds.md)
- [../audio/kenney-impact-sounds](../audio/kenney-impact-sounds.md)

<!-- cloudcompare.md -->
---
id: cloudcompare
name: CloudCompare
url: https://www.cloudcompare.org
category: tools
subcategories: [pipeline]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [LAS, E57, PLY, OBJ]
tags: [lidar, point-cloud]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# CloudCompare

Point-cloud / mesh tool for lidar cleanup, alignment, and sampling down to something an engine can swallow. Download page: "Free as in Free speech". Wiki License page: **CCLib** (core algorithms) is LGPL 2.0 and "can be integrated in any commercial or non-commercial project" if you share modifications of that lib; **CloudCompare the app** plus qCC_db / qCC_io / qCC_gl are GPL 2.0. `license.txt` in GitHub matches GPL-2-or-later for the program. Use the app on your clouds. Do not copy qCC_* into a closed engine without GPL.

## Notes

- Wiki: [cloudcompare.org/doc/wiki/index.php?title=License](https://www.cloudcompare.org/doc/wiki/index.php?title=License) (last edited 2015; still the page they link)
- Homepage fetch via HTML-to-markdown failed on 2026-08-24; download and wiki pages returned 200 as text
- Global Shift exists because lidar is in Earth coordinates. Apply it before export or your mesh is 1e6 units from origin
- Checklist: license on wiki + GitHub, commercial use of the *app* under GPL / CCLib under LGPL, no NC/ND, not a marketplace, named project, not blocklisted, lib vs app split recorded, output ownership unquoted
- The bundled `license.txt` is the project's own header, not stock license text: it elects "version 2 or later", so the SPDX identifier is `GPL-2.0-or-later`.

## Evidence

- Live GitHub `license.txt` (2026-09-22): "the Free Software Foundation; version 2 or later of the License"
- Live wiki License (2026-08-24): "The license of the CCLib library ... is LGPL version 2.0"
- Same page (2026-08-24): "can be integrated in any commercial or non-commercial project"
- Same page (2026-08-24): "The license of the other components is GPL (version 2.0)"
- Live GitHub `license.txt` (2026-08-24): "under the terms of the GNU General Public License ... version 2 or later"

## Related

- [meshlab](meshlab.md)
- [instant-meshes](instant-meshes.md)
- [../environment/opentopography](../environment/opentopography.md)
- [osm2world](osm2world.md)

<!-- colmap.md -->
---
id: colmap
name: COLMAP
url: https://colmap.github.io
category: tools
subcategories: [photogrammetry, pipeline]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: [BIN, TXT, PLY, OBJ]
tags: [mvs]
added: 2026-08-24
verified: 2026-11-09
status: active
---

# COLMAP

ETH Zurich / UNC Chapel Hill Structure-from-Motion and Multi-View Stereo pipeline with a GUI, CLI, and PyCOLMAP. Same job as Meshroom: photos in, sparse cameras plus dense mesh/point cloud out. The library is the "new BSD" license (BSD-3-Clause). `LICENSE` (named `COPYING.txt` until 2026-09-12) warns that building against COLMAP's dependencies "may affect the resulting COLMAP license." Pages fetched on 2026-11-09 do not assign a license to exported reconstructions. Your photos, and whatever they depict, stay outside the BSD grant.

## Notes

- Homepage: [colmap.github.io](https://colmap.github.io). License file: [colmap/colmap `LICENSE`](https://github.com/colmap/colmap/blob/main/LICENSE)
- Sample datasets on demuc.de are for tutorials. Do not treat them as a CC0 kit
- Incremental SfM wants overlap. Phone bursts of a prop on a turntable work; random holiday folders usually do not
- Learned features (ALIKED, LoMa) need ONNX at build time. Default is SIFT
- Checklist: BSD text visible, commercial redistribution of the *software* permitted with notice, no NC/ND, not a marketplace, ETH/UNC named, not blocklisted, tool vs export ownership unquoted

## Evidence

- Live `LICENSE` (2026-11-09): "The COLMAP library is licensed under the new BSD license"
- Same file (2026-11-09): "Redistribution and use in source and binary forms, with or without modification, are permitted"
- Same file (2026-11-09): "Building COLMAP with these dependencies may affect the resulting COLMAP license"

## Related

- [meshroom](meshroom.md)
- [meshlab](meshlab.md)
- [cloudcompare](cloudcompare.md)
- [instant-meshes](instant-meshes.md)
- [assimp](assimp.md)

<!-- color-oracle.md -->
---
id: color-oracle
name: Color Oracle
url: https://colororacle.org/
category: tools
subcategories: [accessibility]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [colorblind]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Color Oracle

Free full-screen colorblindness simulator (Windows/Mac/Linux) for deuteranopia/protanopia/tritanopia checks. Design-time a11y tool, not an in-game filter.

## Notes

- Site points to GitHub: [color-oracle](https://github.com/nvkelso/color-oracle) (Mac) and [color-oracle-java](https://github.com/nvkelso/color-oracle-java) (Win/Linux).
- Complements [sim-daltonism](sim-daltonism.md) / [daltonlens](daltonlens.md).

## Evidence

- colororacle.org: “Color Oracle is open source, available on GitHub…” (homepage returned 406 on 2026-08-24)
- Live `LICENSE.txt` (color-oracle-java) (2026-08-24): **The MIT License (MIT)** — use/modify/sell permitted.

## Related

- [sim-daltonism](sim-daltonism.md)
- [daltonlens](daltonlens.md)
- [ubisoft-chroma](ubisoft-chroma.md)

<!-- creature-2d-runtimes.md -->
---
id: creature-2d-runtimes
name: Creature 2D Runtimes (Godot)
url: https://github.com/kestrelm/Creature_Godot
publisher: Kestrel Moon Studios
category: tools
subcategories: [animation]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: []
delivery: [godot-project]
tags: [2d, soft-body, godot]
added: 2026-07-19
verified: 2026-11-18
status: active
maintenance: inactive
---

# Creature 2D Runtimes (Godot)

Godot plugin/runtime for Creature mesh-deformation 2D animation. **Apache 2.0** for users without a paid Creature editor license (Creature owners get a separate more permissive runtime license). Editor is paid — this entry is the **runtime**, not free Creature content.

## Notes

- Maintenance: no push to the GitHub repository kestrelm/Creature_Godot since 2020-06-07, per the GitHub API on 2026-09-26.
- Repo: `kestrelm/Creature_Godot` (Godot 3 path under `creaturegodot3/`)
- **Godot 3 only, and unmaintained.** Checked 2026-09-23: last push 2020-06-07, no GitHub releases, and the README refers only to Godot 3. There is no Godot 4 runtime in the repository. It is listed beside the Godot 4 add-ons for completeness, not because it runs in Godot 4; porting it is on you
- Other engine runtimes exist under Kestrel Moon — verify each repo’s LICENSE
- Sample UtahRaptor art in demos may have separate credits (Emily Willoughby)

## Evidence

- Live `LICENSE.md` (2026-07-19): Apache License Version 2.0
- Live README License section: non-owners use Apache; Creature license holders use included Creature License (publish/sell without Apache notice requirements)
- Re-read [at the source](https://github.com/kestrelm/Creature_Godot/blob/master/LICENSE.md) (2026-11-18): unchanged, “Apache License Version 2.0, January 2004”

## Related

- [meta-animated-drawings](../animation/meta-animated-drawings.md)
- [dialogic](dialogic.md)
- [pixelorama](pixelorama.md)

<!-- daltonlens.md -->
---
id: daltonlens
name: DaltonLens
url: https://github.com/DaltonLens/DaltonLens
publisher: Nicolas Burrus
category: tools
subcategories: [accessibility]
license: BSD-2-Clause
license_spdx: BSD-2-Clause
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [colorblind, simulator]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# DaltonLens

BSD-2-Clause desktop color-vision-deficiency simulator/filter. Free commercial use with copyright notice retained. Cross-check UI contrast with Chroma/Color Oracle workflows.

## Notes

- Not ColorADD (proprietary — [`docs/high-risk.md`](../../docs/high-risk.md))
- Design-time tool; CVD simulation ≠ fixing contrast ratios

## Evidence

- Live LICENSE (2026-07-19): BSD 2-Clause Copyright (c) 2017 Nicolas Burrus — redistribution permitted with notice
- Re-read [at the source](https://github.com/DaltonLens/DaltonLens/blob/master/LICENSE) (2026-11-18): unchanged, “Copyright (c) 2017, Nicolas Burrus All rights reserved. Redistribution and use in source and binary forms, with or without modification, are permitted”

## Related

- [sim-daltonism](sim-daltonism.md)
- [ubisoft-chroma](ubisoft-chroma.md)
- [color-oracle](color-oracle.md)

<!-- defold.md -->
---
id: defold
name: Defold
url: https://defold.com
license_url: https://defold.com/license/
publisher: Defold Foundation
category: tools
subcategories: [engine]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [2d]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# Defold

A free game engine for 2D and 3D games with Lua scripting and small builds for desktop, mobile, web and consoles.

## Notes

- The Defold License is derived from Apache 2.0; your own game can use a different licence but must comply with it.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live [The Defold License](https://defold.com/license/) (2026-11-18): "The license is derived from Apache 2.0 and explains what you may build, distribute, modify, and commercialize when you use Defold or derivative works."
- Same page (2026-11-18): "Your game or project can have a different license, but it still needs to comply with the original one."

<!-- dialogic.md -->
---
id: dialogic
name: Dialogic
url: https://github.com/dialogic-godot/dialogic
publisher: Dialogic
category: tools
subcategories: [godot, dialogue, ui]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [branching-dialogue]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Dialogic

Visual dialogue and timeline editor for Godot. Useful for in-game notifications, tickets, or narrative UI without building a dialogue system from scratch. Dialogic 2 requires at least Godot 4.5. Keep the MIT notice if you redistribute addon sources.

## Notes

- README: Godot 3.x used Dialogic 1.x; current tree is Dialogic 2
- Software license is MIT; it does not license your written dialogue content
- AssetLib / git submodule install; pin a release for shipping projects

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"
- Live README (2026-08-24): "This project is licensed under the terms of the MIT license"

## Related

- [godot-input-helper](godot-input-helper.md)
- [godot-guide](godot-guide.md)

<!-- dlgsystem.md -->
---
id: dlgsystem
name: DlgSystem
url: https://github.com/NotYetGames/DlgSystem
category: tools
subcategories: [unreal, dialogue]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, dialogue-graph, branching-dialogue, blueprint, narrative]
ue_versions: "5.6-5.8"
added: 2026-10-13
verified: 2026-10-13
status: active
publisher: Not Yet
---

# DlgSystem

Dialogue plugin for Unreal Engine with its own graph editor: each dialogue is an asset of linked speech and choice nodes, with conditions, events and per-participant variables wired in the graph. Full Blueprint and C++ access, so writers can work in the editor while programmers hook conditions and events into game code. The source on GitHub is MIT licensed and can ship inside a closed commercial game.

## Notes

- Supported versions come from the README, which states "Supported Unreal versions: `5.6`, `5.7`, `5.8`"; the `.uplugin` itself declares `"EngineVersion" : "ANY_VERSION"`, so the README is the version claim to trust
- Older engine versions live on their own branches, which the README says "are kept but not updated anymore"
- Free install is a git clone (or ZIP) of the repository into `YourProject/Plugins/DlgSystem`, which needs a C++ project to compile the plugin; the Marketplace/Fab listing is paid and exists to supply prebuilt binaries, and the README says it moved from free to "a small fee" because of the cost of maintaining binaries per engine target
- Graph-based, unlike SUDS which is script-based; closer in shape to Mountea Dialogue System, but MIT rather than MPL-2.0
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL, LGPL and CC-BY-SA; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-06-22

## Evidence

- `LICENSE.txt` in the repository, `master` branch (2026-10-13): "MIT License Copyright (c) Csaba Molnar & Daniel Butum. All Rights Reserved."
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md`, `master` branch (2026-10-13): "Supported Unreal versions: `5.6`, `5.7`, `5.8`"

## Related

- [suds](suds.md)
- [mountea-dialogue-system](mountea-dialogue-system.md)
- [flowgraph](flowgraph.md)
- [dialogic](dialogic.md)

<!-- dn-famitracker.md -->
---
id: dn-famitracker
name: Dn-FamiTracker
url: https://github.com/Dn-Programming-Core-Management/Dn-FamiTracker
category: tools
subcategories: [music]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [nes, tracker, chiptune, retro, windows]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Dn-FamiTracker

Maintained fork of FamiTracker, the classic NES and Famicom tracker. The GitHub description calls it "modifications and improvements for 0CC-FamiTracker". Use it if you want the FamiTracker workflow and module format with current bug fixes. Windows only. The latest release is Dn0.5.3.0 (2026-05-25), and the repository was last pushed on 2026-09-23 (read 2026-09-30).

## Notes

- The application is GPL-3.0-or-later. It inherits FamiTracker and 0CC-FamiTracker code, which was GPLv2-or-later. Music you write and render to WAV is your own
- Its components carry their own licences: emu2413, emu2149 and JSON for Modern C++ are MIT, Blip_buffer is LGPL-2.1, libsamplerate is BSD-2-Clause, and the Mesen cores are GPLv3-or-later
- **NSF driver, only if you ship music inside a NES ROM:** Dn-FT's own driver changes are MIT-0. But `LICENSE.md` says the original FamiTracker driver is "source-available, under no explicit license". Its permission is only "presumed". Read `Source/drivers/asm/LICENSE.md` before building a commercial NES release on it, or use [famistudio](famistudio.md), whose sound engine has an explicit permissive notice
- NSFPlay is used "under an informal license", per the same file

## Evidence

- Live GitHub `LICENSE.md` (2026-09-30): "The application is distributed under the GPLv3+ license, or any later version"
- Same file (2026-09-30): "Dn-FT NSF driver modifications are under MIT-0"
- Live `Source/drivers/asm/LICENSE.md` (2026-09-30): "It is instead source-available, under no explicit license"

## Related

- [famistudio](famistudio.md)
- [furnace](furnace.md)
- [milkytracker](milkytracker.md)

<!-- dragonbones.md -->
---
id: dragonbones
name: DragonBones runtimes
url: https://github.com/DragonBones/DragonBonesJS
publisher: DragonBones team
category: tools
subcategories: [animation]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [JSON, PNG]
delivery: [library]
tags: [2d-animation]
added: 2026-11-18
verified: 2026-11-18
status: needs-review
---

# DragonBones runtimes

Runtimes for DragonBones 2D skeletal animation, for playing DragonBones exports in JavaScript engines; companion runtimes exist for other engines.

## Notes

- This entry covers the runtimes in the DragonBonesJS repository. The DragonBones Pro editor is a separate download with its own terms.
- Review: read the DragonBones Pro editor's terms, which this entry does not cover yet.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [LICENSE](https://github.com/DragonBones/DragonBonesJS/blob/master/LICENSE) (2026-11-18): "The MIT License (MIT) Copyright (c) 2012-2025 The DragonBones team and other contributors."

<!-- espeak-ng.md -->
---
id: espeak-ng
name: eSpeak NG
url: https://github.com/espeak-ng/espeak-ng
publisher: eSpeak NG
category: tools
subcategories: [speech]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [WAV, espeak-ng-data]
tags: [tts, offline]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# eSpeak NG

Formant (robotic) TTS for 100+ languages. Useful for placeholder VO, accessibility debug lines, and tiny footprints where neural models are overkill. The program is GPL-3.0 or later (`COPYING`). GitHub README also notes a BSD-2 `getopt.c` exception on Windows. Pages fetched on 2026-08-24 do not say the WAV you synthesize is yours. Shipping the *engine* inside a closed game is a GPL event. Shipping a bounced line *may* not be; that split is inferred. Prefer [piper-plus](piper-plus.md) / [kokoro-82m](kokoro-82m.md) when you need MIT/Apache TTS code.

## Notes

- Evidence: repo README "License Information" plus `COPYING` (GPL v3). GitHub SPDX `GPL-3.0`
- `espeak-ng-data` (voices, dictionaries) lives in-tree under the same GPL. Do not treat voices as a separate Apache grant
- This is why Piper Plus advertises "without espeak-ng"
- Checklist: license file visible, commercial use of the *program* under GPL, no NC/ND, not a marketplace, named org, not blocklisted, engine vs WAV unquoted
- The project states "GPL version 3 or later", so the SPDX identifier is `GPL-3.0-or-later`. The bundled `getopt.c` is BSD-2-Clause.

## Evidence

- Live GitHub README (2026-09-22): "eSpeak NG Text-to-Speech is released under the GPL version 3 or later license"
- Live GitHub README, License Information (2026-08-24): "released under the GPL version 3 or later license"
- Live `COPYING` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [piper-plus](piper-plus.md)
- [kokoro-82m](kokoro-82m.md)
- [sherpa-onnx](sherpa-onnx.md)
- [melotts](melotts.md)

<!-- ezspritesheet.md -->
---
id: ezspritesheet
name: EzSpriteSheet
url: https://github.com/z64me/EzSpriteSheet
category: tools
subcategories: [atlas, pipeline]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: true
attribution_string: "EzSpriteSheet <z64.me>"
formats: [PNG]
delivery: [desktop-app]
tags: [spritesheet, webp, windows]
added: 2026-09-30
verified: 2026-10-04
status: needs-review
---

# EzSpriteSheet

Sprite sheet packer by z64me. Point it at a folder and it packs, trims, rotates, pads and de-duplicates sprites, reads animated GIF and WebP, detects pivot points, and lets you write your own export modules. The v1.0.0 release (2022-01-23) ships a Windows build. C/SDL2 and JavaScript canvas loaders are in the repo.

## Notes

- Ambiguity 1, a credit on your product: the same `LICENSE.md` that names the GPL adds an "EULA" saying that if you use EzSpriteSheet to build something, "you agree" to credit `EzSpriteSheet <z64.me>` visibly in your product's credits. That is a condition on your game, not on the tool's code, and it sits oddly next to the GPL, which does not reach your packed sheets. Until the author clarifies, treat the credit as required. `attribution_required: true` reflects that clause, not the GPL
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The text says "GNU GPL3" without "only" or "or later"
- The GPL covers the program. Sheets and metadata you export from your own art are your output. Redistributing a modified EzSpriteSheet is the GPL event. The paid "commercial license" is for reusing or rebranding its code, not for shipping games made with its output
- The repository was last pushed on 2026-06-11, so it is not inactive
- Still open on 2026-10-04: whether the "EULA" credit clause is a binding condition on products built with the tool or a request, and how it squares with the GPL. `LICENSE.md` is unchanged and no source file of the project's own carries a licence header. Only the author can settle it
- Review: ask the author whether the EULA credit clause binds products built with the tool.

## Evidence

- Live GitHub `LICENSE.md` (2026-09-30): "EzSpriteSheet is released under the GNU GPL3 license."
- Same file (2026-09-30): "Visibly attribute `EzSpriteSheet <z64.me>` in your product's credits."
- Same file (2026-09-30): "A commercial license is available for those wishing to reuse or rebrand its code"
- Live GitHub `LICENSE.md` re-read (2026-10-04): unchanged; "EzSpriteSheet is released under the GNU GPL3 license." and "If you use EzSpriteSheet to build something awesome, you agree to do the following:". GitHub API `license.spdx_id` "NOASSERTION", `pushed_at` 2026-06-11. A grep of the cloned repository for "GPL", "licen" and "later version" found the same "GNU GPL3" sentence in `README.md`, an About-dialog string in `src/gui/qt/mainwindow.cpp` ("Updates, support, license, and source code are available on my website"), and third-party headers in `dep/`; no "or later" or "only" anywhere

## Related

- [free-tex-packer](free-tex-packer.md)
- [gdx-texture-packer-gui](gdx-texture-packer-gui.md)
- [cheetah-texture-packer](cheetah-texture-packer.md)

<!-- famistudio.md -->
---
id: famistudio
name: FamiStudio
url: https://famistudio.org/
publisher: BleuBleu
category: tools
subcategories: [music]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, mobile-app]
tags: [nes, chiptune, sequencer, retro]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# FamiStudio

NES and Famicom music editor with a piano-roll interface instead of a tracker grid, so it is easier for people who don't read tracker columns. It covers the 2A03 and the expansion audio chips. It exports WAV, MP3 and OGG for any engine, and NSF, ROM and assembly for real NES homebrew. It runs on Windows, macOS, Linux and Android, and is actively maintained: 4.5.3 was released on 2026-08-10.

## Notes

- MIT covers the application. Music you write and render is your own
- For NES homebrew, the bundled sound engine (`SoundEngine/famistudio_*.s`) has its own all-permissive notice. You may copy and modify it without royalty, provided the copyright notice stays in source copies. A ROM built with it owes no product credit
- The engine is a heavily modified FamiTone2 by Shiru, which the header acknowledges
- The author asks contributors to get in touch before opening pull requests
- For a full NES tracker instead of a piano roll, see [dn-famitracker](dn-famitracker.md). For many chips beyond the NES, see [furnace](furnace.md)

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "MIT License", "Copyright (c) 2019 BleuBleu"
- Live GitHub `SoundEngine/famistudio_ca65.s` header (2026-09-30): "permitted in any medium without royalty provided the copyright notice and this notice are preserved"
- Live GitHub releases (2026-09-30): latest release 4.5.3, published 2026-08-10

## Related

- [dn-famitracker](dn-famitracker.md)
- [furnace](furnace.md)
- [milkytracker](milkytracker.md)
- [openmpt](openmpt.md)

<!-- flowgraph.md -->
---
id: flowgraph
name: Flow Graph
url: https://github.com/MothCocoon/FlowGraph
license_url: https://github.com/MothCocoon/FlowGraph/graphs/contributors
publisher: Moth Cocoon
category: tools
subcategories: [unreal]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, narrative, quest, blueprint, scripting]
ue_versions: "5.6-5.8"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# Flow Graph

Design-agnostic node editor for scripting the flow of events in Unreal Engine: quests, story beats, level events and anything else that is a sequence of things waiting on other things. Each node is a UObject that bundles logic and data and is asynchronous by design, so a node can wait on a delegate and fire output pins later, which a Blueprint function cannot. MIT licensed, so it can ship inside a closed commercial game.

## Notes

- A framework rather than a finished system: the README says it is "a convenient base for building systems tailored to fit your needs", so expect to write game-specific nodes in C++ or Blueprints
- Runtime debugging draws messages over active nodes and wires while the game plays
- Engine support comes from the release list: v2.3 shipped as separate releases for UE 5.6, 5.7 and 5.8 (2026-07-11); the README and `Flow.uplugin` name no engine version, and the default branch is `5.x`
- Install by cloning the repository or downloading a release into `YourProject/Plugins`; documentation is on the project's GitHub Pages site
- Pairs with the dialogue plugins in this catalog rather than replacing them: Flow Graph sequences events, while DlgSystem, SUDS or Mountea handle the conversation itself; SUQS covers quest state in data tables if a graph is more than you need
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL, LGPL and CC-BY-SA; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-10-13

## Evidence

- `LICENSE` in the repository, `5.x` branch (2026-10-13): "MIT License Copyright (c) https://github.com/MothCocoon/FlowGraph/graphs/contributors"
- Same file (2026-10-13): "to deal in the Software without restriction"
- GitHub releases (2026-10-13): "Flow v2.3 - UE 5.6", "Flow v2.3 - UE 5.7", "Flow v2.3 - UE 5.8"

## Related

- [suqs](suqs.md)
- [dlgsystem](dlgsystem.md)
- [suds](suds.md)
- [mountea-dialogue-system](mountea-dialogue-system.md)

<!-- fmod-studio.md -->
---
id: fmod-studio
name: FMOD Studio
url: https://www.fmod.com/licensing
publisher: Firelight Technologies
category: tools
subcategories: [audio-middleware]
license: custom
commercial: true
attribution_required: true
attribution_string: "Made using FMOD Studio by Firelight Technologies Pty Ltd."
formats: []
delivery: [middleware]
tags: [audio]
added: 2026-07-19
verified: 2026-09-26
status: active
---

# FMOD Studio

Audio middleware with a Free Indie License for small developers: under $200k USD revenue per year, on a project under $600k development budget. Above that, per-game fees apply. Every licence level requires an in-app credit line and the FMOD logo on a startup splash screen.

## Notes

- Keep comparing [Wwise indie](wwise.md) (budget-cap model; DLC caveats).
- The Free Indie terms are thresholds, not a blanket grant: revenue counts the whole company and all development partners, and budget is the expected cost at full commercial release. Check both before shipping.
- The project must be registered in your FMOD profile before a commercial release.
- The authoring tool (FMOD Studio) is free for all use, including commercial, when making content for the FMOD engine; the licence thresholds apply to the FMOD Engine shipped in the game.
- The logo requirement can be waived only for a fee, on the Basic and Premium licences.
- fmod.com pages are script-rendered, so a plain fetch returns an empty shell (as on 2026-07-19); on 2026-09-26 they were read in a full browser.

## Evidence

- Target URL `https://www.fmod.com/licensing` — fetch returned empty body (2026-07-19). Re-open manually before promoting.
- Live [Licensing](https://www.fmod.com/licensing) (2026-09-26): "Free Indie License available for developers with less than $200k revenue per year, on a small (under $600k) development budget." FMOD Logo row: "Required" for Indie, Basic and Premium.
- Same page (2026-09-26), EULA: "This EULA grants you the right to use FMOD Engine, for limited Commercial use", subject to a development budget under $600k USD, revenue under $200k USD, registration, and "Product includes attribution in accordance with Clause 3."
- Same page (2026-09-26): "All FMOD licenses require a logo be displayed on a splash screen".
- Live [Attribution](https://www.fmod.com/attribution) (2026-09-26): "Projects using FMOD Studio must include an in-app credit line and the FMOD logo." Example credit: "Made using FMOD Studio by Firelight Technologies Pty Ltd."

## Related

- [wwise](wwise.md)

<!-- folded-paper-engine.md -->
---
id: folded-paper-engine
name: Folded Paper Engine
url: https://github.com/papercraftgames/folded-paper-engine
publisher: Papercraft Games
category: tools
subcategories: [godot, level-editor]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon, blender-extension]
tags: [blender, levels, third-person]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Folded Paper Engine

Blender-to-Godot pipeline from Papercraft Games. You tag objects in a Blender side panel as characters, players, triggers, speakers, physics bodies or holdable items, and set scene metadata. Then you add one `FoldedPaperEngine` node in Godot, and the imported scene runs as playable gameplay. Each release ships a Godot add-on zip and a Blender add-on or extension zip.

## Notes

- Section: this is a Godot 4 add-on. The README states "Engine: Godot 4.4+" and "Pipeline: Blender 4.4+", and the Godot side lives in `src/Game/addons/folded_paper_engine`. The Blender half is the authoring tool
- MIT covers both halves. Levels and art you build are your own
- It is opinionated: it drives 2.5D, first-person and third-person controls, triggers and inventory through its own node, which suits small projects. Check that its model fits before building a large game on it
- Active: v1.0.11 released 2026-06-02, last push 2026-07-20 (read 2026-09-30). The README calls it "MVP Released", so expect changes

## Evidence

- Live GitHub `LICENSE.txt` (2026-09-30): "MIT License", "Copyright (c) 2025 Papercraft Games"
- Live foldedpaperengine.com (2026-09-30): "Folded Paper Engine stays free, open-source, and MIT licensed"
- Live GitHub README (2026-09-30): "Engine: Godot 4.4+"

## Related

- [godot-engine](godot-engine.md)
- [blender](blender.md)
- [phantom-camera](phantom-camera.md)
- [trenchbroom](trenchbroom.md)

<!-- fracplanet.md -->
---
id: fracplanet
name: Fracplanet
url: https://sourceforge.net/projects/fracplanet/
category: tools
subcategories: [terrain, procedural]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [heightfield]
maintenance: inactive
added: 2026-09-30
verified: 2026-10-04
status: needs-review
---

# Fracplanet

Tim Day's Qt/OpenGL application that generates random fractal planets and terrain with oceans, mountains, ice caps and rivers, then exports them to POV-Ray or to Blender. Source-only release (0.4.0 tarball); you build it yourself, mainly on Linux. Filed under tools beside [gaea](gaea.md) because it is a generator, not a terrain dataset. It stays `needs-review` because the project states two different GPL versions.

## Notes

- The licence conflict: the SourceForge project page says GPLv2, and the tarball's LICENSE file is the GPLv2 text, but every source file header in the same tarball says GPLv3 or any later version. The frontmatter records the headers, which are the author's own statement about the code; the version is unsettled
- Either version allows commercial use of the program. GPL covers the program, not the planets you generate and export; exported meshes are your output
- Community forks exist on GitHub (Qt5/Qt6 ports, a Blender export fix). They carry the same headers; they are not the author's release
- Maintenance: SourceForge shows last update 2017-11-16, read 2026-09-30
- Still open on 2026-10-04: which GPL version the author intends. The SourceForge page still says GPLv2 while the source headers say GPLv3 or later; only the author can reconcile them. Commercial use and credit are not in doubt under either version
- Review: ask the author which GPL version is intended, since the SourceForge page says GPLv2 and the source headers say GPLv3 or later.

## Evidence

- Live [SourceForge project page](https://sourceforge.net/projects/fracplanet/) (2026-09-30): License "GNU General Public License version 2.0 (GPLv2)"
- fracplanet-0.4.0.tar.gz source headers, downloaded 2026-09-30: "either version 3 of the License, or (at your option) any later version"
- Same tarball, LICENSE file (2026-09-30): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"
- Live SourceForge project page re-read in a browser (2026-10-04): License "GNU General Public License version 2.0 (GPLv2)"; "Last Update: 2017-11-16". The conflict with the source headers is unchanged

## Related

- [gaea](gaea.md)
- [terrain3d](terrain3d.md)
- [opentopography](../environment/opentopography.md)

<!-- free-game-dev-assets-godot.md -->
---
id: free-game-dev-assets-godot
name: Free Game Dev Assets for Godot
url: https://github.com/TMHSDigital/free-game-dev-assets-godot
publisher: TMHSDigital
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [asset-browser]
added: 2026-11-10
verified: 2026-11-10
status: active
---

# Free Game Dev Assets for Godot

Editor plugin that puts this catalog in a Godot 4 dock: search and filter the entries by category, licence family, commercial use, credit and whether they work in Godot, with the licence written on every row. Selecting an entry shows its licence, credit and the date it was read, opens its source or its catalog page, and copies the recorded credit line. A project keeps a list of the entries it uses and exports a `CREDITS.md` with the same sections and lines as this site's shortlist export. GDScript only, Godot 4.3 or later.

## Notes

- Made by this catalog's maintainers, so read this entry with that in mind; the licence below is quoted from the plugin's own repository like any other entry
- Reads the catalog's [`plugin-feed.json`](https://tmhsdigital.github.io/Free-Game-Dev-Assets/plugin-feed.json), at most once a day or on Refresh, and works offline from a saved copy; it never downloads or imports assets
- The only files it writes into a project are `free_game_dev_assets.json` (the asset list, meant to be committed) and `CREDITS.md`, and only when you add an entry or export; it replaces only the block between its own markers, so hand-written credits in the file are kept
- An entry the catalog stops listing stays in the exported `CREDITS.md` under "No longer listed" with the details the plugin last saw, rather than being dropped
- Its CI runs the site's own export code and the plugin's on the whole live catalog and fails if the two `CREDITS.md` files differ
- MIT requires the copyright notice to travel with the plugin's files; it is an editor tool and does not ship inside an exported game unless you export the `addons/` folder yourself
- Version 0.1.0 is the first release (2026-11): pre-1.0, so the changelog flags any change to the files it writes

## Evidence

- `LICENSE` in the repository at tag `v0.1.0` (2026-11-10): "MIT License Copyright (c) 2026 TM Hospitality Strategies"
- Same file (2026-11-10): "to deal in the Software without restriction"

## Related

- [beehave](beehave.md)
- [phantom-camera](phantom-camera.md)
- [godot-guide](godot-guide.md)
- [dialogic](dialogic.md)

<!-- free-tex-packer.md -->
---
id: free-tex-packer
name: Free Tex Packer
url: https://github.com/odrick/free-tex-packer
license_url: https://free-tex-packer.com/
publisher: odrick
category: tools
subcategories: [atlas, pipeline]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG, JSON]
tags: [spritesheet]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Free Tex Packer

Open-source sprite atlas packer (web UI, Electron desktop, Godot/Unity/Phaser JSON). The old apex `free-tex-packer.com` is a "Loading..." shell on 2026-08-24; a follow-through host is not the app. Use the GitHub repo. `LICENSE.md` is MIT. That is a license on the packer, not on the sprites you feed it.

## Notes

- Do not download from `ww1.free-tex-packer.com`
- Self-host `dist/web` or build the Electron app from this repo
- Exported atlas metadata is yours to the extent your input art is. MIT does not launder a ripped sprite sheet
- Checklist: MIT file visible, commercial use of the *software* permitted, no NC/ND, not a marketplace, author named, not blocklisted, tool vs atlas contents distinguished

## Evidence

- Live GitHub `LICENSE.md` (2026-08-24): "MIT License" / "Permission is hereby granted, free of charge"
- Live `https://free-tex-packer.com/` (2026-08-24): body "Loading..." only. Not used as the publisher URL

## Related

- [pixelorama](pixelorama.md)
- [ldtk](ldtk.md)
- [gltf-transform](gltf-transform.md)

<!-- freemocap.md -->
---
id: freemocap
name: FreeMoCap
url: https://github.com/freemocap/freemocap
publisher: FreeMoCap Foundation
category: tools
subcategories: [animation]
license: AGPL-3.0-only
license_spdx: AGPL-3.0-only
commercial: true
attribution_required: false
formats: [BVH]
delivery: [desktop-app]
tags: [humanoid]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# FreeMoCap

Markerless motion capture from ordinary webcams: record a performance with one or more cameras and export the skeleton motion for animation.

## Notes

- The AGPL covers the software, including when it is run as a network service. Motion you capture with it is yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [README](https://github.com/freemocap/freemocap/blob/main/README.md) (2026-11-18): "This project is licensed under the APGL License - see the LICENSE file for details"
- Live GitHub [LICENSE](https://github.com/freemocap/freemocap/blob/main/LICENSE) (2026-11-18): "GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007"

<!-- func-godot.md -->
---
id: func-godot
name: func_godot
url: https://github.com/func-godot/func_godot_plugin
category: tools
subcategories: [godot, level-editor]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [quake, levels, brush-based]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# func_godot

Godot 4 add-on that imports Quake `.map` files, as written by [trenchbroom](trenchbroom.md), into Godot scenes with meshes, collision and entities. It is the usual bridge for building Godot levels in TrenchBroom.

## Notes

- MIT; the notice travels with the add-on source if you redistribute it
- Godot 4 only, per the repository description

## Evidence

- Live GitHub `func-godot/func_godot_plugin` `LICENSE` (2026-09-26): "MIT License", "Copyright (c) 2023 func-godot"
- Live GitHub repository description (2026-09-26): "Quake .map support for Godot 4"

## Related

- [trenchbroom](trenchbroom.md)
- [godot-engine](godot-engine.md)

<!-- furnace.md -->
---
id: furnace
name: Furnace
url: https://github.com/tildearrow/furnace
publisher: tildearrow
category: tools
subcategories: [music]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [tracker, chiptune, retro]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Furnace

Multi-system chiptune tracker that emulates a long list of sound chips (Yamaha FM, AY/YM, SN76489, SNES, Amiga, PC Engine and many more). It is the tool for music that has to sound like a specific retro console or arcade board. Releases for Windows, macOS and Linux are on GitHub.

## Notes

- The GPL covers the program. Music you write and render is your own; shipping Furnace itself inside a closed product would be a GPL event
- **ASIO builds are GPL-3.0:** the `LICENSE` says enabling ASIO support at build time "will result in a GPLv3-licensed binary". Irrelevant to the music you export
- Emulation cores and libraries carry their own licences in their source trees
- Chip emulation is not a licence to any ROM, sample set or trademarked patch name

## Evidence

- Live GitHub `LICENSE` (2026-09-26): "most of Furnace is under the GNU General Public License (GPL) version 2 or later" and "certain components, such as emulation cores, libraries and tools, are under various licenses, which can be found in their respective source files/trees"
- Live GitHub `src/main.cpp` header (2026-09-26): "either version 2 of the License, or (at your option) any later version"
- Live GitHub README (2026-09-26): "available for Windows, macOS and Linux"

## Related

- [openmpt](openmpt.md)
- [beepbox](beepbox.md)
- [lmms](lmms.md)

<!-- gaea.md -->
---
id: gaea
name: Gaea (Community Edition)
url: https://quadspinner.com/download
publisher: QuadSpinner
category: tools
subcategories: [terrain]
license: custom
commercial: false
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [heightfield]
added: 2026-07-19
verified: 2026-10-04
status: active
---

# Gaea (Community Edition)

QuadSpinner terrain tool with a free download on the product site. The free Community Edition is **non-commercial only**. That covers the program and the terrain you export from it: the EULA bundled with the current release says you may use it "for non-commercial purposes, including but not limited to Assets", and "Assets" means everything Gaea produces. Commercial terrain needs a paid edition, which is out of scope here. For a free Godot heightmap path use [terrain3d](terrain3d.md).

## Notes

- Legal hub: [quadspinner.com/legal](https://quadspinner.com/legal). On 2026-10-04 every EULA PDF linked there returned HTTP 404, so the terms were read from `EULA.txt` inside the official `Gaea-2.3.1.0.7z` portable download (EULA "applies to all versions of the Software released on or after July 1, 2025")
- Commercial: `false`. Section 1.4.1 limits the Community Edition to non-commercial purposes, and the download page says the same
- Credit: `false` for what the Community Edition allows. The only credit clause (1.8.2, "Assets created with QuadSpinner Gaea.") applies to retail sales of terrain assets, which is commercial use the Community Edition does not permit anyway
- Other limits, for every edition: no interactive product whose main purpose is terrain generation (games where terrain generation is incidental are exempt), and no AI training on Gaea output without written consent
- Download page lists v2.3.1.0 (released 2026-09-24)

## Evidence

- Live legal page (2026-08-24): Gaea EULA "July 14, 2025 (Active)" as `/PDF/Gaea2-2025-07.pdf` (not fetched as text)
- Live legal page (2026-08-24): "Free versions of our products are available for evaluation prior to purchase"
- Prior `commercial: false` in this catalog was not re-established from a live quote on 2026-08-24
- Live [download page](https://quadspinner.com/download) (2026-10-04): "Community Edition The Community Edition of Gaea is available for free for evaluation and non-commercial use."
- Live legal page (2026-10-04): still links the EULA as "July 14, 2025 (Active)" at `/PDF/Gaea2-2025-07.pdf`; that URL and both previous-version PDFs returned HTTP 404
- `EULA.txt` in the official `https://get.gaea.app/Release/Gaea-2.3.1.0.7z`, extracted 2026-10-04: "1.4.1. Community Edition. You may use the Community Edition of Software without a license for non-commercial purposes, including but not limited to Assets."
- Same file (2026-10-04): "All content produced by the Software, including but not limited to visuals and exported files, shall be collectively referred to as “Assets.”"
- Same file (2026-10-04): "1.8.2. Attribution Requirement. Any public-facing product description for the Assets must include the text: “Assets created with QuadSpinner Gaea.”" (section 1.8 covers retail sales of Assets)
- Same file (2026-10-04): "Assets shall be the sole property of you, the user."

## Related

- [terrain3d](terrain3d.md)
- [../environment/opentopography](../environment/opentopography.md)
- [../environment/poly-haven](../environment/poly-haven.md)

<!-- gas-documentation.md -->
---
id: gas-documentation
name: GASDocumentation
url: https://github.com/tranek/GASDocumentation
publisher: Dan Kestranek
category: tools
subcategories: [unreal]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [unreal-project]
tags: [unreal-engine, multiplayer, replication]
ue_versions: "5.3"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# GASDocumentation

Community guide to Unreal Engine's Gameplay Ability System plugin, with a small multiplayer sample project that implements the concepts it describes. The README covers the Ability System Component, attributes, gameplay effects, abilities, tags, cues, prediction and many worked examples such as stuns, sprinting and critical hits. The text and sample code are MIT licensed. The author states it is unofficial and not affiliated with Epic Games.

## Notes

- The documentation is the repository README itself; the sample project in the same repository is a C++ and Blueprint Unreal project
- Version recorded from the README: "The Sample Project and documentation are current with **Unreal Engine 5.3**"; the `.uproject` declares `"EngineAssociation": "5.3"`; branches for older engine versions exist but the README says they "are no longer supported"
- GAS changes between engine releases, so check the engine source for anything newer than 5.3; the README itself says "The best documentation will always be the plugin source code"
- The author also maintains GASShooter, a sister sample linked from the README for more advanced multiplayer shooter techniques
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL; keep the copyright notice if you reuse the sample code
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2024-04-06

## Evidence

- `LICENSE` in the repository, `master` branch (2026-10-13): "MIT License Copyright (c) 2020 Dan Kestranek"
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md`, `master` branch (2026-10-13): "The Sample Project and documentation are current with **Unreal Engine 5.3** (UE5)."

## Related

- [ue5coro](ue5coro.md)
- [als-community](als-community.md)
- [pb-character-movement](pb-character-movement.md)
- [unreal-imgui](unreal-imgui.md)

<!-- gdevelop.md -->
---
id: gdevelop
name: GDevelop
url: https://gdevelop.io
license_url: https://github.com/4ian/GDevelop/blob/master/LICENSE.md
publisher: GDevelop
category: tools
subcategories: [engine]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, web-app]
tags: [2d]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# GDevelop

An open-source, no-code game engine for 2D and simple 3D games, with an event system instead of scripting and exports to web, desktop and mobile.

## Notes

- The MIT licence covers the core, game engine, editor and extensions. The GDevelop name and logo are not covered, and online services are a separate subscription.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [LICENSE.md](https://github.com/4ian/GDevelop/blob/master/LICENSE.md) (2026-11-18): "The Core library, the game engine, the new IDE, and all extensions (respectively Core, GDJS, new IDE and Extensions folders) are under the MIT license."

<!-- gdx-texture-packer-gui.md -->
---
id: gdx-texture-packer-gui
name: GDX Texture Packer GUI
url: https://github.com/crashinvaders/gdx-texture-packer-gui
publisher: Crashinvaders
category: tools
subcategories: [atlas, pipeline]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [PNG, ktx2]
delivery: [desktop-app, cli]
tags: [spritesheet, java]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# GDX Texture Packer GUI

Desktop front end for the libGDX TexturePacker by Crashinvaders. It manages several atlases in one project file, exposes the packer settings visually, and has a headless batch mode for CI. It can also compress PNG/JPEG to KTX2/Basis. It needs a Java runtime (JRE 8 or newer) and OpenGL 2.0, and runs on Windows, macOS and Linux. Output is the libGDX `.atlas` text file plus PNG pages, which other runtimes can parse too.

## Notes

- Apache-2.0 covers the application. Atlases you pack from your own sprites are your output, and nothing in the licence reaches them
- If you only need the packer inside a Gradle build, the underlying libGDX TexturePacker lives in the libGDX repository (also Apache-2.0). This entry is the GUI
- Last commit to master 2024-07-14 and last release 4.13.0 on 2023-11-02, so not yet inactive
- Checklist: Apache text visible, commercial use of the software permitted, no NC/ND, tool vs atlas contents distinguished

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "Apache License Version 2.0, January 2004"
- Live GitHub README (2026-09-30): "mostly just a visual wrapper over libGDX TexturePacker"
- GitHub API (2026-09-30): `license.spdx_id` "Apache-2.0", `pushed_at` 2024-08-09, not archived

## Related

- [free-tex-packer](free-tex-packer.md)
- [ezspritesheet](ezspritesheet.md)
- [basis-universal](basis-universal.md)

<!-- gimp.md -->
---
id: gimp
name: GIMP
url: https://www.gimp.org
publisher: The GIMP Team
category: tools
subcategories: [painting]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [XCF, PNG, TIFF, PSD, EXR]
tags: [texture-work, dcc, raster, texturing]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# GIMP

GNU Image Manipulation Program: free raster editor for photo work, compositing, and texture authoring. This was the missing general-purpose raster tool beside Krita (painting-first) and Pixelorama (pixel-art-first). The program is GPL-3.0 or later. The FAQ states that GIMP does not restrict the kind of work you produce with it.

## Notes

- FAQ "Can I use GIMP commercially?": yes, and no restrictions on the kind of work produced. That is the output-ownership statement. GPL copyleft applies if you distribute a modified GIMP binary
- Native format is XCF. Export PNG/TIFF/EXR for engines. PSD import exists and is lossy on Photoshop-only features, same class of caveat as Krita
- Wrap-around / tile preview is weaker than Krita's W-key wrap-around mode. Prefer Krita when the job is seamless trim sheets
- Website images and Wilber are a separate question (many are CC-BY-SA). Do not ship the mascot from gimp.org without reading [linking.html](https://www.gimp.org/about/linking.html)
- Third-party "buy GIMP" stores are legal under GPL if they ship source. Prefer gimp.org downloads
- Source headers elect "or any later version", so the SPDX identifier is `GPL-3.0-or-later` rather than the bare, deprecated `GPL-3.0`.

## Evidence

- Live GitHub `app/main.c` header (2026-09-22): "either version 3 of the License, or (at your option) any later version"
- Live FAQ, "Can I use GIMP commercially?" (2026-08-24): "Yes, you can. GIMP is free software, it doesn't put restrictions on the kind of work you produce with it"
- Same FAQ, license section (2026-08-24): "distributed under terms of General Public License v3 and later"
- Live `/about/COPYING` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [krita](krita.md)
- [inkscape](inkscape.md)
- [pixelorama](pixelorama.md)
- [libresprite](libresprite.md)

<!-- gltf-transform.md -->
---
id: gltf-transform
name: glTF Transform
url: https://gltf-transform.dev
publisher: Don McCurdy
category: tools
subcategories: [pipeline, compression]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [JavaScript]
delivery: [cli]
tags: [gltf]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# glTF Transform

MIT CLI/API for validating, compressing, and optimizing glTF/GLB (textures, meshes, instancing). Standard pipeline tool for web/mobile budgets.

## Notes

- Docs moved from gltf-transform.donmccurdy.com to [gltf-transform.dev](https://gltf-transform.dev) (same project; old host redirects)

## Evidence

- Live GitHub `LICENSE.md` (2026-08-24): "The MIT License (MIT) Copyright (c) 2024 Don McCurdy"

## Related

- [meshoptimizer](meshoptimizer.md)
- [ktx-software](ktx-software.md)
- [basis-universal](basis-universal.md)

<!-- godot-destruction-plugin.md -->
---
id: godot-destruction-plugin
name: Godot Destruction Plugin (Jummit)
url: https://github.com/Jummit/godot-destruction-plugin
publisher: Jummit
category: tools
subcategories: [godot, destruction]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [rigidbody, cell-fracture]
added: 2026-09-23
verified: 2026-09-23
status: active
---

# Godot Destruction Plugin (Jummit)

GDScript add-on that replaces an intact mesh with a pre-broken ("segmented") version of it at the moment of destruction, turning each fragment into a rigid body. It does not break meshes itself: you supply the fragments, usually from [blender-cell-fracture](blender-cell-fracture.md). The simplest runtime half of a Blender-to-Godot destruction pipeline.

## Notes

- **Needs pre-broken pieces.** Fracture the mesh in Blender, import both versions, point the plugin at the segmented one
- For Godot 4, install from the GitHub releases rather than the Asset Library, which the README reserves for the Godot 3 version. The README badge reads Godot 4.2
- Last release v7.2, and last commit, both 2024-06-23. Small and finished rather than abandoned, but check it against your engine version before you depend on it
- Pure GDScript, so no .NET build and nothing compiled
- Split licence, REUSE style: the README says "Code licensed under the MIT license" and "All other files licensed under CC0", so the scripts are MIT and the example assets are CC0
- Tested only small: the README says "The plugin is only tested in very small scenes"
- To make the fragments inside Godot instead of Blender, see [voronoishatter](voronoishatter.md)

## Evidence

- Live GitHub `LICENSE` (2026-09-23): "MIT License", "Copyright © 2023-2023 Jummit and contributors"
- Live README (2026-09-23): "For Godot 4 and above, download the addon from the releases"; latest release v7.2 (2024-06-23)

## Related

- [voronoishatter](voronoishatter.md)
- [blender-cell-fracture](blender-cell-fracture.md)
- [godot-voxel-destruction](godot-voxel-destruction.md)

<!-- godot-engine.md -->
---
id: godot-engine
name: Godot Engine
url: https://godotengine.org
license_url: https://godotengine.org/license/
publisher: Godot Engine
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, godot-project]
tags: [2d, 3d, editor, engine]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Godot Engine

Free 2D and 3D game engine and editor under the MIT licence. The Godot add-ons in this folder (Phantom Camera, Dialogic, Terrain3D and the rest) all run inside it, and its Asset Library is the distribution point for many of them. Your game's content is yours: the licence covers the engine, not what you make with it.

## Notes

- **Your game:** the licence page says Godot's terms and copyright "do not apply to the content you create with it"
- **What you owe:** the engine binary you ship with your game is a copy of the MIT-licensed Software, so the copyright notice and licence text must appear somewhere in your documentation. The Godot developers say a link to godotengine.org/license in your documentation or credits is acceptable. This is a notice, not a credit line, so `attribution_required` is false as for other MIT entries
- Third-party components bundled in the engine carry their own notices; see the "Complying with Licenses" page of the Godot documentation linked from the licence page
- Filed in `tools/` as a general-purpose editor, next to [blender](blender.md)

## Evidence

- Live [licence page](https://godotengine.org/license/) (2026-09-26): "Godot Engine is free and open source software released under the permissive MIT license (also named Expat license)" and "You can distribute unmodified and changed versions of Godot Engine, even commercially and under a different license (including proprietary)"
- Same page (2026-09-26): "Godot Engine's license terms and copyright do not apply to the content you create with it" and "you are therefore required to include the copyright notice and license statement somewhere in your documentation"
- Live GitHub `godotengine/godot` `LICENSE.txt` (2026-09-26): MIT text, "Copyright (c) 2014-present Godot Engine contributors (see AUTHORS.md)"

## Related

- [godot-shaders](../shaders-vfx/godot-shaders.md)
- [func-godot](func-godot.md)
- [godotsteam](godotsteam.md)

<!-- godot-guide.md -->
---
id: godot-guide
name: G.U.I.D.E.
url: https://github.com/godotneers/G.U.I.D.E
publisher: godotneers
category: tools
subcategories: [godot, input]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [steam-deck]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# G.U.I.D.E.

Godot Unified Input Detection Engine. Structured input mapping and remapping for Godot 4. Helpful for controller configs and Steam Deck-friendly rebinding. Bundled prompt icons are Xelu's CC0 set (separate from the MIT plugin code).

## Notes

- `LICENSE.md` is MIT grant text without the words "MIT License" in the header; GitHub license API reports MIT
- plugin.cfg version seen on 2026-08-24: 0.14.0
- README credits Xelu prompts under CC0; that is icon art, not a second plugin license

## Evidence

- Live GitHub `LICENSE.md` (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"
- GitHub repo license metadata (2026-08-24): "MIT License" (`spdx_id: MIT`)

## Related

- [godot-input-helper](godot-input-helper.md)
- [xelu-input-prompts](../2d/xelu-input-prompts.md)
- [dialogic](dialogic.md)

<!-- godot-input-helper.md -->
---
id: godot-input-helper
name: Godot Input Helper
url: https://github.com/nathanhoad/godot_input_helper
publisher: Nathan Hoad
category: tools
subcategories: [godot, input]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [gamepad]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Godot Input Helper

Lightweight Godot input utility by Nathan Hoad: device swap detection, prompt helpers, and gamepad rumble. Smaller than G.U.I.D.E. Keep the MIT notice if you redistribute the addon sources.

## Notes

- Complements [godot-guide](godot-guide.md); this one is a helper library rather than a full remapping stack
- Software license only; it does not license your prompt art

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"

## Related

- [godot-guide](godot-guide.md)
- [xelu-input-prompts](../2d/xelu-input-prompts.md)

<!-- godot-mod-loader.md -->
---
id: godot-mod-loader
name: Godot Mod Loader
url: https://github.com/GodotModding/godot-mod-loader
license_url: https://godotengine.org/asset-library/asset/1938
publisher: GodotModding
category: tools
subcategories: [godot]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [workshop]
added: 2026-07-19
verified: 2026-09-23
status: active
---

# Godot Mod Loader

Community mod-loading framework for Godot. Wiki: [wiki.godotmodding.com](https://wiki.godotmodding.com/). The loader is released under **CC0 1.0**, so there is no notice to carry and nothing to credit.

**Corrected 2026-09-23.** This entry previously linked `Godot-Modding/loader` and recorded MIT, and it stated that "older research drafts that said CC0 are wrong". The drafts were right. `Godot-Modding/loader` is a placeholder: it contains a README reading only "The Godot Modloader", a LICENSE and a docs folder, and no code. Its MIT file is real but licenses nothing. The project itself lives at `GodotModding/godot-mod-loader`, which both Godot Asset Library listings link and which ships the addon under `addons/mod_loader`.

## Notes

- Latest release checked 2026-09-23: v7.0.1 (2025-06-11), with the Godot 4 line developed on the `4.x-dev` branch and Godot 3 on `3.x-dev`
- CC0 covers the loader code, not third-party mods you load
- Shipping a mod kit or template that redistributes other people's assets is a different license question
- A name-alike repository with a real licence file and no code is a provenance trap worth remembering: the licence you verify has to belong to the thing people actually download

## Evidence

- Live GitHub `GodotModding/godot-mod-loader` LICENSE (2026-09-23): "Creative Commons Legal Code / CC0 1.0 Universal"
- Live Godot Asset Library listings [1938](https://godotengine.org/asset-library/asset/1938) and [4107](https://godotengine.org/asset-library/asset/4107) (2026-09-23): titled "Godot Mod Loader", linking `github.com/GodotModding/godot-mod-loader`, licence shown CC0
- Live GitHub `Godot-Modding/loader` (2026-09-23): top level is `.gitignore`, `LICENSE`, `README.md`, `docs` only; no addon code

## Related

- [dialogic](dialogic.md)
- [godot-input-helper](godot-input-helper.md)

<!-- godot-voxel-destruction.md -->
---
id: godot-voxel-destruction
name: Godot Voxel Destruction
url: https://github.com/Terabase-Studios/Godot-Voxel-Destruction
publisher: Terabase Studios
category: tools
subcategories: [godot, destruction, voxel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [VOX]
delivery: [godot-addon]
tags: [debris]
added: 2026-09-23
verified: 2026-09-23
status: active
---

# Godot Voxel Destruction

Godot 4.1+ add-on that imports MagicaVoxel `.vox` files and destroys them voxel by voxel, with debris. The voxel alternative to mesh fracture: if your art is already voxels, damage is exact and there are no pre-broken pieces to author.

## Notes

- Ships a custom importer for `.vox`, so pair it with [magicavoxel](../3d/magicavoxel.md) or [goxel](goxel.md)
- **GDScript by default, optional Rust native path.** The add-on runs as GDScript. `rust.md` documents a faster GDExtension, set up from `Project > Tools > Setup Voxel Destruction GDextension`, which "will use prebuilt binaries". Neither the repository tree nor the v1.2.0 release contains those binaries, so find out where the tool downloads them from before running it, or compile the crate yourself
- Latest release v1.2.0 (2026-08-09); `main` already reports `1.3.0-alpha1` in `plugin.cfg`. Install the release unless you want the alpha
- Actively developed: last commit 2026-09-14 at the time of checking

## Evidence

- Live GitHub `LICENSE` (2026-09-23): "MIT License", "Copyright (c) 2025 Terabase Studios"
- Live README (2026-09-23): "A flexible and efficient voxel-based destruction system for Godot 4.1+"

## Related

- [voronoishatter](voronoishatter.md)
- [godot-destruction-plugin](godot-destruction-plugin.md)
- [../3d/magicavoxel](../3d/magicavoxel.md)
- [goxel](goxel.md)

<!-- godotsteam.md -->
---
id: godotsteam
name: GodotSteam (GDExtension)
url: https://godotengine.org/asset-library/asset/2445
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [gdextension]
tags: [steamworks]
added: 2026-07-19
verified: 2026-09-23
status: active
---

# GodotSteam (GDExtension)

GDExtension bindings to Steamworks for Godot 4 (achievements, stats, leaderboards, etc.). Docs/home: [godotsteam.com](https://godotsteam.com/). The add-on itself is MIT. Steamworks is a separate matter: using it at all needs a Steam partner account and Valve's Steamworks SDK agreement, which this catalog cannot read or summarise. Do not treat Asset Library "free" as a shipping clearance for the Steam side.

## Notes

- **Two grants, one checked.** The add-on is MIT, read at source on 2026-09-23. Valve's Steamworks SDK terms sit behind the partner account and are not public; you accept them when you join Steamworks, not by installing this add-on
- MIT asks that the copyright and permission notice ship with the software, so include GodotSteam's licence text with your build's third-party notices
- Godot 4 GDExtension: match the addon build to your engine minor version. A 4.2 build will not load in 4.3 without a rebuild.
- **Source moved to Codeberg.** Checked 2026-09-23: the GitHub repository `GodotSteam/GodotSteam` is archived, and its README reads "This repository has been moved to Codeberg" with a link to `codeberg.org/godotsteam/godotsteam`. It still published v4.22.1 on 2026-09-04 before archiving, so the project is active; only the host changed. The Asset Library URL above still resolves. Codeberg refuses scripted requests, so the licence was read in a browser
- Licence corrected from `custom` to `MIT` on 2026-09-23. The earlier `custom` reflected the unread Steamworks side, which is a precondition for using the add-on rather than its licence

## Evidence

- Live Codeberg `license.md`, branch `godot4` (2026-09-23): "MIT License", "Copyright (c) 2015-Current | GP Garcia, Chris Ridenour, and Contributors"

## Related

- [godot-mod-loader](godot-mod-loader.md)
- [godot-input-helper](godot-input-helper.md)

<!-- google-draco.md -->
---
id: google-draco
name: Google Draco
url: https://github.com/google/draco
license_url: https://github.com/google/draco/blob/main/LICENSE
publisher: Google
category: tools
subcategories: [pipeline, compression]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [DRC, glTF]
tags: [gltf]
added: 2026-07-19
verified: 2026-10-23
status: active
---

# Google Draco

Apache-2.0 mesh/point-cloud compression used widely with glTF `KHR_draco_mesh_compression`. Commercial OK; retain Apache notice.

## Notes

- Encode offline; decode in-engine or via glTF loaders
- Complements [ktx-software](ktx-software.md) / [basis-universal](basis-universal.md) for textures

## Evidence

- Live LICENSE (2026-07-19): **Apache License 2.0**
- Live [LICENSE](https://github.com/google/draco/blob/main/LICENSE) on main (2026-10-23): "Apache License, Version 2.0" with the standard grant text
- Live [README](https://github.com/google/draco/blob/main/README.md) License section (2026-10-23): "Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License."

## Related

- [meshoptimizer](meshoptimizer.md)
- [gltf-transform](gltf-transform.md)
- [assimp](assimp.md)

<!-- goxel.md -->
---
id: goxel
name: Goxel
url: https://goxel.xyz
publisher: Guillaume Chereau
category: tools
subcategories: [voxel]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [VOX, glTF, OBJ, PLY]
tags: [dcc, editor]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# Goxel

Open-source voxel editor (Windows, Mac, Linux, iOS, Android) with sparse unlimited scenes, layers, and export to MagicaVoxel, glTF, OBJ, PLY. This is the GPL alternative to MagicaVoxel's custom freeware. The program is GNU GPL-3. The README offers a separate commercial license if you want to ship Goxel's *code* inside a closed product. Pages fetched on 2026-08-24 do not say "voxels you sculpt are yours" in those words. GPL on an editor does not copyleft exported meshes, but that sentence is inferred, not quoted.

## Notes

- Evidence for the tool license: GitHub `README.md` Licence section plus `COPYING` (GPL v3)
- "If you want to use the code with a commercial project please contact me" is about embedding Goxel, not about selling a game that contains `.vox` / glTF you made
- Export list in README: obj, ply, png, MagicaVoxel, Qubicle. Site also lists glTF2 and Build engine
- MagicaVoxel remains the faster painter for many people. Goxel is the one you can audit and rebuild
- CLA required for contributions, in part so mobile builds can be non-GPL. Irrelevant unless you fork
- Source headers elect "or any later version", so the SPDX identifier is `GPL-3.0-or-later`.
- Publisher: the live README (read 2026-11-18) reads "By Guillaume Chereau".

## Evidence

- Live GitHub `src/goxel.c` header (2026-09-22): "either version 3 of the License, or (at your option) any later version"
- Live GitHub `README.md` Licence (2026-08-24): "Goxel is released under the GNU GPL3 licence"
- Live `COPYING` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [../3d/magicavoxel](../3d/magicavoxel.md)
- [blockbench](blockbench.md)
- [gimp](gimp.md)
- [libresprite](libresprite.md)

<!-- graphicsgale.md -->
---
id: graphicsgale
name: GraphicsGale
url: https://graphicsgale.com/us/
publisher: HUMANBALANCE
category: tools
subcategories: [pixel]
license: custom
commercial: true
attribution_required: false
formats: [PNG, GIF]
delivery: [desktop-app]
tags: [sprite-editor, animation, windows]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# GraphicsGale

Long-running Windows sprite and pixel-art editor from HUMANBALANCE, with layers, onion skinning, real-time animation preview, palette tools and sprite-sheet or GIF export. It was paid software until June 2017 and has been freeware since. It is still updated: 2.11.03 shipped on 2026-05-18.

## Notes

- `custom`: proprietary freeware. The bundled `licenseUS.txt` forbids redistributing the package without permission and forbids reverse engineering. It says nothing about your images
- The site's FAQ settles both questions a game developer asks. The software may be used commercially free of charge, and images you make may be used commercially
- The FAQ adds that third-party material you edit keeps its own terms
- Windows only. Installer and portable zip are both on the download page. Download from graphicsgale.com rather than a mirror, since mirroring needs permission
- A DLL for reading `.gal` files from other programs is published separately

## Evidence

- Live FAQ (2026-09-30): "You may use this software free of charge for both personal and commercial purposes"
- Same FAQ (2026-09-30): "Images you create or edit may be used for both personal and commercial purposes"
- `licenseUS.txt` in the 2.11.03 portable zip (2026-09-30): "You can not distribute the package without our permission"
- Live homepage (2026-09-30): "June 18, 2017 - GraphicsGale became a freeware!"

## Related

- [pixelorama](pixelorama.md)
- [libresprite](libresprite.md)
- [piskel](piskel.md)

<!-- imagealpha.md -->
---
id: imagealpha
name: ImageAlpha
url: https://pngmini.com
license_url: https://pngmini.com/
publisher: Kornel Lesiński
category: tools
subcategories: [compression, pipeline]
license: GPL-2.0-only
license_spdx: GPL-2.0-only
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [png, lossy-png, pngquant, macos]
added: 2026-09-30
verified: 2026-09-30
status: active
maintenance: archived
---

# ImageAlpha

macOS GUI for pngquant, pngnq and posterizer by Kornel Lesiński. It converts 24-bit PNGs to much smaller 8-bit palette PNGs while keeping full alpha, with a live preview against different backgrounds so you can pick the lowest palette size that still looks right. Handy for UI sprites and web builds. macOS only.

## Notes

- Maintenance: the GitHub repository kornelski/ImageAlpha is archived, with the last push on 2019-07-04, per the GitHub API on 2026-09-30.
- The GPL covers the application. PNGs you convert are your own images, and the GPL does not reach them. The bundled pngquant executable carries its own licence (current pngquant is GPL-3.0-or-later), which only matters if you redistribute the tool
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The project says "GPL v2"
- Unmaintained Python/PyObjC app. Compatibility with current macOS releases was not tested this session. The `pngquant` CLI does the same job on any OS

## Evidence

- Live `https://pngmini.com/` (2026-09-30): "ImageAlpha is free, open-source software under terms of the GPL v2"
- Live GitHub `LICENSE` (2026-09-30): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"
- GitHub API (2026-09-30): `archived` true, `pushed_at` 2019-07-04

## Related

- [pngyu](pngyu.md)
- [squoosh](squoosh.md)
- [pnggauntlet](pnggauntlet.md)

<!-- inkscape.md -->
---
id: inkscape
name: Inkscape
url: https://inkscape.org
publisher: Inkscape Project
category: tools
subcategories: [vectors, ui]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [SVG, PNG, PDF, EPS]
tags: [vector, svg, dcc]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# Inkscape

Free vector editor with native SVG as its working format, which makes it the natural companion to the SVG icon sets already in this catalog. Useful for recoloring and recombining icons, authoring resolution-independent UI, and batch-exporting PNG at multiple densities. The project states plainly that exported files belong to you, so the GPL on the application does not reach your artwork.

## Notes

- Inkscape writes SVG with its own `inkscape:` namespace attributes; run Save As plain SVG before importing into Godot or a web build
- Export PNG dialog takes an explicit DPI, so one source file yields 1x/2x/4x UI atlases without redrawing
- Batch export of every object as a separate PNG is under Export, Batch Export, which is how to slice an icon sheet
- The licensing page distinguishes the software license from output ownership; derivative clipart you import keeps its own license, and Inkscape stores that in Document Properties metadata
- Text is not converted to paths on export by default; convert before shipping SVG or the font must ship too
- Version corrected 2026-09-22. The licensing page still shows the GPLv2 text title, but the in-tree `COPYING` states the shipped binaries are GPL-3.0-or-later, because GPL-3-or-later files are linked in. Source files remain mostly GPL-2.0-or-later. Either way the GPL covers the application, not your exported artwork.

## Evidence

- Live GitLab `COPYING` (2026-09-22): "the complete binaries of Inkscape are currently covered by the terms of GNU GPL version 3 or later"
- Same file (2026-09-22): "Most Inkscape source code is available under the GNU General Public License, version 2 or later"
- Live licensing page, "Files made using Inkscape" (2026-08-24): "owned by the creators of the work (that's you)"
- Same page, Software License section (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

## Related

- [krita](krita.md)
- [../2d/lucide-icons](../2d/lucide-icons.md)
- [../2d/game-icons-net](../2d/game-icons-net.md)
- [../2d/tabler-icons](../2d/tabler-icons.md)

<!-- instant-meshes.md -->
---
id: instant-meshes
name: Instant Meshes
url: https://github.com/wjakob/instant-meshes
publisher: Wenzel Jakob
category: tools
subcategories: [pipeline]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: [OBJ]
tags: [retopo, remesh, quad]
added: 2026-08-24
verified: 2026-08-24
status: active
maintenance: inactive
---

# Instant Meshes

Interactive field-aligned remesher from Jakob / Tarini / Panozzo / Sorkine-Hornung (SIGGRAPH Asia 2015). The job it closes here is turning dense scans or sculpt dumps into a quad-ish mesh you can actually UV and skin. The program is BSD-3-Clause. Pages fetched on 2026-08-24 do not say "the mesh you export is yours" in those words. Treat it like other pipeline tools: the code is BSD, the topology you compute from *your* input is not automatically BSD, and third-party scans keep their own licenses.

## Notes

- Maintenance: no push to the GitHub repository wjakob/instant-meshes since 2022-01-03, per the GitHub API on 2026-09-26.
- Evidence: `LICENSE.txt` in [wjakob/instant-meshes](https://github.com/wjakob/instant-meshes). README also links prebuilt Windows / macOS / Linux zips on S3
- The binary expects a sibling `datasets` folder or the Open panel is empty. Those demo meshes are for the paper UI, not a shippable kit
- Workflow: orientation field, then position field, then Export mesh. Brush tools exist; they are easy to overfit
- Modo 10.2+ ships a related auto-retopo. That is Foundry's product, not a second license for this repo
- Checklist: license file visible, commercial redistribution of the *software* permitted with notice, no NC/ND, not a marketplace, ETH/authors are named, not blocklisted, tool vs export ownership unquoted
- Publisher: the live LICENSE.txt (read 2026-11-18) reads "Copyright (c) 2015 Wenzel Jakob, Daniele Panozzo, Marco Tarini, and Olga Sorkine-Hornung".

## Evidence

- Live `LICENSE.txt` (2026-08-24): "Redistribution and use in source and binary forms, with or without modification, are permitted"
- Same file (2026-08-24): "Neither the name of the copyright holder nor the names of its contributors may be used to endorse"

## Related

- [meshoptimizer](meshoptimizer.md)
- [assimp](assimp.md)
- [quadriflow](quadriflow.md)
- [../3d/smithsonian-open-access](../3d/smithsonian-open-access.md)
- [materialize](materialize.md)

<!-- jfxr.md -->
---
id: jfxr
name: jfxr
url: https://jfxr.frozenfractal.com/
publisher: Thomas ten Cate
category: tools
subcategories: [sfx-generator]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: [WAV]
delivery: [web-app]
tags: [sfx, procedural, retro, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# jfxr

Browser-based sound effect generator by Thomas ten Cate. It started from the sfxr/Bfxr idea and exposes more synthesis controls: amplitude, pitch, tone and filters, with presets and a mutate button. It exports WAV. Its synthesis core is also packaged as a JavaScript library, so a game can generate sounds at runtime.

## Notes

- BSD-3-Clause covers the code, in both `app/LICENSE` and `lib/LICENSE`. The README says sounds you make are entirely yours, for any use including commercial. Attribution is not required but a link back is appreciated
- Next to [jsfxr](jsfxr.md) and [chiptone](chiptone.md): jfxr exposes more synthesis parameters than jsfxr and less than ChipTone
- The page notes that WAV export is broken on Safari; saving opens a new tab you can save from
- The repository has no releases. Its last push was 2026-07-08, dependency updates (read 2026-09-30)

## Evidence

- Live GitHub README (2026-09-30): "The code itself is under a three-clause BSD license"
- Same README (2026-09-30): "Any sound you create with jfxr is entirely yours"
- Same README (2026-09-30): "Attribution is not required"
- Live GitHub `app/LICENSE` (2026-09-30): "Copyright (c) 2014, Thomas ten Cate"

## Related

- [jsfxr](jsfxr.md)
- [chiptone](chiptone.md)
- [bfxr](bfxr.md)
- [sfxr](sfxr.md)

<!-- jsfxr.md -->
---
id: jsfxr
name: jsfxr
url: https://sfxr.me
category: tools
subcategories: [sfx-generator]
license: Unlicense
license_spdx: Unlicense
commercial: true
attribution_required: false
formats: [WAV]
delivery: [web-app]
tags: [sfx, procedural, retro, browser, chiptune]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# jsfxr

Browser port of DrPetter's sfxr, the 8-bit sound effect generator. Press a category button (pickup, laser, explosion, powerup, hit, jump, blip), get a usable retro SFX, tweak the oscillator and envelope sliders, export WAV. This closes the gap that no fixed SFX pack can: when a specific interaction needs a sound that is not in Kenney's set, generating one takes seconds and the result is unencumbered because you made it.

## Notes

- Runs entirely client-side, so no upload and no account; the permalink encodes the full parameter set, which makes a sound reproducible from a URL in a design doc
- Exports 8-bit or 16-bit WAV at 44100 Hz; pick 16-bit unless you want the quantization crunch as an aesthetic
- Output is short and mono by design; layer two exports in an editor for anything meaty
- The generator is Unlicense so the code is public domain, and sounds you generate are your own output, not a redistribution of licensed content
- A paid "jsfxr pro" desktop version exists; the web generator linked here is the free one

## Evidence

- `UNLICENSE` in the repository (2026-08-24): "free and unencumbered software released into the public domain"
- Same file (2026-08-24): "for any purpose, commercial or non-commercial, and by any means"

## Related

- [chiptone](chiptone.md)
- [sfxr](sfxr.md)
- [bfxr](bfxr.md)
- [tenacity](tenacity.md)
- [../audio/kenney-interface-sounds](../audio/kenney-interface-sounds.md)
- [../audio/kenney-impact-sounds](../audio/kenney-impact-sounds.md)
- [../audio/kenney-sci-fi-sounds](../audio/kenney-sci-fi-sounds.md)

<!-- kawaii-physics.md -->
---
id: kawaii-physics
name: Kawaii Physics
url: https://github.com/pafuhana1213/KawaiiPhysics
publisher: pafuhana1213
category: tools
subcategories: [unreal, animation]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, anim-graph]
ue_versions: "5.3-5.8"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# Kawaii Physics

Lightweight bone physics for Unreal Engine: an AnimGraph node that adds secondary motion to hair, skirts, tails, ears and accessories without setting up a Physics Asset or a cloth simulation. It is a pseudo-physics solver tuned for stylised characters, cheap enough to run on many characters at once. The GitHub source is MIT licensed and can ship inside a closed commercial game.

## Notes

- Used from an Animation Blueprint: add the `KawaiiPhysics` node to the AnimGraph and point it at a root bone; parameters and external forces (wind, gravity) can be driven at runtime from Blueprint or C++
- Supported versions come from the README, which states "Unreal Engine 5.3 ~ 5.8"; the last UE4 release is v1.11.1 for UE 4.27, linked from the README
- Install by copying `Plugins/KawaiiPhysics` from the repository or a release into your project's `Plugins` folder; the repository root is a sample project with one example level per feature
- The README warns that packaging a Blueprint-only project can fail; converting to a C++ project (add any C++ class) is the stated fix
- A Fab listing exists and the README says it is "Same content as the GitHub version"; the paid listing is a way to support the author, the GitHub copy is the free one
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-10-01; latest release v1.21.0 (2026-06-23)

## Evidence

- `LICENSE` in the repository, `master` branch (2026-10-13): "MIT License Copyright (c) 2019-2026 pafuhana1213"
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md`, `master` branch (2026-10-13): "Unreal Engine 5.3 ~ 5.8"

## Related

- [als-community](als-community.md)
- [ue5coro](ue5coro.md)
- [mixamo](../animation/mixamo.md)
- [dlgsystem](dlgsystem.md)

<!-- kokoro-82m.md -->
---
id: kokoro-82m
name: Kokoro-82M
url: https://huggingface.co/hexgrad/Kokoro-82M
category: tools
subcategories: [speech]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [ONNX]
tags: [ai, tts, offline, local]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Kokoro-82M

Lightweight neural TTS. Hugging Face model card lists Apache-2.0 and calls the weights Apache-licensed. Prefer over non-commercial cloud free tiers. Steam/player-facing AI disclosure may still apply. See [docs/ai-assets.md](../../docs/ai-assets.md).

## Notes

- Catalog URL was `github.com/hexgrad/Kokoro-82M`; that repo returned 404 on 2026-08-24. Live home is Hugging Face
- Apache-2.0 is the weight/code grant. It is not a statement about every clip in the training set
- Pair with [piper-plus](piper-plus.md) if you need a different local TTS stack

## Evidence

- Live Hugging Face model card (2026-08-24): "License: apache-2.0"
- Live README on the same card (2026-08-24): "With Apache-licensed weights"

## Related

- [piper-plus](piper-plus.md)

<!-- krita.md -->
---
id: krita
name: Krita
url: https://krita.org
publisher: Krita Foundation
category: tools
subcategories: [painting]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [KRA, PNG, TIFF, PSD, EXR]
tags: [texture-work, dcc, raster, texturing]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Krita

Free, cross-platform raster painting application built for illustration, concept art, and texture work. Fills the gap left by paid painting tools: full 16/32-bit float channels, a wrap-around canvas mode for seamless tiling textures, and per-layer color spaces. The tool is GPL-3.0, but the files you paint are yours outright, which is the distinction that matters for a commercial project.

## Notes

- Wrap-around mode (W key) previews tiling textures live, useful for terrain and trim sheets
- Exports OpenEXR and 16-bit-per-channel PNG, so it can author height and roughness maps without banding
- PSD import/export exists but is lossy on adjustment layers and layer styles; keep KRA as the master
- Animation timeline exports PNG sequences, which feed a sprite atlas packer directly
- GPL-3.0 obligations attach only if you redistribute a modified Krita binary, not to shipping your art
- Recorded as `-or-later` (#95): the project's own source headers grant "version 2 of the License, or (at your option) any later version", and the GPLv3 text it ships is a later version, so the distributed program may be used under GPLv3 or any later version. Per-file headers are `GPL-2.0-or-later` (and `LGPL-2.0-or-later` for parts of libs/ui); the bundled COPYING is the GPLv3 text.

## Evidence

- Live FAQ, "Can I use Krita commercially?" (2026-08-24): "What you create with Krita is your sole property."
- Same section (2026-08-24): "Krita's GPL license applies to Krita's source code."
- `COPYING` in the KDE repository (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [pixelorama](pixelorama.md)
- [inkscape](inkscape.md)
- [material-maker](material-maker.md)
- [free-tex-packer](free-tex-packer.md)

<!-- ktx-software.md -->
---
id: ktx-software
name: KTX-Software
url: https://github.com/KhronosGroup/KTX-Software
publisher: Khronos Group
category: tools
subcategories: [compression, textures]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [ktx, ktx2]
tags: [pipeline]
added: 2026-07-19
verified: 2026-08-25
status: active
---

# KTX-Software

Khronos tools/SDK for KTX/KTX2 containers. Works with Basis Universal supercompression. Project SPDX is Apache-2.0, but the tree is mixed. `lib/etcdec.cxx` is not open source (Ericsson terms in that file).

## Notes

- LICENSE.md: unique files generally Apache-2.0; other projects keep their own licenses under `LICENSES/`
- Run `reuse spdx` upstream if you need a file-level bill of materials
- Do not treat etcdec as Apache when you redistribute the SDK sources

## Evidence

- Live GitHub `LICENSE.md` (2026-08-25): "Files unique to this repository generally fall under the Apache 2.0 license"
- Same file (2026-08-25): "The file lib/etcdec.cxx is not open source."

## Related

- [basis-universal](basis-universal.md)
- [gltf-transform](gltf-transform.md)

<!-- laigter.md -->
---
id: laigter
name: Laigter
url: https://github.com/azagaya/laigter
publisher: Pablo Ivan Fonovich
category: tools
subcategories: [textures]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [pixel]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# Laigter

Generates normal, specular, occlusion and parallax maps from 2D sprites, so flat art can react to dynamic lights.

## Notes

- The GPL covers the tool. Maps it generates from your art are yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [README](https://github.com/azagaya/laigter/blob/master/README.md) (2026-11-18): "either version 3 of the License, or (at your option) any later version"

<!-- ldtk.md -->
---
id: ldtk
name: LDtk
url: https://ldtk.io
publisher: Deepnight Games
category: tools
subcategories: [level-editor]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [ldtk, JSON]
tags: [2d, levels]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# LDtk

2D level editor (Deepnight / Dead Cells director) with entity/layer workflows and JSON export. Free and MIT. The editor license is not a license on your level content.

## Notes

- Site: "Pay what you want" plus a free download; GitHub LICENSE is MIT
- JSON `.ldtk` files import via community Godot/Unity loaders; pin a loader version to the editor version
- Prefer [tiled](tiled.md) if you need the older TMX ecosystem
- Publisher: the live ldtk.io page (read 2026-11-18) is signed Deepnight Games.

## Evidence

- Live [ldtk.io](https://ldtk.io) (2026-08-24): "LDtk can be used for free without any limitation."
- Live GitHub `deepnight/ldtk` LICENSE (2026-08-24): "MIT License"

## Related

- [tiled](tiled.md)
- [kenney-tiny-dungeon](../2d/kenney-tiny-dungeon.md)

<!-- libresprite.md -->
---
id: libresprite
name: LibreSprite
url: https://github.com/LibreSprite/LibreSprite
publisher: LibreSprite
category: tools
subcategories: [pixel]
license: GPL-2.0-only
license_spdx: GPL-2.0-only
commercial: true
attribution_required: false
formats: [ASE, PNG, GIF]
tags: [editor]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# LibreSprite

Animated sprite editor forked from the last GPLv2 commit of Aseprite. This is the Aseprite-compatible FOSS path when you want `.ase` workflows without Aseprite's proprietary license. The program is GPL-2.0. The GitHub description and LICENSE.txt do not include an explicit "your sprites are yours" sentence; GPL on an editor does not copyleft PNGs you paint, but imported third-party sheets keep their own licenses.

## Notes

- GitHub: "Fork of the last GPLv2 commit of Aseprite". Feature set is frozen relative to modern Aseprite (no Aseprite 1.3+ extras)
- Project site `libresprite.github.io` returned an empty document on 2026-08-24. License evidence is `LICENSE.txt` in the repo
- Keep GPL-2.0 obligations if you redistribute a modified LibreSprite binary. Shipping sprite sheets you drew is not distributing LibreSprite
- Pixelorama is MIT and Godot-native if you do not need `.ase` compatibility
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The repository ships the stock GPLv2 text, whose own "How to Apply" appendix mentions "any later version"; that is boilerplate, not an election by the project.

## Evidence

- Live GitHub description (2026-08-24): "Fork of the last GPLv2 commit of Aseprite"
- Live `LICENSE.txt` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

## Related

- [pixelorama](pixelorama.md)
- [krita](krita.md)
- [gimp](gimp.md)
- [jsfxr](jsfxr.md)

<!-- limboai.md -->
---
id: limboai
name: LimboAI
url: https://github.com/limbonaut/limboai
publisher: Serhii Snitsaruk
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon, gdextension]
tags: [behavior-tree, ai, gdextension]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# LimboAI

Behavior trees plus hierarchical state machines for Godot 4, shipped as a GDExtension with a dedicated editor panel and its own debugger. The combination is the point: a state machine handles coarse modes such as patrol, combat, and flee, while a behavior tree handles the decision detail inside each mode. Heavier to install than a pure GDScript addon, and faster at runtime because the core is compiled.

## Notes

- Distributed as a GDExtension binary per platform, or as a custom Godot build; the binary set must cover every export target you ship, including web if you need it
- Blackboard variables are typed and scoped per tree, which avoids the shared-global-dictionary pattern that makes hand-rolled trees fragile
- Tasks can be written in GDScript or C++; GDScript tasks are the normal path and hot-reload during play
- Ships a behavior tree debugger panel that shows live task status, worth the install cost on its own for a project with many enemy types
- The `LICENSE.md` file carries verbatim MIT terms without an "MIT License" title line; the terms themselves are unambiguous

## Evidence

- `LICENSE.md` in the repository, `master` branch (2026-08-24): "Copyright (c) 2023-2025 Serhii Snitsaruk and the LimboAI contributors."
- Same file (2026-08-24): "to deal in the Software without restriction"

## Related

- [beehave](beehave.md)
- [terrain3d](terrain3d.md)
- [phantom-camera](phantom-camera.md)
- [godot-guide](godot-guide.md)

<!-- lmms.md -->
---
id: lmms
name: LMMS
url: https://lmms.io
category: tools
subcategories: [music]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [WAV, OGG, MIDI, MMP]
tags: [daw]
added: 2026-08-24
verified: 2026-09-22
status: active
---

# LMMS

Cross-platform DAW (Windows, Linux, macOS) with piano roll, mixer, built-in synths, LADSPA/VST, and SoundFont2. This is the missing tracker-adjacent music tool next to [tenacity](tenacity.md), which only edits samples. The application is GNU GPL-2.0. The homepage does not publish a license body (it says "100% free, open source"). GitHub `LICENSE.txt` is GPLv2. Pages fetched on 2026-08-24 do not say your exported song is yours. GPL on a DAW does not copyleft a composition you wrote, but that sentence is inferred. Bundled presets, VSTs, and any SF2 you load keep their own terms.

## Notes

- Evidence for the tool license: [github.com/LMMS/lmms](https://github.com/LMMS/lmms) `LICENSE.txt` and GitHub SPDX `GPL-2.0`
- Shipping LMMS itself inside a closed product is a GPL event. Shipping a WAV you bounced is not automatically that event
- Nintendo / Roland / Yamaha chip emulations in the plugin list are *emulations*. Do not treat ROM dumps or trademarked patch names as free
- Prefer [incompetech](../audio/incompetech.md) or [kenney-music-jingles](../audio/kenney-music-jingles.md) when you want a library grant instead of a DAW
- Checklist: license file on GitHub, commercial use of the *program* under GPL, no NC/ND on the app, not a marketplace, community project, not blocklisted, tool vs song ownership unquoted
- Source headers elect "or any later version", so the SPDX identifier is `GPL-2.0-or-later` rather than the bare, deprecated `GPL-2.0`.

## Evidence

- Live GitHub `src/core/main.cpp` header (2026-09-22): "either version 2 of the License, or (at your option) any later version"
- Live GitHub `LICENSE.txt` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"
- Live GitHub repo license metadata (2026-08-24): SPDX "GPL-2.0"
- Live homepage (2026-08-24): "LMMS is a 100% free, open source, community-driven project" (not a license name)

## Related

- [tenacity](tenacity.md)
- [jsfxr](jsfxr.md)
- [chiptone](chiptone.md)
- [../audio/incompetech](../audio/incompetech.md)
- [../audio/kenney-music-jingles](../audio/kenney-music-jingles.md)

<!-- manage-user-data.md -->
---
id: manage-user-data
name: Manage User Data
url: https://github.com/Lost-Rabbit-Digital/lrd_user_data
license_url: https://github.com/Lost-Rabbit-Digital/lrd_user_data/blob/v2.14.0/LICENSE
publisher: Lost Rabbit Digital
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [editor]
added: 2026-12-12
verified: 2026-12-12
status: needs-review
---

# Manage User Data

Godot 4.3+ editor plugin for browsing and deleting a project's `user://` folder without leaving the editor. A toolbar button opens a checkbox tree with file sizes, search, type filters (JSON, caches, save backups and temp files, test-runner data, logs), sorting and an optional auto-refresh, beside a read-only preview of JSON, text, binary and images. It deletes only rows that are checked and visible, after a confirmation, and never touches anything outside `user://`. It can zip the selection for a bug report and restore such a zip, and can optionally clean chosen paths every time you press Play.

## Notes

- Self-submission: listed by the publisher, Lost Rabbit Digital
- Review: a maintainer re-read of the licence, as required for a self-submission
- Editor-only: it acts on the `user://` folder of the project open in the editor and adds nothing to an exported game
- Deletion is permanent; the README says it "cannot be undone"
- Clean on Play is off by default
- The plugin's help window has buttons that open the publisher's website, Discord, GitHub repository, itch.io page and a Steam store page for the publisher's game
- Also listed on the Godot Asset Library (asset 4811, per the README badge)
- The repository was renamed from `manage_user_data_plugin`; the old URL redirects (v2.14.0 release notes)
- Latest release v2.14.0 (2026-12-12 UTC), with a `Manage-User-Data-v2.14.0.zip` asset; last commit 2026-12-12 at the time of checking

## Evidence

- [`LICENSE`](https://github.com/Lost-Rabbit-Digital/lrd_user_data/blob/v2.14.0/LICENSE) at tag `v2.14.0` (2026-12-12): "MIT License", "Copyright (c) 2026 Lost Rabbit Digital LLC"
- README at tag `v2.14.0` (2026-12-12): "Requires Godot 4.3+", "MIT License"
- `addons/manage_user_data/plugin.cfg` at tag `v2.14.0` (2026-12-12): `min_godot_version="4.3"`

## Related

- [pixelrope](pixelrope.md)
- [rabbit-developer-console](rabbit-developer-console.md)

<!-- material-maker.md -->
---
id: material-maker
name: Material Maker
url: https://www.materialmaker.org
publisher: Material Maker
category: tools
subcategories: [procedural]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG, mm]
tags: [pbr]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Material Maker

Node-based procedural PBR / texture authoring. FOSS alternative pathway to Substance-style graphs. Homepage calls it open source; the GitHub LICENSE.md is MIT. That is the editor license, not a blanket license on every community asset on the site.

## Notes

- Export PNG maps for engines; `.mm` is the graph source
- Confirm license on any downloaded community material separately from the editor MIT
- GitHub: `RodZill4/material-maker`

## Evidence

- Live GitHub `LICENSE.md` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"
- Live homepage (2026-08-24): "The open source procedural materials authoring tool"

## Related

- [ambientcg](../3d/ambientcg.md)
- [texturecan](../3d/texturecan.md)

<!-- materialize.md -->
---
id: materialize
name: Materialize
url: https://boundingboxsoftware.com/materialize/
category: tools
subcategories: [textures]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: false
formats: [PNG, TGA]
tags: [pbr, baker]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Materialize

Standalone Bounding Box Software tool that builds a PBR set from a photo: height, metallic, smoothness, normal, occlusion, plus seamless tiling. Used on the Uncharted Collection remaster for metallic/smoothness/AO. The application is GNU GPL v3. The pages fetched on 2026-08-24 do not spell out ownership of maps you generate. Treat output like other GPL editors: the program is copyleft, the bitmaps you export from your own photos are not automatically GPL, and photos you did not take keep their own licenses.

## Notes

- Source: [github.com/BoundingBoxSoftware/Materialize](https://github.com/BoundingBoxSoftware/Materialize). Unity project in-repo
- Download flow goes through `getkey.php`. Still GPL; not a paid EULA
- Clipboard/XML automation exists for batch open/save. Useful for folder dumps, easy to accidentally process third-party textures whose licenses you do not have
- Prefer this when you already own a photo. Prefer [ambientcg](../3d/ambientcg.md) / [cgbookcase](../3d/cgbookcase.md) when you need a ready CC0 stack
- FAQ fetched on 2026-08-24 is install troubleshooting only. No output-ownership FAQ line
- Recorded under the catalog convention (CONTRIBUTING, #95): a project that names a GPL version without saying "only" or "or later" is recorded as `-only`. The repository ships the stock GPLv3 text with no election of its own.

## Evidence

- Live homepage, Open Source (2026-08-24): "Materialize is open source under the GNU GPL v3"
- Live GitHub `LICENSE` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [material-maker](material-maker.md)
- [../3d/ambientcg](../3d/ambientcg.md)
- [../3d/cgbookcase](../3d/cgbookcase.md)
- [krita](krita.md)
- [xnormal](xnormal.md)

<!-- melotts.md -->
---
id: melotts
name: MeloTTS
url: https://github.com/myshell-ai/MeloTTS
publisher: MyShell
category: tools
subcategories: [speech]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [Python, WAV]
tags: [local, tts]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# MeloTTS

MIT multilingual neural TTS (MyShell / MIT lineage). README states free for **commercial and non-commercial** use. Keep MIT notice; verify any bundled checkpoint provenance before shipping.

## Notes

- Local/offline-oriented library — not a cloud SaaS free tier
- Steam/player-facing AI disclosure may still apply — [`docs/ai-assets.md`](../../docs/ai-assets.md)

## Evidence

- Live LICENSE (2026-07-19): **MIT License** Copyright (c) 2024 MyShell.ai
- Live README License section: “MIT License… free for both commercial and non-commercial use”
- Re-read [at the source](https://github.com/myshell-ai/MeloTTS) (2026-11-18): unchanged, “MIT License”

## Related

- [kokoro-82m](kokoro-82m.md)
- [sherpa-onnx](sherpa-onnx.md)
- [piper-plus](piper-plus.md)

<!-- meshlab.md -->
---
id: meshlab
name: MeshLab
url: https://www.meshlab.net
category: tools
subcategories: [mesh, pipeline]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [OBJ, PLY, glTF, 3MF]
tags: [cleanup]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# MeshLab

ISTI-CNR Visual Computing Lab editor for triangle meshes: cleanup, hole fill, simplification, remesh, glTF/3MF I/O. This is the scan-repair step after a photogrammetry dump and before [instant-meshes](instant-meshes.md). The application is GPL-3.0 (`LICENSE.txt`). Homepage calls it "the open source system" but does not name GPL. GitHub is the license evidence. Exported meshes from *your* input are not automatically GPL; that sentence is inferred. Do not ship MeshLab itself inside a closed binary.

## Notes

- Source: [github.com/cnr-isti-vclab/meshlab](https://github.com/cnr-isti-vclab/meshlab). PyMeshLab is a separate repo
- 2025.07 adds ARM64 Linux/macOS and 3mf. Microsoft Store build exists; store ToS is extra if you install from there
- Filters can silently drop UVs or merge materials. Check the export dialog
- Checklist: GPL file visible, commercial use of the *program* under GPL, no NC/ND, Store is optional, CNR lab, not blocklisted, tool vs mesh ownership unquoted
- Recorded as `-or-later` (#95): the project's own source headers grant "version 2 of the License, or (at your option) any later version", and the GPLv3 text it ships is a later version, so the distributed program may be used under GPLv3 or any later version. LICENSE.txt is the GPLv3 text.

## Evidence

- Live GitHub `LICENSE.txt` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"
- Live GitHub SPDX (2026-08-24): "GPL-3.0"
- Live homepage (2026-08-24): "the open source system for processing and editing 3D triangular meshes" (not a license name)

## Related

- [instant-meshes](instant-meshes.md)
- [cloudcompare](cloudcompare.md)
- [assimp](assimp.md)
- [meshoptimizer](meshoptimizer.md)
- [../3d/smithsonian-open-access](../3d/smithsonian-open-access.md)

<!-- meshoptimizer.md -->
---
id: meshoptimizer
name: meshoptimizer
url: https://github.com/zeux/meshoptimizer
publisher: zeux
category: tools
subcategories: [compression, mesh]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [cli, library]
tags: [gltf, pipeline]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# meshoptimizer

MIT mesh optimization and compression (vertex cache, simplification, glTF tooling). Pairs with glTF-Transform. Keep the MIT notice if you redistribute the library sources.

## Notes

- Library plus CLI; typical path is gltfpack / glTF-Transform meshopt extension
- Software license; it does not change the license of meshes you run through it

## Evidence

- Live GitHub `LICENSE.md` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"

## Related

- [gltf-transform](gltf-transform.md)
- [basis-universal](basis-universal.md)

<!-- meshroom.md -->
---
id: meshroom
name: Meshroom
url: https://alicevision.org
category: tools
subcategories: [photogrammetry, pipeline]
license: MPL-2.0
license_spdx: MPL-2.0
commercial: true
attribution_required: false
formats: [OBJ, ABC, EXR, SFMdata]
tags: [alicevision]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Meshroom

Node-based photogrammetry GUI on the AliceVision library. You point it at a photo set and get a sparse/dense reconstruction and a mesh. That is the gap Instant Meshes and MeshLab do not close: they clean a mesh, they do not build one from photographs. Meshroom and AliceVision are both MPL-2.0. The GUI also ships Qt/PySide6 under LGPL-3.0. Pages fetched on 2026-08-24 do not say "the mesh you export is yours." Treat it like other pipeline tools: the code is MPL, your photos keep their own copyright, and a scan of a copyrighted object is still that object's problem.

## Notes

- Product home [alicevision.org](https://alicevision.org) is a thin JS shell on 2026-08-24 (title plus "Loading..."). License evidence is GitHub `COPYING.md`, not the marketing page
- AliceVision `COPYING.md` is MPL-2.0 plus a long third-party list. CUDA is required for depth maps. Eigen is built `EIGEN_MPL2_ONLY`
- Meshroom `COPYING.md` adds Qt/PySide6 LGPL-3.0. Shipping the GUI inside a closed installer is an LGPL problem. Running it on your machine to export OBJ is not
- Dense MVS wants a CUDA GPU. CPU-only reconstructions stall at depth map
- Checklist: MPL text visible on GitHub, commercial use of the *software* under MPL, no NC/ND, not a marketplace, AliceVision contributors named, not blocklisted, tool vs export ownership unquoted

## Evidence

- Live Meshroom `COPYING.md` (2026-08-24): "Meshroom is licensed under the MPL2 license"
- Live AliceVision `COPYING.md` (2026-08-24): "AliceVision is licensed under the MPL2 license"
- Live Meshroom `COPYING.md` (2026-08-24): Qt/PySide6 "Distributed under the LGPL V3 license"

## Related

- [colmap](colmap.md)
- [meshlab](meshlab.md)
- [cloudcompare](cloudcompare.md)
- [instant-meshes](instant-meshes.md)
- [quadriflow](quadriflow.md)

<!-- milkytracker.md -->
---
id: milkytracker
name: MilkyTracker
url: https://milkytracker.org/
publisher: MilkyTracker
category: tools
subcategories: [music]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [tracker, amiga, retro]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# MilkyTracker

Open-source tracker modelled on Fasttracker II, for XM and MOD music. It will feel familiar to anyone from the 90s demoscene. Module files are small and several game audio libraries play them directly, which still suits retro-styled games. It runs on Windows, macOS and Linux. The latest release is v1.05.01 (2024-11-28), and the repository was last pushed on 2026-09-10 (read 2026-09-30).

## Notes

- The tracker is GPL-3.0-or-later. Music you compose, as a module or rendered audio, is your own
- The player library MilkyPlay is under the New-BSD licence. You can embed it in a closed-source game to play XM and MOD files without the GPL applying
- For a Windows tracker with more formats and a larger plugin ecosystem see [openmpt](openmpt.md); for chip-specific sound see [furnace](furnace.md)

## Evidence

- Live GitHub `COPYING` (2026-09-30): "Milkyplay (the player library used by MilkyTracker) is now licensed under the New-BSD license"
- Same file (2026-09-30): "The rest of MilkyTracker remains covered by the GPL" followed by "Version 3, 29 June 2007"
- Live GitHub `src/tracker/Tracker.cpp` header (2026-09-30): "either version 3 of the License, or (at your option) any later version"

## Related

- [openmpt](openmpt.md)
- [furnace](furnace.md)
- [famistudio](famistudio.md)
- [sunvox](sunvox.md)

<!-- mountea-dialogue-system.md -->
---
id: mountea-dialogue-system
name: Mountea Dialogue System
url: https://github.com/Mountea-Framework/MounteaDialogueSystem
category: tools
subcategories: [unreal, dialogue]
license: MPL-2.0
license_spdx: MPL-2.0
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, dialogue-graph, branching-dialogue, blueprint, narrative]
ue_versions: "5.2-5.8"
added: 2026-10-13
verified: 2026-10-13
status: active
publisher: Mountea Framework
---

# Mountea Dialogue System

Dialogue plugin for Unreal Engine with its own dialogue tree graph editor and a validation system that flags broken graphs before runtime. Per-node Decorators, written in Blueprint, trigger side effects such as cutscenes or camera switches from within a conversation. Licensed MPL-2.0, a file-level copyleft: commercial use is allowed, but changes to the plugin's own files must stay available as source.

## Notes

- MPL-2.0 is not GPL or LGPL, but it is copyleft at the file level: if you modify Mountea's source files and distribute the game, those modified files must be made available under MPL-2.0; your own game code that merely uses the plugin is not affected
- The Unreal Engine EULA forbids combining engine code with licences that require source disclosure, naming GPL, LGPL and CC-BY-SA as examples; MPL-2.0 is not named, and an unmodified plugin raises no disclosure question, but a team that plans to patch the plugin should check this with counsel before shipping
- Engine support: the README support table lists UE 5.2 to 5.5 as supported (5.1 partial, 4.26 to 5.0 deprecated), and the GitHub releases add builds tagged 3.0.5.56, 3.0.5.57 and 3.0.5.58 for 5.6 to 5.8 (the last published 2026-06-27); the `.uplugin` on `master` declares `"EngineVersion": "5.7.0"`
- Install from a GitHub release zip into `YourProject/Plugins`, or from the Marketplace/Fab listing linked in the README; the README points to a wiki Getting Started guide and a tutorial video playlist
- Graph-based like DlgSystem, with a stronger editor-side validation story; SUDS is the text-script alternative
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-10-05

## Evidence

- `LICENSE` in the repository, `master` branch (2026-10-13): "Mozilla Public License Version 2.0"
- GitHub API repository metadata (2026-10-13): licence detected as `MPL-2.0`
- `README.md`, `master` branch (2026-10-13): support table rows "UE 5.2" to "UE 5.5" marked supported

## Related

- [dlgsystem](dlgsystem.md)
- [suds](suds.md)
- [flowgraph](flowgraph.md)
- [dialogic](dialogic.md)

<!-- multipaint.md -->
---
id: multipaint
name: Multipaint
url: https://multipaint.kameli.net/
publisher: Tero Heikkinen
category: tools
subcategories: [pixel]
license: unknown
commercial: unknown
attribution_required: unknown
formats: []
delivery: [desktop-app]
tags: [retro, c64, color-clash, java]
added: 2026-09-30
verified: 2026-10-04
status: needs-review
---

# Multipaint

Paint program that enforces the colour limits of 8-bit and 16-bit machines: Commodore 64, Plus/4 and VIC-20, ZX Spectrum, MSX, Amstrad CPC, Amiga, Atari ST and others. It emulates colour clash, and it exports native formats, executables and source for the target platform. It is written in Processing (Java) by Tero Heikkinen and is actively developed; version 2026.1 is dated 2026-06-08.

## Notes

- Why `needs-review`: no licence or terms were found anywhere on 2026-09-30. The homepage, the application zip and the source-sketch zip (`mpsource_08_06_2026.zip`) were all checked. The main `.pde` file header names only the author. Source you can download is not a licence
- Commercial use of the program and of images you make with it is therefore unstated, not forbidden. Pictures you draw are your own work, but the catalog cannot record a grant the author has not written down
- To settle it, the author would need to state terms on the site or add a licence to the source zip. Re-checked 2026-10-04: still no licence, terms or copyright notice anywhere, so licence, commercial use and credit all remain open
- macOS builds are unsigned; the site says the packaged app is likely to be reported as damaged and gives workarounds
- Review: obtain a licence or terms statement from the author covering the program, commercial use and credit.

## Evidence

- Live homepage (2026-09-30): "Multipaint 2026.1 (Version 8.6.2026)"
- Live homepage (2026-09-30): no licence statement found; the source sketch zip contains no licence file
- `multipaint.pde` in the source zip (2026-09-30): header reads "Multipaint 2026", "Tero Heikkinen (Dr. Terrorz)", with no licence line
- Re-check (2026-10-04): live homepage still "Multipaint 2026.1 (Version 8.6.2026)" with no licence statement; `mpsource_08_06_2026.zip` and `multipaint.zip` downloaded again, neither lists a licence, COPYING or readme file, and a grep of the sketch sources for "license", "copyright", "GPL" and "all rights" found no match

## Related

- [pixelorama](pixelorama.md)
- [graphicsgale](graphicsgale.md)
- [libresprite](libresprite.md)

<!-- nebula-forge.md -->
---
id: nebula-forge
name: Nebula Forge
url: https://nebulakit.itch.io/nebula-forge
publisher: nebulakit
category: tools
subcategories: [procedural]
license: custom
commercial: true
attribution_required: false
formats: [PNG]
delivery: [web-app]
tags: [space, skybox, browser, sci-fi]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Nebula Forge

Browser-based generator for space nebula backgrounds. It raymarches a 3D volume of gas and dust on your GPU rather than colouring 2D noise, with sliders, a randomise button and PNG export. Nothing is uploaded and there is no signup. It runs as an HTML5 page on itch.io.

## Notes

- `custom`: the page states terms for what you export, not a licence for the generator's code. Exported images are yours for personal and commercial use with no credit owed
- One restriction: the page asks you not to resell the exported images "as their own asset pack". Using them as backgrounds inside a game is the intended use
- The publisher also sells a paid Blender add-on, a motion pack and pre-rendered layered packs. Only the browser generator is covered here
- The page discloses that the code and interface text were developed with AI assistance. The images are rendered by the procedural algorithm, not an image-generation model
- New tool: the itch page shows it updated 17 days before 2026-09-30. There is no source repository to read maintenance from

## Evidence

- Live itch page (2026-09-30): "Anything you export is yours to use in personal and commercial projects"
- Same page (2026-09-30): "no attribution required"
- Same page (2026-09-30): "Please don't resell the exported images as their own asset pack"

## Related

- [material-maker](material-maker.md)
- [tilemancer](tilemancer.md)

<!-- normalpainter.md -->
---
id: normalpainter
name: NormalPainter
url: https://winteralexander.itch.io/normalpainter
license_url: https://github.com/WinterAlexander/NormalPainter
publisher: Alexander Winter
category: tools
subcategories: [textures]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [normals, pixel, 2d, java]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# NormalPainter

Small Java editor for hand painting normal maps for 2D sprites. Instead of picking a normal colour and then painting it, you steer the direction with the tilt of a tablet pen or a gamepad stick while you draw, and a built-in light tester shows the result. It is aimed at lit pixel art, where generated normal maps tend to look wrong. Downloads for Windows, macOS and Linux are name-your-own-price on itch.io, and the source is on GitHub.

## Notes

- The MIT licence covers the editor. Normal maps you paint are your own work; the licence text travels only with copies of the program
- Needs Java 8 or later (Java 8 only on Linux, per the itch page). A tablet with tilt support gives the best results; joysticks work
- The author calls it "in early stages of development" and a side project. The last release is 1.6.1 (2023-10-12) and the last push to `WinterAlexander/NormalPainter` was 2023-10-15 (read 2026-09-30). That is just under the three-year line for `maintenance: inactive`, which it crosses on 2026-10-15
- For generated rather than painted normal maps from photos or height, see [materialize](materialize.md)

## Evidence

- Live itch page (2026-09-30): "Code license MIT License"
- Live GitHub `LICENSE` (2026-09-30): "MIT License", "Copyright (c) 2021 Alexander Winter"
- Live itch page (2026-09-30): "NormalPainter is open source: https://github.com/WinterAlexander/NormalPainter"

## Related

- [materialize](materialize.md)
- [xnormal](xnormal.md)
- [pixelorama](pixelorama.md)

<!-- ogmo-editor.md -->
---
id: ogmo-editor
name: Ogmo Editor 3
url: https://ogmo-editor-3.github.io/
publisher: Noel Berry
category: tools
subcategories: [level-editor]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [JSON]
delivery: [desktop-app]
tags: [2d, levels, tilemap]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Ogmo Editor 3

Free 2D level editor with tile, grid, decal and entity layers. Levels save as plain JSON, so any engine can read them with a small loader. The Community Edition on GitHub is the maintained line of the project.

## Notes

- Commercial use of the editor is stated outright on the homepage, and the source is MIT
- Development is slower than [ldtk](ldtk.md) or [tiled](tiled.md): the last push to `Ogmo-Editor-3/OgmoEditor3-CE` was on 2024-06-19 (read 2026-09-26). That is under the three-year line for `maintenance: inactive`
- Levels are your own data; the MIT licence applies to the editor

## Evidence

- Live homepage (2026-09-26): "OGMO Editor is free to use for personal and commercial projects - no strings attached - forever! OGMO Editor is also open sourced using the very permissive MIT license!"
- Live GitHub `OgmoEditor3-CE` `LICENSE` (2026-09-26): "MIT License", "Copyright (c) 2019 Noel Berry"
- Live homepage (2026-09-26): "save your level to a handy JSON file"

## Related

- [ldtk](ldtk.md)
- [tiled](tiled.md)

<!-- openmpt.md -->
---
id: openmpt
name: OpenMPT
url: https://openmpt.org/
publisher: OpenMPT
category: tools
subcategories: [music]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [tracker]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# OpenMPT

Open ModPlug Tracker: a Windows module tracker (MOD, XM, S3M, IT and more) with VST plugin and ASIO support. Runs on Windows 7 or later, or under Wine. Its playback library, libopenmpt, is the usual way to play tracker modules inside a game.

## Notes

- BSD-3-Clause: carry the copyright notice and licence text if you redistribute the program or libopenmpt; the music you write owes nothing
- The GitHub repository is the project's official read-only mirror of its Subversion repository
- VST and ASIO are Steinberg trademarks, as the site footer says; plugins you load carry their own licences

## Evidence

- Live homepage (2026-09-26): "OpenMPT is a popular tracker software for Windows. OpenMPT ... is completely free" and "OpenMPT is free software", linked to the BSD-3-Clause licence at opensource.org
- Live GitHub `OpenMPT/openmpt` `LICENSE` (2026-09-26): "Copyright (c) 2004-2026, OpenMPT Project Developers and Contributors", three-clause BSD text ("Redistribution and use in source and binary forms, with or without modification, are permitted provided that ...")
- Live download page (2026-09-26): latest stable "OpenMPT 1.32.11.00, released on 15 August 2026"

## Related

- [furnace](furnace.md)
- [lmms](lmms.md)

<!-- opentoonz.md -->
---
id: opentoonz
name: OpenToonz
url: https://opentoonz.github.io/e/
publisher: DWANGO
category: tools
subcategories: [animation]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [2d-animation, frame-by-frame]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# OpenToonz

Full production 2D animation suite, open-sourced by DWANGO from the Toonz software used in studio animation work. Covers drawing, scanning and cleanup, timing (Xsheet), effects and compositing. Heavier than [pencil2d](pencil2d.md), aimed at longer or more polished animation.

## Notes

- The site says OpenToonz can be used free of charge for both commercial and non-commercial projects, and the source is New BSD
- The site points to separate "rules of use" for the installer build, but the page links no such document; it was not read for this entry. The commercial statement above is on the project's own homepage
- Third-party code in `thirdparty/` and the bundled MyPaint brushes carry their own licences, per the `LICENSE.txt` header
- Filed in `tools/` with the other general 2D art and animation editors

## Evidence

- Live homepage (2026-09-26): "OpenToonz can be used free of charge for both commercial and non-commercial projects" and "Its source code is available under the terms of the New BSD License"
- Live GitHub `opentoonz/opentoonz` `LICENSE.txt` (2026-09-26): "Copyright (c) 2016 - 2026, DWANGO Co., Ltd." and "BSD 3-Clause \"New\" or \"Revised\" License"

## Related

- [pencil2d](pencil2d.md)
- [synfig](synfig.md)
- [krita](krita.md)

<!-- osm2world.md -->
---
id: osm2world
name: OSM2World
url: https://osm2world.org
category: tools
subcategories: [conversion]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [glTF, OBJ]
tags: [geo]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# OSM2World

Converts OpenStreetMap into textured 3D (glTF/glb/OBJ). Tool is MIT; **OSM geodata remains ODbL** — credit OSM and handle Derivative Database rules if you redistribute edited map data.

## Notes

- Site: code + default-style assets are openly licensed; “Use it freely for any purpose.”
- Historical catalog note said LGPL-3.0 — live GitHub `LICENSE.txt` is MIT (2020–2026 contributors).

## Evidence

- osm2world.org (2026-08-24): “Fully open source… Use it freely for any purpose.”
- Live `LICENSE.txt` (2026-08-24): MIT permission grant — use/modify/sell permitted.

## Related

- [environment](../environment/README.md) — DEM/HDRI companions for city/terrain pipelines

<!-- paint-net.md -->
---
id: paint-net
name: Paint.NET
url: https://paint.net/
category: tools
subcategories: [painting]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [layers, plugin, windows, raster]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Paint.NET

Windows image editor that started as a free replacement for Microsoft Paint and grew into a layered editor with effects and a large plugin ecosystem. It is lighter than GIMP or Krita, and many texture and UI workflows only need that much. The current release is 5.1.12.

## Notes

- `custom`: proprietary freeware. The "Classic" release from the website is free. The Microsoft Store release is paid and has the same features plus automatic updates
- The licensing FAQ allows business and commercial use outright. The images you edit are not the program's concern
- The main restriction is that you may not modify Paint.NET or distribute modified copies. Its DLLs may not be used inside your own software
- Forum plugins belong to their authors. You may not redistribute them without permission
- Windows only. The old `getpaint.net` address now redirects to `paint.net`

## Evidence

- Live licensing FAQ (2026-09-30): "Yes, you may use it for business, commercial, school, and government use"
- Same page (2026-09-30): "you may not modify the Paint.NET software itself"
- Same page (2026-09-30): "Paint.NET is only licensed for use as an application"

## Related

- [gimp](gimp.md)
- [krita](krita.md)
- [graphicsgale](graphicsgale.md)

<!-- palette-extractor.md -->
---
id: palette-extractor
name: Palette Extractor (SpriteWright)
url: https://pixelpixi.github.io/spritewright/palette-extractor/
publisher: SpriteWright
category: tools
subcategories: [pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [gpl-palette, JSON, PNG]
delivery: [web-app]
tags: [browser, quantization]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Palette Extractor (SpriteWright)

Single-page browser tool that pulls the palette out of a sprite, tileset or photo. It lists exact colours for pixel art or median-cut reduces a photo to a set size. It exports a `.gpl` palette for Aseprite, GIMP, Krita or Inkscape, a Lospec `.hex` list, CSS variables, JSON or a PNG swatch strip. Everything runs client-side, so the image never leaves your machine.

## Notes

- MIT covers the tool's code, in the `pixelpixi/spritewright` repository. A palette taken from someone else's art is a list of colours. The art itself keeps its licence
- The same site sells paid Aseprite extensions. They are separate products and are not covered here; one of them, PaletteOut, is also free
- The `LICENSE` copyright line names "violetpixel13", not the `pixelpixi` account that hosts it. It is the same MIT grant either way
- New project: last push 2026-08-05 (read 2026-09-30)

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "MIT License", "Copyright (c) 2026 violetpixel13"
- Live GitHub README (2026-09-30): "MIT — see `LICENSE`."
- Live tool page (2026-09-30): "Everything runs in your browser; the image never leaves your machine"

## Related

- [pixelorama](pixelorama.md)
- [sprite-fusion-pixel-snapper](sprite-fusion-pixel-snapper.md)
- [piskel](piskel.md)

<!-- pb-character-movement.md -->
---
id: pb-character-movement
name: PBCharacterMovement
url: https://github.com/ProjectBorealis/PBCharacterMovement
publisher: Project Borealis
category: tools
subcategories: [unreal]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, character-movement, fps, crouch-slide, first-person]
ue_versions: "5.5"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# PBCharacterMovement

Half-Life 2 style first-person movement for Unreal Engine, written in C++ by the Project Borealis team. It replaces the default character movement feel with classic Source-engine behaviour: air strafing, bunny hopping, surface friction, crouch sliding and step sounds. MIT licensed, so it can ship inside a closed commercial game.

## Notes

- Built as a character movement component plus a `PBPlayerCharacter` base class; the README's setup creates a Blueprint child of that class and a game mode that uses it, so tuning happens in Blueprint while the movement code is C++
- Version recorded from the README: "Binaries are compiled for `5.5`"; other engine versions need a recompile, and the README says "Versions prior to `5.5` may require additional code changes"
- Install by downloading the repository ZIP into your project's `Plugins` folder; the README states Blueprint-only projects "must upgrade to a C++ project, or else the game will fail to package"
- Release 3.1.0 (2025-03-10) added air jumps and edge friction and made crouch sliding available without recompiling
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2025-06-08

## Evidence

- `LICENSE` in the repository, `main` branch (2026-10-13): "MIT License Copyright (c) 2019-2025 Project Borealis"
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md`, `main` branch (2026-10-13): "Binaries are compiled for `5.5`, and will work on C++ projects."

## Related

- [als-community](als-community.md)
- [gas-documentation](gas-documentation.md)
- [ue5coro](ue5coro.md)

<!-- pencil2d.md -->
---
id: pencil2d
name: Pencil2D
url: https://www.pencil2d.org/
category: tools
subcategories: [animation]
license: GPL-2.0-only
license_spdx: GPL-2.0-only
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [2d-animation, frame-by-frame, hand-drawn]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Pencil2D

Small, simple frame-by-frame animation program with raster and vector layers, for hand-drawn sprite animation and animatics. Runs on Windows, macOS, Linux and FreeBSD.

## Notes

- **GPL version 2 only:** the source headers grant "version 2 of the License" with no "or any later version" clause, so the licence is `GPL-2.0-only`
- The GPL covers the program. Animations you draw are your own; the homepage says it is free to use "even commercially"
- Filed in `tools/` with the other general 2D art and animation editors

## Evidence

- Live homepage (2026-09-26): "Pencil2D is completely open source and free to use, even commercially!"
- Live GitHub `app/src/main.cpp` and `core_lib/src/structure/object.cpp` headers (2026-09-26): "under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License"
- Live GitHub `LICENSE.TXT` (2026-09-26): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

## Related

- [opentoonz](opentoonz.md)
- [synfig](synfig.md)
- [libresprite](libresprite.md)

<!-- phantom-camera.md -->
---
id: phantom-camera
name: Phantom Camera
url: https://github.com/ramokz/phantom-camera
publisher: ramokz
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [cinematic]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Phantom Camera

Godot 4 camera addon (Cinemachine-inspired) for target tracking, transitions, and cinematic shake. Useful during destruction and impact feedback. Keep the MIT notice if you redistribute the addon sources.

## Notes

- Godot 4 addon; pin a release rather than tracking main
- Software license only

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"

## Related

- [dialogic](dialogic.md)
- [godot-input-helper](godot-input-helper.md)

<!-- piper-plus.md -->
---
id: piper-plus
name: Piper Plus
url: https://github.com/ayutaz/piper-plus
category: tools
subcategories: [speech]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [model]
tags: [ai, tts, offline, local]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Piper Plus

MIT fork of archived rhasspy/piper — local neural TTS (JA/EN/ZH/KO/ES/FR/PT/SV) without espeak-ng, positioned for commercial/embedded use. Prefer over GPL piper1-gpl when shipping closed-source games.

## Notes

- Engine/code is MIT (`LICENSE.md` on `dev`). Voice/model packs may still carry their own terms — check each HF/model card before bundling.
- Compare [sherpa-onnx](sherpa-onnx.md) / [melotts](melotts.md) for alternate local TTS paths. [espeak-ng](espeak-ng.md) is GPL-3.0 formant TTS; this fork exists to avoid that copyleft.

## Evidence

- Repo About + badge: **License: MIT**; README_EN (2026-08-24): “suitable for commercial and embedded use.”
- Live `LICENSE.md` (dev) (2026-08-24): MIT License, Copyright Michael Hansen / ayutaz — use/modify/sell permitted.

## Related

- [sherpa-onnx](sherpa-onnx.md)
- [melotts](melotts.md)
- [kokoro-82m](kokoro-82m.md)
- [espeak-ng](espeak-ng.md)

<!-- piskel.md -->
---
id: piskel
name: Piskel
url: https://www.piskelapp.com/
category: tools
subcategories: [pixel]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [PNG, GIF]
delivery: [web-app]
tags: [sprite-editor, animation, spritesheet, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Piskel

Free browser-based editor for animated sprites and pixel art, with a live animation preview, onion skinning and layers. It exports animated GIFs, PNG sprite sheets or ZIPs of frames. It runs locally in the browser with no account, which makes it the fastest way to rough out a sprite animation.

## Notes

- Apache-2.0 covers the editor's code. The site's terms say you keep all rights to artwork you create, and a credit is requested but not required
- The site does not store your work and has no autosave, so export or save before closing the tab
- The GitHub repository is active (last push 2026-09-29, read 2026-09-30), but the downloadable desktop build is old. Its latest GitHub release is v0.15.0 from 2018-11-25, so prefer the web version
- Apache-2.0 notice duties apply only if you redistribute Piskel's code, not to sprites you export

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "Apache License Version 2.0, January 2004"
- Live Terms and Conditions, last updated June 1st 2025 (2026-09-30): "You retain all rights to any artwork you create using the Service"
- Same terms (2026-09-30): "we kindly ask (but do not require) that you credit piskelapp.com"

## Related

- [pixelorama](pixelorama.md)
- [libresprite](libresprite.md)
- [graphicsgale](graphicsgale.md)

<!-- pixel-composer.md -->
---
id: pixel-composer
name: Pixel Composer
url: https://github.com/Ttanasart-pt/Pixel-Composer
license_url: https://makham.itch.io/pixel-composer
publisher: MakhamDev
category: tools
subcategories: [pixel, procedural]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [vfx, animation]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Pixel Composer

Node-based editor by MakhamDev for procedural pixel-art effects and animation: particles, explosions, shaders and sprite processing built as node graphs. The source is MIT on GitHub. The ready-built Windows, macOS and Linux binaries are not free: itch.io sells them at $15 or more and Steam sells them too, with a free itch demo. Free here means building from source. It is listed in tools, not shaders-vfx, following [material-maker](material-maker.md) and [pixelorama](pixelorama.md): it is an editor that makes effects, not a pack of effects.

## Notes

- Building from source needs GameMaker, and the README lists YellowAfterLife's Apollo extension ($15) for the Lua nodes. Budget for that, or buy the binary
- MIT covers the editor's code. What you render with it is your own work; bundled example art is credited on the itch page to other artists (DantePixels, zrghr), so do not ship those samples
- itch metadata: "No generative AI was used"
- Maintenance: GitHub API on 2026-09-30 shows a push that day

## Evidence

- Live GitHub `Ttanasart-pt/Pixel-Composer` LICENSE (2026-09-30): "MIT License", "Copyright (c) 2023 Tanasart"
- Live [itch page](https://makham.itch.io/pixel-composer) (2026-09-30): "$15.00 USD or more"; Code license "MIT License"; "PixelComposer 1.19 itch DEMO.zip"
- Live GitHub README (2026-09-30): "YellowAfterLife Apollo ($15, used in Lua nodes)"

## Related

- [pixelorama](pixelorama.md)
- [libresprite](libresprite.md)
- [material-maker](material-maker.md)
- [nixie-fx](../shaders-vfx/nixie-fx.md)

<!-- pixelarthive-upscaler.md -->
---
id: pixelarthive-upscaler
name: Pixel Art Upscaler (PixelArtHive)
url: https://pixelarthive.com/pixel-art-upscaler
license_url: https://pixelarthive.com/terms
category: tools
subcategories: [pixel]
license: custom
commercial: true
attribution_required: false
publisher: PixelArtHive
formats: [PNG, GIF]
delivery: [web-app]
tags: [browser]
added: 2026-11-17
verified: 2026-11-17
status: needs-review
---

# Pixel Art Upscaler (PixelArtHive)

Free, no-account browser tool that scales pixel art up or down without blur. Nearest neighbour is the default, at whole-number scales from 2× to 32× or down to fractions such as ½× and ⅛×. It can also fit a sprite to an exact canvas size with padding, rebuild the native pixel grid of an already enlarged or JPG-compressed sprite, and apply edge-smoothing scalers such as Scale2x, Eagle, MMPX, ScaleFX and xBR. Input is PNG, GIF (animated too), JPG, WebP or BMP; output is PNG for stills, GIF for animations, or an Aseprite file. Images are processed in the browser, and the site states it uses fixed algorithms, not generative AI.

## Notes

- Licence: the site's Terms of Use, not a software licence. Results may be used in personal or commercial projects, and no attribution to PixelArtHive is required. The tool grants no rights to the image you bring: your input keeps its own licence.
- The terms keep the site's code, text, illustrations and branding separate from the permission to use the tool and its results; third-party software on the site keeps its own licences.
- Source: PixelArtHive's project contact submitted this source in issue #301 and said so. The terms and tool page were re-read live on 2026-11-17.
- Review: open the tool in a browser and confirm it runs without an account and that the results download as described.

## Evidence

- Live [Terms of Use](https://pixelarthive.com/terms) (last updated 2026-10-24, read 2026-11-17): "You may use your results for personal or commercial projects, provided you have the necessary rights to the source material."
- Same page (2026-11-17): "PixelArtHive does not require attribution for using your results."
- Same page (2026-11-17): "The tools are free to use and process images in your browser."
- Live tool page (2026-11-17): "It uses fixed algorithms, not generative AI, so the same image and settings always give the same result."

<!-- pixelorama.md -->
---
id: pixelorama
name: Pixelorama
url: https://orama-interactive.itch.io/pixelorama
publisher: Orama Interactive
category: tools
subcategories: [pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [pxo, PNG]
tags: [editor]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Pixelorama

Open-source pixel art and animation editor with tileset-oriented features. MIT. The editor license is not a license on the sprites you paint.

## Notes

- itch page and GitHub `Orama-Interactive/Pixelorama` LICENSE both say MIT
- `.pxo` is the native project; export PNG sheets for engines
- Command-line export exists for bulk pipelines

## Evidence

- Live itch page (2026-08-24): "licensed under the MIT license"
- Live GitHub `LICENSE` (2026-08-24): "MIT License"

## Related

- [krita](krita.md)
- [ldtk](ldtk.md)

<!-- pixelrope.md -->
---
id: pixelrope
name: PixelRope
url: https://github.com/Lost-Rabbit-Digital/lrd_pixel_rope_physics
license_url: https://github.com/Lost-Rabbit-Digital/lrd_pixel_rope_physics/blob/v3.2.1/LICENSE.md
publisher: Lost Rabbit Digital
category: tools
subcategories: [godot]
license: MPL-2.0
license_spdx: MPL-2.0
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [2d, rigidbody]
added: 2026-12-12
verified: 2026-12-12
status: needs-review
---

# PixelRope

Godot 4.4+ add-on for 2D rope simulation, written in GDScript. It adds `PixelRope` and `RopeAnchor` nodes with Verlet physics, collisions on any collision mask, grabbing, breaking and anchors that can move at runtime. An end tied to a `RigidBody2D` is pulled by the rope, and an end tied to a `CharacterBody2D` swings on it; rope length can change at runtime for winches and climbing. Ropes draw as pixel lines, smooth lines, textured lines or per-segment sprites such as chain links, and settled ropes can sleep so many of them cost little. The editor shows a live preview while placing ropes and has a toolbar button to drag new ones out in the 2D view. Ten example scenes ship inside the add-on folder.

## Notes

- Self-submission: listed by the publisher, Lost Rabbit Digital
- Review: a maintainer re-read of the licence, as required for a self-submission
- MPL-2.0 is file-level copyleft: if you distribute changed versions of the add-on's own files, those files stay under MPL-2.0 and their source must be available; the rest of your game is not affected
- The README says "Pure GDScript" and that it was developed and tested on Godot 4.7; `plugin.cfg` sets `min_godot_version="4.4"`
- The repository also holds a Rust prototype with prebuilt binaries under `native/`, outside the add-on folder; the add-on's scripts do not load it, and `.gitattributes` leaves it out of archive downloads
- Upgrading from 2.x: the folder moved from `addons/pixel_rope/` to `addons/lrd_pixel_rope_physics/` (README)
- Latest release v3.2.1 (2026-12-12 UTC), with a `PixelRope-v3.2.1.zip` asset; last commit 2026-12-12 at the time of checking
- The publisher's itch.io page sells the add-on as a ready-to-open demo project; the README says "the code here stays free". This entry covers the GitHub repository only
- The README has an AI disclosure: parts of the code and documentation were written with AI tools and reviewed by a human before release

## Evidence

- [`LICENSE.md`](https://github.com/Lost-Rabbit-Digital/lrd_pixel_rope_physics/blob/v3.2.1/LICENSE.md) at tag `v3.2.1` (2026-12-12): "Mozilla Public License Version 2.0"
- README at tag `v3.2.1` (2026-12-12): "Requires Godot 4.4+", "Pure GDScript: works on every platform Godot exports to, including web and mobile"
- `addons/lrd_pixel_rope_physics/plugin.cfg` at tag `v3.2.1` (2026-12-12): `author="Lost Rabbit Digital LLC"`, `min_godot_version="4.4"`

## Related

- [rabbit-developer-console](rabbit-developer-console.md)
- [manage-user-data](manage-user-data.md)

<!-- pnggauntlet.md -->
---
id: pnggauntlet
name: PNGGauntlet
url: https://pnggauntlet.com
license_url: https://pnggauntlet.com/
publisher: Benjamin Hollis
category: tools
subcategories: [compression, pipeline]
license: custom
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [png, windows]
added: 2026-09-30
verified: 2026-10-04
status: active
maintenance: inactive
---

# PNGGauntlet

Windows (.NET 4.0) freeware by Benjamin Hollis that runs PNGOUT, OptiPNG and DeflOpt over a batch of images to produce the smallest lossless PNGs, and converts JPG, GIF, TIFF and BMP to PNG. Version 3.1.2 is still downloadable from the official page. It is closed-source freeware, not open source.

## Notes

- Maintenance: the official page says PNGGauntlet "isn't being updated anymore" and still works, read on 2026-09-30. There is no public source repository.
- The licence: on 2026-10-04 the `License.txt` inside the official 3.1.2 installer (`PNGGauntletSetup.msi`) was read. It permits "Redistribution and use in binary forms" with conditions that all concern redistribution: no modified or bundled redistribution without permission, no charging for it, keep the copyright notice and disclaimer, no endorsement use of the name. Use of the program carries no commercial restriction, and the licence claims nothing over the images you compress, so `commercial: true`
- Credit: the copyright notice must travel with redistributed copies of PNGGauntlet itself. Nothing asks you to credit PNGGauntlet in a game whose PNGs it optimised, so `attribution_required: false`
- The licence is only published inside the installer, not on a web page. If the download disappears, this entry should be re-checked
- The bundled PNGOUT and DeflOpt are "used with permission" from their authors; OptiPNG is zlib/libpng. Those terms govern redistributing those binaries, not your images
- The page itself points to Squoosh as an alternative. Prefer [squoosh](squoosh.md) or [pngyu](pngyu.md) if you need a licence you can link to

## Evidence

- Live `https://pnggauntlet.com/` (2026-09-30): "permits unlimited distribution as long as nobody charges money for it"
- Same page (2026-09-30): "A copy of the actual license is included in the installation"
- Same page (2026-09-30): "PNGGauntlet isn't being updated anymore. It still works fine"
- Live download `PNGGauntlet-3.1.2.exe` (2026-09-30): HTTP 200
- `License.txt` in the official `https://pnggauntlet.com/PNGGauntlet-3.1.2.exe` installer, extracted 2026-10-04: "PNGGauntlet is Copyright (c) 2005-2012, Benjamin Hollis"; "Redistribution and use in binary forms are permitted provided that the following conditions are met"
- Same file (2026-10-04): "Redistributions with modification or as part of a larger software package are not permitted without specific prior written permission." and "Redistributions, with or without modification, must be distributed free of charge, unless specific prior written permission is given."
- Same file (2026-10-04): "Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer"

## Related

- [squoosh](squoosh.md)
- [pngyu](pngyu.md)
- [imagealpha](imagealpha.md)

<!-- pngyu.md -->
---
id: pngyu
name: Pngyu
url: https://github.com/nukesaq88/Pngyu
license_url: https://nukesaq88.github.io/Pngyu/
category: tools
subcategories: [compression, pipeline]
license: BSD
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [png, lossy-png, pngquant, batch, windows, macos]
added: 2026-09-30
verified: 2026-10-04
status: needs-review
---

# Pngyu

Qt front end for pngquant by nukesaq88: drop a folder of PNGs, pick colour count and speed, and batch-convert them to 8-bit palette PNGs with alpha. Pre-built binaries for Windows and macOS are on the project homepage, and v1.0.5 was released on 2026-01-22. Building from source needs Qt 6.

## Notes

- Licence variant open: the project states only "the BSD license", with no clause count, no `LICENSE` file in the repository and no licence or copyright header in the sources (re-checked 2026-10-04). It is recorded as the bare vocabulary value `BSD`; BSD-2-Clause vs BSD-3-Clause cannot be chosen, so `license_spdx` is left out. Without the licence text there is also no copyright line to reproduce. That is why the entry stays `needs-review`
- The pre-built binaries bundle pngquant, which is GPL-3.0-or-later. That affects redistributing the download, not the PNGs you compress
- Compressed PNGs are your own images. Neither licence claims them
- Repository last pushed 2026-01-25
- Review: settle whether the bare BSD licence is BSD-2-Clause or BSD-3-Clause, as there is no LICENSE file or source header.

## Evidence

- Live GitHub README (2026-09-30): "Pngyu itself is distributed under the BSD license."
- Same README (2026-09-30): "the pre-built binaries include pngquant, which is licensed under GPL v3 or later"
- Live homepage `https://nukesaq88.github.io/Pngyu/` (2026-09-30): "Pngyu is Free Software released under the BSD License."
- GitHub API (2026-09-30): `license` null (no licence file detected)
- Re-check (2026-10-04): GitHub API `license` still null, `pushed_at` 2026-01-25; README still reads "Pngyu itself is distributed under the BSD license."; a grep of the cloned repository outside the bundled pngquant for "BSD", "license", "copyright" and "redistribut" matched only that README section

## Related

- [imagealpha](imagealpha.md)
- [squoosh](squoosh.md)
- [pnggauntlet](pnggauntlet.md)

<!-- polyglot-gamedev.md -->
---
id: polyglot-gamedev
name: Polyglot Gamedev Master Sheet
url: https://docs.google.com/spreadsheets/d/17f0dQawb-s_Fd7DHgmVvJoEGDMH_yoSd8EYigrb0zmM/
category: tools
subcategories: [localization]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [CSV]
tags: [ui-strings]
added: 2026-07-19
verified: 2026-08-25
status: active
---

# Polyglot Gamedev Master Sheet

Crowdsourced UI/menu string translations for indie games. The live Google Sheet states CC0, commercial use, and no required credit.

## Notes

- Bootstrap UI strings, not a full ICU/plural/gender engine
- Sheet copy warns translation quality is not guaranteed
- Reddit wiki still 403; the sheet is the grant

## Evidence

- Live Google Sheet (2026-08-25): "It can be used for commercial or non-commercial purposes."
- Same sheet (2026-08-25): "Credit and attribution are appreciated, but not required. CC0 Zero Copyright"
- Same sheet (2026-08-25): "a solid launchpad for indiedevs to start localizing their games"

## Related

- [dialogic](dialogic.md)

<!-- proton-scatter.md -->
---
id: proton-scatter
name: ProtonScatter
url: https://github.com/HungryProton/scatter
publisher: HungryProton
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [foliage, scatter]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# ProtonScatter

Godot 4 MIT scatter addon for procedural 3D prop and foliage placement (modifier-stack style). Keep the MIT notice if you redistribute the addon sources. The addon license is not a license on the meshes you scatter.

## Notes

- Godot 4 addon; pin a release
- Pair with Kenney/Quaternius kits when you need CC0 meshes to actually instance

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "MIT License"
- Same file (2026-08-24): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"

## Related

- [kenney](../3d/kenney.md)
- [quaternius](../3d/quaternius.md)
- [scatter2d](scatter2d.md)

<!-- quadriflow.md -->
---
id: quadriflow
name: QuadriFlow
url: https://github.com/hjwdzh/QuadriFlow
publisher: hjwdzh
category: tools
subcategories: [pipeline]
license: BSD-3-Clause
license_spdx: BSD-3-Clause
commercial: true
attribution_required: false
formats: [OBJ]
tags: [retopo, remesh, quad]
added: 2026-08-24
verified: 2026-08-24
status: active
maintenance: inactive
---

# QuadriFlow

Huang / Zhou / Niessner / Shewchuk / Guibas quadrangulation (SIGGRAPH 2018). Same production need as Instant Meshes: turn a triangle dump into quads you can UV. The README says MIT. `LICENSE.txt` is a BSD-3-Clause text, not MIT. This entry follows the license file. Eigen's Sparse Cholesky path is LGPL unless you pass `-DBUILD_FREE_LICENSE=ON`. Pages fetched on 2026-08-24 do not say the exported mesh is BSD. The remesher is; the input scan is not.

## Notes

- Maintenance: no push to the GitHub repository hjwdzh/QuadriFlow since 2019-12-07, per the GitHub API on 2026-09-26.
- Build from source. No first-party Windows zip on the repo page on 2026-08-24
- `LICENSE.txt` also has a "you are under no obligation to provide Enhancements" paragraph. That is extra BSD language, not a second grant for game assets
- Prefer Instant Meshes if you want a GUI. QuadriFlow is the batch/research CLI sibling
- Checklist: license file visible, commercial redistribution of the *software* permitted with notice, Eigen LGPL trap recorded, not a marketplace, authors named, not blocklisted, tool vs export ownership unquoted

## Evidence

- Live `LICENSE.txt` (2026-08-24): "Redistribution and use in source and binary forms, with or without modification, are permitted"
- Live README Licenses (2026-08-24): "QuadriFlow is released under MIT License" (contradicts `LICENSE.txt`; not used as the catalog license)
- Live README (2026-08-24): enable `BUILD_FREE_LICENSE` to avoid Eigen LGPL Sparse Cholesky

## Related

- [instant-meshes](instant-meshes.md)
- [meshlab](meshlab.md)
- [meshoptimizer](meshoptimizer.md)
- [assimp](assimp.md)

<!-- rabbit-developer-console.md -->
---
id: rabbit-developer-console
name: Rabbit Developer Console
url: https://github.com/Lost-Rabbit-Digital/lrd_developer_console
license_url: https://github.com/Lost-Rabbit-Digital/lrd_developer_console/blob/v1.4.1/LICENSE
publisher: Lost Rabbit Digital
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [terminal, scripting]
added: 2026-12-12
verified: 2026-12-12
status: needs-review
---

# Rabbit Developer Console

Godot 4.3+ in-game developer console in GDScript, opened with the tilde key during play. It has 30+ built-in commands (scene, time scale, audio, performance, node inspection), custom commands registered from any script through a `Console` autoload, Tab autocomplete, persisted history, command chaining with `;`, aliases, an autoexec script run at start-up, and a watch overlay that pins live values on screen. On Godot 4.5+ it also shows engine errors and warnings in the console. It is locked in release builds unless the project opts in.

## Notes

- Self-submission: listed by the publisher, Lost Rabbit Digital
- Review: a maintainer re-read of the licence, as required for a self-submission
- Based on jitspoe's Godot Console; that project's `LICENSE.md` reads "MIT No Attribution" (read 2026-12-12)
- In a release export the console is locked by default; the `console/enable_on_release_build` project setting or `Console.enable_on_release_build` turns it on
- The engine-error capture needs Godot 4.5+ and is skipped on 4.3 and 4.4 (README)
- Version 1.4.1 removed a built-in `discord` command; the changelog says "the console now ships no links or promotion"
- MIT requires the copyright notice to travel with the code; a `LICENSE` file ships inside `addons/rabbit_developer_console/`
- Latest release v1.4.1 (2026-12-12 UTC), with a `Rabbit-Developer-Console-v1.4.1.zip` asset; last commit 2026-12-12 at the time of checking

## Evidence

- [`LICENSE`](https://github.com/Lost-Rabbit-Digital/lrd_developer_console/blob/v1.4.1/LICENSE) at tag `v1.4.1` (2026-12-12): "MIT License", "Copyright (c) 2026 Lost Rabbit Digital LLC"
- Same file (2026-12-12): "to deal in the Software without restriction"
- `addons/rabbit_developer_console/plugin.cfg` at tag `v1.4.1` (2026-12-12): `min_godot_version="4.3"`

## Related

- [pixelrope](pixelrope.md)
- [manage-user-data](manage-user-data.md)

<!-- renpy.md -->
---
id: renpy
name: "Ren'Py"
url: https://www.renpy.org
license_url: https://www.renpy.org/doc/html/license.html
category: tools
subcategories: [engine, dialogue]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [narrative, python]
added: 2026-11-18
verified: 2026-11-18
status: needs-review
---

# Ren'Py

The engine behind most visual novels: Python-based scripting for branching dialogue, images and sound, exporting to desktop, mobile and web.

## Notes

- Parts of Ren'Py are LGPL, so a game made with it must be distributed in a way that satisfies the LGPL; the licence page lists every component's licence.
- Review: quote Ren'Py's own licence grant from the licence page, which this entry has not recorded yet.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live [License page](https://www.renpy.org/doc/html/license.html) (2026-11-18): "Portions of Ren'Py are derived from source code that is licensed under the GNU Lesser General Public License, so Ren'Py games must be distributed in a manner that satisfies the LGPL"

<!-- retro-sfx-lab.md -->
---
id: retro-sfx-lab
name: Retro SFX Lab
url: https://secondwindmc.github.io/retro-sfx-lab.html
category: tools
subcategories: [sfx-generator]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [WAV, JSON]
delivery: [web-app]
tags: [sfx, procedural, retro, browser]
added: 2026-11-25
verified: 2026-12-03
status: needs-review
publisher: SecondWindMC
license_url: https://github.com/SecondWindMC/CircuitUI-SFX/blob/main/LICENSE
---

# Retro SFX Lab

Browser-only retro game sound-effect generator with presets for UI clicks, confirms, coins, pickups, jumps, hits, lasers, explosions, and success cues. Users can tune waveform, frequency sweep, duration, noise, bit depth, volume, attack time, and decay shape, then export a single WAV or batch-export five variations as a ZIP. The batch ZIP includes a usage/license README and a settings JSON file so the exact variation parameters can be reproduced or kept with a project. Everything runs locally; there is no signup, upload, account, or server processing.

## Notes

- The live tool is a self-contained HTML/JavaScript page mirrored under CC0 in the publisher's CircuitUI-SFX repository.
- Generated sounds are user output and may be used in commercial and non-commercial projects according to the tool page; attribution is appreciated but not required.
- Shareable URLs encode the exact parameter set, so a sound can be kept in a design document or recreated later.
- Source: the publisher submitted this entry and operates the linked tool.
- Review: a maintainer re-read the tool page and the repository LICENSE file on 2026-12-03 and the terms match. Still open: run the tool in a browser and confirm the WAV and ZIP exports work as described.

## Evidence

- Live tool page (2026-12-03): "Generated sounds are yours to use in commercial and non-commercial projects. Attribution is appreciated but not required."
- Same page (2026-12-03): "Everything runs locally — no signup, upload, or audio leaves your device."
- Same page (2026-12-03): "The complete tool source is CC0 in the CircuitUI-SFX repository"
- [`LICENSE`](https://github.com/SecondWindMC/CircuitUI-SFX/blob/main/LICENSE) in the source repository (2026-12-03): "CC0 1.0 Universal" and the CC0 waiver covers use "for any purpose whatsoever, including without limitation commercial, advertising or promotional purposes".

## Related

- [jsfxr](jsfxr.md)
- [chiptone](chiptone.md)
- [bfxr](bfxr.md)
- [jfxr](jfxr.md)

<!-- rexpaint.md -->
---
id: rexpaint
name: REXPaint
url: https://www.gridsagegames.com/rexpaint/
publisher: Grid Sage Games
category: tools
subcategories: [painting]
license: custom
commercial: true
attribution_required: false
formats: [PNG, TXT, CSV, XML]
delivery: [desktop-app]
tags: [roguelike, ui, windows]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# REXPaint

ASCII and ANSI art editor from Grid Sage Games, the studio behind Cogmind. It was built as an in-house tool for roguelike development. Use it for character-cell maps, UI layouts and mockups, with layers, palette swaps, custom fonts and tilesets. It saves a compact native `.xp` format, which has community loaders for many languages, and exports PNG, ANS, TXT, CSV, XML and more.

## Notes

- `custom`: proprietary freeware. The licence in `REXPaint-README.txt` and on the downloads page allows free use of the program and commercial use of what you make with it. No credit is asked for
- Conditions: REXPaint may not be sold, and may not be redistributed over public channels. Link to the official page rather than bundling the program with your game. Private copies are allowed if all files are unchanged
- Windows only; runs under Wine on Linux. Newer macOS needs Crossover
- Current version 1.70 (240110, i.e. 2024-01-10). There is no public repository; the release history lists 1.60 (201011) before it, so updates are occasional
- Fonts on the Resources page from other users carry their own licences (some are CC BY 3.0)

## Evidence

- `REXPaint-README.txt` in the v1.70 zip, section "License" (2026-09-30): "or even to create images (or other file exports) for your own commercial product"
- Same file (2026-09-30): "REXPaint may NOT be redistributed over public channels"
- Same file (2026-09-30): "REXPaint itself may NOT be sold in any form"
- Live downloads page (2026-09-30): "Current Version: 1.70 (240110)"

## Related

- [tiled](tiled.md)
- [ldtk](ldtk.md)
- [graphicsgale](graphicsgale.md)

<!-- rive.md -->
---
id: rive
name: Rive
url: https://rive.app
license_url: https://rive.app/pricing
publisher: Rive
category: tools
subcategories: [animation, ui]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, web-app]
tags: [vector]
added: 2026-11-18
verified: 2026-11-18
status: needs-review
---

# Rive

An editor and runtimes for interactive vector animation, UI and small games, with runtimes for engines, web and mobile. The free tier lets you build and ship; its exports show a Rive splash screen.

## Notes

- Paid plans remove the splash screen and add team features.
- Review: read Rive's terms of service for what the free tier allows in a sold game beyond the pricing page's summary.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live [pricing page](https://rive.app/pricing) (2026-11-18): "Build and ship for free"; "Free exports play a Rive splash screen."

<!-- rx-pixel-editor.md -->
---
id: rx-pixel-editor
name: rx
url: https://rx.cloudhead.io/
publisher: Alexis Sellier
category: tools
subcategories: [pixel]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: false
formats: [PNG]
delivery: [desktop-app]
tags: [editor, vi-like]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# rx

A minimalist, keyboard-driven pixel art editor written in Rust by Alexis Sellier (cloudhead), with vi-style commands, a command line and multi-frame sprite views. It suits artists who prefer typing commands to clicking through panels; for a conventional layered editor use [libresprite](libresprite.md) or [pixelorama](pixelorama.md). The program is GPLv3. Development has slowed: the last tagged release is v0.5.2 from August 2021, though the repository was still receiving pushes in early 2024.

## Notes

- Licence of the tool: GPLv3. The repository's `Cargo.toml` declares `GPL-3.0-only`, which is the value recorded here.
- Your output: the GPL covers the editor's source code, not the images you draw with it. Sprites you create are yours to license as you choose.
- Install: build with Cargo (`cargo install` from the v0.5.2 tag, needs CMake) or use the pre-built binaries linked from the guide's binary releases section.
- Maintenance: last push to cloudhead/rx on 2024-01-31 and latest release v0.5.2 published 2021-08-15, per the GitHub API on 2026-09-30. Under three years since the last push, so no maintenance flag, but expect few updates.

## Evidence

- Live site (2026-09-30): "rx is free software, licensed under the GPL."
- Live `Cargo.toml` in cloudhead/rx (2026-09-30): `license = "GPL-3.0-only"`
- Live `LICENSE` (2026-09-30): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [libresprite](libresprite.md)
- [pixelorama](pixelorama.md)
- [spritemate](spritemate.md)

<!-- scatter2d.md -->
---
id: scatter2d
name: Scatter2D
url: https://github.com/alex9978/scatter2d
publisher: Alessandro Rasulo
category: tools
subcategories: [godot]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [2d, scatter]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Scatter2D

Godot 4 MIT 2D scatter addon (HungryProton fork by Alessandro Rasulo) — shapes / TileMapLayer–oriented placement for foliage, props, etc.

## Notes

- Default branch is `v4`. Pair with [proton-scatter](proton-scatter.md) for 3D scenes.
- Keep copyright notice when redistributing the addon source.

## Evidence

- Live `LICENSE.md` (v4) (2026-08-24): MIT-style grant (“Permission is hereby granted… sell copies”) — HungryProton + Alessandro Rasulo.

## Related

- [proton-scatter](proton-scatter.md)

<!-- sfxr.md -->
---
id: sfxr
name: sfxr
url: https://www.drpetter.se/project_sfxr.html
publisher: DrPetter
category: tools
subcategories: [sfx-generator]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [WAV]
tags: [sfx, procedural, retro, chiptune]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# sfxr

DrPetter's original 2007 Ludum Dare sound-effect generator (win32 zip + SDL tarball). This is the ancestor of [jsfxr](jsfxr.md), [bfxr](bfxr.md), and [chiptone](chiptone.md). Project page: source is MIT, "free to use it for anything you please". That sentence is about the *code*. WAV output ownership is not stated. Prefer jsfxr in a browser and ChipTone when you need a quoted CC0 grant on generated sounds.

## Notes

- Page still hosts `sfxr.zip` (win32) and `sfxr-sdl-1.2.1.tar.gz`. Old tool; expect DPI/audio-device pain on modern Windows
- jsfxr's Unlicense is the *port's* license, not a restatement of this MIT file
- Checklist: MIT named on the project page, commercial use of the *code* implied by MIT, no NC/ND, not a marketplace, named author, not blocklisted, tool vs WAV unquoted

## Evidence

- Live project page (2026-08-24): "I've put it under the MIT free software license"
- Same page (2026-08-24): "you're free to use it for anything you please"

## Related

- [jsfxr](jsfxr.md)
- [bfxr](bfxr.md)
- [chiptone](chiptone.md)
- [tenacity](tenacity.md)

<!-- sherpa-onnx.md -->
---
id: sherpa-onnx
name: sherpa-onnx
url: https://github.com/k2-fsa/sherpa-onnx
category: tools
subcategories: [speech]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [ONNX, C++, Python, WASM]
tags: [local, offline, tts]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# sherpa-onnx

Local ONNX runtime for **TTS + ASR** (and VAD/diarization) across desktop/mobile/WASM. **Apache-2.0** toolkit — commercial OK. Check **per-voice/model** licenses when bundling Piper/Matcha/etc. checkpoints.

## Notes

- Prefer over cloud free tiers ([`docs/high-risk.md`](../../docs/high-risk.md) ElevenLabs)
- Retain Apache notice with redistributed binaries
- Complements [kokoro-82m](kokoro-82m.md) / [piper-plus](piper-plus.md)

## Evidence

- Live LICENSE (2026-07-19): **Apache License 2.0**
- Live README: supports local speech synthesis (TTS) and recognition
- Re-read [at the source](https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE) (2026-11-18): unchanged, “Apache License Version 2.0”

## Related

- [kokoro-82m](kokoro-82m.md)
- [piper-plus](piper-plus.md)
- [melotts](melotts.md)

<!-- sim-daltonism.md -->
---
id: sim-daltonism
name: Sim Daltonism
url: https://michelf.ca/projects/sim-daltonism/
category: tools
subcategories: [accessibility]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, mobile-app]
tags: [colorblind, simulator, macos]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# Sim Daltonism

Apache-2.0 color-blindness simulator (Mac screen filter + iOS camera). Design/playtest tool — not shipped in-game. Complements [ubisoft-chroma](ubisoft-chroma.md) / [daltonlens](daltonlens.md).

## Notes

- Open source: github.com/michelf/sim-daltonism (`Apache License 2.0.txt`)
- Apple platforms only; use DaltonLens/Chroma on Windows

## Evidence

- Live project page (2026-07-19): open source link to GitHub
- Live repo `Apache License 2.0.txt` (2026-07-19): **Apache License 2.0**
- Re-read [at the source](https://github.com/michelf/sim-daltonism/blob/master/Apache%20License%202.0.txt) (2026-11-18): unchanged, “Apache License Version 2.0, January 2004”

## Related

- [daltonlens](daltonlens.md)
- [ubisoft-chroma](ubisoft-chroma.md)
- [color-oracle](color-oracle.md)

<!-- slade.md -->
---
id: slade
name: SLADE
url: https://slade.mancubus.net
license_url: https://github.com/sirjuddington/SLADE/blob/master/LICENSE
publisher: Simon Judd
category: tools
subcategories: [level-editor]
license: GPL-2.0-only
license_spdx: GPL-2.0-only
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [doom, retro]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# SLADE

An editor for Doom-engine game data (WAD and PK3 archives): browse and edit graphics, sounds, text lumps and maps.

## Notes

- Recorded under the catalog convention (CONTRIBUTING, #95): the repository ships the GPL version 2 text without an "or later" election read for this entry.
- The GPL covers the editor. Content you make is yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [LICENSE](https://github.com/sirjuddington/SLADE/blob/master/LICENSE) (2026-11-18): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

<!-- smartshape2d.md -->
---
id: smartshape2d
name: SmartShape2D
url: https://github.com/SirRamEsq/SmartShape2D
publisher: Robert Morse
category: tools
subcategories: [godot, terrain]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [2d]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# SmartShape2D

Godot 4 addon for textured 2D polygons: place points, assign a shape material, get terrain-style edges without building a TileMap for every contour. Closes the 2D-terrain gap next to Scatter2D (foliage placement) and Terrain3D (3D heightmaps). MIT, so it can ship in a closed commercial build if you keep the copyright notice.

## Notes

- Current `master` is Godot 4.x (badge on the README shows 4.3). Godot 3 lives on `Godot3-latest` and is unmaintained
- Addon folder is `addons/rmsmartshape`. Copy that folder; do not assume the Asset Library name matches the GitHub clone root
- README warns that some markdown docs are outdated. Prefer in-engine F1 docs. If SS2D nodes are missing from help, re-save the scripts (Godot issues #72406 / #86577; README says this should be fixed in 4.5)
- Textures are the same kind of edge/fill strips you would feed a 2D tileset, not 3D PBR
- MIT requires the copyright notice in distributions. That is not CC-BY user-facing credit

## Evidence

- Live `LICENSE` (2026-08-24): "MIT License Copyright (c) 2018 Robert Morse"
- Same file (2026-08-24): "Permission is hereby granted, free of charge"
- Live GitHub sidebar (2026-08-24): MIT license badge

## Related

- [scatter2d](scatter2d.md)
- [proton-scatter](proton-scatter.md)
- [terrain3d](terrain3d.md)
- [tiled](tiled.md)

<!-- snowb-bmf.md -->
---
id: snowb-bmf
name: SnowB Bitmap Font
url: https://snowb.org
category: tools
subcategories: [atlas, ui]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG, XML, JSON, TXT, BIN]
delivery: [web-app]
tags: [browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# SnowB Bitmap Font

Browser-based bitmap font generator (SnowBamboo BMF). Load a TTF/OTF/WOFF, style the glyphs, and export AngelCode BMFont text, XML, binary or JSON descriptors with PNG atlas pages. SDF and MSDF rendering are built in, and it imports old Littera `.ltr` projects. Source is on GitHub at SilenceLeo/snowb-bmf, and everything runs locally in the page.

## Notes

- MIT covers the web app's code. The glyph atlas you export is a rendering of the font you loaded, so the font's own licence decides whether you may ship it (OFL is fine, many commercial desktop fonts are not). The tool grants nothing on the font
- Output works with engines that read BMFont (Godot, Unity TextMesh Pro, Phaser, PixiJS, Cocos)
- Third-party components are listed in `THIRD_PARTY_LICENSES.md` in the repo
- Repository last pushed 2026-06-30

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "MIT License" / "Permission is hereby granted, free of charge"
- Live GitHub README (2026-09-30): "Bitmap font generator that runs in your browser"
- Same README, File formats (2026-09-30): "AngelCode BMFont Text, XML, Binary, JSON, C Header, PNG atlases"

## Related

- [free-tex-packer](free-tex-packer.md)
- [inkscape](inkscape.md)
- [../fonts/atkinson-hyperlegible](../fonts/atkinson-hyperlegible.md)

<!-- sollumz.md -->
---
id: sollumz
name: Sollumz
url: https://github.com/Sollumz/Sollumz
category: tools
subcategories: [blender-addon]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [YDR, YDD, YFT, YBN, YTYP, YCD, YMAP, Blend]
tags: [gta-format]
added: 2026-08-25
verified: 2026-09-22
status: active
---

# Sollumz

Blender 4+ add-on that imports, exports, and authors GTA V format drawables, collisions, archetypes, and (partial) maps. This entry is the **plugin's GPL-3 software license**. It is not a catalog of GTA V assets and not a commercial grant for Rockstar files.

## Notes

- `commercial: true` means you may run this GPL program in a commercial studio, same class of claim as GIMP. It does **not** mean exported GTA V rips are yours to ship.
- Meshes you model yourself follow the same idea as other GPL editors: the program license is not the mesh license. Sollumz has no FAQ sentence that says "exports are yours"; that part is inferred from GPL-on-an-editor, not quoted.
- Importing a drawable from a GTA V RPF does not change ownership. Convert original CC0/CC-BY work (Kenney, KayKit, and similar verified packs), not game files.
- README lists YDD, YDR, YFT, YBN, YTYP, YCD, and partial YMAP. Wiki: [docs.sollumz.org](https://docs.sollumz.org/)
- README recommends CodeWalker (Discord). This catalog does **not** list CodeWalker: no `LICENSE` file on GitHub, and it reads GTA V archives. Owning GTA V is not a redistribution license.
- Distributing a modified Sollumz add-on is GPL-3. That is separate from shipping a game that contains meshes you authored.
- The project states the "or any later version" election directly, so the SPDX identifier is `GPL-3.0-or-later`.

## Evidence

- Live GitHub README (2026-09-22): "either version 3 of the License, or (at your option) any later version"
- Live GitHub `README.md` License (2026-08-25): "GNU General Public License ... version 3 ... or later"
- Live `LICENSE` (2026-08-25): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"
- Live README Features (2026-08-25): supported formats YDD, YDR, YFT, YBN, YTYP, YCD, YMAP (Partial)

## Related

- [blender](blender.md)
- [../3d/kenney-city-kit-roads](../3d/kenney-city-kit-roads.md)
- [../3d/kenney-furniture-kit](../3d/kenney-furniture-kit.md)
- [../../docs/fivem.md](../../docs/fivem.md)
- [../../docs/high-risk.md](../../docs/high-risk.md)

<!-- sprite-fusion-pixel-snapper.md -->
---
id: sprite-fusion-pixel-snapper
name: Sprite Fusion Pixel Snapper
url: https://github.com/Hugo-Dz/spritefusion-pixel-snapper
category: tools
subcategories: [pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG]
delivery: [cli]
tags: [cleanup, quantization, batch, rust]
added: 2026-09-30
verified: 2026-09-30
status: active
publisher: Sprite Fusion
---

# Sprite Fusion Pixel Snapper

Fixes pixel art that is not on a grid. It detects the pixel size, snaps every pixel to a consistent grid and quantises colours to a fixed or supplied palette, keeping details such as dithering. It is built for AI-generated "pixel art", but it works on any upscaled or resampled sprite. Rust source and a CLI are on GitHub, and there is a free web version on spritefusion.com.

## Notes

- MIT covers the code, the CLI and the web version's engine. The PNGs it writes are derived from your input, so they carry whatever rights your input had. Cleaning an image does not clear its licence
- CLI: install with `cargo install spritefusion-pixel-snapper` or Homebrew. It takes a PNG or JPEG, or a directory for batch runs
- A paid "Desktop Edition" with batch processing is sold on the site. The free CLI already does batch processing from the command line
- Last push to the repository was 2026-07-16 (read 2026-09-30)

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "MIT License", "Copyright (c) 2025 Hugo Duprez"
- Live product page (2026-09-30): "Pixel Snapper is free and open source"
- Live product page (2026-09-30): "Web Edition FREE", "Commercial projects", "No account required"

## Related

- [sprite-fusion](sprite-fusion.md)
- [palette-extractor](palette-extractor.md)
- [pixelorama](pixelorama.md)

<!-- sprite-fusion.md -->
---
id: sprite-fusion
name: Sprite Fusion
url: https://www.spritefusion.com/
category: tools
subcategories: [level-editor]
license: custom
commercial: true
attribution_required: false
formats: [JSON, tmx, PNG]
delivery: [web-app]
tags: [tilemap, levels, 2d, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
publisher: Sprite Fusion
---

# Sprite Fusion

Browser tilemap editor. Drop in any tileset, paint layers with auto-tiling and collision, and export straight to a Unity package, a Godot scene, Defold assets or several other engines, or as JSON, TMX or PNG. The free Web Edition needs no account. It is a hosted service, not open source.

## Notes

- `custom`: the Sprite Fusion Terms of Service cover the site, the editor and the desktop apps. They do not claim ownership of what you make and allow commercial use of it. No credit line is asked for
- The free tier is the Web Edition. It limits a map export to 4.5 MB. The paid Desktop Edition removes that and works offline; it is not covered here
- The same site sells AI pixel-art generation on credits. That part is out of scope here, and the terms say nothing guarantees AI outputs are "free from third-party rights"
- Your tileset keeps its own licence. The editor grants nothing over art you import
- The terms are governed by French law and can change when posted. Re-read them before relying on a specific clause

## Evidence

- Live homepage FAQ (2026-09-30): "you can use Sprite Fusion for commercial projects, no need to pay or ask for permission"
- Live homepage pricing (2026-09-30): "Web Edition FREE", "Personal & commercial use", "No login required"
- Live Terms of Service (2026-09-30): "We do not claim ownership over Outputs You create through the Service"
- Same terms (2026-09-30): "You may use Outputs for personal or commercial projects"

## Related

- [sprite-fusion-pixel-snapper](sprite-fusion-pixel-snapper.md)
- [ldtk](ldtk.md)
- [tiled](tiled.md)
- [ogmo-editor](ogmo-editor.md)

<!-- spritemate.md -->
---
id: spritemate
name: Spritemate
url: https://www.spritemate.com/
publisher: Ingo Hinterding
category: tools
subcategories: [pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG]
delivery: [web-app]
tags: [c64, retro, sprite-editor, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Spritemate

A browser-based sprite editor for the Commodore 64 by Ingo Hinterding (awsm). It enforces the C64's 24x21 sprite size and single-colour or multicolour modes, previews animation, and saves to SpritePad formats, assembly source (KickAssembler and ACME), BASIC listings or PNG images and sprite sheets. It is the tool to reach for when building a real C64 or C64-styled homebrew game; for general pixel art use [libresprite](libresprite.md) or [pixelorama](pixelorama.md). The source is MIT on GitHub and was still being updated in September 2026.

## Notes

- Licence of the tool: MIT, per the LICENSE file in Esshahn/spritemate. The hosted site at spritemate.com runs the same code in the browser; no account is needed.
- Your output: the sprites, assembly and BASIC data you export are your own work. The MIT licence covers the editor's code, not what you draw.
- Import: PNG images and sprite sheets, SpritePad files and VICE snapshots, so existing C64 sprites can be pulled out of a running emulator session.
- Maintenance: last push to Esshahn/spritemate on 2026-09-10, per the GitHub API on 2026-09-30.

## Evidence

- Live `LICENSE` in Esshahn/spritemate (2026-09-30): "MIT License Copyright (c) 2017 Ingo Hinterding"
- Live site menu (2026-09-30): "Export... Assembly Code KICK ASS (hex notation)" and "Spritesheet (*.png)"

## Related

- [libresprite](libresprite.md)
- [pixelorama](pixelorama.md)
- [rx-pixel-editor](rx-pixel-editor.md)

<!-- spritesheet-dev.md -->
---
id: spritesheet-dev
name: SpriteSheet.dev
url: https://spritesheet.dev/
license_url: https://spritesheet.dev/terms-of-service
category: tools
subcategories: [atlas, conversion]
license: custom
commercial: true
attribution_required: false
formats: [PNG, JSON, XML, GIF]
delivery: [web-app]
tags: [spritesheet, 2d-animation, browser]
added: 2026-11-30
verified: 2026-12-07
status: needs-review
---

# SpriteSheet.dev

Free browser tool that packs PNG, JPG or WebP frames, or an animated GIF, APNG or WebP, into one sprite sheet and writes the data file an engine reads: TexturePacker-style JSON (Hash or Array), Aseprite JSON, Sparrow XML (the format Friday Night Funkin' uses), CSS animation, or a Godot 4 SpriteFrames resource (marked beta). Several named animations can share one sheet, each frame keeps its own delay, and an optional pivot is written into the JSON. A cutter splits an existing sheet back into PNG frames by grid, by its JSON or XML, or automatically, and the same cutting turns a sheet into an animated GIF. There is no account and no watermark. It is a hosted service, not open source.

## Notes

- `custom`: the site's Terms of Service, not a software licence. They allow personal and commercial use of the tools, claim no ownership of the sheets you make, and ask for no credit line
- Your frames keep their own licence. The terms ask you to use only files you have the right to use; the tool grants nothing over the art you bring
- The terms say the tools run in your browser and the site does not receive your files. That holds for the free tools only
- The same site sells an AI sprite sheet generator on credits. It needs a Google account and uploads the picture you give it; that part is out of scope here
- The terms are governed by the laws of the People's Republic of China and can change; the date at the top of the page shows the version in force. Re-read them before relying on a specific clause
- Source: the site's developer submitted this entry in issue #328 and said so. The terms and the homepage were read live on 2026-11-30, and the terms and pricing page again on 2026-12-07 after the developer's correction in issue #374
- Review: open the tool in a browser and confirm it runs without an account and that the sheet and its data file download as described

## Evidence

- Live [Terms of Service](https://spritesheet.dev/terms-of-service) (last updated 2026-12-06, read 2026-12-07): "The sprite sheet tools on this site are free to use, for personal and commercial projects, with no sign-up and no watermark."
- Same page (2026-12-07): "You keep all rights to the images you use and the sprite sheets you make. We claim no ownership of them."
- Same page (2026-12-07): "They run in your browser; we don’t receive your files."
- Same page (2026-12-07), on the paid part: "The AI generator turns a picture of your character into animated sprite sheets. It needs a Google account and credits."
- Live [pricing page](https://spritesheet.dev/pricing) (2026-12-07): "One credit makes one move: an idle, walk or attack animation of your character."

## Related

- [free-tex-packer](free-tex-packer.md)
- [cheetah-texture-packer](cheetah-texture-packer.md)
- [gdx-texture-packer-gui](gdx-texture-packer-gui.md)
- [ezspritesheet](ezspritesheet.md)

<!-- sprytile.md -->
---
id: sprytile
name: Sprytile
url: https://github.com/Sprytile/Sprytile
publisher: Jeiel Dionisio Aranal
category: tools
subcategories: [blender-addon, pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [Blend]
delivery: [blender-extension]
tags: [tileset]
added: 2026-11-18
verified: 2026-11-18
status: active
maintenance: inactive
---

# Sprytile

A Blender add-on for building 3D scenes from 2D tilesets, painting tiles onto faces in the style of retro and voxel-like games.

## Notes

- Last checked for Blender compatibility: not recorded; read the repository before relying on it in a current Blender.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [license.txt](https://github.com/Sprytile/Sprytile/blob/master/license.txt) (2026-11-18): "MIT License Copyright (c) 2016-2017 Jeiel Dionisio Aranal"

<!-- spud.md -->
---
id: spud
name: SPUD (Steve's Persistent Unreal Data)
url: https://github.com/sinbad/SPUD
category: tools
subcategories: [unreal]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, blueprint, save-system]
added: 2026-10-13
verified: 2026-10-13
status: active
publisher: Steve Streeting
---

# SPUD (Steve's Persistent Unreal Data)

Save game and level persistence plugin for Unreal Engine 5. Actors opt in through a marker interface and properties through the engine's existing SaveGame flag, and SPUD then saves and restores them, including references between objects, spawned actors and destroyed level actors. Streamed levels keep their state as they unload and reload, without an explicit save. MIT licensed, so it can ship inside a closed commercial game.

## Notes

- Two jobs in one: whole-game save/load, and per-level state retention across level streaming, which is the part that is tedious to write by hand
- Usable from C++ or Blueprints, per the README; transform, controller rotation and physics state are saved automatically
- Install by cloning the repository (git submodule) or unzipping it into `YourProject/Plugins/SPUD`; it builds from source, so the project needs C++ enabled
- A separate SPUD Examples repository shows usage; the main repository carries the documentation
- Engine support: the README says "Unreal Engine 5" without naming minor versions, and the `.uplugin` has no `EngineVersion` key, so no `ue_versions` is recorded
- Companion to SUDS and SUQS by the same author, both of which can store their state through SPUD
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL, LGPL and CC-BY-SA; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-08-24

## Evidence

- `License.txt` in the repository, `master` branch (2026-10-13): "The MIT License (MIT) Copyright © 2021 Steve Streeting"
- Same file (2026-10-13): "to deal in the Software without restriction"

## Related

- [suds](suds.md)
- [suqs](suqs.md)
- [flowgraph](flowgraph.md)

<!-- squoosh.md -->
---
id: squoosh
name: Squoosh
url: https://squoosh.app
category: tools
subcategories: [compression, pipeline]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: [PNG, JPG]
delivery: [web-app]
tags: [webp, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# Squoosh

Google Chrome Labs image compression web app. Drop in an image, pick a codec and settings, compare against the original, and export. The repository ships MozJPEG, OxiPNG, WebP, AVIF, JPEG XL, QOI and WebP2 codecs plus resize and palette reduction (libimagequant), all compiled to WebAssembly and run locally in the browser. Useful for tuning web-build textures and store-page art.

## Notes

- Apache-2.0 covers the web app. Images you compress are your own. The app does not upload them
- The app uses Google Analytics for visit data and before/after sizes, per its README
- Individual codecs in `codecs/` carry their own upstream licences, which only matter if you redistribute a self-hosted build
- Last commit to the default `dev` branch was 2024-08-19. Not inactive yet, but development has slowed

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "Apache License Version 2.0, January 2004"
- Live GitHub README (2026-09-30): "Squoosh does not send your image to a server."
- GitHub API (2026-09-30): `license.spdx_id` "Apache-2.0", not archived

## Related

- [pngyu](pngyu.md)
- [imagealpha](imagealpha.md)
- [basis-universal](basis-universal.md)

<!-- suds.md -->
---
id: suds
name: SUDS (Steve's Unreal Dialogue System)
url: https://github.com/sinbad/SUDS
category: tools
subcategories: [unreal, dialogue]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, branching-dialogue, scripting, localization, blueprint]
added: 2026-10-13
verified: 2026-10-13
status: active
publisher: Steve Streeting
---

# SUDS (Steve's Unreal Dialogue System)

Dialogue plugin for Unreal Engine 5 where conversations are written as plain-text scripts rather than drawn as graphs. Scripts cover speaker lines, player choices, goto and gosub, conditional branches, random lines, persistent variables and events sent back to C++ or Blueprints, and import as assets with localisation support. MIT licensed, so it can ship inside a closed commercial game.

## Notes

- Text-script workflow inspired by Ink and Yarn Spinner, per the README; suits writers who prefer a text editor to a node graph, and a VSCode extension provides syntax highlighting
- Includes an in-editor testing tool for running a script without playing the game
- Install by cloning the repository (git submodule) or unzipping it into `YourProject/Plugins/SUDS`; it builds from source, so the project needs C++ enabled
- SUDS Pro on Fab is a separate paid add-on with prebuilt binaries and camera, cutscene and animation integration; the README says core SUDS is "a perfectly capable dialogue engine on its own", and this entry covers only the free MIT repository
- Engine support: the README says "Unreal Engine 5" without naming minor versions, and the `.uplugin` has no `EngineVersion` key, so no `ue_versions` is recorded
- Compared with DlgSystem and Mountea Dialogue System, which are graph editors, SUDS is the text-first option; it integrates with SPUD for saving dialogue variable state
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL, LGPL and CC-BY-SA; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-06-19

## Evidence

- `License.txt` in the repository, `master` branch (2026-10-13): "The MIT License (MIT) Copyright © 2022 Steve Streeting"
- Same file (2026-10-13): "to deal in the Software without restriction"

## Related

- [spud](spud.md)
- [suqs](suqs.md)
- [dlgsystem](dlgsystem.md)
- [mountea-dialogue-system](mountea-dialogue-system.md)
- [dialogic](dialogic.md)

<!-- sunvox.md -->
---
id: sunvox
name: SunVox
url: https://www.warmplace.ru/soft/sunvox/
publisher: Alexander Zolotov
category: tools
subcategories: [music]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [tracker, sequencer]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# SunVox

Modular synthesizer and pattern-based tracker from Alexander Zolotov (WarmPlace). You wire synth and effect modules into a graph and sequence them in tracker patterns. It is small and fast, runs on very old hardware, and does well at electronic music, generative loops and sound design. It exports WAV (including multitrack) and MIDI. It is actively developed; the latest release is 2.1.4d (29 Dec 2025).

## Notes

- `custom`: proprietary freeware. It is free on Windows, macOS and Linux (and Windows CE), and paid on iOS and Android. This entry covers only the free desktop downloads
- The bundled licence (`docs/license/sunvox.txt`) puts no restriction on content you create, and allows free redistribution of the program
- Bundled codecs (libvorbis, libFLAC, Tremor) and contributed modules have their own files in `docs/license/`
- A separate SunVox library lets a game play `.sunvox` projects at runtime. Its page says you can use it in commercial products, but also "read the license file" inside `sunvox_lib-2.1.4d.zip`, which was not read on 2026-09-30. Check that file before shipping the library; rendered audio does not need it
- The site says that since 2024-12-27 Google does not allow buying apps from developers registered in Russia, so the paid Android version is sold through a workaround by email

## Evidence

- `docs/license/sunvox.txt` in `sunvox-2.1.4d.zip` (2026-09-30): "There are no restrictions on the use of your own content created with this software."
- Same file (2026-09-30): "This is freeware, so you may use this software without charge."
- Live SunVox page (2026-09-30): "It's free for most platforms, except Android and iOS."
- Live library page (2026-09-30): "You can freely use it in your own products (even commercial ones)"

## Related

- [lmms](lmms.md)
- [milkytracker](milkytracker.md)
- [furnace](furnace.md)
- [bosca-ceoil-blue](bosca-ceoil-blue.md)

<!-- suqs.md -->
---
id: suqs
name: SUQS (Steve's Unreal Quest System)
url: https://github.com/sinbad/SUQS
category: tools
subcategories: [unreal]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, quest, blueprint]
added: 2026-10-13
verified: 2026-10-13
status: active
publisher: Steve Streeting
---

# SUQS (Steve's Unreal Quest System)

Data-driven quest system for Unreal Engine. Quest structures, objectives and tasks are defined in data tables, edited in the editor or written as JSON with a provided schema for autocomplete and validation, and a small runtime API records progress: accept quests, complete tasks, increment counters. Callbacks and a query API let the world react as tasks complete. MIT licensed, so it can ship inside a closed commercial game.

## Notes

- Quest data lives in static data tables, so quests are content rather than code; the JSON route suits version control and bulk editing
- Progression rules are deliberately simple; branching narrative logic belongs in your own code, or in a flow tool such as FlowGraph
- Install by cloning the repository (git submodule) or unzipping it into `YourProject/Plugins/SUQS`; it builds from source, so the project needs C++ enabled
- Engine support: the README refers to the UE5 editor but names no minor versions, and the `.uplugin` has no `EngineVersion` key, so no `ue_versions` is recorded
- Companion to SUDS (dialogue) and SPUD (saving) by the same author; quest progress can be persisted through SPUD
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL, LGPL and CC-BY-SA; keep the copyright notice in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-10-13

## Evidence

- `License.txt` in the repository, `master` branch (2026-10-13): "The MIT License (MIT) Copyright © 2021 Steve Streeting"
- Same file (2026-10-13): "to deal in the Software without restriction"

## Related

- [suds](suds.md)
- [spud](spud.md)
- [flowgraph](flowgraph.md)

<!-- surge-xt.md -->
---
id: surge-xt
name: Surge XT
url: https://surge-synthesizer.github.io
license_url: https://github.com/surge-synthesizer/surge
publisher: Surge Synth Team
category: tools
subcategories: [music]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: [VST]
delivery: [desktop-app]
tags: [audio]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# Surge XT

A free hybrid software synthesizer, standalone and as a plugin, with hundreds of presets: a capable instrument for writing game music.

## Notes

- The GPL covers the synth. Music you make with it is yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live [GitHub repository](https://github.com/surge-synthesizer/surge) source header, `SurgeStorage.cpp` (2026-11-18): "Surge XT is released under the GNU General Public Licence v3 or later (GPL-3.0-or-later)"

<!-- svgcode.md -->
---
id: svgcode
name: SVGcode
url: https://svgco.de
category: tools
subcategories: [vectors, conversion]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [SVG]
delivery: [web-app]
tags: [vectorize, tracing, browser]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# SVGcode

Progressive Web App (repository tomayac/SVGcode, copyright Google LLC) that converts raster images such as JPG, PNG, GIF, WebP and AVIF to colour or monochrome SVG, using Potrace-based tracing plus SVGO optimisation. Use it at svgco.de or install it from the Microsoft Store on Windows. Useful for turning sketches and logos into scalable UI art.

## Notes

- The GPL covers the web app. SVGs you trace from your own images are your output. Redistributing a modified SVGcode is the GPL event
- The README gives the licence as "GNU General Public License v2.0" and explains it follows Potrace. The source headers settle the version as GPL-2.0-or-later
- Tracing does not change who owns the input. Vectorising someone else's logo is still their logo
- Repository last pushed 2026-09-15

## Evidence

- Live GitHub `src/js/main.js` header (2026-09-30): "either version 2 of the License, or (at your option) any later version"
- Live GitHub README License section (2026-09-30): "GNU General Public License v2.0"
- Live GitHub `LICENSE` (2026-09-30): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"

## Related

- [vtracer](vtracer.md)
- [inkscape](inkscape.md)
- [squoosh](squoosh.md)

<!-- synfig.md -->
---
id: synfig
name: Synfig Studio
url: https://www.synfig.org/
category: tools
subcategories: [animation, vectors]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [2d-animation, vector]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# Synfig Studio

Vector 2D animation program built around tweening: you set keyframes and Synfig interpolates shapes, transforms and bone rigs between them, instead of drawing every frame. Useful for cut-out style character animation and animated UI.

## Notes

- **Version wording:** the site and README say GPL v3 and the repository `LICENSE` is the GPLv3 text, while the source headers (for example `synfig-studio/src/gui/main.cpp`) say "version 2 of the License, or (at your option) any later version". Recorded as `-or-later` (#95): the GPLv3 text it ships is a later version, so the distributed program may be used under GPLv3 or any later version.
- The GPL covers the program. Animations and rendered frames you make are your own work
- Filed in `tools/` with [krita](krita.md) and [pixelorama](pixelorama.md), the other general 2D art and animation editors; `animation/` holds clips and capture tools

## Evidence

- Live homepage (2026-09-26): "Synfig is a free and open-source software licensed under GNU GPL v3"
- Live GitHub README (2026-09-26): "This project is licensed under the GNU General Public License v3.0"
- Live GitHub `synfig-studio/src/gui/main.cpp` header (2026-09-26): "either version 2 of the License, or (at your option) any later version"

## Related

- [opentoonz](opentoonz.md)
- [pencil2d](pencil2d.md)
- [krita](krita.md)

<!-- tenacity.md -->
---
id: tenacity
name: Tenacity
url: https://codeberg.org/tenacityteam/tenacity
publisher: Tenacity
category: tools
subcategories: [audio-editing]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [WAV, FLAC, OGG, MP3, AUP3]
tags: [audio, editor, sfx, dcc]
added: 2026-08-24
verified: 2026-09-23
status: active
---

# Tenacity

Community fork of Audacity, maintained on Codeberg, for trimming and cleaning the sample-based SFX this catalog points at. Covers the unglamorous work a game project actually needs: batch resampling a downloaded pack to a consistent rate, trimming silence off attack transients, normalizing loudness across a footstep set, and looping music beds. Chosen over upstream Audacity because the fork was created specifically to strip the telemetry and updated terms that upstream added.

## Notes

- Set Project Rate before importing a mixed-rate pack, or exports inherit whichever file was loaded first
- Truncate Silence plus Normalize is the standard pass for a downloaded footstep or impact set
- Export as 16-bit PCM WAV for engine-side SFX and OGG Vorbis for music beds; Godot streams OGG but decodes WAV to memory
- No non-destructive automation lanes, so keep the original downloads and treat the AUP3 project as scratch
- The GPL covers the application; recordings and edits you make carry whatever license the source audio had, which for CC-BY sources means the attribution obligation survives your edit
- Licence corrected from bare `GPL-2.0` to `GPL-2.0-or-later` on 2026-09-23. `LICENSE.txt` names "Version 2" without choosing between "only" and "or later"; the project's README makes the election explicitly. Codeberg blocks scripted requests, so both were read in a browser. Code under `lib-src` may carry other GPL-compatible licences

## Evidence

- Live Codeberg README (2026-09-23): "either version 2 of the License, or (at your option) any later version"
- Live `LICENSE.txt` (2026-09-23): "Tenacity is distributed under the terms of the GNU GPL Version 2. This includes everything in the source code distribution except code in the lib-src directory"

- `LICENSE.txt` in the Codeberg repository (2026-08-24): "Tenacity is distributed under the terms of the GNU GPL Version 2."
- Same file (2026-08-24): documentation is separately "under the Creative Commons license (CC BY 3.0)"

## Related

- [jsfxr](jsfxr.md)
- [audacity](audacity.md)
- [../audio/kenney-impact-sounds](../audio/kenney-impact-sounds.md)
- [../audio/freesound](../audio/freesound.md)
- [../audio/voxengo-impulses](../audio/voxengo-impulses.md)

<!-- terrain3d.md -->
---
id: terrain3d
name: Terrain3D
url: https://github.com/TokisanGames/Terrain3D
publisher: TokisanGames
category: tools
subcategories: [godot, terrain]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [EXR, R16, PNG]
delivery: [godot-addon, gdextension]
tags: [heightmap, gdextension]
added: 2026-08-24
verified: 2026-08-24
status: active
---

# Terrain3D

Clipmap terrain system for Godot 4, built as a C++ GDExtension. This is the piece the catalog was missing between raw elevation data and a playable world: it imports 16-bit heightmaps, paints up to 32 texture layers with a detiling and triplanar option, and handles the LOD and collision generation that a MeshInstance-based terrain cannot at scale. Pairs directly with the DEM sources already catalogued.

## Notes

- Imports R16, EXR, and PNG heightmaps; R16 is the format most DEM tools export cleanly, and 16-bit is required to avoid terracing
- Regions are 1024x1024 by default and sparse, so a large world costs memory only where regions actually exist
- Collision is generated for a moving area around the camera rather than the whole terrain; raise the collision radius before doing long-distance raycasts or navmesh baking
- GDExtension binaries are per-platform and per-Godot-version; a Godot minor version bump usually needs a matching Terrain3D release
- Texture arrays require all albedo and normal maps at identical resolution and format, so batch-convert an AmbientCG or Poly Haven set before assigning slots

## Evidence

- `LICENSE.txt` in the repository, `main` branch (2026-08-24): "MIT License Copyright (c) 2023-2026 Cory Petkovsek, Roope Palmroos, and Contributors."
- Same file (2026-08-24): "to deal in the Software without restriction"

## Related

- [proton-scatter](proton-scatter.md)
- [gaea](gaea.md)
- [limboai](limboai.md)
- [../environment/copernicus-dem-glo30](../environment/copernicus-dem-glo30.md)
- [../3d/ambientcg](../3d/ambientcg.md)

<!-- tic-80.md -->
---
id: tic-80
name: TIC-80
url: https://tic80.com
license_url: https://github.com/nesbox/TIC-80/blob/main/LICENSE
publisher: Vadim Grigoruk
category: tools
subcategories: [engine, pixel]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app, web-app]
tags: [retro]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# TIC-80

A fantasy computer for tiny retro games: built-in code, sprite, map, sound and music editors in a fixed 240x136 screen, with several scripting languages.

## Notes

- A paid Pro build adds features; the MIT source covers the free version.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [LICENSE](https://github.com/nesbox/TIC-80/blob/main/LICENSE) (2026-11-18): "MIT License Copyright (c) 2017 Vadim Grigoruk"

<!-- tiled.md -->
---
id: tiled
name: Tiled Map Editor
url: https://www.mapeditor.org/
publisher: Thorbjørn Lindeijer
category: tools
subcategories: [level-editor]
license: GPL-2.0-or-later
license_spdx: GPL-2.0-or-later
commercial: true
attribution_required: false
formats: [tmx, JSON]
tags: [tilemap]
added: 2026-07-19
verified: 2026-09-22
status: active
---

# Tiled Map Editor

Mature tilemap editor (isometric/hex/ortho). The editor (`src/tiled`) is GPL-2.0. Official `libtiled` is BSD-2-Clause, not MIT. You can ship commercial games that load Tiled maps through a BSD/MIT loader. Do not statically link the GPL editor into a closed-source shipping binary.

## Notes

- Homepage: "free and open source"; versioned grant is GitHub `LICENSE.GPL` (GPL Version 2, June 1991)
- `COPYING` table: plugins GPL; libtiled / tmxviewer / tmxrasterizer BSD-2-Clause
- Complements [ldtk](ldtk.md) (MIT editor)
- Version precision corrected 2026-09-22. The bundled `LICENSE.GPL` is simply the stock GPLv2 text; the editor's own source headers elect "or any later version", making it `GPL-2.0-or-later`.
- Publisher: the live mapeditor.org home page (read 2026-11-18) names Thorbjørn Lindeijer as the developer whose Tiled work sponsors fund.

## Evidence

- Live GitHub `src/tiled/mainwindow.cpp` header (2026-09-22): "either version 2 of the License, or (at your option) any later version"
- Live GitHub `LICENSE.GPL` (2026-08-24): "GNU GENERAL PUBLIC LICENSE Version 2, June 1991"
- Live GitHub `COPYING` (2026-08-24): "Tiled src/tiled GPL" and "libtiled src/libtiled BSD 2-clause license"
- Live homepage (2026-08-24): "Tiled is a free and open source"

## Related

- [ldtk](ldtk.md)
- [kenney-tiny-dungeon](../2d/kenney-tiny-dungeon.md)

<!-- tilemancer.md -->
---
id: tilemancer
name: Tilemancer
url: https://led.itch.io/tilemancer
publisher: led
category: tools
subcategories: [procedural]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [pixel, tileset, heightmap]
added: 2026-09-30
verified: 2026-09-30
status: active
maintenance: inactive
---

# Tilemancer

Node-based procedural tile generator for pixel-art games. You build a heightmap from noise generators and filters, and the program shades it into a tile. Nodes and presets are Lua scripts, so you can write your own. It is quick for game-jam terrain and texture variations. The Windows and macOS downloads are name-your-own-price on itch.io.

## Notes

- GPL-3.0-or-later covers the program, per the licence and source headers in `Ledgamedev/Tilemancer`. That repository belongs to the same author, "Led", and its last commit is the 0.2.1 update, the version itch.io serves. Tiles you generate are your own output; the GPL only matters if you redistribute or modify the program
- Maintenance: the itch page says that "As of 03/04/2019, Tilemancer is officially no longer in development". The last push to `Ledgamedev/Tilemancer` was 2016-07-04 (read 2026-09-30). It is still downloadable
- The itch community board has a thread titled "Tilemancer No Longer Works on Mac". Expect the Windows build to be the one that runs
- The author's successor, Tilesetter, is a separate commercial product and is not covered here

## Evidence

- Live GitHub `LICENSE.TXT` (2026-09-30): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"
- Live GitHub `main.cpp` header (2026-09-30): "either version 3 of the License, or (at your option) any later version"
- Live itch page (2026-09-30): "Tilemancer is officially no longer in development"

## Related

- [material-maker](material-maker.md)
- [pixelorama](pixelorama.md)
- [nebula-forge](nebula-forge.md)

<!-- tilesplit.md -->
---
id: tilesplit
name: tilesplit
url: https://github.com/morganholly/tilesplit
publisher: Morgan Holly
category: tools
subcategories: [atlas, pipeline]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [PNG]
delivery: [cli]
tags: [tileset, spritesheet, splitter, python]
added: 2026-09-30
verified: 2026-09-30
status: active
maintenance: inactive
---

# tilesplit

A small Python 3 command-line script by Morgan Holly that cuts a tilesheet into separate PNG files, either numbered by grid position or named from a text file you supply. A `.tsn` template file can declare the image path and tile size and handle tiles that are not all the same size. It is the reverse of an atlas packer such as [free-tex-packer](free-tex-packer.md): useful when an asset pack ships one big sheet and your engine or editor wants individual frames. Older awesome lists link it under its previous owner name, AlexPoulsen/tilesplit, which now resolves to this repository.

## Notes

- Licence of the tool: MIT. Keep the copyright notice if you redistribute the script.
- Your output: the tiles it writes are cut from your input image and keep that image's licence. Splitting a CC-BY or custom-licensed sheet does not change its terms.
- Usage from the README: `python3 tilesplit.py tilesheet.png 16 names.txt` for named tiles, or omit the names file for `tile_x_y.png` output.
- Maintenance: no push to morganholly/tilesplit since 2022-02-27, per the GitHub API on 2026-09-30. It is a single script with no build step, so age matters less than for a GUI tool.

## Evidence

- Live `LICENSE` (2026-09-30): "MIT License Copyright (c) 2019 Morgan Holly"
- Same file (2026-09-30): "Permission is hereby granted, free of charge, to any person obtaining a copy"
- Live README (2026-09-30): "exports named tiles in a dir with the name of the tilesheet"

## Related

- [free-tex-packer](free-tex-packer.md)
- [tiled](tiled.md)
- [ldtk](ldtk.md)

<!-- trenchbroom.md -->
---
id: trenchbroom
name: TrenchBroom
url: https://trenchbroom.github.io/
category: tools
subcategories: [level-editor]
license: GPL-3.0-or-later
license_spdx: GPL-3.0-or-later
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [3d, levels, brush-based, quake]
added: 2026-09-26
verified: 2026-09-26
status: active
---

# TrenchBroom

Brush-based 3D level editor for Quake-engine map formats, on Windows, macOS and Linux. With [func-godot](func-godot.md) the `.map` files it writes import straight into Godot, which makes it a blockout and level tool for Godot projects as well as Quake-family ones.

## Notes

- The GPL covers the editor. Maps you author are your own work; the GPL does not attach to them because you used a GPL program to make them
- Shipping TrenchBroom itself, or code taken from it, inside a closed product is a GPL event
- Supported games per the homepage: Quake, Quake 2 and Hexen 2; others through game configurations

## Evidence

- Live homepage (2026-09-26): "TrenchBroom is a free (GPLv3+), cross platform level editor for Quake-engine based games"
- Live GitHub `app/TrenchBroom/src/Main.cpp` header (2026-09-26): "either version 3 of the License, or (at your option) any later version"
- Live GitHub `LICENSE.txt` (2026-09-26): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

## Related

- [func-godot](func-godot.md)
- [tiled](tiled.md)
- [ldtk](ldtk.md)

<!-- ubisoft-chroma.md -->
---
id: ubisoft-chroma
name: Ubisoft Chroma
url: https://github.com/ubisoft/chroma
publisher: Ubisoft
category: tools
subcategories: [accessibility]
license: Apache-2.0
license_spdx: Apache-2.0
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [colorblind, windows]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Ubisoft Chroma

Apache 2.0 Windows overlay for real-time colorblind / CVD simulation during playtests. Complements Color Oracle-style workflows. Tool license; it does not license your game's art.

## Notes

- Windows overlay; not a Godot/Unity plugin
- Keep NOTICE/LICENSE if you redistribute the overlay sources

## Evidence

- Live GitHub `LICENSE` (2026-08-24): "Apache License Version 2.0, January 2004"

## Related

- [color-oracle](color-oracle.md)

<!-- ue5coro.md -->
---
id: ue5coro
name: UE5Coro
url: https://github.com/landelare/ue5coro
publisher: landelare
category: tools
subcategories: [unreal]
license: BSD-3-Clause-Clear
license_spdx: BSD-3-Clause-Clear
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine, latent-actions, multithreading, gameplay-programming]
added: 2026-10-13
verified: 2026-10-13
status: active
maintenance: archived
---

# UE5Coro

C++20 coroutine support for Unreal Engine, built around gameplay code. Changing a function's return type to one of the plugin's coroutine types lets it `co_await` delays, ticks, async asset loads, delegates, timelines and thread switches, replacing chains of callbacks and timers with straight-line code. Latent UFUNCTIONs written this way appear as ordinary latent nodes in Blueprint. Licensed under the BSD 3-Clause Clear licence, which permits closed commercial use.

## Notes

- C++ only: coroutines are authored in C++; Blueprint sees the result as latent nodes, with the coroutine return type hidden from designers
- Install from a numbered release, not a Git branch (the README says "Only numbered releases are supported"); extract into `Plugins/UE5Coro` without the version suffix, then reference the `UE5Coro` module in Build.cs; optional modules such as `UE5CoroGAS` add Gameplay Ability System support
- Requires C++20, which the README says is standard "in new projects made in Unreal Engine 5.3 or later"; older projects must switch Target.cs to the latest build settings and include order
- No supported UE5 version range is stated in the README or `.uplugin`, so none is recorded here; a separate `-ue4` release targets Unreal Engine 4.27.2 and is marked unsupported by the author
- The v2.3.2 release notes warn that builds made with LLVM 22 are unstable and that Clang "remains unsupported"; check this before building for Clang-based platforms
- BSD-3-Clause-Clear is BSD 3-Clause plus an explicit statement that no patent licence is granted; binary redistribution must reproduce the copyright notice and disclaimer in documentation, so add it to your third-party credits
- Permissive, so compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL
- Maintenance: GitHub API (2026-10-13) reports the repository not archived, last push 2026-07-19; latest release v2.3.2 (2026-07-19)
- Maintenance: the repository was archived after a final push on 2026-10-16, per the GitHub API on 2026-10-22. The README now says "UE5Coro is complete, with no known bugs at the time of archival. Unreal Engine 5 has reached the end of its lifecycle, and this plugin with it." The licence file is unchanged (API still reports BSD-3-Clause-Clear); releases stay downloadable, but expect no fixes for newer engine versions

## Evidence

- `COPYING` in the repository, `master` branch (2026-10-13): "Copyright © Laura Andelare All rights reserved."
- Same file (2026-10-13): "Redistribution and use in source and binary forms, with or without modification, are permitted (subject to the limitations in the disclaimer below)"
- Same file (2026-10-13): "NO EXPRESS OR IMPLIED LICENSES TO ANY PARTY'S PATENT RIGHTS ARE GRANTED BY THIS LICENSE."
- GitHub API repository licence field (2026-10-13): `BSD-3-Clause-Clear`

## Related

- [gas-documentation](gas-documentation.md)
- [unreal-imgui](unreal-imgui.md)
- [pb-character-movement](pb-character-movement.md)
- [dlgsystem](dlgsystem.md)

<!-- ultimate-doom-builder.md -->
---
id: ultimate-doom-builder
name: Ultimate Doom Builder
url: https://github.com/UltimateDoomBuilder/UltimateDoomBuilder
category: tools
subcategories: [level-editor]
license: GPL-3.0-only
license_spdx: GPL-3.0-only
commercial: true
attribution_required: false
formats: []
delivery: [desktop-app]
tags: [doom, retro]
added: 2026-11-18
verified: 2026-11-18
status: active
---

# Ultimate Doom Builder

A map editor for Doom-engine games with 2D and live 3D editing, used to build levels for Doom source ports and Freedoom.

## Notes

- Recorded under the catalog convention (CONTRIBUTING, #95): the source headers say "GNU General Public License" without a version, and the bundled text is GPL version 3.
- The GPL covers the editor. Maps you make are yours.
- Source: added for #100 (catalog coverage gaps); the licence was read at the source on 2026-11-18.

## Evidence

- Live GitHub [LICENSE.txt](https://github.com/UltimateDoomBuilder/UltimateDoomBuilder/blob/master/LICENSE.txt) (2026-11-18): "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"

<!-- unreal-imgui.md -->
---
id: unreal-imgui
name: UnrealImGui (IDI-Systems fork)
url: https://github.com/IDI-Systems/UnrealImGui
publisher: Sebastian Gross
category: tools
subcategories: [unreal, ui]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [C++]
delivery: [unreal-plugin]
tags: [unreal-engine]
ue_versions: "4.27-5.5"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# UnrealImGui (IDI-Systems fork)

Unreal Engine plugin that integrates Dear ImGui, the immediate-mode GUI library, for in-game debug windows, tweak panels and developer tools drawn from a few lines of C++. This entry links the IDI-Systems fork, which carries the original segross/UnrealImGui forward to Unreal Engine 5 and bundles ImPlot. MIT licensed, as are the bundled Dear ImGui and ImPlot sources.

## Notes

- Canonical link choice: the original [segross/UnrealImGui](https://github.com/segross/UnrealImGui) README states "Supported engine version: 4.26" and its last commit on `master` is dated 2021-04-16; the IDI-Systems fork (GitHub lists segross/UnrealImGui as its parent) states support for 4.27 through 5.5 and was last pushed 2026-02-10, with a commit for 5.6+ compiler warnings
- Supported versions come from the fork's README: "Supported Unreal Engine version: `4.27`, `5.0`, `5.1`, `5.2`, `5.3`, `5.4`, `5.5`"; the latest commit touches 5.6+ warnings but the README has not been updated to claim 5.6
- C++ only: windows are drawn with ImGui calls from C++ code; there is no Blueprint authoring
- Install by cloning into `YourProject/Plugins`; a docking variant of Dear ImGui is on the `docking` branch, and the fork's README notes its NetImGui branch is not up to date with the fork's changes
- Alternative: [VesCodes/ImGui](https://github.com/VesCodes/ImGui) is a separate MIT plugin (not a fork) with docking, multi-viewports, editor and per-PIE contexts and NetImGui remote drawing, last pushed 2026-05-22; its README states no general engine version range, only that Slate-application use before UE 5.4 needs an engine patch
- Debug tooling: strip or compile out ImGui in shipping builds if players should not reach it
- MIT is compatible with the Unreal Engine EULA, which forbids combining engine code with copyleft licences such as GPL and LGPL; keep the copyright notices (plugin, Dear ImGui, ImPlot) in your third-party credits
- Maintenance: GitHub API (2026-10-13) reports IDI-Systems/UnrealImGui not archived, last push 2026-02-10; segross/UnrealImGui not archived, last push 2024-07-22

## Evidence

- `LICENSE` in IDI-Systems/UnrealImGui, `master` branch (2026-10-13): "The MIT License (MIT) Copyright (c) 2017-2021 Sebastian Gross Copyright (c) 2025 International Development and Integration Systems LLC (IDI-Systems)"
- Same file (2026-10-13): "to deal in the Software without restriction"
- `README.md` in IDI-Systems/UnrealImGui (2026-10-13): "Supported Unreal Engine version: `4.27`, `5.0`, `5.1`, `5.2`, `5.3`, `5.4`, `5.5`"
- `LICENSE` in segross/UnrealImGui, `master` branch (2026-10-13): "The MIT License (MIT) Copyright (c) 2017-2021 Sebastian Gross"

## Related

- [ue5coro](ue5coro.md)
- [gas-documentation](gas-documentation.md)
- [dlgsystem](dlgsystem.md)

<!-- voronoishatter.md -->
---
id: voronoishatter
name: VoronoiShatter
url: https://github.com/robertvaradan/voronoishatter
publisher: Robert Varadan
category: tools
subcategories: [godot, destruction]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [godot-addon]
tags: [fracture, debris, rigidbody]
added: 2026-09-23
verified: 2026-09-23
status: active
---

# VoronoiShatter

Godot add-on that breaks a mesh into Voronoi fragments inside the editor, then builds rigid bodies and collision shapes for the pieces. This is the catalog's answer to "where do my pre-broken debris meshes come from" without leaving Godot: add the node, put a `MeshInstance3D` under it, press "Generate Fracture Meshes", then "Create Rigid Bodies".

## Notes

- **Shatter in the editor, not at runtime.** The README says running it "just in time" in a game is possible but costly, and recommends pre-fragmenting. Bake the pieces, then swap them in when the object breaks
- The core is GDScript (the plugin script is `voronoishatterplugin.gd`); the three C# files are optional adapter classes for C# projects. A GDScript-only project does not need the .NET build
- Pre-1.0: v0.3, released 2026-06-01, and the README still says it "applies to v0.2"
- The README states no Godot version. The addon ships `.uid` sidecar files, which Godot introduced in 4.4, so plan on 4.4 or newer; this is an inference from the files, not a stated requirement
- MIT covers the addon. The fragments it generates from your meshes are yours
- For the Blender route instead, fracture with [blender-cell-fracture](blender-cell-fracture.md) and swap pieces at runtime with [godot-destruction-plugin](godot-destruction-plugin.md)

## Evidence

- Live GitHub `LICENSE.md` (2026-09-23): "MIT License", "Copyright (c) 2025 Robert Varadan"
- Live `addons/voronoishatter/plugin.cfg` (2026-09-23): `version="0.3"`, `script="voronoishatterplugin.gd"`

## Related

- [godot-destruction-plugin](godot-destruction-plugin.md)
- [godot-voxel-destruction](godot-voxel-destruction.md)
- [blender-cell-fracture](blender-cell-fracture.md)
- [../3d/kenney-factory-kit](../3d/kenney-factory-kit.md)

<!-- vtracer.md -->
---
id: vtracer
name: VTracer
url: https://github.com/visioncortex/vtracer
publisher: Vision Cortex
category: tools
subcategories: [vectors, conversion]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [SVG]
delivery: [desktop-app, cli, library]
tags: [vectorize, tracing, rust, python]
added: 2026-09-30
verified: 2026-09-30
status: active
---

# VTracer

Raster-to-vector converter from visioncortex, written in Rust. Unlike Potrace it handles full-colour images, and it stacks shapes instead of cutting holes, so the SVG output is compact. It ships as desktop apps for Windows, macOS and Linux, a CLI, a Rust crate, a Python package and an npm WebAssembly build, and there is a web demo on visioncortex.org. Good for vectorising pixel art and scanned sketches for scalable UI.

## Notes

- MIT covers the software. SVGs you convert from your own images are your output
- Current release is 1.0.0-alpha.4 (2026-08-29). The API may still change before 1.0
- Tracing does not change who owns the input image

## Evidence

- Live GitHub `LICENSE` (2026-09-30): "Permission is hereby granted, free of charge, to any person obtaining a copy"
- GitHub API (2026-09-30): `license.spdx_id` "MIT", `pushed_at` 2026-09-29, not archived
- Live GitHub README (2026-09-30): "open source software to convert raster images (like jpg & png) into vector graphics"

## Related

- [svgcode](svgcode.md)
- [inkscape](inkscape.md)

<!-- wwise.md -->
---
id: wwise
name: Wwise (Indie tier)
url: https://www.audiokinetic.com/en/wwise/pricing/
license_url: https://www.audiokinetic.com/en/terms-of-use/
publisher: Audiokinetic
category: tools
subcategories: [audio-middleware]
license: custom
commercial: true
attribution_required: unknown
formats: []
delivery: [middleware]
tags: [audio]
added: 2026-07-19
verified: 2026-10-04
status: needs-review
---

# Wwise (Indie tier)

Audiokinetic middleware — the Indie plan is free for game projects with a production budget under $250K, royalty free, with unlimited sounds. A licence is per title and per platform (Indie platforms are free). DLC with new audio needs a DLC licence, which is also free at Indie level. Compare [FMOD](fmod-studio.md).

## Notes

- Pricing/download pages returned **HTTP 403** on 2026-07-19 — cannot confirm current indie thresholds.
- Re-checked 2026-09-26: the pricing pages load with a browser user agent and confirm the $250K Indie cap. Still open: whether a shipped game must credit Audiokinetic or show a "Powered by Wwise" logo. Neither pricing page says so, and the Wwise EULA / licence agreement that would settle it was not found on a public page (`/en/licensing/faq/` and `/en/legal/` paths return 404; the public SDK Agreement PDF covers plug-in developers, not shipped games). Keep `attribution_required: unknown` until that text is read
- The Free Trial (no registered project) is non-commercial only and capped at 200 media assets; register the project for the Indie licence before shipping
- The licence is tied to one title; a new game needs its own registration
- Still open on 2026-10-04: the credit / "Powered by Wwise" question. The pricing pages name "the Audiokinetic Master License Agreement, or the Audiokinetic License Agreement, and the EULA" but link to none of them; the "Licensing FAQ" link now goes to `/en/strata-library/licensing/faq/strataLicenses`, which serves a captcha, and the old `/licensing/faq/` path still 404s. The site Terms of Use only say Audiokinetic logos need written consent, which is not a credit requirement either way
- Review: read the Wwise licence agreement or EULA to settle whether a shipped game must credit Audiokinetic or show a Powered by Wwise logo.

## Evidence

- `audiokinetic.com` pricing/download: HTTP 403 (2026-07-19). Leave `needs-review` until a live quote is possible.
- Live [Pricing](https://www.audiokinetic.com/en/wwise/pricing/) (2026-09-26): Indie "Free"; "Production Budget: Less than $250K"; "Sound Files / Media Assets: Unlimited"; Royalty Free (0%) ticked for Indie.
- Same page FAQ (2026-09-26): "The Free Trial version allows you to create a project for non-commercial use only and is limited to 200 media assets"; "The Wwise Project License is tied to a specific project (Licensee Title)".
- Live [Wwise for Games](https://www.audiokinetic.com/en/wwise/pricing/for-games/) (2026-09-26): "the Indie plan is valid for projects with a production budget up to $250K"; Indie first platform and extra platforms "Free"; Wwise DLC License 12-Month Term "Indie (Level A) Free"; "Licenses allow for worldwide distribution of your game title."
- Live Wwise for Games (2026-10-04): "the Indie plan is valid for projects with a production budget up to $250K"; Wwise DLC License "Indie (Level A) Free". No credit or logo requirement on the page
- Live Pricing FAQ (2026-10-04): "Doing so breaches the terms of the Audiokinetic Master License Agreement, or the Audiokinetic License Agreement, and the EULA." None of those agreements is linked
- Live [Terms of Use](https://www.audiokinetic.com/en/terms-of-use/) (2026-10-04): "Such product names, company names and logos of Audiokinetic may not be copied, imitated or used, in whole or in part, without the prior written consent of Audiokinetic."

## Related

- [fmod-studio](fmod-studio.md)

<!-- xnormal.md -->
---
id: xnormal
name: xNormal
url: https://xnormal.net
license_url: https://xnormal.net/infLeg_en.php
category: tools
subcategories: [textures]
license: custom
commercial: true
attribution_required: false
formats: [PNG, TGA, EXR]
tags: [baker, normals, windows]
added: 2026-08-24
verified: 2026-10-04
status: active
---

# xNormal

Windows baker (v3.19.3c) for normal maps, AO, and related texture maps from high/low meshes. DirectX 10+, 4 GB RAM. The homepage only calls it a "free app", but the licence shipped inside the official installer (`docs/xNormal_legal_unified.rtf`) is a zlib-style freeware licence that allows use "for any purpose, including commercial applications" and makes credit optional. If you need a licence you can link to on a web page, [materialize](materialize.md) (GPL v3) is the alternative.

## Notes

- Licence: read on 2026-10-04 from `docs/xNormal_legal_unified.rtf` inside `xNormal-3.19.3c-installer.exe`, served by the download form on xnormal.net. The site's own legal page says the program "will be ruled by its own conditions" accepted during installation, so the installer text is the authoritative one. It is published nowhere on the web
- Commercial: use and free redistribution are allowed "for any purpose, including commercial applications". You may not sell, rent or lend the program itself, or reverse-engineer or modify its files
- Credit: an acknowledgment "would be appreciated, but is not required". If you redistribute xNormal, the copyright notice and licence must go with it
- The licence covers the program; it claims nothing over the maps you bake. Third-party high-poly scans you bake from keep their own licences, and bundled plug-ins/libraries (Lua and others) have their own terms, listed in the same file
- Copyright holder per the licence: S.Orgaz (2005-2018)
- Windows-only. No macOS/Linux build on the page fetched

## Evidence

- Live homepage (2026-08-24): "xNormal is a free app to bake texture maps"
- Live `/eula.html` and `/license.txt` (2026-08-24): HTTP 404. No EULA body on 2026-08-24
- Re-check (2026-10-04): live homepage still reads "xNormal™ is a free app to bake texture maps ( like normal maps and ambient occlusion )." and carries no licence, EULA or commercial-use sentence; `/eula.html` and `/license.txt` still HTTP 404
- Live [legal info page](https://xnormal.net/infLeg_en.php) (2026-10-04): "The use of the download service offered on this site, and the program's install process in your computer, will be ruled by its own conditions"
- `docs/xNormal_legal_unified.rtf` in the official `xNormal-3.19.3c-installer.exe` from https://xnormal.net, extracted 2026-10-04: "xNormal's main license & copyright"; "Copyright (c) 2005-2018 S.Orgaz"
- Same file (2026-10-04): "Permission is granted to anyone to use, copy and/or redistribute this software for any purpose, including commercial applications, subject to the following restrictions:"
- Same file (2026-10-04): "If you use this software in a product, an acknowledgment in the product documentation would be appreciated, but is not required."
- Same file (2026-10-04): "3. You can't sell, resell, rent, lease or lend this software." and "5. The Copyright notice above and this license must be included in any redistribution of this software."

## Related

- [materialize](materialize.md)
- [material-maker](material-maker.md)
- [../3d/ambientcg](../3d/ambientcg.md)
