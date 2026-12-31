---
title: "6.3 Patches and the boundary of the study area"
---

> **Research route.** Stage 6 of 8 – the fire calendar. We already know the fire history of every place: in which years since 1985 it burnt and how many times. Today we keep only the land our study is about, divide it into fire patches and find the study area in which we will answer the questions. Next comes the vegetation stage.

## Where we are

Last time we got the `fire_history` layer: 17,077 places, each with its fire years recorded.

This layer has two problems.

1. **It holds all the land, without distinction:** forest, fields, meadows, valleys, summits, neighbouring concejos. But the study is only about the mountain slope with shrub that is burnt for pasture.
2. **It holds a lot of rubbish.** 15,036 places are smaller than 5 hectares. Most of them are narrow strips on the edges, where the boundaries of fires of different years almost coincide.

The question of the lesson: **how many real fire patches are there on our land, and are there enough for the answers?**

## Why this matters for the study

We want to compare slopes that burnt once, twice, and three or more times. For the comparison to be honest, each group needs several independent examples.

An independent example is a **fire patch**: a whole piece of slope with one fire history. Everything inside a patch burnt in the same years, so a patch is one example, however many hectares it has.

The study plan sets two rules, written down before the count:

- each group must have at least **8 patches**; with fewer, the spread within the group cannot be estimated;
- the study area is **the smallest square** around the 2026 burnt area where this holds: first 10 × 10 km, if that is not enough 15 × 15 km, and so on.

Today we apply these rules.

## What we will have at the end

- `work/land_10km.gpkg` – our land in the 10 × 10 km square.
- `work/patches_10km.gpkg` – **the main result**: fire patches of at least 5 hectares, each with its own fire history.
- `work/small_pieces_10km.gpkg` – pieces smaller than 5 hectares: we do not count them, but we show them.
- An answer: how many patches there are in each group, and whether the 10 km square is enough.

Skill: building a mask of land from several conditions, and joining pieces with the same history into connected patches.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. We need the layers `fire_2026`, `fire_history`, `MFE_12`, `mdt02_bustantigo` and the concejos layer `ideas_concejos — concejos`. They are all already in the project.
- About 300 MB of disk space.
- Time: two and a half hours.

## Research

The work goes in three steps: **cut away the extra land → join the patches → count.**

### First: cut away the extra land

Our land must meet four conditions. Each one cuts away something of its own.

| Condition | What it cuts away | Where we take it from |
|---|---|---|
| inside a square around the 2026 burnt area | everything far away | we build it ourselves |
| in Allande or Tineo | neighbouring concejos – not our search area | the concejos layer |
| non-forest land | forest, fields, hay meadows, villages: there the land is changed not by fire but by the plough, the scythe and planting | the MFE25 vegetation map, field `UsoMFE` = `Desarbolado` |
| from 400 to 1,200 m | the floors of deep valleys and the summits: there the climate is different, and so is the life of the slope | the MDT02 terrain model |

Non-forest land and boundaries are outlines. Height is a raster. We turn the raster into outlines the same way as the burnt area map: first a raster of "1 – the height fits, 0 – it does not", then outlines of the ones.

The MDT02 model has 2 m cells. Such precision is not needed for the line "above or below 400 m", and the outlines would be made of millions of little steps. So first we coarsen the cells to 10 m, taking the average height. The line will shift by no more than 10 m – a trifle next to a patch of 5 hectares.

### Second: join the patches

When we overlay the fire history on our land, the land will be cut into pieces. Each piece has its own fire years (the `fire_years` field).

But neighbouring pieces with the **same** years are one slope. They were cut by lines that have nothing to do with fire, for example the boundary between two units on the vegetation map. So such pieces have to be joined. The `Dissolve` tool does this.

Only pieces that **touch** each other may be joined. Two pieces with the history "2017,2026" at opposite ends of the square are two different slopes, two patches. The `Keep disjoint features separate` box takes care of this.

Here the sorting of the years in the history of the places comes in useful: for the program, "2017,2026" and "2026,2017" are different values, and such pieces would not be joined.

### Third: count

We count only patches of **at least 5 hectares**. Why 5: it is the smallest fire ESFire30 draws. Everything smaller is mostly strips on the edges of fires, and on them the eight-patch rule would be met falsely. We do not throw away the pieces smaller than 5 hectares silently: we show how many there are and what their area is.

We divide the patches into three groups: burnt once, twice, three or more times. If each group has at least 8, the 10 km square is enough, and nothing more needs to be built.

### What could mislead us

- **Invalid geometries.** If the vegetation map has a shape with an invalid boundary, the overlay will stop. We fix it in advance, as we fixed the burn patch.
- **The edge of the terrain model.** Our MDT02 is four sheets around the fire. The 10 km square lies inside them. A larger square would need more sheets to be downloaded.
- **A forgotten 5 hectare threshold.** Without it there would be thousands of patches, and the rule would be "met" on rubbish.

## The whole path of the lesson as one story

1. We find the centre of the 2026 burnt area and build a 10 × 10 km square around it.
2. Of the square we keep only what is in Allande and Tineo.
3. From the vegetation map we take the non-forest land, fix it, and keep what is in the square.
4. From the terrain model we make outlines of the land between 400 and 1,200 m and keep the non-forest land only at these heights. This is our land.
5. We overlay the fire history on our land: each piece gets its own fire years.
6. We join neighbouring pieces with the same years into patches.
7. We divide the patches into "at least 5 hectares" and "smaller".
8. We count the patches of at least 5 hectares in each group and check the eight-patch rule.

## How to do it

### Step 1. The centre of the 2026 burnt area

