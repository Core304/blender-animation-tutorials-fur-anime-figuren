# Katalog: environment

<!-- ahn-netherlands.md -->
---
id: ahn-netherlands
name: Actueel Hoogtebestand Nederland (AHN)
url: https://www.ahn.nl/dataroom
category: environment
subcategories: [heightmaps, dem]
license: unknown
commercial: unknown
attribution_required: false
formats: [GeoTIFF, LAZ]
tags: [terrain, lidar, netherlands, point-cloud]
publisher: AHN
added: 2026-10-04
verified: 2026-12-07
status: needs-review
---

# Actueel Hoogtebestand Nederland (AHN)

Dutch national height map built from airborne lidar, with raster grids (0.5 m and 5 m) and point clouds, downloadable per map sheet through PDOK. Excellent for flat polder and urban terrain. Marked needs-review: the old AHN open-data page said the data is free to use "without restrictions" but names no licence instrument this session, so the exact licence is unconfirmed.

## Notes

- The open-data page moved: `www.ahn.nl/open-data` answered 404 on 2026-12-07, and the downloads now sit on the Dataroom page. It names AHN1 to AHN3 as open data since 2014 and says later versions were released as open data too; AHN2 to AHN6 are listed with their download services.
- Subunits are the map sheets for the 0.5 m raster and the point clouds; units are used for the 5 m raster. Sheet layout files are on the page.
- Format names (GeoTIFF raster, LAZ point cloud) are from general knowledge of the PDOK downloads, not from the page; confirm on download.
- Before moving to active, find a licence statement (for example a CC0 or public domain mark) on a PDOK or Nationaal Georegister record and quote it.
- The licence page `www.ahn.nl/licentie` returned 404 this session.
- Review: find and quote a licence instrument, such as a CC0 or public domain mark, on a PDOK or Nationaal Georegister record.

## Evidence

- AHN open data page (2026-10-04), in Dutch: "De datasets van het AHN1, AHN2 en AHN3 zijn beschikbaar als Open Data."
- Same page (2026-10-04): "door iedereen gratis en zonder beperkingen te gebruiken is" (free for anyone to use without restrictions). That page now answers 404.
- Live Dataroom page (2026-12-07), in Dutch: "Sinds 2014 zijn de datasets AHN1, AHN2 en AHN3 vrij beschikbaar als open data. Ook de daarop volgende versies zijn kort na de verspreiding onder de deelnemers als open data vrijgegeven."
- No licence name located on either page; status is needs-review for that reason.

## Related

- [copernicus-dem-glo30](copernicus-dem-glo30.md)
- [nls-finland-elevation-model](nls-finland-elevation-model.md)
- [openstreetmap](openstreetmap.md)

<!-- city-sample.md -->
---
id: city-sample
name: City Sample
url: https://www.fab.com/listings/4898e707-7855-404b-af0e-a505ee690e68
license_url: https://www.fab.com/eula
category: environment
subcategories: [sample-projects, buildings]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [unreal-project]
limits: "May not be redistributed in source form or committed to a public repository"
tags: [unreal-engine, city, realistic, nanite, vehicles]
publisher: Epic Games
ue_versions: "5.0-5.8"
added: 2026-10-13
verified: 2026-10-13
status: needs-review
---

# City Sample

Epic's free sample project showing how the city from The Matrix Awakens: An Unreal Engine 5 Experience was built: a full city with buildings, drivable vehicles and MetaHuman-based crowds, demonstrating World Partition, Nanite, Lumen, Chaos, Mass AI, Niagara, MetaSounds and Temporal Super Resolution. Delivered as an Unreal project through Fab. Three extracted packs (Buildings, Vehicles, Crowds) are also on Fab separately and are marked UE-only.

## Notes

