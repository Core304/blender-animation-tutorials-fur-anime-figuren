# Katalog: animation

<!-- accad-mocap.md -->
---
id: accad-mocap
name: ACCAD Open Motion Project
url: https://accad.osu.edu/research/motion-lab/mocap-system-and-data
publisher: ACCAD
category: animation
subcategories: [mocap]
license: CC-BY-3.0
license_spdx: CC-BY-3.0
commercial: true
attribution_required: true
attribution_string: "Open Motion Project by ACCAD/The Ohio State University is licensed under a Creative Commons Attribution 3.0 Unported License."
formats: [BVH, C3D, FBX, AMC]
tags: [academic, locomotion]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# ACCAD Open Motion Project

Ohio State ACCAD free mocap samples (walk/run/gestures/dance/breakdance, etc.) in BVH/C3D/FBX. Strong locomotion source when CMU isn’t enough — expect cleanup/retarget before engine use.

## Notes

- Credit: Open Motion Project / ACCAD / The Ohio State University (CC BY 3.0)
- Example: `Motion data © ACCAD/The Ohio State University — CC BY 3.0`
- Complements [cmu-mocap](cmu-mocap.md); not a drop-in Mixamo replacement

## Evidence

- Live page footer (2026-08-24): "Open Motion Project by ACCAD/The Ohio State University is licensed under a Creative Commons Attribution 3.0 Unported License."
- CC BY 3.0 deed: share/adapt “for any purpose, even commercially” with attribution.

## Related

- [cmu-mocap](cmu-mocap.md)
- [mixamo](mixamo.md)
- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)

<!-- blender-ellie-poses.md -->
---
id: blender-ellie-poses
name: Blender Studio Ellie Pose Library
url: https://www.blender.org/download/demo-files/#assets
license_url: https://www.blender.org/download/demo-files/
publisher: Blender Studio
category: animation
subcategories: [poses, rigs]
license: CC-BY
commercial: true
attribution_required: true
attribution_string: "Ellie Pose Library (c) Blender Studio. CC-BY. Suggested format; card does not specify wording."
formats: [Blend]
tags: [humanoid]
preview: none   # the page's og:image is the publisher's general promo, not this pack
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Blender Studio Ellie Pose Library