**What we do and why.** The `Centroids` tool puts a point at the centroid of each feature. The `fire_2026` layer has one feature – the burnt patch – so there will be one point. We do not tick `Create centroid for each part`: the patch has four parts (we saw this when we fixed its geometry), and we need one centre for the whole patch.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Project` | `Save` | the project is saved |
| 2 | menu `Processing` | `Toolbox` (macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`) | the `Processing Toolbox` panel |
| 3 | the panel's search field | type `centroids`; in the `Vector geometry` group, double-click `Centroids` | the `Centroids` window |
| 4 | `Input layer` | choose `fire_2026` | |
| 5 | `Create centroid for each part` | do not tick | |
| 6 | `Centroids`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `burn_centre`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | window | `Run`, then `Close` | the layer `burn_centre`, one point |

**Check.** `Identify Features`, a click on the `burn_centre` point. In the `Identify Results` window open `(Derived)`: `X` – about `688469.0`, `Y` – about `4801951.5`.

**What we saw and what it means.** The centre of the burnt area is the point 688,469, 4,801,951 in the metres of our coordinate reference system. It lies six metres from the point 688,474, 4,801,954, at which we looked at the spectrum before and after the fire – in the middle of the slope that burnt in 2026.

### Step 2. The 10 × 10 km square

**What we do and why.** The `Rectangles, ovals, diamonds` tool builds a shape of a given size around each point. We set a rectangle 10,000 m wide and 10,000 m high with no rotation – the result is a 10 × 10 km square with its sides along the coordinate axes.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `rectangles`; in the `Vector geometry` group, double-click `Rectangles, ovals, diamonds` | the `Rectangles, Ovals, Diamonds` window |
| 2 | `Input layer` | choose `burn_centre` | |
| 3 | `Shape` | choose `Rectangle` | |
| 4 | `Width` | type `10000`; `meters` must be shown on the right | |
| 5 | `Height` | type `10000`; `meters` on the right | |
| 6 | `Rotation` | leave `0` | |
| 7 | `Segments` | leave as it is: it does not matter for a rectangle | |
| 8 | `Polygon`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `square_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 9 | window | `Run`, then `Close` | the layer `square_10km` |

**Check.** The `Statistics` panel (menu `View` → `Panels` → `Statistics`), layer `square_10km`, the `ε` button, expression `area($geometry) / 10000` → `OK`: `Sum` – `10000`, which is 10,000 ha = 10 × 10 km.

**What we saw and what it means.** The square lies around the burnt area, with the burnt area in the middle. If we turn on the concejos layer, we can see that part of the square lies in neighbouring concejos. We will now cut it off.

![Figure 1. The 10 × 10 km square square_10km around the 2026 burnt area; in the centre the burn_centre point, the blue outline is the burnt area.](../../images/ch06-03-01-square.jpg)

*Figure 1. The 10 × 10 km square around the 2026 burnt area. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 3. The search area – Allande and Tineo

**What we do and why.** We take two concejos from the concejos layer – Allande and Tineo – and save them to a file of their own. The expression is the same one we used to select them when we checked ESFire30.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group, double-click `Extract by expression` | the `Extract by Expression` window |
| 2 | `Input layer` | choose `ideas_concejos — concejos` | |
| 3 | `Expression` | type `"CONCEJO" IN ('ALLANDE', 'TINEO')` | |
| 4 | `Matching features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `search_area`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | leave `[Skip output]` | |
| 6 | window | `Run`, then `Close` | the layer `search_area`, two features |

**What we saw and what it means.** The `search_area` layer is two concejos, the whole search area.

![Figure 2. The search_area layer – Allande and Tineo – under the square: part of the square can be seen extending beyond their boundaries.](../../images/ch06-03-02-search-area.jpg)

*Figure 2. The search area – Allande and Tineo – and the square. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; base map © OpenStreetMap contributors.*

### Step 4. The square inside Allande and Tineo

