# Data register

Every input file of the project. Large files are not stored in this repository; with the name and the checksum anyone can download the same file and confirm that it is identical. Data still to be obtained are listed at the end with their source and use.

Last update: 27 December 2026.

## Sentinel-2 products

Source: Copernicus Data Space Ecosystem, Copernicus Browser (https://browser.dataspace.copernicus.eu). All products: relative orbit R037, tile T29TPJ, processing baseline 05.12, full product in SAFE format.

The checksum is the SHA-256 of the file `manifest.safe` inside the product. That file lists every file of the product with its own checksum, so it identifies the whole product.

| Product name | Level | Sensing date | Satellite | Downloaded | Size, MB | SHA-256 of `manifest.safe` |
|---|---|---|---|---|---|---|
| `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE` | L2A | 3 April 2026 | 2B | 19 Nov 2026 | 888 | `71aebb11084a63d69a8842193c7d5b5d246efe625fd8b87b0223c2c96eceb2d1` |
| `S2B_MSIL1C_20260403T112109_N0512_R037_T29TPJ_20260403T152544.SAFE` | L1C | 3 April 2026 | 2B | 21 Nov 2026 | 611 | `1984aec7e2fe30d5fbbb3529a6f9a78164134ed55a7ffc723dc67a846462027b` |
| `S2C_MSIL2A_20260408T112111_N0512_R037_T29TPJ_20260408T150520.SAFE` | L2A | 8 April 2026 | 2C | 19 Nov 2026 | 912 | `b2a6b26faa1a8fbe5880a8d074b5f041485a86e084ee13796d8d61aa01ac85d5` |
| `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE` | L2A | 10 April 2026 | 2A | 19 Nov 2026 | 992 | `2cc7f18cc39834aa17e9d69a2549d1c91ccba8250576dbd2a3541eb2332c287f` |
| `S2A_MSIL2A_20260420T112131_N0512_R037_T29TPJ_20260420T195012.SAFE` | L2A | 20 April 2026 | 2A | 19 Nov 2026 | 944 | `70de4f1bc7791ebcff3ce06cbf4e144fcc668b3ce0bba3967ca38ca0b4451944` |

Read from the product metadata:

| Sensing date | Sun zenith angle | Sun azimuth | Cloud cover of the whole tile | Role |
|---|---|---|---|---|
| 3 April 2026 | 40.71° | 155.79° | 0.02% | pre-fire image of the burn map (Q1) |
| 8 April 2026 | — | — | 52.87% | alternative post-fire image (two small clouds over the area of interest); not used for the burn map; for reference labels only outside clouds and cloud shadows (scene classification) |
| 10 April 2026 | 38.02° | 155.41° | 43.18% | post-fire image of the burn map (Q1); no cloud over the area of interest |
| 20 April 2026 | — | — | 77.89% | second post-fire date; a small cloud over the middle of the burn (scene classification: 97 pixels of 20 m, about 3.9 ha), so it fails rule 4 of the image selection and is not used for the burn map; for reference labels only outside clouds and cloud shadows (scene classification) |

Scene classification of 3 and 10 April 2026 over the window of the image pair (250 x 300 pixels of 20 m), checked on 23 December 2026: no clouds, cloud shadows, water or snow on either date; the classes shadow, not vegetated and unclassified of 10 April cover the burn and are not masked (`decisions.md`, 23 December 2026).

The terrain model named in the L2A metadata (`DEM_TYPE`) is `CopernicusDEM30`.

The L1C product of 3 April 2026 is kept to show what atmospheric correction does (lesson on processing levels); it does not enter the analysis.

## Fire outlines

**EFFIS burnt areas, full database** (shapefile `modis.ba.poly`, inside `effis_layer.zip`). Source: https://forest-fire.emergency.copernicus.eu/applications/data-and-services ; downloaded 2 December 2026. Licence: CC BY 4.0.

| File | SHA-256 |
|---|---|
| `modis.ba.poly.shp` | `284e6ee20de9a5c8f1997bd82b6646fdc5292cb3bb9eb96daa9c1d6cc5f47713` |
| `modis.ba.poly.dbf` | `2df21b659bf78d87fff0ad9bc95b5108967941565a333dc6f563084cf07e7217` |

**EFFIS burnt areas API**, https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/ , retrieved 19 November 2026:

| File | Content | SHA-256 |
|---|---|---|
| `effis_asturias_all_years_attributes.json` | attributes of all 2693 EFFIS burnt areas of Asturias, without geometry (monthly shares of burnt area) | `c86222fdccb9d8dda1b73fe81c5865187be7bcf7a21b48ff20c963d06496adfe` |
| `effis_allande_2017_2023.geojson` | outlines of the earlier burns at Bustantigo (2017, 2023) | `b45188152e2674ed2a7480ee0b8032f6c5f26f34298639caab580a2dda2297de` |

**EFFIS burnt areas API, Asturias 2000–2015** (outlines of the older records, used for the screening of 6 December 2026), retrieved 6 December 2026:

| File | SHA-256 |
|---|---|
| `effis_api_asturias_2000_2015.gpkg` | `3f21389a3ff4075241a33aca260c8ad7699e17635e449d1863441ac832eb544f` |

## Active fires

**NASA FIRMS archive download**, VIIRS 375 m, Spain (https://firms.modaps.eosdis.nasa.gov/download/), requested 6 November 2026. Two requests: Suomi NPP (`DL_FIRE_SV-C2_810761`) and NOAA-20 (`DL_FIRE_J1V-C2_839330`); a third request (MODIS, `DL_FIRE_M-C61_839329`) is kept but not used. Acknowledgement: "We acknowledge the use of data and/or imagery from NASA's Fire Information for Resource Management System (FIRMS) (https://earthdata.nasa.gov/firms), part of NASA's Land, Atmosphere Near real-time Capability for Earth observations (LANCE) (https://earthdata.nasa.gov/lance) and NASA's Earth Science Data and Information System (ESDIS)."

| File | Bytes | SHA-256 |
|---|---|---|
| `fire_archive_SV-C2_810761.shp` | 6632768 | `1f5bf3b112c86277ef409c558366493611d1c9a2f4ffa78d89d612f14b7a9eef` |
| `fire_archive_SV-C2_810761.dbf` | 61352692 | `c7b5f3d76294274f24ff685ff4b38a892574f486d0aa03a3158e4ce0ca0cc45e` |
| `fire_nrt_SV-C2_810761.shp` | 387060 | `029661e34419d2572afa9c274123120b1d5385db5973eef56c4c65d39c4b3083` |
| `fire_nrt_SV-C2_810761.dbf` | 3496941 | `86aaa02ef863ac4335235b4296bb1689ee283b0c21ba681f714c2dfd6eed5c23` |
| `fire_archive_J1V-C2_839330.shp` | 4265648 | `df7407ae6425c4c42e1058b3d76fc5a3c9446bef03361abc22335a376cb1d14d` |
| `fire_archive_J1V-C2_839330.dbf` | 39456832 | `e1a26ee9ae1dfda28982b8feb494822c853ef0f68e6923c37f4313f017b8528d` |
| `fire_nrt_J1V-C2_839330.shp` | 199768 | `65efed0efa459eea754318375dc4dccd3a75f099e349612d3f35d38d3fbdd028` |
| `fire_nrt_J1V-C2_839330.dbf` | 1804624 | `069fc8d95e850014213ce03efd24580722ed3e350ecf1ce4aa5c88ed155f40b9` |

## Terrain

**MDT02, 2nd coverage** (digital terrain model, 2 m), four sheets, ETRS89 / UTM zone 29N. Source: CNIG download centre (https://centrodedescargas.cnig.es); downloaded 8 December 2026. Licence: CC BY 4.0; credit: "Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es".

| File | Bytes | SHA-256 |
|---|---|---|
| `MDT02-ETRS89-HU29-0026-3-COB2.tif` | 147858865 | `45b12a7578a05f19279e15f3aced34e75bb9558d543c7a0e8ebbf57545740a3a` |
| `MDT02-ETRS89-HU29-0026-4-COB2.tif` | 147125178 | `01500d2cea70674d802fe56b8073e83644763965925b232d3bcbfd5958200e3c` |
| `MDT02-ETRS89-HU29-0050-1-COB2.tif` | 145873278 | `0f5567867a1c5010eb8f39c407222f70ac18688b6874a19765d92853cb277dd3` |
| `MDT02-ETRS89-HU29-0050-2-COB2.tif` | 140209396 | `6d5d34ce578a9daf2020362b708a68dea7f644bb6b3bdb20612c11c4adaede6a` |

## Reference spectra

**USGS Spectral Library Version 7** (splib07a, ASCII data), U.S. Geological Survey Data Series 1035 (https://doi.org/10.5066/F7RR1WDJ); downloaded 10 December 2026; public domain.

| File | Bytes | SHA-256 |
|---|---|---|
| `ASCIIdata_splib07a.zip` | 21812828 | `d232645740869a82aafcad5839448c50b1dc72965ce042d1374f29b7a798a91c` |

## Administrative boundaries

**Concejos of Asturias** (78 municipalities). Source: IDEAS, Principado de Asturias, WFS service `UnidadesAdministrativas`, layer `Concejos`, https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer ; retrieved 4 December 2026 and saved without changes as `ideas_concejos.gpkg`, layer `concejos`, EPSG:25830. Licence: CC BY 4.0; attribution "Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN)" (the IDEAS terms ask for the first part and a link to https://www.asturias.es/; the layer description names IGN as the holder of the boundaries). A copy saved from the service on another day may differ in its bytes even if the boundaries are the same; the number of features (78) and the areas in `../results/area_by_concejo_294223.csv` identify the version used.

| File | SHA-256 |
|---|---|
| `ideas_concejos.gpkg` | `0585509af36d32f4438292fcc71612bc97d1c9ee17bc3488764d089fbe5b1ef4` |

**Administrative boundaries of the National Geographic Institute (IGN)**, national register of municipal boundaries (BDLJE), WFS INSPIRE service https://www.ign.es/wfs-inspire/unidades-administrativas , feature type `au:AdministrativeBoundary`, bounding box 43.3253 N, 6.7059 W - 43.3691 N, 6.6426 W (around the burn). Request: `service=WFS&version=2.0.0&request=GetFeature&typeNames=au:AdministrativeBoundary&srsName=urn:ogc:def:crs:EPSG::4258&bbox=43.3253,-6.7059,43.3691,-6.6426,urn:ogc:def:crs:EPSG::4258`. Retrieved 7 December 2026 and saved as `ign_au_boundaries_bbox_2026-12-07.xml`. Used only as a check of the IDEAS border Allande-Tineo (`../results/border_allande_tineo.csv`). Licence: CC BY 4.0; attribution "BDLJE CC-BY 4.0 ign.es".

| File | SHA-256 |
|---|---|
| `ign_au_boundaries_bbox_2026-12-07.xml` | `96a7d0347e2c37c365bdb3211683bfb307a912910c212a52533be41432833fe8` |

## Vegetation map

**Spanish Forest Map 1:25,000 (MFE25), Principado de Asturias** (`mfe_principadodeasturias.zip`, layer `MFE_12`, 33,726 polygons, EPSG:25830; data dictionary `MaximaActualidadMFE25_50_Dic2021_dd.xlsx` in the same archive). Source: MITECO, https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html ; downloaded 5 December 2026. Photo-interpreted on PNOA orthophotos 2006-2007, published 2012, file compiled December 2021. Licence: CC BY 4.0 (IDEE metadata); attribution "© Ministerio para la Transición Ecológica y el Reto Demográfico".

| File | SHA-256 |
|---|---|
| `MFE_12.shp` | `79130930ec84166b2781a840574c46ea78ce9494158ee82964dcf1f457753875` |
| `MFE_12.dbf` | `62346c1a4f10d46e25e243fadf7c360b1164148cedf4717df0a7b9ae4731dc7f` |

## Vegetation height (MDSnV2.5)

Source: CNIG download centre, Modelo Digital de Superficies Vegetación MDSnV2,5, first coverage (https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-mdsnv2_5-primera-cobertura) and second coverage (https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-segunda-cobertura). Downloaded 18 December 2026. Licence CC BY 4.0. Attribution: "MDSNV 2008-2015 CC-BY 4.0 scne.es" (first coverage) and "MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es" (second coverage). Use: vegetation height at the first and second laser dates (`analysis-plan.md`, version 3.0, 8.3).

| File | Bytes | SHA-256 |
|---|---|---|
| `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif` | 160553798 | `cc9e958ecee2ca404f8c192262ce9509bbfc1c1d8dd0cb3e2dcad4fb543fdfbb` |
| `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif` | 140751113 | `316946c29c35f43da64ae850af2b3ac4dd69e7eafff49b08c7f497ed90ae0008` |
| `NDSM-VEGETACION-H29-0011-COB2.tif` | 44944224 | `178d535a746ac09a500abe589be909a42544f06693a6cd11eafef6110a9f3248` |
| `NDSM-VEGETACION-H29-0025-COB2.tif` | 162591404 | `4f2becb33a0c2b4f0fe367e6ef665bf70d525cf277620fbaba03809e9e24906e` |
| `NDSM-VEGETACION-H29-0026-COB2.tif` | 152915237 | `15f3c9c2129bd0cd6162d6c642a73ff2c3d8df65c1940f6e2f14a01752659bad` |
| `NDSM-VEGETACION-H29-0027-COB2.tif` | 153651892 | `5286b40ee0e1a81ab5fdc9dfc2818883197c20758a2d7a011436d95ba9a9241a` |
| `NDSM-VEGETACION-H29-0050-COB2.tif` | 137231254 | `6526764ed36c5eba6e579a6ade5ed63c1b3cf7195bc2c9ca0804025b4aad12e1` |

Flights over Asturias (PNOA-LiDAR pages of each coverage, table of lots, row AST; checked 24 and 27 December 2026, https://pnoa.ign.es/web/portal/pnoa-lidar/primera-cobertura and https://pnoa.ign.es/web/portal/pnoa-lidar/segunda-cobertura): first coverage May–October 2012, 0.5 points/m², RMSE z 0.20 m; second coverage November 2020 – July 2021, 1 point/m², RMSE z 0.15 m; third coverage May 2024 – February 2026, 5 points/m² (https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura). The months were written to the project log on 27 December 2026 before any height was read. The month of each sheet is not on these pages. The month of flight of each sheet is read from the CNIG auxiliary information before use. Sheets 0026 and 0050 cover a square of 20 km × 20 km around the 2026 burn.

Check of the four sheets used (27 December 2026): sheets 0026 and 0050 of both coverages are in EPSG:25829, cell 2.5 m, NoData −32767, and lie on the same grid (0026: 11,043 × 7,747 cells; 0050: 11,073 × 7,747 cells). The two sheets of each coverage were joined (`Build virtual raster`) and cut to the 10 km square without resampling: 4,001 × 4,001 cells for each date. On the land of the study (5,670.9 ha) the first coverage has a value in 700,004 cells (437.5 ha, 7.7%) and the second in 5,515,673 cells (3,447.3 ha, 60.8%); cells from 0.5 m to below 5 m: 555,415 (347.1 ha, 6.1%) and 1,213,898 (758.7 ha, 13.4%).

## Fire history (ESFire30)

Source: Ochoa, C. et al., ESFire30, version 3 of 26 May 2026, Zenodo, CC BY 4.0, https://doi.org/10.5281/zenodo.20257001 (`analysis-plan.md`, 8.2, reference 24). Yearly shapefiles of burnt area polygons for 1985–2025 (`BA_<year>`, field `area_ha`) and MODIS-dated polygons for 2001–2025 (`burned_areas_<year>_MODIS`, fields with the date). Coordinate system EPSG:25830. Downloaded on 24 December 2026.

| File | Bytes | SHA-256 |
|---|---|---|
| `ESFire30_1985_2025.zip` | 22735012 | `95096c93b3d65d00f9cb26351bd2a3ed0b68d15508236c0187ce0e32460bddfb` |
| `ESFire30_2001_2025.zip` | 10465068 | `f3077ffe4bb1dfa29e5cddaac61c4457056b7b375545b91f2cfe86f677656ba4` |

Copy used in the book: `bustantigo/data/esfire30_2026-12-24/ESFire30_1985_2025.zip` (same SHA-256). The files differ by year: 1985–2023 in EPSG:25830 with the field `area_ha`, 2024 in EPSG:4326 with `area_ha1`, 2025 in EPSG:4326 with `value1`; these area fields are not used, areas are computed in EPSG:32629.

## Forest map of 1862 (context only)

Source: Torrente, J. P., Quevedo, M. (2025). Digitalización y vectorizado del mapa de formaciones vegetales de Asturias de 1862: el Bosquejo Dasográfico [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.15548737. Downloaded 18 December 2026. Licence CC BY 4.0. Use: description of the wider area (`analysis-plan.md`, *Changes* of 18 December 2026, evening, item 6); not used in any answer.

| File | Bytes | SHA-256 |
|---|---|---|
| `bosquejo_web.gpkg` | 774144 | `2c1eda62569c423a716fc20831671fac78fb5c21ed8ff064a07a89c829de8eac` |

## Used only in the exploratory test of 18 December 2026

Landsat Collection 2 Level-2 scenes (U.S. Geological Survey), 1999–2025, read through the Microsoft Planetary Computer for the window of 13 km × 13 km around the 2026 burn (`analysis-plan.md`, *Changes* of 18 December 2026, evening). Not used for any result; the fire history is built from the mosaics. Landsat data courtesy of the U.S. Geological Survey. All scenes over the window were used (clear pixels only); the query and the test records are kept and published with the data.

## To be obtained

Version 3.0 of the plan (24 December 2026) dropped the Landsat bi-monthly mosaics, the Sentinel-2 series for the history and the cover map, and the PlanetScope images as a reference for the burn map, and added the third PNOA-LiDAR coverage and PlanetScope NDVI.

| Data | Source | Use |
|---|---|---|
| PNOA orthophotos 2006, 2009, 2011, 2014, 2017, 2020, 2023 | IGN, historical PNOA service (https://www.ign.es/wms/pnoa-historico) and CNIG download centre | reference areas for the NDVI thresholds; visual check of the shrub class; slope chronicle |
| Historical orthophotos of Asturias 1956–57 (AMS B), 1968–70 and 2003 (added 13 December 2026) | Principado de Asturias, SITPA-IDEAS (https://ideas.asturias.es/w/nuevo-ortofoto-historica-ams-b-1956-1957) | slope chronicle (8.5) |
| PNOA orthophoto 2026 (flown 5 July – 19 September 2026, 0.20 m; on 22 December 2026 listed on the PNOA status page but not available for download) | CNIG download centre | slope chronicle; visual check after the 2026 fire, if published |
| PNOA-LiDAR point clouds, third coverage, sheets of 1 km × 1 km over the study area (Asturias, May 2024 – February 2026, 5 points/m², NPC01 with classes 2–5) | CNIG download centre, LiDAR tercera cobertura | vegetation height at the third date (8.3) |
| PlanetScope surface reflectance scenes, clear, spring (April–June) and late summer (August–September) of 2021, of the year of the third coverage and of 2026 | Planet, Education and Research programme (access granted, quota 3,000 km² per month) | NDVI: green grass or bare ground among low cells (8.4) |
| Settlements and roads (official national topographic data) | IGN / CNIG | covariates: distance to settlement and road |
| Livestock by concejo; grazing status of land parcels | to be checked for open access | context for Q3 |
| EGIF forest fire statistics: records of Allande and Tineo, all years available | MITECO, https://www.miteco.gob.es/es/biodiversidad/temas/incendios-forestales/estadisticas-datos.html | context: causes and small fires |
| Authorised burns, fire investigations, clearing (optional; the project does not depend on them) | Principado de Asturias, on request | to explain single fires in the history |
| Station records | AEMET OpenData | weather of the first years after each fire |
