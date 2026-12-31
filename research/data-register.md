# Data register

Every input file of the project. Large files are not stored in this repository; with the name and the checksum anyone can download the same file and confirm that it is identical. Data still to be obtained are listed at the end with their source and use.

Last update: 30 December 2026.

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

Flights over Asturias (PNOA-LiDAR pages of each coverage, table of lots, row AST; checked 24 and 27 December 2026, https://pnoa.ign.es/web/portal/pnoa-lidar/primera-cobertura and https://pnoa.ign.es/web/portal/pnoa-lidar/segunda-cobertura): first coverage May–October 2012, 0.5 points/m², RMSE z 0.20 m; second coverage November 2020 – July 2021, 1 point/m², RMSE z 0.15 m; third coverage May 2024 – February 2026, 5 points/m² (https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura). The months were written to the project log on 27 December 2026 before any height was read. The month of each sheet is not on these pages. Second coverage over the study square, from the CNIG auxiliary information (index of files `LiDAR_2_COBERTURA.shp` and its `LEEME.txt`, read 30 December 2026): all 36 sheets of 2 km × 2 km that touch the square are named `PNOA_2020_AST_…` (lot `2021_ASTURIAS-2020_H29`), and the note states that the year of flight of a file is the year in its name; so the square was flown in 2020, that is in November or December 2020. The day is not given; the flight lines in the auxiliary information are the planned ones, without dates. Sheets 0026 and 0050 cover a square of 20 km × 20 km around the 2026 burn. The clip to the square starts its grid at the corner of the square, on lines that are multiples of 2.5 m (origin 683467.5, 4806952.5); the lines of the sheets lie 1.25 m aside, so each cell takes the value of the nearest sheet cell (shift of at most half a cell, the same for both coverages). This grid is the analysis grid.

Check of the four sheets used (27 December 2026): sheets 0026 and 0050 of both coverages are in EPSG:25829, cell 2.5 m, NoData −32767, and lie on the same grid (0026: 11,043 × 7,747 cells; 0050: 11,073 × 7,747 cells). The two sheets of each coverage were joined (`Build virtual raster`) and cut to the 10 km square without resampling: 4,001 × 4,001 cells for each date. On the land of the study (5,670.9 ha) the first coverage has a value in 700,004 cells (437.5 ha, 7.7%) and the second in 5,515,673 cells (3,447.3 ha, 60.8%); cells from 0.5 m to below 5 m: 555,415 (347.1 ha, 6.1%) and 1,213,898 (758.7 ha, 13.4%).

## Point clouds of the third laser coverage

Source: CNIG download centre, product "LiDAR - 3ª Cobertura (2022-2025)", point clouds of the PNOA-LiDAR third coverage in sheets of 1 km × 1 km, LAZ (LAS 1.4, point format 8), 5 points/m², classification NPC01 (automatic, provisional; classes defined in https://pnoa.ign.es/resources/archivos/EspTec/Definicion_Clases_241004-LID3-SPC-LID-00122-IGN_Ed_2.0_NP.pdf). Licence CC BY 4.0 (scne.es). Downloaded on 27 December 2026 (13 sheets touched by the outline of the 2026 burn) and 28 December 2026 (89 sheets): the 102 sheets of the 10 km square that hold land of the study; the 19 sheets of the square without such land are not used. Use: vegetation height at the third date (`analysis-plan.md`, 8.3). Total 5761006118 bytes.

The sheet name gives the west edge (x, km) and the north edge (y, km) in ETRS89 / UTM zone 29N. Some files carry no coordinate system; EPSG:25829 is assigned before use. Sheet 688-4802, which holds the centre of the 2026 burn: 5,343,324 points; flown on 22 July 2024 (GPS time of the points).

| File | Bytes | Downloaded (2026) | SHA-256 |
|---|---|---|---|
| `PNOA_2024_AST_683-4798_H29_NPC01.LAZ` | 71320023 | 28 Dec | `99df4d238a4f2e488e1dad2c51c7d90c32ed3df356e4ba8474961501ee912224` |
| `PNOA_2024_AST_683-4799_H29_NPC01.LAZ` | 46561400 | 28 Dec | `4abfbdc30d35e6e0ece0b6ee0ffc212fc154abe6861c418d9e27c58f342315e4` |
| `PNOA_2024_AST_683-4800_H29_NPC01.LAZ` | 28833260 | 28 Dec | `bea2feb76c58d2666ef75d7e213f18b9342595e498eed97a32c41b52ce91e2e2` |
| `PNOA_2024_AST_683-4801_H29_NPC01.LAZ` | 64333969 | 28 Dec | `3a47926824d9279bf495bafe795e2c8ea09d8e69c9d147edc5c7548b1ecb630a` |
| `PNOA_2024_AST_684-4797_H29_NPC01.LAZ` | 41568597 | 28 Dec | `02c5dc24f8427ff50797a21870de9b7e90493cce08dbcb2febeb48128ccdb7f7` |
| `PNOA_2024_AST_684-4798_H29_NPC01.LAZ` | 61910988 | 28 Dec | `d3f5527d991df919a943a4b16efa92f628f16a41015838f9ee1f9e5e4549dca2` |
| `PNOA_2024_AST_684-4799_H29_NPC01.LAZ` | 77369836 | 28 Dec | `3224573beeea03db85ea7271334624f4c5f4a3b5b0ac800490f1fc60562f3b74` |
| `PNOA_2024_AST_684-4800_H29_NPC01.LAZ` | 56410785 | 28 Dec | `a14fda321e22962c35e95afa0c8378b19cfa46e7ab358894e0f68352aec455be` |
| `PNOA_2024_AST_684-4801_H29_NPC01.LAZ` | 51552038 | 28 Dec | `504f92db232bea5296aa89a1e8a663108a093d132ee61e4c79ca2aaa3c02bac3` |
| `PNOA_2024_AST_684-4802_H29_NPC01.LAZ` | 38606130 | 28 Dec | `5f9736b47ea59ff6457b3cf27de713921feb566154d067f297eb859e1e4f37ad` |
| `PNOA_2024_AST_685-4797_H29_NPC01.LAZ` | 55747602 | 28 Dec | `d62e02b7c1964696fb549f2db851cfe0f384f56492b0d9aa06bb2105cf2c1959` |
| `PNOA_2024_AST_685-4798_H29_NPC01.LAZ` | 64657444 | 28 Dec | `7902da73301361218c74453d9006efe7df06918dda60347b57b72c3ac4563e52` |
| `PNOA_2024_AST_685-4799_H29_NPC01.LAZ` | 65891125 | 28 Dec | `548dab684570fa116c7b07443249931c043716e5d18ea25e05917da985259304` |
| `PNOA_2024_AST_685-4800_H29_NPC01.LAZ` | 39726430 | 28 Dec | `a101d2c4fcbde7b21bf9ac1d7a216fcf0e293fd0da09f559f31476f7c725a46e` |
| `PNOA_2024_AST_685-4801_H29_NPC01.LAZ` | 47948464 | 28 Dec | `f31f3306cf0746d5e78354b016390ee3a4add527e9dc40401ac5f8504cf3d96f` |
| `PNOA_2024_AST_685-4802_H29_NPC01.LAZ` | 37417554 | 28 Dec | `ece686adb0def37ba25e664ab7c19f288e8d49fdac203c4227172e8898085b51` |
| `PNOA_2024_AST_685-4803_H29_NPC01.LAZ` | 83699162 | 28 Dec | `feaa1e0908e726b3fde227b059e9007a907e68c931d3c69c177f219e4fb636e4` |
| `PNOA_2024_AST_685-4804_H29_NPC01.LAZ` | 83155424 | 28 Dec | `2c2a36dbc49428808ee34ac4fc78818f2e369ab903d0838d003f7278cee5eda6` |
| `PNOA_2024_AST_686-4797_H29_NPC01.LAZ` | 51124876 | 28 Dec | `37477db72c38b2c8a8400d226e88d46623b4d46d6bed7f4ed21843d59317357e` |
| `PNOA_2024_AST_686-4798_H29_NPC01.LAZ` | 55726821 | 28 Dec | `311d86164972780bd064c3c97ea4b5b3552fbbc72e872a14279c33db2c9f9256` |
| `PNOA_2024_AST_686-4799_H29_NPC01.LAZ` | 46730806 | 28 Dec | `8a523ad2515461878eadb7964a28591f5dde91433bea2794f15553ca6af366d8` |
| `PNOA_2024_AST_686-4800_H29_NPC01.LAZ` | 35435009 | 28 Dec | `cfb9242c400ed05ecee83a56fd700ff5ddc9c509c398cf3bb530016448d9dc22` |
| `PNOA_2024_AST_686-4801_H29_NPC01.LAZ` | 54891801 | 28 Dec | `72cf92620be861399f37afc82905b7f3c66027ac8cccbd7744234b9f0c632fc0` |
| `PNOA_2024_AST_686-4802_H29_NPC01.LAZ` | 54784965 | 28 Dec | `17d229975867f7c0b3a2dee2a329437cc5a891760ff50ff8f3228d92786fdb56` |
| `PNOA_2024_AST_686-4803_H29_NPC01.LAZ` | 79405921 | 28 Dec | `06242c73eda8f443e330e4c32d4f3c598af3da73cfb464ed28ffb7f6d1b33804` |
| `PNOA_2024_AST_686-4804_H29_NPC01.LAZ` | 81306540 | 28 Dec | `38f2fc04d51d7d3dfdf73fa4be8c3822228078ac8614ce97293b8e2d31454bc8` |
| `PNOA_2024_AST_686-4805_H29_NPC01.LAZ` | 54352070 | 28 Dec | `63b40e94b8e1b4930c21ceef936341a0fb339154e2b74b7c9ec1424913b7b0bb` |
| `PNOA_2024_AST_686-4806_H29_NPC01.LAZ` | 69761457 | 28 Dec | `71be9d5fc8d7bf4e3e7588b18ef42984b0e1a5bab5fdf24d62daf3de821f1b18` |
| `PNOA_2024_AST_687-4797_H29_NPC01.LAZ` | 53684579 | 28 Dec | `6a565a59174488ea56ef9814c1f43facdafd5600db9619f3b5e8348eda74b3ef` |
| `PNOA_2024_AST_687-4798_H29_NPC01.LAZ` | 59111496 | 28 Dec | `ba1917154e1e856e4840ef9b4da026e0fd8ea45c7b6efe8ca8d617996d811da5` |
| `PNOA_2024_AST_687-4799_H29_NPC01.LAZ` | 43813745 | 28 Dec | `a4699d2ffe343b5cc9a38a0c3a4f2c1692f8481a353d05a3224633f3abdc1647` |
| `PNOA_2024_AST_687-4800_H29_NPC01.LAZ` | 41011656 | 28 Dec | `b923ed5c56e57c214035ea085bcd59780bcbf54882246d7f2987796575822882` |
| `PNOA_2024_AST_687-4801_H29_NPC01.LAZ` | 52480177 | 27 Dec | `8d1b3a726f6b506d4233d2ef52934f73f7c6d2bf844c557f8de60a769b06ad3d` |
| `PNOA_2024_AST_687-4802_H29_NPC01.LAZ` | 39973483 | 27 Dec | `33306e17ecb642ad497fcc6853d4a74aad3ed6bc166aade28c55a2cf923c4099` |
| `PNOA_2024_AST_687-4803_H29_NPC01.LAZ` | 107913466 | 27 Dec | `fb098b33bf43377f96bf845134b4eb233959c068f5ea0003c6b77557ae8850da` |
| `PNOA_2024_AST_687-4804_H29_NPC01.LAZ` | 107091234 | 27 Dec | `ba38e1ad35c98e55d71a84b29a1b5468737cf8bc7e6fd628ff0ca6bf1fe864e5` |
| `PNOA_2024_AST_687-4805_H29_NPC01.LAZ` | 46184072 | 28 Dec | `a7ee850250ee46ded9c32d2906d8d312bb97e1c6689a59e4a64f9dd5bfb30ebb` |
| `PNOA_2024_AST_687-4806_H29_NPC01.LAZ` | 65080997 | 28 Dec | `0748353ad002432a3fd652404d5626b2834025988798c6e427cbf29c7e273d8f` |
| `PNOA_2024_AST_688-4797_H29_NPC01.LAZ` | 38799257 | 28 Dec | `cdf409d6008cd925872340ea7dea61c0f61c8a39add5c10ebaa49a58bff5914a` |
| `PNOA_2024_AST_688-4798_H29_NPC01.LAZ` | 52482440 | 28 Dec | `e74adfee2d3a8d4a52767085beac3f4c217d8a34126271084215f7c3868772a8` |
| `PNOA_2024_AST_688-4799_H29_NPC01.LAZ` | 58691212 | 28 Dec | `32b5cb464663cf1f0c36989cb9d178d349e370049a7241bbec24cfd099b0645a` |
| `PNOA_2024_AST_688-4800_H29_NPC01.LAZ` | 44628670 | 27 Dec | `e649269b2064b2b3171dfc67f172c23457f82a34184ecc6c4f1f68ce63b07a8b` |
| `PNOA_2024_AST_688-4801_H29_NPC01.LAZ` | 55030915 | 27 Dec | `2030d73133e35955c134cecb2a2804acd5e46337abde4f377e13209e50cdafb2` |
| `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` | 29390267 | 27 Dec | `4906c670b7094befa3b345b3a7c1f31856c3161239937695a824427ad00b9cb8` |
| `PNOA_2024_AST_688-4803_H29_NPC01.LAZ` | 83336252 | 27 Dec | `5ced4cd5213e1229ba6c733b88e128ccede80d1425263064a487e8191d0ff6bb` |
| `PNOA_2024_AST_688-4804_H29_NPC01.LAZ` | 82070343 | 27 Dec | `1bc7f7dce0c7df34f6696cffa581dbf839614a08b118b72f41f05fc38f430434` |
| `PNOA_2024_AST_688-4805_H29_NPC01.LAZ` | 31845806 | 28 Dec | `b366cd0ec2b582ffe5c3fbf9eebf132eb996a92534c230797b6760f3268fed01` |
| `PNOA_2024_AST_689-4797_H29_NPC01.LAZ` | 33925396 | 28 Dec | `66be7722332cfe48508531b20da668021bc15c79b6c77b79d891d7a5b180e9d4` |
| `PNOA_2024_AST_689-4798_H29_NPC01.LAZ` | 48732589 | 28 Dec | `96f88018565cf9d1643978ea7659bb391753d43fee2148b83df27b1a80aa7f98` |
| `PNOA_2024_AST_689-4799_H29_NPC01.LAZ` | 59878951 | 28 Dec | `86989a36e73454ffddd8d5f80d1bd7db94350ed5ddb97161ec9092a36b59b991` |
| `PNOA_2024_AST_689-4800_H29_NPC01.LAZ` | 76022699 | 28 Dec | `ee01291daf0e465fb1ba072aba0dcbc760e219e69499565f7d0de314271caffb` |
| `PNOA_2024_AST_689-4801_H29_NPC01.LAZ` | 102687471 | 27 Dec | `7fb4d86679cc099ac0c59f77faddf893cf7cce3b76fe9c47a5c57d598fa73927` |
| `PNOA_2024_AST_689-4802_H29_NPC01.LAZ` | 53399170 | 27 Dec | `eef56edc8c74510953ff3399a1ab6772ecc9c5f1cc03408f57c3883cf2813ea2` |
| `PNOA_2024_AST_689-4803_H29_NPC01.LAZ` | 85460821 | 27 Dec | `9102dc68b645510699631981ac0f4a401b911ca66343b3958254502a613a60ae` |
| `PNOA_2024_AST_689-4804_H29_NPC01.LAZ` | 62820369 | 27 Dec | `e1fcec21287c4e35c1f18a7e2e82235fb49fe71de112065123006f82dc313d80` |
| `PNOA_2024_AST_689-4805_H29_NPC01.LAZ` | 31789723 | 28 Dec | `6264ea17d79f5b4c363815002695441876301f148f33af4f94d9da20f8de24f8` |
| `PNOA_2024_AST_689-4806_H29_NPC01.LAZ` | 50648006 | 28 Dec | `2d4a4a079c669a0bd4c3493608e20f1414df2a33dbab9ced3a553a0938f76722` |
| `PNOA_2024_AST_689-4807_H29_NPC01.LAZ` | 47240746 | 28 Dec | `656dcb2404723d514aef00bb26ef3871b535233950f2b6f2c17c91ebcb18fd3c` |
| `PNOA_2024_AST_690-4797_H29_NPC01.LAZ` | 44332404 | 28 Dec | `86a4a645da06039543cf6b5123b7d026eba2bc0515a5d0de6cf4f47178e20050` |
| `PNOA_2024_AST_690-4798_H29_NPC01.LAZ` | 53365003 | 28 Dec | `48ee7be4cda1d8703a1a1a081fa0be1fe531e321d3eb4884d22102fdaec80261` |
| `PNOA_2024_AST_690-4799_H29_NPC01.LAZ` | 42850391 | 28 Dec | `9221611d084eb225a276e0052a55ea02367d3d9185372212256535d9bdf3c701` |
| `PNOA_2024_AST_690-4800_H29_NPC01.LAZ` | 61449521 | 28 Dec | `629156b4ec79b44755e2ea09065c7178afc060495fc0e3a2e4cd61c97581276d` |
| `PNOA_2024_AST_690-4801_H29_NPC01.LAZ` | 53352099 | 28 Dec | `87f0b7b3ad089772b76dad871e0bb9eba85195798ba63a45e16f4f817e6b49a3` |
| `PNOA_2024_AST_690-4802_H29_NPC01.LAZ` | 38636806 | 28 Dec | `4c21ec4b6918aea82099bea265cdb65f90e433949a75744cd7479241ece8f1da` |
| `PNOA_2024_AST_690-4803_H29_NPC01.LAZ` | 81568665 | 28 Dec | `69f1b9b7e0dc6b0c6188f181c8869cb612982250263d520378d0a35feb63bd91` |
| `PNOA_2024_AST_690-4804_H29_NPC01.LAZ` | 98804799 | 28 Dec | `b587920cc9597a6f4f38686195e0de3743bf62e04eed1e93405cc35120f0d92e` |
| `PNOA_2024_AST_690-4805_H29_NPC01.LAZ` | 59967634 | 28 Dec | `c26101c4c37841689b99f3c8fb36501fe8506a8f82b14d1a9e466a1166e324bc` |
| `PNOA_2024_AST_690-4806_H29_NPC01.LAZ` | 73003841 | 28 Dec | `f250c1e0f0315f885a34aae72a74d91e74c36e476c80a019c06e71db3395983e` |
| `PNOA_2024_AST_690-4807_H29_NPC01.LAZ` | 41930202 | 28 Dec | `32a4e89e9b189061d3c62e4345c625da7bf0c36796d8113273d8c2f4ddbbb15f` |
| `PNOA_2024_AST_691-4797_H29_NPC01.LAZ` | 40220337 | 28 Dec | `e9b0f630829eecadc74a5e6dab160df2a09707e36ff9228bda4b892db2fded3b` |
| `PNOA_2024_AST_691-4798_H29_NPC01.LAZ` | 58617238 | 28 Dec | `066cff17286da5b6dea876db3b6b21176d71c5638e39d4262d9dd8aee38f694a` |
| `PNOA_2024_AST_691-4799_H29_NPC01.LAZ` | 44033363 | 28 Dec | `071107a19beed0c97f29ec47323f56c29dd6b93161cac4677701786b34473f94` |
| `PNOA_2024_AST_691-4800_H29_NPC01.LAZ` | 52248325 | 28 Dec | `20eaa53130a17d603aeb2f3499c56e3d1f1ef40c9dacf9900718e2edd17f82f2` |
| `PNOA_2024_AST_691-4801_H29_NPC01.LAZ` | 79582825 | 28 Dec | `e25dd470738faca7c5c53bc9a0eb8a0ddfa737edf054b911e1ede3d0e51f8005` |
| `PNOA_2024_AST_691-4802_H29_NPC01.LAZ` | 30310375 | 28 Dec | `0c3c6c4d2ead1ea04dab28929708db85f0d65929efbfc9dbe056f741d6aa7ed0` |
| `PNOA_2024_AST_691-4803_H29_NPC01.LAZ` | 43600743 | 28 Dec | `1c29576de474fbd957c5737ab611d560172027733b5bc97f375d549ee6408cbb` |
| `PNOA_2024_AST_691-4804_H29_NPC01.LAZ` | 49676836 | 28 Dec | `881f0d08788bd7b48ca7f59c3b1a50b1b433a268615970e0609a3488528e7f6d` |
| `PNOA_2024_AST_691-4805_H29_NPC01.LAZ` | 38166201 | 28 Dec | `451930339d46733bb5c257b4ef3e5518ef3fd9386d312f554bda900aaaf090c9` |
| `PNOA_2024_AST_691-4806_H29_NPC01.LAZ` | 81532083 | 28 Dec | `66af19556eccd5720937e584bfa7e6aa683b0cbd3500ea31e38d55c15f4fddd1` |
| `PNOA_2024_AST_691-4807_H29_NPC01.LAZ` | 69994182 | 28 Dec | `068a8495d150d0e9ba2f924b799426ab13265254b23f9689be96d147591a2a13` |
| `PNOA_2024_AST_692-4797_H29_NPC01.LAZ` | 36274509 | 28 Dec | `5659bf4b798e5c3d8045c3adc8b015391600995b1a32fc6408144c18f75f270f` |
| `PNOA_2024_AST_692-4798_H29_NPC01.LAZ` | 53912313 | 28 Dec | `4171356f4c33e8efc58f6401dafa0d4540871fe0c9b07f09cf682a0067a7170d` |
| `PNOA_2024_AST_692-4799_H29_NPC01.LAZ` | 47684946 | 28 Dec | `a7231d1bc2e8bdfe0551d7bde2908bfc12d58ff92a42afeefc6dce8e8c0bd6de` |
| `PNOA_2024_AST_692-4800_H29_NPC01.LAZ` | 77976592 | 28 Dec | `577e4173270a42eeaf64de1c8c24f7402a7820435e65246f301056228116d0fb` |
| `PNOA_2024_AST_692-4801_H29_NPC01.LAZ` | 81662470 | 28 Dec | `924d8573143fb742bf060d4436ee3ab2f1164a20d5d0dfff37db0d3f8d971609` |
| `PNOA_2024_AST_692-4802_H29_NPC01.LAZ` | 32954227 | 28 Dec | `7c07c9abd164820bf8e6a44a45bd3245c2aba4b5422231324983bb2faf50bae9` |
| `PNOA_2024_AST_692-4803_H29_NPC01.LAZ` | 54697942 | 28 Dec | `d66f490c43d2ca5d087c3bbad778cac0473302a8a53ac7664a28e3414aecca26` |
| `PNOA_2024_AST_692-4804_H29_NPC01.LAZ` | 47913235 | 28 Dec | `1fff56c78bfb2fc9be803be996610dc5044d0ee39c0cf9d36fce8c0880bbd0c0` |
| `PNOA_2024_AST_692-4805_H29_NPC01.LAZ` | 39117772 | 28 Dec | `98ec026aabb152c7fc317c0b5ea8bc0d2346026dee79c775d0ede0041cebfbfb` |
| `PNOA_2024_AST_692-4806_H29_NPC01.LAZ` | 51605287 | 28 Dec | `1c57df6c29c508785e6460a3b7606c6cd17b488d9d6d225e21979bcfd6a04849` |
| `PNOA_2024_AST_692-4807_H29_NPC01.LAZ` | 70212247 | 28 Dec | `e2ce2417bb5e810b40bf3cb97cf4ae35d21c5649713bc1bea294dc86cf9d8b77` |
| `PNOA_2024_AST_693-4797_H29_NPC01.LAZ` | 49964427 | 28 Dec | `19224d741350ca75165d3352426096cf2892e43cb02d8999a38293f46d99ecda` |
| `PNOA_2024_AST_693-4798_H29_NPC01.LAZ` | 54450658 | 28 Dec | `c37327227a570bd5cb5d232bf364b6d2389ba53103ac57ff71e0069c4e05995d` |
| `PNOA_2024_AST_693-4799_H29_NPC01.LAZ` | 33783821 | 28 Dec | `8664c99b741dc4d7a4d4b55a1d873e44c5186e6d3b198e3d41a13e594cf234b2` |
| `PNOA_2024_AST_693-4800_H29_NPC01.LAZ` | 63023186 | 28 Dec | `0a2a347aa2d061f8953af3d6b4fa0b249c708aeb95e4471219e9921bdb510ea3` |
| `PNOA_2024_AST_693-4801_H29_NPC01.LAZ` | 75475528 | 28 Dec | `de7130218104028ab7226d24a286dcb4f60a97e34cd33dc04d46eaee9fa5484b` |
| `PNOA_2024_AST_693-4802_H29_NPC01.LAZ` | 34462938 | 28 Dec | `88f2c966062b26231335029b831b2b96ab346aaefbc7ca7d1adf0b395a8dbf6d` |
| `PNOA_2024_AST_693-4803_H29_NPC01.LAZ` | 52082109 | 28 Dec | `f84226092430d98f6b60ba4a3797e6a6d4e967f46d6e8867ad3b81b71944a7e5` |
| `PNOA_2024_AST_693-4804_H29_NPC01.LAZ` | 66086442 | 28 Dec | `ef400ddf8dd457aed4bfd6697b1bc2caa7055fdfda941130a1c4c2ab363a81b0` |
| `PNOA_2024_AST_693-4805_H29_NPC01.LAZ` | 49099356 | 28 Dec | `261feff7cc9907e71ddd5bce4e1b4d8ed43623e054fe7b4ba98a6a894be6e6e2` |
| `PNOA_2024_AST_693-4806_H29_NPC01.LAZ` | 56883986 | 28 Dec | `af8d7ad33f35bdf83b07168e809cdbe4b69abb2ebc8fde7a492588ccc68ee27b` |
| `PNOA_2024_AST_693-4807_H29_NPC01.LAZ` | 48981749 | 28 Dec | `ac8c2d4542875531e3025892b3e96941f7ffb480bfd9fb3c4cef68898b9f959d` |

### Third laser coverage: processing of the whole study area (28 December 2026)

All 102 sheets: thinned to every fifth point, EPSG:25829 written, height above ground by triangulation of the ground points; one virtual point cloud; counts of vegetation points (classes 3–5) per 2.5 m cell with tile origin 683000 / 4796000: all (71,015,741 points), at 0.5 m or more (42,165,570), at 5 m or more (23,299,832); raster of 4400 × 4400 cells, 683000, 4796000 : 694000, 4807000. Classes of the three dates: `class_2012`, `class_2021` (from MDSnV2,5), `class_2024` (from the counts). Unburnt land: land of the study minus burnt land, 1,175.8 ha, 511 pieces.

| Cells on unburnt land (1,881,466) | 2012 | 2020–21 | 2024, thinned |
|---|---|---|---|
| no vegetation point | 1,694,771 | 731,848 | 449,746 |
| low, below 0.5 m | 16,102 | 769,215 | 894,404 |
| shrub, 0.5 m to below 5 m | 152,820 | 355,132 | 477,039 |
| trees, 5 m or more | 17,773 | 25,271 | 60,277 |

Sheet 688-4802 in the whole-area run, cells by class 0 / 1 / 2 / 3: 39,997 / 100,753 / 19,234 / 16 (single-sheet run: 40,085 / 100,657 / 19,240 / 18). Flight days of the sheets, read from the GPS time of the points (`results/third_coverage_flight_days.csv`, 30 December 2026): three days, 22 July 2024 (48.5% of the points of the 102 sheets), 26 August 2024 (45.1%) and 3 August 2025 (6.3%). 32 sheets hold points of 22 July 2024 only and 43 of 26 August 2024 only; 11 hold both days of 2024; in 16 sheets (x 684–689, y 4802–4805) points of 3 August 2025 are added to those of 22 July 2024, from 0.1% to 43.4% of the points of a sheet. Sheet 688-4802 holds points of 22 July 2024 only.

## PlanetScope images (Planet, Education and Research programme)

Ortho scenes, surface reflectance, 4 bands (blue, green, red, near-infrared), 3 m, EPSG:32629, clipped to the 10 km square, each with its usable data mask (UDM2); all taken by PSB.SD instruments. Searched and ordered on 28 December 2026 (order `f488e06d-0463-4f12-9f95-4d9e54c21c19`). The image files and the NDVI rasters are not in this repository (licence of the programme).

| Window | Scene | Acquired (UTC) | Sun elevation | Days from the middle of the window | Over the square |
|---|---|---|---|---|---|
| spring 2021 | `20210520_111905_49_2401` | 20 May 2021, 11:19 | 63.3° | 5 | clear |
| late summer 2021 | `20210825_103018_41_2434` | 25 August 2021, 10:30 | 48.2° | 6 | clear |
| spring 2024 | `20240601_103324_08_24c3` | 1 June 2024, 10:33 | 59.1° | 17 | one small cloud and its shadow at the east edge, masked |
| late summer 2024 | `20240826_113221_40_2523` | 26 August 2024, 11:32 | 54.8° | 5 | clear |
| spring 2026 | `20260520_120242_18_24f7` | 20 May 2026, 12:02 | 66.2° | 5 | clear |
| late summer 2026 | `20260905_111903_78_255f`, `20260905_111901_43_255f` | 5 September 2026, 11:19 | 50.7° | 5 | clear; two scenes of one pass |

Quality category in the metadata of the scenes (`quality_category`): `test` for `20240826_113221_40_2523`, `standard` for the other six.

Days rejected closer to the middle of a window: 31 August 2021 (a streak of haze inside the square), 28 August 2021 (three scenes of an older instrument, pale over the whole square, clearness could not be judged), 26 August 2021 (haze in one of two passes); 9 May 2024 (cloudy), 29 April 2024 (clouds inside the square); 27 August 2024 (scattered clouds); 31 August 2026 (clouds over the square).

Late summer 2021, the other days closer to the middle of the window than 25 August (catalogue looked through again on 31 December 2026, PlanetScope scenes over the same square): 30 August, 3 and 4 September (clouds inside the square); 29 August (a strip of cloud or haze in the east of the square); 27 August and 5 September (35% and 77% of the square covered); 1 and 2 September (no scenes).

NDVI on the analysis grid (4001 × 4001 cells of 2.5 m); cells of the land of the study: 9,073,440.

| Date | Cells of the land with a value | Median NDVI, land of the study | Median NDVI, unburnt land |
|---|---|---|---|
| 20 May 2021 | 9,073,295 | 0.683 | 0.687 |
| 25 August 2021 | 9,009,307 | 0.731 | 0.731 |
| 1 June 2024 | 8,993,712 | 0.729 | 0.731 |
| 26 August 2024 | 8,992,524 | 0.739 | 0.736 |
| 20 May 2026 | 8,893,906 | 0.698 | 0.704 |
| 5 September 2026 | 9,051,582 | 0.640 | 0.646 |

No threshold is set at this point.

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
| PlanetScope surface reflectance scenes, clear, spring (April–June) and late summer (August–September) of 2021, of the year of the third coverage and of 2026 | Planet, Education and Research programme (access granted, quota 3,000 km² per month) | NDVI: green grass or bare ground among low cells (8.4) |
| Settlements and roads (official national topographic data) | IGN / CNIG | covariates: distance to settlement and road |
| Livestock by concejo; grazing status of land parcels | to be checked for open access | context for Q3 |
| EGIF forest fire statistics: records of Allande and Tineo, all years available | MITECO, https://www.miteco.gob.es/es/biodiversidad/temas/incendios-forestales/estadisticas-datos.html | context: causes and small fires |
| Authorised burns, fire investigations, clearing (optional; the project does not depend on them) | Principado de Asturias, on request | to explain single fires in the history |
| Station records | AEMET OpenData | weather of the first years after each fire |