**What we do and why.** The `Intersection` tool keeps only the part of the square that lies inside Allande and Tineo, and cuts it along the concejo boundary. It keeps the fields of both layers; we leave the lists `Input fields to keep` and `Overlay fields to keep` empty – then all the fields are kept.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `intersection`; in the `Vector overlay` group, double-click `Intersection` | the `Intersection` window |
| 2 | `Input layer` | choose `square_10km` | |
| 3 | `Overlay layer` | choose `search_area` | |
| 4 | `Input fields to keep` and `Overlay fields to keep` | leave empty | |
| 5 | `Intersection`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `search_square_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | the layer `search_square_10km`, two features |

**Check.** Right-click `search_square_10km` → `Open Attribute Table`: two rows, the `CONCEJO` field holds `ALLANDE` and `TINEO`. The `Statistics` panel (menu `View` → `Panels` → `Statistics`), layer `search_square_10km`, the `ε` button, expression `area($geometry) / 10000` → `OK`: `Sum` – `7680.7`.

**What we saw and what it means.** Of the 10,000 ha of the square, 7,680.7 ha lie in Allande and Tineo: 3,202.1 ha in Allande and 4,478.6 ha in Tineo (this can be seen by selecting a row in the table and looking at `Sum` with the `Selected features only` box ticked). The remaining 2,319 ha are neighbouring concejos, which are not our search area.

![Figure 3. The search_square_10km layer (light blue): the square cut along the boundaries of Allande and Tineo.](../../images/ch06-03-03-search-square.jpg)

*Figure 3. The square cut along the boundaries of Allande and Tineo. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; base map © OpenStreetMap contributors.*

### Step 5. Non-forest land from the MFE25 map

**What we do and why.** From the vegetation map we take the features with `UsoMFE` = `Desarbolado`. The `Extract by attribute` tool does this without an expression: we choose the field, the operator and the value. We write the value exactly as it is written in the map: with a capital letter, without quotation marks.

**Data**

- **The `MFE_12` layer – the official forest map of Asturias, the Mapa Forestal de España 1:25 000 (MFE25).** We downloaded it when we found out what grew on the slope before the fire: the MITECO page "MFE25, base cartográfica IFN4. Principado de Asturias", the archive `mfe_principadodeasturias.zip`; we keep it in `bustantigo/data/mfe25_<date>/mfe_principadodeasturias/`. We read it at the same time: the map is drawn by a photo-interpreter from PNOA orthophotos, who divides the land into units of uniform vegetation (teselas) and describes each one; for Asturias the most recent map is based on images from 2006–2007 and was published in 2012. Licence CC BY 4.0, attribution "© Ministerio para la Transición Ecológica y el Reto Demográfico".
- **The `UsoMFE` field** – the type of land on the map. We did not use it then, so we go through it now. In the Asturias map it has seven values: `Arbolado` (forest), `Arbolado ralo` (sparse forest), `Arbolado disperso` (scattered trees), `Desarbolado` (non-forest land: shrub, heath, natural grassland, rock, scree, bare ground, burnt non-forest land), `Cultivos` (fields and hay meadows), `Artificial` (built-up land, roads) and `Agua` (water). You can see them like this: right-click `MFE_12` → `Properties…` → `Symbology` → `Categorized`, `Value` – `UsoMFE` → `Classify`; all the values of the field appear. Then `Cancel`, so as not to change the layer's colours. We need one value – `Desarbolado`.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by attribute`; in the `Vector selection` group, double-click `Extract by attribute` | the `Extract by Attribute` window |
| 2 | `Input layer` | choose `MFE_12` | |
| 3 | `Selection attribute` | choose `UsoMFE` | |
| 4 | `Operator` | choose `=` | |
| 5 | `Value` | type `Desarbolado` | |
| 6 | `Extracted (attribute)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `mfe_desarbolado`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | `Extracted (non-matching)` | leave `[Skip output]` | |
| 8 | window | `Run`, then `Close` | the layer `mfe_desarbolado` |
| 9 | `Layers` panel | right-click `mfe_desarbolado` → `Show Feature Count` | `[7734]` |

**What we saw and what it means.** 7,734 features of non-forest land across the whole of Asturias. The layer is in the coordinate reference system of the map itself, `EPSG:25830`; this is no problem: in the overlay QGIS will convert it to the system of the square by itself.

![Figure 4. The mfe_desarbolado layer: MFE25 non-forest land across the whole map of Asturias, 7734 features.](../../images/ch06-03-04-mfe-desarbolado.jpg)

*Figure 4. MFE25 non-forest land across the whole of Asturias. Screenshot by the author, QGIS. Data: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; base map © OpenStreetMap contributors.*

### Step 6. We fix the geometries of the non-forest land

**What we do and why.** The vegetation map has a feature with invalid geometry. The overlay would stop on it with the message `has invalid geometry`, so we fix it in advance with the same tool and the same method as the burn patch.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `fix geometries`; in the `Vector geometry` group, double-click `Fix geometries` | the `Fix Geometries` window |
| 2 | `Input layer` | choose `mfe_desarbolado` | |
| 3 | `Repair method` | choose `Structure` | |
| 4 | `Fixed geometries`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `mfe_desarbolado_valid`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | window | `Run`, then `Close` | the layer `mfe_desarbolado_valid`, `[7734]` |

**What we saw and what it means.** The number of features is the same – the repair removes nothing. There was one invalid feature, and now its geometry is recorded according to the rules.

![Figure 5. The mfe_desarbolado_valid layer: the same non-forest land after the geometries were fixed – nothing has changed on the map.](../../images/ch06-03-05-mfe-valid.jpg)

*Figure 5. Non-forest land after the geometries were fixed. Screenshot by the author, QGIS. Data: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; base map © OpenStreetMap contributors.*

### Step 7. Non-forest land in the square

**What we do and why.** We overlay the non-forest land on the square inside Allande and Tineo. What remains is only the non-forest land of our search area within the square. The input layer is the square: the result will be in its coordinate reference system, `EPSG:32629`, like all our layers.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `intersection`; in the `Vector overlay` group, double-click `Intersection` | the `Intersection` window |
| 2 | `Input layer` | choose `search_square_10km` | |
| 3 | `Overlay layer` | choose `mfe_desarbolado_valid` | |
| 4 | `Input fields to keep` and `Overlay fields to keep` | leave empty | |
| 5 | `Intersection`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `mfe_square_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | the layer `mfe_square_10km`, `[35]` |

**Check.** The `Statistics` panel, layer `mfe_square_10km`, expression `area($geometry) / 10000`: `Sum` – `5736.9`.

**What we saw and what it means.** In the square inside Allande and Tineo there are 5,736.9 ha of non-forest land – three quarters of the search area in the square. The layer table shows what kind of land it is: the `DesTipEstr` field almost everywhere holds `Arbustedos` (shrubland) – 5,689.2 ha; a little `Herbazal-Pastizal` (natural grassland) – 35.8 ha – and `Canchales` (scree) – 11.8 ha. This is the mountain slope our question is about: shrub that burns and grows again.

![Figure 6. The mfe_square_10km layer (orange): non-forest land inside the square in Allande and Tineo, 35 features.](../../images/ch06-03-06-mfe-square.jpg)

*Figure 6. Non-forest land in the square. Screenshot by the author, QGIS. Data: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; base map © OpenStreetMap contributors.*

### Step 8. Heights on a 10 m grid

