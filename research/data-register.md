# Data register

Every input file of the project. Large files are not stored in this repository; with the name and the checksum below anyone can download the same file and confirm it is identical.

Last update: 30 November 2026.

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
| 3 April 2026 | 40.71° | 155.79° | 0.02% | pre-fire image (Q1, Q3) |
| 8 April 2026 | — | — | 52.87% | alternative post-fire image (two small clouds over the area of interest) |
| 10 April 2026 | 38.02° | 155.41° | 43.18% | post-fire image (Q1, Q3); no cloud over the area of interest |
| 20 April 2026 | — | — | 77.89% | second post-fire date |

The terrain model named in the L2A metadata (`DEM_TYPE`) is `CopernicusDEM30`.

Still to download: the L1C product of 10 April 2026 (same acquisition as the L2A product above).

## Fire outlines

Source: EFFIS burnt areas API, https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/ , retrieved 19 November 2026.

| File | Content | SHA-256 |
|---|---|---|
| `effis_asturias_2026-02_04_min200ha.geojson` | the 7 burnt areas of Asturias that started between 1 February and 30 April 2026 with at least 200 ha (Q2) | `2eaef7ab4ff0017d91aa0b322ebb6ef48a10b5d8e87dfeaf09111bcb8d5b234e` |
| `effis_allande_2017_2023.geojson` | earlier burnt areas at Bustantigo (2017, 2023) | `b45188152e2674ed2a7480ee0b8032f6c5f26f34298639caab580a2dda2297de` |
| `effis_asturias_all_years_attributes.json` | attributes of all 2693 EFFIS burnt areas of Asturias, without geometry | `c86222fdccb9d8dda1b73fe81c5865187be7bcf7a21b48ff20c963d06496adfe` |

## Our own files

| File | Content | Made | SHA-256 of the `.shp` |
|---|---|---|---|
| `quick_perimeter_Polygon.shp` (+ `.shx`, `.dbf`, `.prj`) | quick outline of the burn scar drawn by hand in SNAP on the image of 10 April 2026, WGS 84; a working sketch, not a result | 29 Nov 2026 | `6edc9dc3a0c2725576a29d87e7459dfad32a680d98d9583a1790949155de038f` |

## Not yet obtained

| Data | Source | For |
|---|---|---|
| Terrain model Copernicus DEM 30 m and PNOA MDT05 | Copernicus Data Space; CNIG download centre | slope illumination (Q1–Q3) |
| Orthophoto of the 2026 national flight (PNOA; flight 5 July – 19 September 2026, production pending on 30 November 2026) | CNIG download centre, when published | reference data (validation protocol) |
| Sentinel-2 series February–November 2026 and 2023–2025 over the seven fires | Google Earth Engine, collection `COPERNICUS/S2_SR_HARMONIZED` | Q2 |