Humanoid pose library from Blender Studio. The verified card on the [demo-files](https://www.blender.org/download/demo-files/#assets) listing is **Ellie Pose Library v2.0.0** (Asset Bundles section, 24 MB, CC-BY). That listing mixes CC0 and CC-BY cards on one page; this entry is only the Ellie card, not Cube Diorama or Human Base Meshes.

## Notes

- Direct zip (v2.0.0, Blender 4.0+): listed `url`. Version bumps change the filename; re-check the Asset Bundles card if the zip 404s.
- License evidence lives on the demo-files listing, not inside the zip.
- Attribution example: `Ellie Pose Library © Blender Studio — CC-BY`

## Evidence

- Live [Demo Files](https://www.blender.org/download/demo-files/) (2026-08-24): "CC-BY" on the Ellie Pose Library card (24 MB, Blender Studio)

## Related

- [cmu-mocap](cmu-mocap.md)
- [mixamo](mixamo.md)

<!-- cmu-mocap.md -->
---
id: cmu-mocap
name: CMU Graphics Lab Motion Capture Database
url: http://mocap.cs.cmu.edu
publisher: Carnegie Mellon Graphics Lab
category: animation
subcategories: [mocap]
license: custom
commercial: true
attribution_required: false
formats: [BVH]
tags: [academic, research]
added: 2026-07-19
verified: 2026-10-23
status: active
---

# CMU Graphics Lab Motion Capture Database

Free human motion clips from Carnegie Mellon Graphics Lab. Site grant is "free for all uses" with no separate commercial carve-out and no attribution requirement on the pages loaded on 2026-08-24. Raw academic capture. Expect cleanup and retargeting before engine import.

## Notes

- Homepage points at cgspeed BVH conversions for Max/MotionBuilder
- ASF/AMC scale note on FAQs: multiply by 0.056444 to get meters
- FAQs cover format and markers, not a second license document
- Pair with [accad-mocap](accad-mocap.md) / [rokoko-vision](rokoko-vision.md) when you need cleaner modern clips
- DAHOX `cmu-mocap-gltf` is a format conversion of this grant, not a second license. Prefer this primary if you need the original terms.
- The site serves plain http only (https refused on 2026-10-22), so the entry `url` stays `http://`

## Evidence

- Live homepage (2026-08-24): "This dataset of motions is free for all uses."
- Live homepage (2026-10-23): "This dataset of motions is free for all uses." is still the headline statement
- Live homepage, footer terms (2026-10-23): "This data is free for use in research projects. You may include this data in commercially-sold products, but you may not resell this data directly, even in converted form."
- Same footer (2026-10-23): asks that published papers send their citation to the project email; no credit requirement is stated for products

## Related

- [accad-mocap](accad-mocap.md)
- [rokoko-vision](rokoko-vision.md)
- [mixamo](mixamo.md)

<!-- game-animation-sample.md -->
---
id: game-animation-sample
name: Game Animation Sample (GASP)
url: https://www.fab.com/listings/880e319a-a59e-4ed2-b268-b32dac7fa016
license_url: https://www.fab.com/eula
category: animation
subcategories: [sample-projects, mocap]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [unreal-project]
tags: [unreal-engine, third-person, locomotion, humanoid]
publisher: Epic Games
ue_versions: "5.4-5.8"
added: 2026-10-13
verified: 2026-10-13
status: needs-review
---

# Game Animation Sample (GASP)

Epic's free Unreal Engine sample project for a third-person animation system built on Motion Matching. It ships a capsule-driven locomotion set (walk, run, jump, fall), a simple traversal system (ledges, vaulting) and a library of over 500 motion-captured animations on the UE5 Mannequin skeleton, wired up with Choosers and Pose Search databases. Delivered as an Unreal project through Fab; there are no standalone FBX downloads.

## Notes

- Contents: the Fab description lists "500+ of game-ready animations compatible with the UE5 Mannequin Skeleton through runtime retargeting", Motion Matching locomotion and a traversal example; Epic's docs describe it as a living project updated with each engine release
- UE versions: the Fab listing's "Unreal Engine versions" field read 5.4 – 5.8 on 2026-10-13 (first published June 2024, last update August 17, 2026). The UE 5.8 tech-blog post returned HTTP 403 to a plain fetch and was not read
- Licence: the listing's licence terms are the Fab Standard License, free on both the Personal and Professional tiers. Unlike Lyra, Cropout and the City Sample sub-packs, this listing's description carries no "UE-Only Content" line, so `engine_lock` is omitted. Open question: whether Epic intends this Mannequin animation set to be usable outside Unreal; the Standard License summary says usage "is not limited to Unreal Engine", but confirm on the listing before exporting animations to another engine. Kept at needs-review for that reason
- Redistribution: this is Epic content and may not be redistributed in source form or committed to a public repository. Epic's content licence says you "may not Distribute Licensed Content in source format to third parties except to employees, affiliates, and contractors who are utilizing the Licensed Content in good faith to develop a Project on your behalf"; the Fab Standard License summary likewise allows sharing only "via a private repository or in the Project" with collaborators. Keep the project's Content folder out of public Git
- Gotchas: the project is large and expects the matching engine version; the animations target the UE5 Mannequin (Manny/Quinn) skeleton, so other characters need an IK retargeter; motion matching databases must be rebuilt after adding or changing animations
- The listing's "Allows usage with AI" field reads No
- Review: confirm whether Epic intends the Game Animation Sample animations to be usable outside Unreal Engine, as the listing has no UE-Only line.

## Evidence

- Live [Fab listing](https://www.fab.com/listings/880e319a-a59e-4ed2-b268-b32dac7fa016) (2026-10-13): "License terms" "Standard License"; both Personal and Professional tiers priced at 0 USD; "Unreal Engine versions" "5.4 – 5.8"
- Same listing description (2026-10-13): "3rd person capsule driven locomotion, powered by Motion Matching, complete with walk, run, jump and fall states."; no "UE-Only Content" line present
- Live [Fab EULA](https://www.fab.com/eula) Standard License summary (2026-10-13): "Use the assets commercially or privately"; "You are not required to give credit to the publisher you acquired the Fab asset from"; "You may not: Resell or redistribute the asset for free on a standalone basis"
- Live [Unreal Engine content licence](https://www.unrealengine.com/eula/content) (2026-10-13): "you may not Distribute Licensed Content in source format to third parties except to employees, affiliates, and contractors who are utilizing the Licensed Content in good faith to develop a Project on your behalf"
- Live [Game Animation Sample docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/game-animation-sample-project-in-unreal-engine) (2026-10-13): "This project will continue to be updated and improved upon with each major engine release."

## Related

- [mixamo](mixamo.md)
- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [cmu-mocap](cmu-mocap.md)
- [lyra-starter-game](../3d/lyra-starter-game.md)

<!-- kaykit-character-animations.md -->
---
id: kaykit-character-animations
name: KayKit Character Animations
url: https://kaylousberg.itch.io/kaykit-character-animations
publisher: KayKit
category: animation
subcategories: [characters]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, glTF]
tags: [low-poly]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# KayKit Character Animations

CC0 humanoid clips for KayKit characters (also retargetable onto other humanoids). Split by Rig_Medium and Rig_Large. Mixamo alternative for stylized kits. 161 animations across general, movement, melee, ranged, sim, special, and tool sets.

## Notes

- FBX and glTF; retarget in-engine onto non-KayKit humanoids
- Special skeleton variants are for the Skeleton pack, not the default adventurers
- Author ask on other KayKit pages: do not resell unmodified copies

## Evidence

- Live itch page (2026-08-24): "Free for personal and commercial use, no attribution required."
- Same page (2026-08-24): "(CC0 Licensed)"

## Related

- [kaykit](../3d/kaykit.md)
- [kaykit-prototype-bits](../3d/kaykit-prototype-bits.md)
- [kaykit-adventurers](../characters/kaykit-adventurers.md)

<!-- meta-animated-drawings.md -->
---
id: meta-animated-drawings
name: Meta Animated Drawings
url: https://github.com/facebookresearch/AnimatedDrawings
publisher: Meta
category: animation
subcategories: [2d]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: [Python]
tags: [research, pipeline]
added: 2026-07-19
verified: 2026-11-18
status: active
maintenance: archived
---

# Meta Animated Drawings

MIT code to animate children’s-style human figure drawings (FAIR paper implementation). Useful creative/2D pipeline — **not** a drop-in 3D mocap pack. Repo archived Sep 2025 (read-only); still usable as-is.

## Notes

- Maintenance: the GitHub repository facebookresearch/AnimatedDrawings is archived (read-only), per the GitHub API on 2026-09-26; last push 2025-09-03.
- Local Python install; example configs under `examples/`
- Keep MIT copyright notice with redistributed code
- Attribution example (optional): `Animated Drawings © Meta Platforms — MIT`

## Evidence

- Live `LICENSE` (2026-07-19): “MIT License … Copyright (c) Meta Platforms, Inc. and affiliates” with use/modify/sell rights subject to notice
- Re-read [at the source](https://github.com/facebookresearch/AnimatedDrawings) (2026-11-18): unchanged, “MIT License”

## Related

- [kaykit-character-animations](kaykit-character-animations.md) — 3D clip packs
- [creature-2d-runtimes](../tools/creature-2d-runtimes.md) — 2D creature runtime

<!-- microsoft-movebox.md -->
---
id: microsoft-movebox
name: MoveBox for Microsoft Rocketbox
url: https://github.com/microsoft/MoveBox-for-Microsoft-Rocketbox
publisher: Microsoft
category: animation
subcategories: [mocap]
license: MIT
license_spdx: MIT
commercial: true
attribution_required: false
formats: []
delivery: [unity-package]
tags: [kinect]
added: 2026-07-19
verified: 2026-11-18
status: active
maintenance: archived
---

# MoveBox for Microsoft Rocketbox

MIT Unity toolbox to drive [Microsoft Rocketbox](../characters/microsoft-rocketbox.md) avatars from Kinect V2 / Azure Kinect mocap (real-time + record/playback, basic lipsync). Archived Jun 2026 — still a free Kinect→Rocketbox path when you already own that sensor stack.

## Notes

- Maintenance: the GitHub repository microsoft/MoveBox-for-Microsoft-Rocketbox is archived (read-only), per the GitHub API on 2026-09-26; last push 2024-01-29.
- Tied to Rocketbox skeleton / Unity capture studio scenes
- Not a general clip library — capture/retarget tool
- Keep MIT notice; Attribution example (optional): `MoveBox © Microsoft — MIT`

## Evidence

- Live `LICENSE` (2026-07-19): MIT License, Copyright (c) Microsoft Corporation — use/modify/sell with notice retention
- Re-read [at the source](https://github.com/microsoft/MoveBox-for-Microsoft-Rocketbox/blob/master/LICENSE) (2026-11-18): unchanged, “MIT License Copyright (c) Microsoft Corporation”

## Related

- [microsoft-rocketbox](../characters/microsoft-rocketbox.md)
- [cmu-mocap](cmu-mocap.md)

<!-- mixamo.md -->
---
id: mixamo
name: Mixamo
url: https://www.mixamo.com
license_url: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
publisher: Adobe
category: animation
subcategories: [mocap, characters]
license: custom
commercial: true
attribution_required: false
formats: [FBX]
tags: [humanoid]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# Mixamo

Adobe’s free character + animation service (Adobe ID required; no CC subscription). Royalty-free for **personal and commercial** projects including video games. Proprietary Mixamo rigs — plan retargeting to your engine skeleton. Not CC0.

## Notes

- Unavailable for Enterprise/Federated IDs and China country codes (per Adobe FAQ)
- Humanoid bipeds only for auto-rigger / animation library
- Save rigged characters locally; service keeps only the last character
- Unreal Engine: the IK Rig editor's Auto Retarget Chains tool matches bone chains by name against templates. Epic's templates name the UE4/UE5 Mannequins, MetaHumans and Stack O Bot, not Mixamo, so check the generated chains before batch-retargeting. For a third-person Unreal project, the [Game Animation Sample](game-animation-sample.md) already targets the UE5 Mannequin
- Prefer CC0 packs ([Quaternius UAL](quaternius-universal-animation-library.md), [KayKit](kaykit-character-animations.md)) when you want redistribute-friendly sources

## Evidence

- Live [Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) (checked 2026-07-19): “You can use both characters and animations royalty free for personal, commercial, and non-profit projects including: … Create video games.” Free with Adobe ID, no Creative Cloud subscription required.
- Re-read [at the source](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) (2026-11-18): unchanged, “You can use both characters and animations royalty free for personal, commercial, and non-profit projects including:”

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [cmu-mocap](cmu-mocap.md)
- [game-animation-sample](game-animation-sample.md)

<!-- mocap-online.md -->
---
id: mocap-online
name: MoCap Online (free samples)
url: https://mocaponline.com/collections/free-mocap-animations
publisher: MoCap Online
category: animation
subcategories: [mocap]
license: custom
commercial: true
attribution_required: false
formats: [FBX, BIP, Blend]
delivery: [unity-package, unreal-project]
tags: [professional, combat]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# MoCap Online (free samples)

Professional optical mocap shop with **$0 demo packs** (sampler, sword combat, UE blueprint demo). Purchases include a **Standard License** (personal + commercial, royalty-free, up to **1M end users / $1M revenue**; no AI training without AI Permit). Over-cap / client-transfer needs paid Commercial license.

## Notes

- Free collection: [free-mocap-animations](https://mocaponline.com/collections/free-mocap-animations)
- Full library is paid — this entry is for free/demo + Standard License ceiling awareness
- No AI usage under Standard without separate AI Permit
- Attribution example (optional): `Animations from MoCap Online`

## Evidence

- Live Licensing page (2026-07-19): Standard License “Use in personal & commercial projects … Up to 1M end users / $1M revenue … Royalty-free, perpetual”
- Live free collection (2026-07-19): three $0 packs for evaluation/getting started; site banner “Standard License included”
- Re-read [at the source](https://mocaponline.com/pages/licensing) (2026-11-18): unchanged, “Use in personal & commercial projects … Up to 1M end users / $1M gross revenue … Unlimited projects … Modify animations for your project … Royalty-free, perpetual”

## Related

- [mixamo](mixamo.md)
- [cmu-mocap](cmu-mocap.md)

<!-- quaternius-animated-guns-pack.md -->
---
id: quaternius-animated-guns-pack
name: Quaternius Animated Guns Pack
url: https://quaternius.com/packs/animatedguns.html
publisher: Quaternius
category: animation
subcategories: [weapons]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, OBJ, Blend]
tags: [animated, fps, low-poly]
added: 2026-10-04
verified: 2026-10-04
status: active
---

# Quaternius Animated Guns Pack

Six animated low-poly guns (P90, revolver, pistol, shotgun, sniper rifle and similar) in FBX, OBJ and Blend. Handy for FPS or shooter prototypes needing fire and reload motion on the weapon itself. Weapon-only animation, no arms or character.

## Notes

- Page lists 6 animated, textured models (June 2018)
- Pair with a first-person arms rig of your own
- Attribution example (optional): `Animations by Quaternius (CC0)`
- Quaternius published a separate Quaternius Asset License (QAL v1.0, dated 2026-08-28) that says it governs future releases and that earlier versions are not changed retroactively. This 2018-2019 pack page still shows CC0. Keep a copy of the pack page or download date with your project files.

## Evidence

- Live pack page (2026-10-04): License field shows "CC0"; page text "free to use in personal and commercial projects"
- Live Quaternius FAQ (2026-10-04): "All models are under the CC0 License."

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-animated-men-pack.md -->
---
id: quaternius-animated-men-pack
name: Quaternius Animated Men Pack
url: https://quaternius.com/packs/animatedmen.html
publisher: Quaternius
category: animation
subcategories: [characters, humanoid, rigs]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, OBJ, Blend]
tags: [animated, stylized, low-poly]
added: 2026-10-04
verified: 2026-10-04
status: active
---

# Quaternius Animated Men Pack

Four rigged male low-poly human models with many animations, in FBX, OBJ and Blend. Small, quick to drop into a prototype or to harvest clips from. Models are textured and each has its own rig.

## Notes

- Page lists 4 animated, textured models (February 2019)
- Companion to the Animated Women pack
- Attribution example (optional): `Animations by Quaternius (CC0)`
- Quaternius published a separate Quaternius Asset License (QAL v1.0, dated 2026-08-28) that says it governs future releases and that earlier versions are not changed retroactively. This 2018-2019 pack page still shows CC0. Keep a copy of the pack page or download date with your project files.

## Evidence

- Live pack page (2026-10-04): License field shows "CC0"; page text "free to use in personal and commercial projects"
- Live Quaternius FAQ (2026-10-04): "All models are under the CC0 License."

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-animated-women-pack.md -->
---
id: quaternius-animated-women-pack
name: Quaternius Animated Women Pack
url: https://quaternius.com/packs/animatedwomen.html
publisher: Quaternius
category: animation
subcategories: [characters, humanoid, rigs]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, OBJ, Blend]
tags: [animated, stylized, low-poly]
added: 2026-10-04
verified: 2026-10-04
status: active
---

# Quaternius Animated Women Pack

Four rigged female low-poly human models with many animations, in FBX, OBJ and Blend. Small, quick to drop into a prototype or to harvest clips from. Models are textured and each has its own rig.

## Notes

- Page lists 4 animated, textured models (February 2019)
- Companion to the Animated Men pack
- Attribution example (optional): `Animations by Quaternius (CC0)`
- Quaternius published a separate Quaternius Asset License (QAL v1.0, dated 2026-08-28) that says it governs future releases and that earlier versions are not changed retroactively. This 2018-2019 pack page still shows CC0. Keep a copy of the pack page or download date with your project files.

## Evidence

- Live pack page (2026-10-04): License field shows "CC0"; page text "free to use in personal and commercial projects"
- Live Quaternius FAQ (2026-10-04): "All models are under the CC0 License."

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-background-posed-humans.md -->
---
id: quaternius-background-posed-humans
name: Quaternius Background Posed Humans Pack
url: https://quaternius.com/packs/backgroundposedhumans.html
publisher: Quaternius
category: animation
subcategories: [poses, characters]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, OBJ, Blend]
tags: [background, low-poly]
added: 2026-10-04
verified: 2026-10-04
status: active
---

# Quaternius Background Posed Humans Pack

A set of 20 posed low-poly humans with 8 hairstyles in FBX, OBJ and Blend, for crowds and scene dressing. Static poses rather than motion clips, so it suits background filler more than gameplay characters.

## Notes

- Page lists 28 models (August 2018); description says 20 posed humans plus hairstyles
- Static poses; no locomotion or action clips
- Attribution example (optional): `Animations by Quaternius (CC0)`
- Quaternius published a separate Quaternius Asset License (QAL v1.0, dated 2026-08-28) that says it governs future releases and that earlier versions are not changed retroactively. This 2018-2019 pack page still shows CC0. Keep a copy of the pack page or download date with your project files.

## Evidence

- Live pack page (2026-10-04): License field shows "CC0"; page text "free to use in personal and commercial projects"
- Live Quaternius FAQ (2026-10-04): "All models are under the CC0 License."

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-ultimate-animated-character-pack.md -->
---
id: quaternius-ultimate-animated-character-pack
name: Quaternius Ultimate Animated Character Pack
url: https://quaternius.com/packs/ultimatedanimatedcharacter.html
publisher: Quaternius
category: animation
subcategories: [characters, humanoid, rigs]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, OBJ, Blend]
tags: [animated, stylized, low-poly]
added: 2026-10-04
verified: 2026-10-04
status: active
---

# Quaternius Ultimate Animated Character Pack

50+ animated low-poly characters with many baked animations, shipped as FBX, OBJ and Blend. Useful as ready-to-play animated placeholders or as source clips to retarget. Animations are per-character, not on one shared rig, so retargeting needs work.

## Notes

- Page lists 52 animated, textured models; characters carry their own skeletons
- Not a universal rig: for retarget-friendly clips prefer the Universal Animation Library
- Attribution example (optional): `Animations by Quaternius (CC0)`
- Quaternius published a separate Quaternius Asset License (QAL v1.0, dated 2026-08-28) that says it governs future releases and that earlier versions are not changed retroactively. This 2018-2019 pack page still shows CC0. Keep a copy of the pack page or download date with your project files.

## Evidence

- Live pack page (2026-10-04): License field shows "CC0"; page text "free to use in personal and commercial projects"
- Live Quaternius FAQ (2026-10-04): "All models are under the CC0 License."

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [kaykit-character-animations](kaykit-character-animations.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-universal-animation-library-2.md -->
---
id: quaternius-universal-animation-library-2
name: Quaternius Universal Animation Library 2
url: https://quaternius.com/packs/universalanimationlibrary2.html
publisher: Quaternius
category: animation
subcategories: [characters, retarget, humanoid]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, glTF, GLB, Blend]
tags: [combat, zombie]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# Quaternius Universal Animation Library 2

130+ follow-up humanoid clips (melee/armed combos, parkour, farming/fishing, zombie locomotion, etc.) on the same universal rig family as UAL 1. **CC0**; Godot/Unity/Unreal export sets.

## Notes

- Complements [UAL 1](quaternius-universal-animation-library.md) — not a duplicate pack
- Attribution example (optional): `Animations by Quaternius (CC0)`

## Evidence

- Live pack page (2026-07-19): License badge **CC0**; “130+ Animations” for Godot/Unity/Unreal
- Re-read [at the source](https://quaternius.com/packs/universalanimationlibrary2.html) (2026-11-18): unchanged, “License CC0”

## Related

- [quaternius-universal-animation-library](quaternius-universal-animation-library.md)
- [quaternius](../3d/quaternius.md)

<!-- quaternius-universal-animation-library.md -->
---
id: quaternius-universal-animation-library
name: Quaternius Universal Animation Library
url: https://quaternius.com/packs/universalanimationlibrary.html
publisher: Quaternius
category: animation
subcategories: [characters, retarget, humanoid]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [FBX, glTF, GLB, Blend]
tags: [godot, unreal-engine, locomotion]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# Quaternius Universal Animation Library

120+ humanoid clips on a universal retarget-friendly rig (locomotion, combat/gun, emotes, swim/crawl, etc.). **CC0** — tested export sets for Godot, Unity, and Unreal. Strong Mixamo alternative for stylized pipelines.

## Notes

- Free download on pack page / itch; Source `.blend` via Patreon tiers (optional)
- Pair with Quaternius base characters or other humanoids via retarget
- Attribution example (optional): `Animations by Quaternius (CC0)`

## Evidence

- Live pack page (2026-07-19): License badge links **CC0** (`creativecommons.org/publicdomain/zero/1.0/`); describes 120+ animations for UE/Godot/Unity retargeting
- Re-read [at the source](https://quaternius.com/packs/universalanimationlibrary.html) (2026-11-18): unchanged, “License CC0”

## Related

- [quaternius-universal-animation-library-2](quaternius-universal-animation-library-2.md)
- [quaternius](../3d/quaternius.md)
- [kaykit-character-animations](kaykit-character-animations.md)

<!-- rokoko-vision.md -->
---
id: rokoko-vision
name: Rokoko Vision (Create)
url: https://www.rokoko.com/products/vision
publisher: Rokoko
category: animation
subcategories: [mocap]
license: custom
commercial: true
attribution_required: false
formats: [FBX, BVH]
tags: [ai]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Rokoko Vision (Create)

Markerless video to skeleton (Vision 3.0) inside Rokoko Create, plus text-to-motion. Free Starter: about 30s Vision processing per month, FBX export; paid plans raise quotas. Generated clips are stated commercial-OK.

## Notes

- App: [create.rokoko.com](https://create.rokoko.com/) — edit/export via Rokoko Studio (HIK / Mixamo / UE skeletons)
- Free tier is quota-limited; not a substitute for large mocap libraries ([cmu-mocap](cmu-mocap.md), [accad-mocap](accad-mocap.md), [mixamo](mixamo.md))
- Site `/terms` is store ToS; commercial grant for generated motion is on the Create FAQ
- You still own/need rights to the input video you upload

## Evidence

- Live Create FAQ (2026-08-24): “Can I use the generated motion data commercially? Yes, all generated data with text-to-motion and with video-to-motion can be used commercially.”
- Live Vision page (2026-08-24): Starter $0 — “Record & export mocap”, “Export to .FBX”, “Vision AI video processing: 30s/month”.

## Related

- [mixamo](mixamo.md)
- [accad-mocap](accad-mocap.md)
- [microsoft-movebox](microsoft-movebox.md)

<!-- truebones-zoo.md -->
---
id: truebones-zoo
name: Truebones ZOO
url: https://truebones.gumroad.com/l/skZMC
license_url: https://truebones.gumroad.com/l/vlvPq
publisher: Truebones
category: animation
subcategories: [mocap, creatures]
license: custom
commercial: true
attribution_required: true
attribution_string: "Truebones"
formats: [FBX, BVH]
tags: [creature, animals]
added: 2026-08-29
verified: 2026-10-04
status: needs-review
---

# Truebones ZOO

75+ animal FBX/BVH clips with textures. Only Wave 1 source whose terms name Games for creature mocap. Gumroad list price is $99+ with occasional promo free codes. Not CC0. Not featured.

## Notes

- Product page body is JS-thin. License evidence on 2026-08-29 is the Gumroad meta description on the ToS product [vlvPq](https://truebones.gumroad.com/l/vlvPq) (page titled 2019-era "TERMS OF SERVICE AND USE RESTRICTIONS").
- ToS: royalty-free commercial use including Games. Credit Truebones. No redistributing or reselling raw FBX, BVH, or i-Motion files.
- Product blurb also markets "animated movie productions." Use the ToS Games clause, not the marketing sentence, for interactive work.
- Vendor-reputation risk. Keep `needs-review` even with a game-naming quote.
- Still open (re-checked 2026-10-04): the full ToS text is now readable in the Gumroad page data and matches the earlier meta quotes word for word (commercial use including Games, credit Truebones, no resale or redistribution of the raw .FBX, .BVH or i-Motion files; the ban names those file formats and does not mention compiled games). What stays open is which terms cover the ZOO download itself: the ToS is a separate Gumroad product, and the ZOO page says "use free code to download for FREE (if you have one) Other purchase liscense for 99+", which may mean the free-code copy and the $99+ purchase carry different licences. No licence text ships on the ZOO page beyond "A 100% ROYALTY FREE License!"
- Do not catalog the Truebones Mixamo 2400 dump. That is a Mixamo repack; see [`docs/high-risk.md`](../../docs/high-risk.md).
- Prefer [quaternius-ultimate-monsters](../characters/quaternius-ultimate-monsters.md) / [quaternius-farm-animal-pack](../characters/quaternius-farm-animal-pack.md) when you want CC0 creatures.
- Review: confirm which terms cover the ZOO download itself, and whether the free-code copy and the paid purchase carry different licences.

## Evidence

- Live Gumroad ToS meta description (2026-08-29): "royalty free and can be used for any and all purposes even commercial, This includes but is not limited to: Movies, Animations, Games"
- Same meta (2026-08-29): "Re-Distribution or ReSale of Truebones in .FBX, .BVH or i-Motion formats is strictly prohibited"
- Same meta (2026-08-29): "Please provide credit to Truebones when using Truebones."
- Product page HTML body did not expose the ToS text on 2026-08-29 (meta only).
- Live [ToS product vlvPq](https://truebones.gumroad.com/l/vlvPq), full description from the page data (2026-10-04): "TRUEBONES products are absolutely royalty free and can be used for any and all purposes even commercial, This includes but is not limited to: Movies, Animations, Games, VR, AR, Research, Education, etc..."; "However please note: Re-Distribution or ReSale of Truebones in .FBX, .BVH or i-Motion formats is strictly prohibited and protected by copyright law."; "Please provide credit to Truebones when using Truebones."
- Live [ZOO product skZMC](https://truebones.gumroad.com/l/skZMC) (2026-10-04): "note : use free code to download for FREE (if you have one) Other purchase liscense for 99+"; "CAN BE USED AS REFERENCE OR IN YOUR ANIMATED MOVIE PRODUCTIONS, includes Animals, Animations and Textures Plus A 100% ROYALTY FREE License!"; price meta 99.0 USD

## Related

- [mixamo](mixamo.md)
- [cmu-mocap](cmu-mocap.md)
- [../characters/quaternius-ultimate-monsters](../characters/quaternius-ultimate-monsters.md)
- [../characters/quaternius-farm-animal-pack](../characters/quaternius-farm-animal-pack.md)