**What we do and why.** We coarsen the terrain model to 10 m cells, averaging the heights. The `Warp (reproject)` tool can do two things at once: convert a raster to another coordinate reference system and set a new cell size. Our MDT02 is in `ETRS89 / UTM zone 29N`, while all our layers are in `EPSG:32629`; we convert it. The resampling method is `Average`: the height of a new cell is the mean of all the old cells that fall into it.

**Data**

- **The `mdt02_bustantigo` layer – the MDT02 terrain model, second coverage.** This is a model of the bare ground without vegetation or buildings: the height above sea level in each 2 × 2 m cell, built from PNOA laser scanning. We downloaded it when we got to know rasters and the terrain model: CNIG, Centro de Descargas, product `MDT02 - 2ª cobertura`, four sheets under the burnt area – 0026-3, 0026-4, 0050-1, 0050-2 – in the system `ETRS89 / UTM zone 29N`; we keep them in `bustantigo/data/mdt02_<date>/`. When we looked inside the raster, we put the four sheets together into one virtual raster, `work/mdt02_bustantigo.vrt` – that is the one we use. Empty cells (NoData) in MDT02 are recorded as the number −32767. Licence CC BY 4.0, attribution "Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es".

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `warp`; in the `GDAL` → `Raster projections` group, double-click `Warp (reproject)` | the `Warp (Reproject)` window |
| 2 | `Input layer` | choose `mdt02_bustantigo` | |
| 3 | `Source CRS` | leave empty: QGIS will take the system from the file | |
| 4 | `Target CRS`, the system selector icon on the right | find `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | |
| 5 | `Resampling method to use` | choose `Average` | |
| 6 | `Nodata value for output bands` | leave empty | |
| 7 | `Output file resolution in target georeferenced units` | type `10` | |
| 8 | `Reprojected`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `dem10`, type `TIF files (*.tif)` → `Save` | |
| 9 | window | `Run`, then `Close` | the layer `dem10` |

**Check.** Right-click `dem10` → `Properties…` → the `Information` tab: size `2765` × `1937` cells, cell size `10` × `-10`, system `EPSG:32629`. `OK`.

**What we saw and what it means.** The same terrain, but the cells are twenty-five times larger in area. To the eye the picture has hardly changed: the valleys and ridges are in place. The small details of a couple of metres, which we do not need for the 400 m line, have gone.

![Figure 7. The dem10 layer: the terrain model on a 10 m grid; light is high, dark is low; the valleys show as dark branches.](../../images/ch06-03-07-dem10.jpg)

*Figure 7. The terrain model on a 10 m grid. Screenshot by the author, QGIS. Data: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 9. The "from 400 to 1,200 m" raster

**What we do and why.** In the raster calculator we write a condition. A comparison in the calculator gives 1 if the condition is true and 0 if it is not. `AND` requires both conditions to hold at once. So a cell gets 1 only if its height is at least 400 and at most 1,200 m.

An example by hand. A cell at a height of 650 m: 650 ≥ 400 – 1; 650 ≤ 1200 – 1; 1 AND 1 = 1. A cell in a valley, at 320 m: 320 ≥ 400 – 0; 0 AND anything = 0.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `raster calculator`; in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button on the right | tick only `dem10`, `OK` | one layer selected |
| 3 | `Expression` | type `("dem10@1" >= 400) AND ("dem10@1" <= 1200)` | |
| 4 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `band_400_1200`, type `TIF files (*.tif)` → `Save` | |
| 5 | window | `Run`, then `Close` | the layer `band_400_1200` |

**Check.** `Identify Features`, a click on a `band_400_1200` cell in the middle of the 2026 burnt area: the value `1`. A click on a cell of the other colour on the floor of any deep valley: `0`.

**What we saw and what it means.** The map shows a raster of two colours: slopes at middle heights are ones; the floors of deep valleys and the rare summits above 1,200 m are zeros. Beyond the edge of the MDT02 sheets there are no cells at all.

![Figure 8. The band_400_1200 layer: white is a height from 400 to 1200 m (1), black is lower or higher (0).](../../images/ch06-03-08-band.jpg)

*Figure 8. The "from 400 to 1,200 m" raster. Screenshot by the author, QGIS. Data: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 10. The height raster – into outlines

**What we do and why.** We draw round the patches of zeros and ones, as we did with the burnt area map. Here we do not tick 8-connectedness: we need only the area of suitable land, not separate patches, so it does not matter whether parts that touch at a corner become one polygon or two.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `polygonize`; in the `GDAL` → `Raster conversion` group, double-click `Polygonize (raster to vector)` | the `Polygonize (Raster to Vector)` window |
| 2 | `Input layer` | choose `band_400_1200` | |
| 3 | `Band number` | leave `Band 1` | |
| 4 | `Name of the field to create` | leave `DN` | |
| 5 | `Use 8-connectedness` | do not tick | |
| 6 | `Vectorized`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `band_polygons`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | window | `Run`, then `Close` | the layer `band_polygons`, `[59]` |

**What we saw and what it means.** 59 polygons: patches of land between 400 and 1,200 m and patches above or below.

![Figure 9. The band_polygons layer: the same raster as outlines, 59 polygons.](../../images/ch06-03-09-band-polygons.jpg)

*Figure 9. The height raster as outlines. Screenshot by the author, QGIS. Data: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 11. We keep the heights from 400 to 1,200 m

**What we do and why.** We keep the polygons with `DN` = 1.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group, double-click `Extract by expression` | the `Extract by Expression` window |
| 2 | `Input layer` | choose `band_polygons` | |
| 3 | `Expression` | type `"DN" = 1` | |
| 4 | `Matching features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `band_in`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | leave `[Skip output]` | |
| 6 | window | `Run`, then `Close` | the layer `band_in`, `[24]` |