- Contents: the full city project; from 5.8 it is built in-engine with the PCG framework and includes the CitySamplePCG plugin with building primitives and examples for building cities through the Unreal MCP server
- Sub-packs: [City Sample Buildings](https://www.fab.com/listings/008fe959-5511-428e-93bd-f99b1179f6d5) (over 2,000 modular modules, UE 5.0 – 5.4), [City Sample Vehicles](https://www.fab.com/listings/2909157b-ddfa-4cef-a925-69dc2467021f) (13 drivable vehicles, UE 5.0 – 5.3) and [City Sample Crowds](https://www.fab.com/listings/903037e9-e1ac-4f41-96e8-1683c6fa7ad4) (MetaHuman-adapted crowd characters and wardrobe, UE 5.0 – 5.3). Use them when you need only part of the city
- UE versions: the main listing's "Unreal Engine versions" field read 5.0 – 5.8 on 2026-10-13 (last update August 27, 2026); the sub-packs stop at 5.3 or 5.4 as listed above
- Licence: all four listings use the Fab Standard License, free on both tiers. The three sub-pack descriptions state "UE-Only Content - Licensed for Use Only with Unreal Engine-based Products"; the main City Sample description does not. Since the sub-packs are extracted from the same project, treat the whole city as Unreal-only until Epic says otherwise. `engine_lock` is omitted only because the main listing does not carry the line; kept at needs-review for that open question
- Redistribution: this is Epic content and may not be redistributed in source form or committed to a public repository. Epic's content licence says you "may not Distribute Licensed Content in source format to third parties except to employees, affiliates, and contractors who are utilizing the Licensed Content in good faith to develop a Project on your behalf"
- Gotchas: the full project is a very large download and is built for high-end hardware; grab a sub-pack instead if you only need buildings, cars or crowd characters. The sub-packs have not been updated past UE 5.3 or 5.4, so check they open in your engine version before relying on them
- Review: confirm whether the main City Sample project is UE-only like its three sub-packs, whose listings carry the UE-Only line.

## Evidence

- Live [Fab listing](https://www.fab.com/listings/4898e707-7855-404b-af0e-a505ee690e68) (2026-10-13): "License terms" "Standard License"; both Personal and Professional tiers priced at 0 USD; "Unreal Engine versions" "5.0 – 5.8"; no "UE-Only Content" line in the description
- Same listing description (2026-10-13): "It consists of a city, complete with buildings, vehicles, and crowds of MetaHuman characters."; "With 5.8, we added our building primitives and examples that allow LLMs to build cities using the Unreal MCP server."
- Live City Sample Buildings, Vehicles and Crowds listings (2026-10-13): each description ends "UE-Only Content - Licensed for Use Only with Unreal Engine-based Products"; each lists "License terms" "Standard License"
- Live [Fab EULA](https://www.fab.com/eula) Standard License summary (2026-10-13): "Use the assets commercially or privately"; "You are not required to give credit to the publisher you acquired the Fab asset from"
- Live [Unreal Engine content licence](https://www.unrealengine.com/eula/content) (2026-10-13): "you may not Distribute Licensed Content in source format to third parties except to employees, affiliates, and contractors who are utilizing the Licensed Content in good faith to develop a Project on your behalf"

## Related

- [quaternius-downtown-city-megakit](../3d/quaternius-downtown-city-megakit.md)
- [kenney-city-kit-commercial](../3d/kenney-city-kit-commercial.md)
- [3dmodelscc0-city](../3d/3dmodelscc0-city.md)
- [lyra-starter-game](../3d/lyra-starter-game.md)

<!-- copernicus-dem-glo30.md -->
---
id: copernicus-dem-glo30
name: Copernicus DEM GLO-30
url: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
publisher: Copernicus
category: environment
subcategories: [heightmaps, dem]
license: custom
commercial: true
attribution_required: true
attribution_string: "© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved."
formats: [GeoTIFF, COG, DTED]
tags: [terrain, government]
added: 2026-07-19
verified: 2026-08-25
status: active
---

# Copernicus DEM GLO-30

Radar DSM ~30 m (TanDEM-X / WorldDEM lineage) via CDSE. **Full, Free & Open** licence for WorldDEM-30: free reproduction, distribution, public communication, and adaptation worldwide. Prefer over FABDEM (NC — high-risk).

## Notes

- Required credit when distributing / showing publicly: `© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.`
- Adapted data: prefix with `produced using Copernicus WorldDEM-30 …`
- GLO-90 has a parallel Free & Open licence; EEA-10 / WorldDEM-10 stay restricted.
- COP-DEM **view service** needs CCM user registration from **28 Jul 2026** — download/API paths still require CDSE account + CCM licence acceptance.
- Do not imply EU/ESA/Airbus endorsement.

## Evidence

- CDSE COP-DEM page (2026-08-25): "The GLO-30 and GLO-90 datasets are available worldwide with a free license."
- Same page (2026-08-25): "© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved"
- Live ESA CCM licence PDF (Issue 21/02/2025; not re-downloaded 2026-08-25): “Full, Free & Open Licence for the use of the Copernicus WorldDEM-30” — Art. 4 rights (a–d) reproduction/distribution/public communication/adaptation; Art. 5 free of charge; Art. 3 worldwide. Parked: PDF bytes were not fetched on 2026-08-25.

## Related

- [nasadem](nasadem.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)
- [gebco](gebco.md)

<!-- electric-dreams-environment.md -->
---
id: electric-dreams-environment
name: Electric Dreams Env
url: https://www.fab.com/listings/d79688f5-29be-4fb2-a650-2d4a813f5306
license_url: https://www.fab.com/eula
category: environment
subcategories: [sample-projects]
license: custom
commercial: true
attribution_required: false
formats: []
delivery: [unreal-project]
tags: [unreal-engine, nanite, photogrammetry, foliage, procedural]
publisher: Epic Games
engine_lock: unreal
ue_versions: "5.2-5.8"
added: 2026-10-13
verified: 2026-10-13
status: active
---

# Electric Dreams Env

Epic's free sample project from the Electric Dreams demo shown at GDC 2023 alongside Unreal Engine 5.2. It is a jungle environment built from a handful of Quixel Megascans assets and populated with the Procedural Content Generation framework (PCG), plus a Substrate opal shader ball and examples of Lumen, Nanite and Soundscape. The project ships seven levels, from the full environment to small PCG examples (close range, spline, large assembly, ditch assembly, forest). It is a study project for PCG and UE5 rendering, not a drop-in asset kit, and it is locked to Unreal Engine.

## Notes

- The listing carries the line "UE-Only Content - Licensed for Use Only with Unreal Engine-based Products" while its Details panel says "Standard License". The Fab Standard License summary says usage "is not limited to Unreal Engine", so the listing-level UE-Only designation is the narrower term and is the one recorded here (`engine_lock: unreal`)
- The Epic Content License defines UE-Only Content as content "only permitted for use in conjunction with Unreal Engine and Unreal Engine-based products as designated by Epic, such as Twinmotion"
- No redistribution: the Fab EULA summary says you may not "Resell or redistribute the asset for free on a standalone basis or allow others to do the same". Do not commit the project or its assets in source form to a public repository; share only with collaborators on your project
- PCG and Substrate were Experimental when the sample shipped, and the listing still says they "are not recommended for use on live projects"
- Heavy: the listing's suggested minimum spec is an 8-core Intel i9 and an NVIDIA RTX 2080 with 8 GB VRAM
- Delivered as a complete project, Windows and Mac targets

## Evidence

- Live [Fab listing](https://www.fab.com/listings/d79688f5-29be-4fb2-a650-2d4a813f5306) (2026-10-13): "UE-Only Content - Licensed for Use Only with Unreal Engine-based Products"; Details: "License terms Standard License"; price "Free"; seller "Epic Games"
- Same page (2026-10-13): "Unreal Engine versions 5.2 – 5.8"; "Distribution method Complete project"; "This sample includes seven levels to better explore and understand the PCG tools."
- Same page (2026-10-13): "The demo, entitled Electric Dreams, showed off the Procedural Content Generation framework (PCG), as well as a new material authoring system called Substrate"
- Live [Fab EULA](https://www.fab.com/eula) Standard License summary (2026-10-13): "Use the assets commercially or privately"; "You may not: Resell or redistribute the asset for free on a standalone basis or allow others to do the same"; "You are not required to give credit to the publisher you acquired the Fab asset from"
- Live [Epic Content License](https://www.unrealengine.com/eula/content) (2026-10-13): "“UE-Only Content” means Licensed Content that is designated as only permitted for use in conjunction with Unreal Engine and Unreal Engine-based products as designated by Epic, such as Twinmotion."

## Related

- [game-animation-sample](../animation/game-animation-sample.md)
- [megascans-starter-content](../3d/megascans-starter-content.md)
- [fab-megascans-standard](../3d/fab-megascans-standard.md)
- [poly-haven](poly-haven.md)

<!-- esa-worldcover.md -->
---
id: esa-worldcover
name: ESA WorldCover
url: https://esa-worldcover.org/en/data-access
publisher: ESA
category: environment
subcategories: [geodata, landcover]
license: CC-BY-4.0
license_spdx: CC-BY-4.0
commercial: true
attribution_required: true
attribution_string: "Contains modified Copernicus Sentinel data / ESA WorldCover. Suggested format; CC-BY-4.0 requires a credits-screen source link."
formats: [GeoTIFF]
tags: [sentinel]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# ESA WorldCover

10 m global land-cover maps (2020/2021) + annual Sentinel composites. Good for biome masks, foliage density, and procedural biome painting — not a heightmap.

## Notes

- Free via Terrascope / AWS Open Data. Attribute per CC-BY-4.0 and cite the dataset/paper as on the data-access page.
- 2020 vs 2021 use different algorithm versions — don’t treat year-to-year diffs as pure real change.

## Evidence

- Live data-access License (2026-08-24): “provided free of charge, without restriction of use… Creative Commons Attribution 4.0 International License.”

## Related

- [nasadem](nasadem.md)
- [natural-earth](natural-earth.md)

<!-- etopo-2022.md -->
---
id: etopo-2022
name: ETOPO 2022 (NOAA)
url: https://www.ncei.noaa.gov/products/etopo-global-relief-model
publisher: NOAA
category: environment
subcategories: [heightmaps, dem, bathymetry]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [GeoTIFF, netCDF]
tags: [15-arc-second]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# ETOPO 2022 (NOAA)

NOAA global relief model integrating topo + bathy (15″ / 30″ / 60″; ice-surface and bedrock). Handy single grid for planet views and tsunami-style water sims. **Not for navigation.**

## Notes

- Cite DOI `10.25921/fd45-gt74` when practical.
- Overlaps [gebco](gebco.md) for oceans; pick one pipeline and stick to it.

## Evidence

- NCEI metadata Constraints (2026-08-24): “produced by NOAA and are not subject to copyright protection in the United States. NOAA waives … rights … through Creative Commons Zero 1.0” (SPDX CC0-1.0).

## Related

- [gebco](gebco.md)
- [nasadem](nasadem.md)

<!-- gebco.md -->
---
id: gebco
name: GEBCO Grid
url: https://www.gebco.net/data-products/gridded-bathymetry-data
license_url: https://www.gebco.net/data-products/gridded-bathymetry/terms-of-use
publisher: GEBCO
category: environment
subcategories: [heightmaps, dem, bathymetry]
license: public-domain
commercial: true
attribution_required: true
attribution_string: "GEBCO Compilation Group. Users must acknowledge the source of The GEBCO Grid."
formats: [netCDF, GeoTIFF, ASCII]
tags: [ocean, terrain, 15-arc-second]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# GEBCO Grid

Global ocean + land terrain model (~15″). Best free bathymetry source for undersea levels, coastal games, and planet-scale heightmaps. **Not for navigation.**

## Notes

- Current release: GEBCO_2026 (tiles / global / OPeNDAP).
- Must attribute GEBCO; must not imply IHO/IOC endorsement.
- Related land DEMs: [nasadem](nasadem.md), [etopo-2022](etopo-2022.md), [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md).

## Evidence

- Live [Terms of use](https://www.gebco.net/data-products/gridded-bathymetry/terms-of-use) (2026-08-24): “The GEBCO Grid is placed in the public domain and may be used free of charge… Commercially exploit The GEBCO Grid… Users must: Acknowledge the source…”

## Related

- [etopo-2022](etopo-2022.md)
- [nasadem](nasadem.md)

<!-- jaxa-alos-aw3d30.md -->
---
id: jaxa-alos-aw3d30
name: JAXA ALOS World 3D (AW3D30)
url: https://www.eorc.jaxa.jp/ALOS/en/dataset/aw3d30/aw3d30_e.htm
license_url: https://earth.jaxa.jp/en/data/policy/
publisher: JAXA
category: environment
subcategories: [heightmaps, dem]
license: custom
commercial: true
attribution_required: true
attribution_string: "Credit: AW3D30 (JAXA)"
formats: [GeoTIFF]
tags: [terrain, government]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# JAXA ALOS World 3D (AW3D30)

Global ~30 m DSM from ALOS/PRISM. Free for commercial and non-commercial use under JAXA research-data terms — **© JAXA credit required**; **notify JAXA in advance for commercial use**. Optical DEM — cloud/snow voids possible. Complements USGS / Copernicus.

## Notes

- Download requires free AW3D30 account
- Credit examples: `Credit: AW3D30 (JAXA)` / `Provided by AW3D30 (Japan Aerospace Exploration Agency)`
- Commercial projects: follow §2.3 advance notification in Terms of Use of Research Data

## Evidence

- Live AW3D30 page (2026-07-19): “Any of the commercial and non-commercial purposes can be used free of charge under the conditions of the Terms of Use”
- Live [Terms of Use of Research Data](https://earth.jaxa.jp/en/data/policy/) (2026-07-19): use/modify/distribute without fee if credit JAXA; “The user can use the Research Data for commercial purposes without a fee; however, the user needs to notify JAXA thereof in advance.”
- Re-read [at the source](https://earth.jaxa.jp/en/data/policy/) (2026-11-18): unchanged, “The user can use the Research Data for commercial purposes without a fee; however, the user needs to notify JAXA thereof in advance”

## Related

- [copernicus-dem-glo30](copernicus-dem-glo30.md)
- [usgs-earth-explorer](usgs-earth-explorer.md)

<!-- ms-building-footprints.md -->
---
id: ms-building-footprints
name: Microsoft Global Building Footprints
url: https://github.com/microsoft/GlobalMLBuildingFootprints
license_url: https://cdla.dev/permissive-2-0/
publisher: Microsoft
category: environment
subcategories: [geodata, buildings]
license: CDLA-Permissive-2.0
license_spdx: CDLA-Permissive-2.0
commercial: true
attribution_required: false
formats: [GeoJSON, CSV]
tags: [city]
added: 2026-07-19
verified: 2026-09-26
status: active
---

# Microsoft Global Building Footprints

~1.4B ML-detected building footprints (many with height estimates) from Bing Maps imagery. Useful for city kits, proxy LOD0 buildings, and OSM gap-fill — not as a ToS-safe Google/Bing mesh scrape.

## Notes

- Redistributing the **Data** requires including CDLA Permissive 2.0 text. Derived “Results” (e.g. analysis outputs) are unrestricted under the license.
- Imagery sources vary by region; treat footprints as approximate.
- Keep the CDLA Permissive 2.0 text with any copy of the Data you share (section 2.1); no on-screen credit is required, and neither the licence nor the repository README asks for one.

## Evidence

- Repo `LICENSE` (2026-08-24): “licensed by Microsoft under CLDA Permissive 2.0” (CDLA Permissive 2.0).
- README (2026-08-24): “freely available for download and use under CDLA Permissive 2.0.”
- Live CDLA Permissive 2.0: use/modify/share Data; no restriction on Results.
- Live [CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/) (2026-09-26): "A Data Recipient may share Data, with or without modifications, so long as the Data Recipient makes available the text of this agreement with the shared Data."
- Same page, section 3.1 (2026-09-26): "This agreement does not impose any restriction or obligations with respect to the use, modification, or sharing of Results."
- Live README, License section (2026-09-26): "This data is licensed by Microsoft under the CDLA Permissive 2.0." No credit or citation request elsewhere in the README

## Related

- [openstreetmap](openstreetmap.md)
- [osm2world](../tools/osm2world.md)

<!-- nasa-deep-star-maps.md -->
---
id: nasa-deep-star-maps
name: NASA Deep Star Maps 2020
url: https://svs.gsfc.nasa.gov/4851/
category: environment
subcategories: [hdri, skybox]
license: custom
commercial: unknown
attribution_required: true
attribution_string: "NASA/Goddard Space Flight Center Scientific Visualization Studio. Gaia DR2: ESA/Gaia/DPAC."
formats: [EXR, TIFF]
tags: [space, milky-way]
publisher: NASA
added: 2026-10-04
verified: 2026-10-04
status: needs-review
---

# NASA Deep Star Maps 2020

Full-sky star map built from 1.7 billion stars (Hipparcos-2, Tycho-2, Gaia DR2), supplied as linear half-float OpenEXR in plate carree projection from 4k up to 64k wide. A strong source for a space skybox. Marked needs-review: the page states credits but no licence of its own, and the data blends NASA output with ESA Gaia data and Sky and Telescope constellation figures.

## Notes

- Celestial (ICRF/J2000 RA and Dec) and galactic mappings are both offered; celestial is better for 3D, per the page. Boundary, figure and grid overlays are grayscale TIFF.
- Equirectangular, so it maps straight onto a sphere or skybox cube in most engines. Distortion near the poles is a projection effect, not galaxies.
- The 64k EXR is 3.8 GB; the 4k is 34 MB. Convert to a compressed cubemap for shipping.
- The page's credit line asks for NASA/Goddard SVS and for Gaia DR2: ESA/Gaia/DPAC. Constellation figures are credited to IAU / Alan MacRobert of Sky and Telescope; omit those overlays if you cannot clear them.
- NASA's media guidelines say NASA should be acknowledged and that content must not imply endorsement. See also [nasa-3d-resources](../3d/nasa-3d-resources.md).
- Review: confirm the licence for the star map, since the page states credits but no licence and blends NASA, ESA Gaia and Sky and Telescope material.

## Evidence

- SVS page (2026-10-04): "Please give credit for this item to: NASA/Goddard Space Flight Center Scientific Visualization Studio."
- Same page (2026-10-04): "Gaia DR2: ESA/Gaia/DPAC"
- NASA media guidelines (2026-10-04): "NASA should be acknowledged as the source of the material."
- Same guidelines: "may be used without needing explicit permission" when used factually without implying endorsement. The SVS page has no per-item licence statement, so commercial status is unconfirmed here.

## Related

- [nasa-3d-resources](../3d/nasa-3d-resources.md)
- [poly-haven](poly-haven.md)
- [open-hdri](open-hdri.md)

<!-- nasadem.md -->
---
id: nasadem
name: NASADEM (LP DAAC)
url: https://www.earthdata.nasa.gov/data/catalog/lpcloud-nasadem-hgt-001
publisher: NASA
category: environment
subcategories: [heightmaps, dem]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [HGT, GeoTIFF]
tags: [srtm]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# NASADEM (LP DAAC)

~30 m global land DEM reprocessed from SRTM (+ ASTER/AW3D30 void fills). Strong default heightmap for continents when you want clearer voids than raw SRTM. Free Earthdata login for download.

## Notes

- Coverage roughly 60°N–56°S land. Citation strongly urged even though CC0.
- Prefer over scraping Google/Bing elevation — see [`docs/high-risk.md`](../../docs/high-risk.md).
- Entry `url` moved to the Earthdata catalog on 2026-09-22 after a link check; the LP DAAC product page redirects there. Domain move only, no license re-check that day.

## Evidence

- LP DAAC product page (2026-08-24): “openly shared, without restriction” per EOSDIS Data Use Guidance.
- Live EOSDIS guidance (2026-08-24): NASA-led mission data unmarked by a license are **CC0**; acknowledge NASA as source.

## Related

- [usgs-earth-explorer](usgs-earth-explorer.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)
- [copernicus-dem-glo30](copernicus-dem-glo30.md)

<!-- natural-earth.md -->
---
id: natural-earth
name: Natural Earth
url: https://www.naturalearthdata.com/
publisher: Natural Earth
category: environment
subcategories: [geodata, maps]
license: public-domain
commercial: true
attribution_required: false
formats: [shapefile, GeoTIFF]
tags: [vector, raster]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# Natural Earth

Public-domain vector + raster map data at 1:10m / 1:50m / 1:110m (coastlines, admin, physical). Ideal for stylized world maps, UI globes, and low-detail terrain masks — not high-res heightfields.

## Notes

- Credit optional (“Made with Natural Earth”) — not required.
- Pair with [openstreetmap](openstreetmap.md) / [osm2world](../tools/osm2world.md) when you need street-level detail.

## Evidence

- Live Terms of Use (2026-08-24): “All versions of Natural Earth raster + vector map data … are in the public domain… including … commercial purposes. No permission is needed… Crediting the authors is unnecessary.”

## Related

- [openstreetmap](openstreetmap.md)
- [gebco](gebco.md)

<!-- nls-finland-elevation-model.md -->
---
id: nls-finland-elevation-model
name: National Land Survey of Finland Elevation Model 2 m
url: https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/elevation-model-2-m
category: environment
subcategories: [heightmaps, dem]
license: CC-BY-4.0
license_spdx: CC-BY-4.0
commercial: true
attribution_required: true
attribution_string: "Contains data from the National Land Survey of Finland Elevation Model 2 m {MM/YYYY}"
formats: [GeoTIFF, ASCII]
tags: [terrain, government, lidar-derived]
publisher: National Land Survey of Finland
added: 2026-10-04
verified: 2026-10-04
status: active
---

# National Land Survey of Finland Elevation Model 2 m

Finnish national 2 m elevation grid from the National Land Survey (Maanmittauslaitos), released as open data under CC BY 4.0. Good for realistic northern lake, forest and fell terrain at a resolution far above the global 30 m DEMs. Coverage is Finland only, and the attribution must name the dataset and its delivery date.

## Notes

- The publisher's required wording: name the Licensor (the National Land Survey of Finland), the dataset, and the time the dataset was delivered. The publisher's own example reads "contains data from the National Land Survey of Finland Topographic Database 06/2014"; the `attribution_string` above adapts that pattern to this dataset, so replace MM/YYYY with your delivery date.
- The product page lists distribution as Ascii grid and GeoTiff, via MapSite and the file download service (OGC API Processes, Finnish-language interface).
- The same licence covers the NLS's other open datasets (for example the Topographic Database), which are not catalogued separately here.
- A heightmap baked from the DEM is a derived work and keeps the CC BY 4.0 credit.
- The older open data licence version 1.0 (valid 1.5.2012 to 15.1.2015) is listed as superseded; the terms in force at the time of acquisition apply to old downloads.

## Evidence

- Product page (2026-10-04): "Attribution 4.0 International (CC BY 4.0)" under "Conditions applying to access and use".
- Same page (2026-10-04): "Mention the name of the Licensor (the National Land Survey of Finland), the name of the dataset(s) and the time"
- Licence page (2026-10-04): "Open data by National Land Survey of Finland is licensed under a Creative Commons Attribution 4.0 International License."
- CC BY 4.0 permits commercial use; the pages quoted do not add a non-commercial restriction.

## Related

- [copernicus-dem-glo30](copernicus-dem-glo30.md)
- [swisstopo-swissalti3d](swisstopo-swissalti3d.md)
- [nasadem](nasadem.md)

<!-- open-hdri.md -->
---
id: open-hdri
name: Open HDRI
url: https://openhdri.org
publisher: Grzegorz Wronkowski
category: environment
subcategories: [hdri]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [EXR]
tags: [exr]
added: 2026-08-29
verified: 2026-08-29
status: active
---

# Open HDRI

Second CC0 HDRI publisher besides Poly Haven. Real-world captured unclipped linear 32-bit EXRs (library claims up to 29K). Author Grzegorz Wronkowski also runs HDRMaps; this catalog uses the Open HDRI CC0 grant, not a second "independent" HDRI house.

## Notes

- Homepage grant covers the library as CC0. Confirm the badge on a given EXR if a listing ever diverges.
- No account, no ads. Hosting is Patreon/Ko-fi funded.
- HDRMaps freebies are the same photographer. Do not add a sibling HDRMaps entry for the same grant.
- Pair with [poly-haven](poly-haven.md) when you want a second CC0 IBL vendor.

## Evidence

- Live homepage (2026-08-29): "released as CC0 for unrestricted use"
- Same page og:description (2026-08-29): "completely free for personal and commercial use"

## Related

- [poly-haven](poly-haven.md)
- [nasa-3d-resources](../3d/nasa-3d-resources.md)
- [../3d/ambientcg](../3d/ambientcg.md)

<!-- openstreetmap.md -->
---
id: openstreetmap
name: OpenStreetMap
url: https://www.openstreetmap.org
license_url: https://www.openstreetmap.org/copyright
publisher: OpenStreetMap contributors
category: environment
subcategories: [geodata, maps]
license: ODbL
license_spdx: ODbL-1.0
commercial: true
attribution_required: true
attribution_string: "© OpenStreetMap contributors"
formats: [OSM, PBF]
tags: [geo]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# OpenStreetMap

Global geodata under **ODbL**. Compiled games are usually “Produced Works” (binary not copylefted); redistributing a modified database can trigger share-alike. Credit OSM contributors. Related converter: [OSM2World](../tools/osm2world.md).

## Notes

- Required: attribution notice + make clear data is under ODbL ([copyright](https://www.openstreetmap.org/copyright))
- Attribution example: `© OpenStreetMap contributors (ODbL)`
- See OSMF attribution guidelines for maps vs static embeds

## Evidence

- Live [Copyright and License](https://www.openstreetmap.org/copyright) (2026-07-19): “OpenStreetMap is open data, licensed under the Open Data Commons Open Database License (ODbL) … free to copy, distribute, transmit and adapt … as long as you credit OpenStreetMap and its contributors.”
- Re-read [at the source](https://www.openstreetmap.org/copyright) (2026-11-18): unchanged, “OpenStreetMap is open data, licensed under the Open Data Commons Open Database License (ODbL)”

## Related

- [osm2world](../tools/osm2world.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)

<!-- opentopography.md -->
---
id: opentopography
name: OpenTopography
url: https://opentopography.org
category: environment
subcategories: [heightmaps, dem, lidar]
license: varies
commercial: varies
attribution_required: true
formats: [GeoTIFF, LAS, LAZ]
tags: [terrain]
attribution_string: "Cite the dataset landing page plus OpenTopography (see opentopography.org/citations)"
added: 2026-08-24
verified: 2026-08-24
status: active
---

# OpenTopography

NSF-backed portal for lidar point clouds and DEMs (US, global SRTM-class, country-wide 1 m sets). This is the *access* layer, not one license. Citations page: hosted data are "free of all copyright restrictions" and available for commercial use, **and** some datasets carry a named open license such as CC BY 4.0. You must cite the dataset. Read the landing page for the tile you actually pull. Do not treat the portal sentence as CC0 for every job.

## Notes

- Policy: [opentopography.org/citations](https://www.opentopography.org/citations)
- Account/API keys are normal. Point Elevation API exists; still inherits the source DEM's terms
- Country-wide 1 m DEMs added in 2026 news are not automatically the same grant as USGS PD tiles. Open the dataset page
- GIS first: reproject, downsample, then heightmap. Raw LAS is not a Godot terrain
- Checklist: license policy in HTML, commercial allowed at portal level, citation required, not a marketplace, NSF/university, not blocklisted, no rights claimed, per-dataset licenses called out

## Evidence

- Live Citations (2026-08-24): "fully and freely available for both non-commercial and commercial uses"
- Same page (2026-08-24): "Certain datasets may have open data licenses (e.g., Creative Common CC BY 4.0)"
- Same page (2026-08-24): "you must cite the use of OpenTopography data"

## Related

- [usgs-earth-explorer](usgs-earth-explorer.md)
- [copernicus-dem-glo30](copernicus-dem-glo30.md)
- [nasadem](nasadem.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)
- [etopo-2022](etopo-2022.md)

<!-- overture-maps.md -->
---
id: overture-maps
name: Overture Maps
url: https://docs.overturemaps.org/attribution/
category: environment
subcategories: [geodata]
license: varies
commercial: unknown
attribution_required: true
attribution_string: "© OpenStreetMap contributors, Overture Maps Foundation"
formats: [GeoJSON]
tags: [buildings, roads]
publisher: Overture Maps Foundation
added: 2026-10-04
verified: 2026-10-04
status: per-item
---

# Overture Maps

Open map dataset (buildings, roads, places, administrative divisions, base land and water, addresses) conflated from many sources. It is convenient for generating city layouts, but there is no single licence: each theme carries the licences of its sources, and several themes include ODbL (share-alike) OpenStreetMap data. Marked per-item because the licence depends on which theme and region you pull.

## Notes

- Per the attribution page, the Buildings, Base, Divisions and Transportation themes each list "License for theme: ODbL" with OpenStreetMap as a source; Places lists CDLA Permissive 2.0, Apache 2.0 and CC0 sources; many Buildings, Divisions and address sources are CC BY 4.0.
- ODbL share-alike applies if you ship a derived database, not to a game that only uses baked meshes; see [docs/geodata.md](../../docs/geodata.md) and [openstreetmap](openstreetmap.md). Verify each source you rely on rather than treating the whole dataset as permissive.
- Credit line used by the publisher where OSM-derived data is shown: "© OpenStreetMap contributors, Overture Maps Foundation". Other sources add their own credit lines, listed on the attribution page.
- The getting-data docs show a Python CLI that exports by bounding box to GeoJSON, and DuckDB queries over the cloud-hosted GeoParquet files.
- Some sources need non-standard terms (for example Australian G-NAF addresses under an end user licence agreement).
- Per item: check the licence of each theme and source you pull on the attribution page (ODbL, CDLA Permissive 2.0, Apache 2.0, CC0, CC BY 4.0) and carry each source's credit line.

## Evidence

- Attribution page (2026-10-04): "Some of the data sources we use in Overture datasets require their own attribution"
- Same page (2026-10-04): Buildings, Base, Divisions and Transportation each state "License for theme: ODbL".
- Same page (2026-10-04): Places sources "Available under CDLA Permissive 2.0".
- No single blanket commercial grant is stated; status is per-item for that reason.

## Related

- [openstreetmap](openstreetmap.md)
- [ms-building-footprints](ms-building-footprints.md)
- [esa-worldcover](esa-worldcover.md)

<!-- poly-haven.md -->
---
id: poly-haven
name: Poly Haven
url: https://polyhaven.com
publisher: Poly Haven
category: environment
subcategories: [hdri]
license: CC0
license_spdx: CC0-1.0
commercial: true
attribution_required: false
formats: [EXR, HDR, PNG, glTF, FBX]
tags: [pbr, concrete, metal, brick, models]
added: 2026-07-19
verified: 2026-11-18
status: active
---

# Poly Haven

Photometrically oriented **CC0** HDRIs (up to 8K), seamless PBR textures, and environment models. Top safe pick for IBL/sky lighting versus unmoderated aggregators.

## Notes

- Primary license page: [polyhaven.com/license](https://polyhaven.com/license)
- Textures: albedo, normal, roughness, AO, height — confirm channels per asset
- HDRIs are the lighting probe; materials alone are not IBL
- Credit appreciated but not required
- Attribution example (optional): `HDRI from Poly Haven (CC0)`

## Evidence

- Live License page (2026-07-19): “Our assets are all licensed as CC0 … You can use our assets for any purpose, including commercial work. You do not need to give credit … You can redistribute them.”
- Re-read [at the source](https://polyhaven.com/license) (2026-11-18): unchanged, “Our assets are all licensed as CC0”

## Related

- [ambientcg](../3d/ambientcg.md) — CC0 PBR materials
- [open-hdri](open-hdri.md)
- [nasa-3d-resources](../3d/nasa-3d-resources.md)

<!-- swisstopo-swissalti3d.md -->
---
id: swisstopo-swissalti3d
name: swisstopo swissALTI3D
url: https://www.swisstopo.admin.ch/en/height-model-swissalti3d
category: environment
subcategories: [heightmaps, dem]
license: custom
commercial: true
attribution_required: true
attribution_string: "Federal Office of Topography swisstopo"
formats: [COG, GeoTIFF, ASCII]
tags: [terrain, government]
publisher: swisstopo
added: 2026-10-04
verified: 2026-10-04
status: active
---

# swisstopo swissALTI3D

High-precision bare-earth terrain model of Switzerland at 0.5 m or 2 m grid spacing, delivered in 1 km tiles. Alpine relief at this detail is rare in free data. It falls under swisstopo's open government data (OGD) terms, which allow commercial use but require a source reference.

## Notes

- The OGD terms list the accepted source references in German, French, Italian and English (for example "Federal Office of Topography swisstopo" or "©swisstopo"); use one of them. Some products, including swissALTI Regio and swissEO, require different wording, so check each product's own documentation.
- Data is a surface without vegetation and buildings. The 0.5 m grid is oversampled where the source density is too low.
- Formats per the product page: Cloud Optimized GeoTIFF (LZW) and ASCII X,Y,Z; ESRI ASCII GRID on request. A 2 m tile is about 1 MB, a 0.5 m tile about 26 MB, full coverage 44 GB at 2 m.
- Coordinate system is Swiss LV95 / LN02; reproject before importing into a game engine.
- Excessive use of the geoservices may be throttled; download tiles rather than scraping services.

## Evidence

- OGD terms page (2026-10-04): "may be used, distributed and made accessible"
- Same page (2026-10-04): "they may be enriched and processed and also used commercially. A reference to the source is mandatory."
- Product page (2026-10-04) links to these terms ("Terms of use") and lists COG and ASCII X,Y,Z delivery.

## Related

- [nls-finland-elevation-model](nls-finland-elevation-model.md)
- [copernicus-dem-glo30](copernicus-dem-glo30.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)

<!-- usgs-earth-explorer.md -->
---
id: usgs-earth-explorer
name: USGS EarthExplorer
url: https://earthexplorer.usgs.gov/
license_url: https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits
publisher: USGS
category: environment
subcategories: [heightmaps, imagery, dem]
license: public-domain
commercial: true
attribution_required: false
formats: [GeoTIFF, DEM]
tags: [government, terrain, srtm]
added: 2026-07-19
verified: 2026-08-24
status: active
---

# USGS EarthExplorer

Official USGS/EROS portal for Landsat, SRTM, and other Earth archives. USGS-authored scientific content is U.S. public domain — strong source for SRTM/3DEP-style heightmaps and satellite textures. Expect GIS reprojection/downsample before runtime use.

## Notes

- Free account may be required for downloads. Portal had scheduled maintenance notices in Jul 2026.
- **Third-party / copyrighted embeds** on USGS pages are marked separately — those need permission; do not assume every EarthExplorer hit is PD.
- SRTM 1″ media on USGS is explicitly labeled Public Domain. For reprocessed global DEMs prefer [nasadem](nasadem.md).

## Evidence

- Live USGS [Copyrights and Credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) (2026-08-24): USGS information/products “are considered to be in the U.S. Public Domain” (with noted exceptions for third-party material).
- Live EROS SRTM page / media: “Sources/Usage: Public Domain.” (SRTM product page returned 403 on 2026-08-24; copyrights page is the grant used.)

## Related

- [nasadem](nasadem.md)
- [etopo-2022](etopo-2022.md)
- [jaxa-alos-aw3d30](jaxa-alos-aw3d30.md)