**What we saw and what it means.** 24 polygons of land between 400 and 1,200 m. There are no invalid geometries here: without 8-connectedness the polygons do not touch themselves at a corner, so there is nothing to fix.

![Figure 10. The band_in layer: only the polygons with a height from 400 to 1200 m remain, 24 features.](../../images/ch06-03-10-band-in.jpg)

*Figure 10. Heights from 400 to 1,200 m. Screenshot by the author, QGIS. Data: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 12. The land of the study

**What we do and why.** We overlay the non-forest land of the square on the heights from 400 to 1,200 m. This is the last of the four conditions: the result is the land of the study.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `intersection`; in the `Vector overlay` group, double-click `Intersection` | the `Intersection` window |
| 2 | `Input layer` | choose `mfe_square_10km` | |
| 3 | `Overlay layer` | choose `band_in` | |
| 4 | `Input fields to keep` and `Overlay fields to keep` | leave empty | |
| 5 | `Intersection`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `land_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | the layer `land_10km`, `[34]` |
| 7 | menu `Project` | `Save` | the project is saved |

**Check.** The `Statistics` panel, layer `land_10km`, expression `area($geometry) / 10000`: `Sum` – `5670.9`.

**What we saw and what it means.** The land of the study in the 10 km square is 5,670.9 ha. The height condition cut only 66 ha off the non-forest land (5,736.9 − 5,670.9): almost all the shrub in the square lies between 400 and 1,200 m anyway. This agrees well with the 2026 fire lying between 460 and 1,090 m.

![Figure 11. The land_10km layer (dark, inside the square): the land of the study – non-forest, from 400 to 1200 m, in Allande and Tineo.](../../images/ch06-03-11-land.jpg)

*Figure 11. The land of the study. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 13. The fire history on the land of the study

**What we do and why.** We overlay the fire history of every place on the land of the study. The input layer is `fire_history`: then each piece of the result will have the history fields `fire_years`, `n_fires`, `last_year`. The pieces of `fire_history` outside the land of the study drop away by themselves.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `intersection`; in the `Vector overlay` group, double-click `Intersection` | the `Intersection` window |
| 2 | `Input layer` | choose `fire_history` | |
| 3 | `Overlay layer` | choose `land_10km` | |
| 4 | `Input fields to keep` and `Overlay fields to keep` | leave empty | |
| 5 | `Intersection`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `burnt_land_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`; wait about ten seconds; then `Close` | the layer `burnt_land_10km`, `[2024]` |

**Check.** The `Statistics` panel, layer `burnt_land_10km`, expression `area($geometry) / 10000`: `Sum` – `4495.1`.

**What we saw and what it means.** Of the 5,670.9 ha of the land of the study, 4,495.1 ha have burnt at least once since 1985 – 79%. 1,175.8 ha have not burnt. Four fifths of the mountain shrub around Bustantigo has been through fire since 1985.

![Figure 12. The burnt_land_10km layer: the fire history on the land of the study, 2024 pieces.](../../images/ch06-03-12-burnt-land.jpg)

*Figure 12. The fire history on the land of the study. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 14. We join pieces with one history into patches

**What we do and why.** The `Dissolve` tool joins features with the same value of a chosen field. The field is `fire_years`. The `Keep disjoint features separate` box is hidden in the `Advanced Parameters` section at the bottom of the window: the section has to be opened. With this box ticked, pieces with the same history that do not touch each other remain separate patches.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `dissolve`; in the `Vector geometry` group, double-click `Dissolve` | the `Dissolve` window |
| 2 | `Input layer` | choose `burnt_land_10km` | |
| 3 | `Dissolve field(s)`, the `…` button on the right | tick only `fire_years`, `OK` | the field shows `1 field(s) selected` |
| 4 | bottom of the window, `Advanced Parameters` | click the triangle to open the section | the `Keep disjoint features separate` box is visible |
| 5 | `Keep disjoint features separate` | tick it | |
| 6 | `Dissolved`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `patches_all_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | window | `Run`, then `Close` | the layer `patches_all_10km`, `[4884]` |

**What we saw and what it means.** The 2,024 pieces were joined and then fell apart again into 4,884 connected patches. There are more patches than pieces because many `fire_history` pieces are several separate parts of one history in different places, and now each connected part is a patch of its own. The area has not changed: joining adds nothing and takes nothing away (check `Sum` in the `Statistics` panel: again `4495.1`).

![Figure 13. The patches_all_10km layer: pieces with the same history joined into connected patches, 4884.](../../images/ch06-03-13-patches-all.jpg)

*Figure 13. Pieces with one history joined into patches. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 15. Patches of at least 5 hectares

**What we do and why.** We divide the patches into two files: at least 5 hectares (50,000 m²) – these are patches; smaller – pieces that do not count as patches. We save the second file too: the plan requires us to show how many there are and what their area is.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group, double-click `Extract by expression` | the `Extract by Expression` window |
| 2 | `Input layer` | choose `patches_all_10km` | |
| 3 | `Expression` | type `area($geometry) >= 50000` | |
| 4 | `Matching features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `patches_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `small_pieces_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | the layers `patches_10km` and `small_pieces_10km` |
| 7 | `Layers` panel | right-click each → `Show Feature Count` | `patches_10km` `[209]`; `small_pieces_10km` `[4675]` |

**Check.** 209 + 4,675 = 4,884 – all the patches have gone into the two files. The `Statistics` panel, expression `area($geometry) / 10000`: for `patches_10km` `Sum` – `2705.9`, for `small_pieces_10km` – `1789.2`; together 4,495.1.

**What we saw and what it means.** There are 209 real patches of at least 5 hectares, holding 2,705.9 ha of burnt land. Another 4,675 pieces smaller than 5 hectares take up 1,789.2 ha – two fifths of the burnt land. That is a lot, and it is important to say so honestly: on this land fire has passed so often and so unevenly that its histories are broken into small scraps. We will answer the questions with the patches of at least 5 hectares, and show the area of the pieces next to each answer.

![Figure 14. The layers patches_10km (209 patches of at least 5 hectares) and small_pieces_10km (4675 pieces smaller than 5 hectares).](../../images/ch06-03-14-patches.jpg)

*Figure 14. Patches of at least 5 hectares and small pieces. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 16. How many patches in each group

**What we do and why.** We count the patches of at least 5 hectares by the number of fires: one, two, three or more. This is the check of the rule.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | select the `patches_10km` layer | |
| 2 | menu `Edit` → `Select` | `Select Features by Expression…`; expression `"n_fires" = 1` → `Select Features`, `Close` | |
| 3 | right-click `patches_10km` → `Open Attribute Table` | read the title | `Selected: 64` |
| 4 | `Statistics` panel, layer `patches_10km`, expression `area($geometry) / 10000`, the `Selected features only` box ticked | read `Sum` | `1119.4` |
| 5 | menu `Edit` → `Select` | `Select Features by Expression…`; expression `"n_fires" = 2` → `Select Features`, `Close` | the table title shows `Selected: 70` |
| 6 | `Statistics` panel | read `Sum` | `938.3` |
| 7 | menu `Edit` → `Select` | `Select Features by Expression…`; expression `"n_fires" >= 3` → `Select Features`, `Close` | the table title shows `Selected: 75` |
| 8 | `Statistics` panel | read `Sum` | `648.1` |
| 9 | menu `Edit` → `Select` | `Deselect Features from All Layers` | the selection is cleared |

**What we saw and what it means.**

| How many times it has burnt since 1985 | Patches of at least 5 ha | Area, ha |
|---|---|---|
| 1 | 64 | 1,119.4 |
| 2 | 70 | 938.3 |
| 3 or more | 75 | 648.1 |

Each group has far more than eight patches: from 64 to 75. The rule is met already for the smallest square, 10 km. So **the study area is the 10 × 10 km square around the 2026 burnt area**, inside Allande and Tineo, on non-forest land between 400 and 1,200 m. A larger square is not needed, and the groups "two" and "three or more" will not have to be merged: we can answer the question about bare ground as a question about a trend – one, two, three or more fires.

### Step 17. We check on a familiar place

**What we do and why.** The slope below Bustantigo, the point 688474, 4801954. Last time we saw here a piece of 132 ha with the history "2017,2026". Now, on the land of the study, it should become a patch with the same history, but smaller: part of that piece lay outside the non-forest land.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | bottom of the QGIS window, the `Coordinate` field | type `688474,4801954`, Enter | the map is centred on the point |
| 2 | the `Scale` field | type `1:5000`, Enter | |
| 3 | `Layers` panel | select the `patches_10km` layer | |
| 4 | toolbar | `Identify Features`, a click in the centre of the map | the `Identify Results` window |
| 5 | `Identify Results` window | read `fire_years` and, in `(Derived)`, `Area (Cartesian)` | `fire_years` = `2017,2026`; area about 17 ha (QGIS chooses the units and rounding itself: it may show `17 ha` or about `167000 m²`) |

**What we saw and what it means.** The patch under the point burnt in 2017 and 2026, as it should, and covers about 17 ha. The rest of the earlier 132 ha piece is either not non-forest land on the MFE25 map or separate patches with the same history: the largest "2017,2026" patch in the square is 101.8 ha.

![Figure 15. The Identify Results window on the slope below Bustantigo: a patches_10km patch with the history 2017,2026, n_fires 2, area 17 ha.](../../images/ch06-03-15-identify.jpg)

*Figure 15. A patch on the slope below Bustantigo: the years 2017 and 2026. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026).*

### Step 18. We look at the patches on the map

**What we do and why.** We colour the patches by the number of fires and lay the square on top, to see the study area as a whole.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `patches_10km` → `Properties…` → the `Symbology` tab | |
| 2 | top list | choose `Categorized` | |
| 3 | `Value` | choose `n_fires` | |
| 4 | `Color ramp` | choose `Reds` | |
| 5 | button at the bottom | `Classify` | rows 1, 2, 3, 4, 5 |
| 6 | window | `OK` | the patches are coloured |
| 7 | `Layers` panel | right-click `square_10km` → `Properties…` → `Symbology`; `Simple Fill`; `Fill style` – `No Brush`; `Stroke width` – `0.8` → `OK` | the square shows as a single frame |
| 8 | `Layers` panel | untick all layers except `patches_10km`, `land_10km`, `square_10km` and the base map | |
| 9 | menu `Project` | `Save` | the project is saved |

**What we saw and what it means.** Inside the frame of the square the land of the study is grey, with red patches on it. The light patches, which burnt once, are larger; the dark ones, which burnt three or more times, are smaller and gathered on the same slopes. The white places inside the square are forest, fields, hay meadows, valleys and the land of neighbouring concejos: they are not part of the study.

![Figure 16. The patches_10km patches coloured by the number of fires (1 – 64, 2 – 70, 3 – 56, 4 – 15, 5 – 4), on the land of the study inside the frame of the 10 km square.](../../images/ch06-03-16-map-square.jpg)

*Figure 16. Patches by number of fires on the land of the study. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

![Figure 17. The same, closer: the 2026 burnt area (blue outline) lies on patches with different histories.](../../images/ch06-03-17-map-zoom.jpg)

*Figure 17. The 2026 burnt area on patches with different histories. Screenshot by the author, QGIS. Data: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 19. We write it in the log

**What we do and why.** The log is the memory of the project: what we took, what we did and what we got.

We open `bustantigo/log.txt` and add at the end, with the date and our own numbers instead of `...`:

```
## Fire patches and the study area — <date>
- square 10 x 10 km around the centroid of the 2026 burn (..., ...): work/square_10km.gpkg; in Allande and Tineo: ... ha
- non-forest land, MFE25 UsoMFE = Desarbolado, in the square: ... ha; between 400 and 1200 m (MDT02 averaged to 10 m): work/land_10km.gpkg, ... ha
- fire history on that land: work/burnt_land_10km.gpkg, ... ha burnt at least once since 1985; not burnt ... ha
- Dissolve by fire_years, disjoint parts kept separate: ... connected pieces; patches of at least 5 ha: work/patches_10km.gpkg, ..., ... ha; smaller pieces: work/small_pieces_10km.gpkg, ..., ... ha
- patches by number of fires: 1 fire ..., 2 fires ..., 3 or more ...; rule of 8 patches per group: met with the 10 km square
- check: point 688474, 4801954: patch with fire_years ..., ... ha
- limit: MFE25 is drawn on images of 2006-2007; pieces smaller than 5 ha are reported, not used in the answers
```

## What we got and what it means

| | Area, ha |
|---|---|
| 10 × 10 km square | 10,000.0 |
| of which in Allande and Tineo | 7,680.7 |
| non-forest land (MFE25 `Desarbolado`) | 5,736.9 |
| from 400 to 1,200 m – **the land of the study** | 5,670.9 |
| burnt at least once since 1985 | 4,495.1 |
| in patches of at least 5 ha | 2,705.9 |
| in pieces smaller than 5 ha | 1,789.2 |
| not burnt since 1985 | 1,175.8 |

**The study area is the 10 km square.** It holds 209 fire patches of at least 5 hectares: 64 burnt once, 70 twice, 75 three or more times (of them, 56 three times, 15 four times, 4 five times). The eight-patch rule is met with a large margin.

**What this means for the questions.**

- We have all three groups, and each has dozens of patches. So we can compare places with one, two and three fires, and we will calculate the intervals from patches.
- The land of the study is almost entirely shrub. It is the very slope the question is about: shrub, fire and what comes after it.
- Four fifths of this land has burnt in forty years. Repeated fire here is not the exception but the ordinary life of the slope.

**What the lesson does not give.** Two fifths of the burnt land lies in pieces smaller than 5 hectares and will not go into the answers. That is the price of an honest rule: no comparison can be built on slivers. For now the unburnt land is one piece – 1,175.8 ha; we will divide it by classes of aspect and slope when we compare burnt land with unburnt land.

## Three questions

1. Why do we count patches and not cells or hectares?

   :::{dropdown} Answer
   The cells of one patch burnt in the same years and grow in the same conditions, so they are not independent – they are one observation broken into thousands of parts. If we counted cells, it would seem that there are millions of observations, and the intervals would come out deceptively narrow. A patch is far more independent than a cell: different patches have lived through different histories. But patches are not fully independent either: the patches of one large fire burnt on the same day. We will take this into account in the conclusions.
   :::

2. What is the `Keep disjoint features separate` box in `Dissolve` for?

   :::{dropdown} Answer
   Without it, `Dissolve` would join all the pieces with the same history into one feature, even if they lie at opposite ends of the square. There would be one "patch" for each history, and there would be as many patches as different histories, not as many as connected pieces of land. The eight-patch rule would count the wrong thing.
   :::

3. The 10 km square passed the rule with a margin. Why did we not take a larger square – it would have had even more patches?

   :::{dropdown} Answer
   The rule was written before the count: the smallest square that passes. The larger the square, the more land with other conditions it holds – other slopes, other heights, other owners – and the harder it is to separate the effect of fire from everything else. Taking more than is needed would mean choosing the study area after seeing the data, and that is exactly what the plan does not allow.
   :::

## Why we can trust it

- **The rule was written in advance.** The square rule, the definition of non-forest land and the 5 hectare threshold are written in the study plan and were registered on OSF before the fire history was calculated by place. The way the rule is applied (the centre, the square, heights on a 10 m grid) was written in the decision log before the study area was recorded.
- **The areas add up at every step.** Joining into patches did not change the area of burnt land (4,495.1 ha before and after); the patches and the small pieces together give the same 4,495.1 ha; 209 + 4,675 = 4,884 (steps 14 and 15).
- **A familiar point.** On the slope below Bustantigo the patch kept the history "2017,2026" (step 17).
- **A margin on the rule.** The smallest group has 64 patches against the eight needed. Even if ESFire30 missed a fire somewhere and a patch ended up in the wrong group, each group would still have dozens of patches.
- **What has not been checked.** The MFE25 map was drawn from images of 2006–2007: where shrub has since grown into forest or become pasture, it does not know. We will check this with the laser: the height of the vegetation will show where there is shrub now and where there are trees.

## Worth knowing

The centroid of a shape does not have to lie inside it. In a horseshoe or a crescent it falls in the empty space between the ends. The centroid of our burnt patch lies inside it – we saw this on the map – but for patches of complicated shape this is not always so. That is why QGIS has, next to `Centroids`, the `Point on surface` tool: it places a point that is guaranteed to lie on the shape itself [1].

## Programmer's tips

**Reusing expressions in the `Statistics` panel.** We typed the expression `area($geometry) / 10000` many times. In the expression window (the `ε` button), the middle list has a `Recent` group: it holds the latest expressions, and a double-click inserts the one you need without typing. This saves time and protects against typos when the same expression is needed in a dozen places.

## New terms

| Term | What it is |
|---|---|
| Search area | the land inside which the plan allows the study area to be sought: Allande and Tineo. |
| Study area | the land on which we answer the questions: the 10 km square, non-forest land from 400 to 1,200 m. |
| Mask | a layer that keeps the land we need and cuts away all the rest. |
| Centroid | the balance point of a shape. |
| Fire patch | a connected piece of the land of the study with one fire history, of at least 5 hectares. |
| Average resampling | a way of recalculating a raster onto larger cells, in which the value of a new cell is the mean of the old cells inside it. |
| Connectedness (disjoint / connected) | whether parts touch each other along a border; disconnected parts with one history are different patches. |

## Possible mistakes

- **The overlay stopped with the message `has invalid geometry`.** The input layer was not fixed. Pass it through `Fix geometries` (method `Structure`) and repeat the overlay on the fixed layer.
- **`patches_all_10km` has far fewer features than 4,884.** `Keep disjoint features separate` was not ticked: the `Advanced Parameters` section in the `Dissolve` window was not opened. Repeat step 14.
- **`mfe_desarbolado` has zero features.** The value in `Value` is not written as in the map: it must be `Desarbolado` with a capital letter, without quotation marks or spaces.
- **The square came out tiny or huge.** In the `Rectangles, ovals, diamonds` window the units to the right of `Width` and `Height` are not `meters`. Choose `meters` and repeat step 2.
- **The `dem10` layer is empty or black.** `Target CRS` was not chosen, or `10` was not typed in `Output file resolution`. Repeat step 8.
- **An error in the expression in the raster calculator.** The layer name in quotation marks must match the name in the `Layers` panel and end in `@1` – the band number: `"dem10@1"`.
- **There are 210 patches, not 209 (71, not 70, in the "two fires" group).** This happens if the fire history was built from a fires layer with a different feature order: the slivers on the edges are cut slightly differently. The area of the land of the study is the same, the burnt area changes by less than a hectare, and the eight-patch rule is met with the same margin.

## Exercise

How many patches of at least 5 hectares contain the 2026 fire, and which of them is the largest? Hint: the expression `"fire_years" LIKE '%2026%'` selects the patches whose history includes 2026; the `%` sign means "any characters in this place".

:::{dropdown} Answer
33 patches. The largest is 101.8 ha with the history "2017,2026": a slope that burnt in 2017 and again nine years later. Next come 29.7 ha ("2012,2026") and 23.1 ha ("2026" – land burning for the first time since 1985). The 2026 fire spread over 33 patches with different past histories – which is why one and the same fire will give us a comparison of slopes that burnt once, twice and many times.
:::

## What we can do now

- Build a centre point and a square of a given size around it.
- Make a mask of land from several conditions: boundaries, a vegetation map, heights.
- Coarsen a raster by averaging and turn a height condition into outlines.
- Join pieces with the same field value into connected patches.
- Apply a rule for choosing the study area written in advance, and check it by group.

## What we saved

In the folder `bustantigo/work/`:

- `burn_centre.gpkg` – the centre of the 2026 burnt area: 688,469, 4,801,951.
- `square_10km.gpkg` – the 10 × 10 km square around the centre.
- `search_area.gpkg` – Allande and Tineo.
- `search_square_10km.gpkg` – the square inside Allande and Tineo: 7,680.7 ha.
- `mfe_desarbolado.gpkg` – MFE25 non-forest land across the whole of Asturias: 7,734 features.
- `mfe_desarbolado_valid.gpkg` – the same with fixed geometries.
- `mfe_square_10km.gpkg` – non-forest land in the square: 5,736.9 ha.
- `dem10.tif` – the MDT02 terrain model on a 10 m grid.
- `band_400_1200.tif` – the raster "1 – from 400 to 1,200 m".
- `band_polygons.gpkg` – this raster as outlines: 59 polygons.
- `band_in.gpkg` – land from 400 to 1,200 m: 24 polygons.
- `land_10km.gpkg` – **the land of the study**: 5,670.9 ha.
- `burnt_land_10km.gpkg` – the fire history on the land of the study: 2,024 pieces, 4,495.1 ha.
- `patches_all_10km.gpkg` – all the connected patches: 4,884.
- `patches_10km.gpkg` – **fire patches of at least 5 hectares**: 209, 2,705.9 ha.
- `small_pieces_10km.gpkg` – pieces smaller than 5 hectares: 4,675, 1,789.2 ha.

The project `bustantigo.qgz` is saved with the patches coloured by the number of fires and the frame of the square.

## Sources

1. Background reading: QGIS 4.4 documentation, the tools `Centroids`, `Rectangles, ovals, diamonds`, `Intersection`, `Dissolve`, `Warp (reproject)`, `Raster calculator`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (accessed 26 December 2026).
2. MITECO. Mapa Forestal de España 1:25 000, Principado de Asturias. Drawn from PNOA orthophotos of 2006–2007, published in 2012. <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> (downloaded on 5 December 2026). Licence CC BY 4.0. © Ministerio para la Transición Ecológica y el Reto Demográfico.
3. CNIG. Modelo Digital del Terreno MDT02, segunda cobertura. <https://centrodedescargas.cnig.es> (downloaded on 8 December 2026). Licence CC BY 4.0.
4. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035 ; data: ESFire30, version 3 (26 May 2026), Zenodo, CC BY 4.0, https://doi.org/10.5281/zenodo.20257001

The 2026 burnt area map was built from Sentinel-2 images: Contains modified Copernicus Sentinel data (2026).
