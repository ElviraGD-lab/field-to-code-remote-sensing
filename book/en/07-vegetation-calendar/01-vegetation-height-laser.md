---
title: "7.1 Vegetation height by laser"
---

> **Research route.** Stage 7 of 8 – the vegetation calendar. We know the fire history of every place since 1985 and the boundary of the study area: a 10 × 10 km square with 209 patches. Now we need the other half of the answer: what grows on those patches. Today we take the ready-made vegetation height maps of two laser surveys, of 2012 and 2020–21, and check whether they can be compared with each other.

## Where we are

For every place of the study area we have written down how many times it burnt and when. But our question is what fire does to the slope: whether the shrub comes back. So for every place we need to know whether it has shrub.

A satellite with 10–20 m pixels tells a bush from grass badly: we saw this when we looked at the reflectance curves. A bush has another property that grass does not have – height. Height is measured by a laser from an aircraft.

The question of the lesson: **how does an aircraft measure the height of a bush, and can two surveys made nine years apart be put side by side?**

## Why this matters for the study

In the research plan, shrub is vegetation from 0.5 to 5 m high. Below half a metre is "low": grass, bare ground or young regrowth. From 5 m up are trees [1].

To answer in how many years shrub comes back after a fire, we will look at the share of shrub on patches with different numbers of years since fire. The height for this comes from the three laser surveys of the country: 2012, 2020–21 and 2024–26.

The three surveys were made with three different instruments. If one instrument sees a bush and another does not, we will take the difference between instruments for growth of shrub. So the first thing we do with height is not to read answers but to check the surveys themselves.

## What we will have at the end

- Four sheets of the ready-made vegetation height map MDSnV2,5 in the folder `data/mdsnv_<date>/`: two sheets of the first survey and two of the second.
- `work/veg_height_2012.tif` and `work/veg_height_2021.tif` – vegetation height on our square at two dates.
- `work/shrub_2012.tif` and `work/shrub_2021.tif` – the rasters "shrub: yes or no".
- Two numbers for each survey: on what share of the land of the study the survey saw anything at all, and what share of the land is shrub.
- The flight months of the three surveys, written in the log.

What we learn: to read a laser survey product and to check whether two surveys are comparable before looking for change between them.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project must have two layers from the lesson on patches and the study area: `square_10km`, the 10 × 10 km square, and `land_10km`, the land of the study, 5,670.9 ha.
- The file `work/effis_294223_wgs84.geojson` – the outline of the burnt area in degrees. We made it when we downloaded the terrain model.
- About 700 MB of disk space.
- A calculator.
- Time: two hours, about twenty minutes of them for the download.

## Research

### How a laser measures height

Let us start with the simplest. The aircraft flies over the slope and sends short laser pulses down. A pulse reaches the surface, is reflected and comes back. The instrument measures the travel time. The speed of light is known, so the time gives the distance. The position of the aircraft at every moment is known too. So every pulse gives a point with three coordinates: x, y and the height above sea level.

Such an instrument is called a lidar (LiDAR, light detection and ranging). We have met it already: the MDT02 terrain model is made from these same points.

Now the main thing. A pulse is not a needle but a spot some tens of centimetres wide. If there is a bush in the way, part of the light is reflected by the branches and part passes between them and reaches the ground. The instrument records two returns: the first from the bush, the last from the ground.

Then software sorts all the points into classes: ground; low, medium and high vegetation; buildings. The vegetation height at a place is a difference: the height of the vegetation point minus the height of the ground under it.

### The ready-made map: MDSnV2,5

For the first two surveys we do not need to compute this difference ourselves. The National Geographic Institute of Spain (IGN) has done it and published the raster MDSnV2,5 (modelo digital de superficies normalizado de vegetación). Each 2.5 × 2.5 m cell holds the vegetation height above the ground in metres [2].

One property of this raster must be understood at once. If no vegetation point fell into a cell, the cell holds NoData – "no data". This is not zero. It means: at this place the laser found nothing above the ground. There can be two reasons:

- there really is only ground, rock or low grass;
- there is a bush, but no pulse hit it, or the software took its points for ground.

One raster cannot tell these two reasons apart. Let us remember this: further down it becomes the main point.

### Three surveys – three instruments

| | First survey | Second survey | Third survey |
|---|---|---|---|
| Points per square metre | 0.5 | 1 (over Asturias) | 5 |
| Height error, RMSE z | 0.2 m (Asturias) | 0.15 m (Asturias) | no more than 0.1 m (required of the survey) |
| Ready-made vegetation height map, MDSnV2,5 | we take it in this lesson | we take it in this lesson | in the plan we compute the height ourselves from the points [1] |

The numbers are from the pages of the PNOA-LiDAR project [3]. When exactly the aircraft flew over Asturias we will read ourselves in step 4.

Look at the second row. Half a point per square metre is one pulse per two square metres. A gorse bush one metre wide may simply not be touched by such a survey. With one point per metre the chances double. With five they are ten times higher.

From this comes the expectation that we write down before computing: **the first survey must see less low vegetation than the second, even if nothing has changed on the slope.** How much less, the numbers will show.

### What we will compute

For each of the two surveys, on the land of the study only (5,670.9 ha):

1. On what share of the land the raster has a value, that is, the laser found something above the ground.
2. What share of the land is shrub, from 0.5 to 5 m.

If the first number is close in the two surveys, the surveys can be compared directly. If it is very different, we will first have to measure how much of this difference comes from the instrument. That is separate work, and it lies ahead.

### What could mislead us

- **NoData is not zero.** The mean height of the cells with a value says nothing about the cells without one. So we compute not the mean height but shares of area.
- **Another coordinate reference system.** The MDSnV2,5 sheets are in `EPSG:25829`, our project is in `EPSG:32629`. On our area they differ by less than a metre, and QGIS overlays them by itself. We do not reproject the raster: its 2.5 m grid becomes the grid of all further computations [1].
- **The season.** In summer bracken and grass are higher than in winter. So we write down the flight months before reading the heights.

## The whole path of the lesson as one story

First, briefly, what we will do and in what order. The order is simple: download – load everything at once – check – and only then work.

1. **We download** four files: two sheets of the first survey and two of the second. Our square lies on the join of sheets 0026 and 0050, hence two sheets of each.
2. **We load** all four files into the QGIS project, one by one, and give each layer a short name at once. The files have long and similar names, and it is easy to mix them up. The short name says the main thing: which survey and which sheet.
3. **We check** all four layers: we read the passport of each. We make sure they have one coordinate reference system, one grid and one code for empty cells.
4. **We find the flight months** and write them in the log – before reading the heights.
5. **We join** the two sheets of the first survey into one layer, then the two sheets of the second survey into another.
6. **We cut** our 10 × 10 km square out of each. We get two vegetation height rasters: 2012 and 2020–21.
7. **We look** at both rasters at one place.
8. **We make** a raster "shrub: yes or no" from each height raster.
9. **We count**, on the land of the study, how many cells have a value and how many of them are shrub.
10. **We compare** the two surveys and decide what can be done with them next.

The names of the layers in this lesson:

| Short layer name | What it is |
|---|---|
| `h2012_0026` | first survey (2012), sheet 0026 |
| `h2012_0050` | first survey (2012), sheet 0050 |
| `h2021_0026` | second survey (2020–21), sheet 0026 |
| `h2021_0050` | second survey (2020–21), sheet 0050 |
| `mdsnv_2012` | the two sheets of the first survey as one layer |
| `mdsnv_2021` | the two sheets of the second survey as one layer |
| `veg_height_2012` | vegetation height on our square, first survey |
| `veg_height_2021` | vegetation height on our square, second survey |
| `shrub_2012` | shrub (1) or not shrub (0), first survey |
| `shrub_2021` | shrub (1) or not shrub (0), second survey |

The letter `h` is for height. The name of the second survey has 2021 in it: it is shorter. We remember that it ran from November 2020 to July 2021.

## How to do it

All the tools are in QGIS, in the `Processing Toolbox` panel. If it is not visible: menu `Processing` → `Toolbox`.

### Step 1. We download the four sheets

**What we do and why.** We take the vegetation height map from the original source – the Centro de Descargas of CNIG. We took the terrain model from there, and the path is the same: we upload the outline of the burnt area to the site, choose the product, and the site shows the sheets that this outline touches. Only now there are two products: the first survey and the second. From each we take two sheets: 0026 and 0050.

**Data**

- **MDSnV2,5** – a raster of vegetation height above the ground. Cell 2.5 × 2.5 m, values in metres. Made by IGN from the points of the PNOA-LiDAR laser survey that the software assigned to vegetation [2].
- **Where from:** Centro de Descargas of CNIG, two products – first coverage and second coverage. The addresses of the product pages are in the sources [2].
- **When downloaded in the book:** 18 December 2026.
- **A sheet** is a sheet of the MTN50 map. The number is the same as the sheets of the terrain model had: `0026` and `0050`.
- **Where it lies on our disk:** `bustantigo/data/mdsnv_<date>/`, where `<date>` is the day of the download, for example `mdsnv_2026-12-18`.
- **Licence:** CC BY 4.0. Attributions: "MDSNV 2008-2015 CC-BY 4.0 scne.es" for the first coverage and "MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es" for the second.

First, the first survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | the map search page; the `Ámbito geográfico` panel on the left |
| 2 | `Ámbito geográfico` panel | press the icon with the tooltip `Cargar fichero` → `Examinar` → choose the file `bustantigo/work/effis_294223_wgs84.geojson` | the file name next to the button; the outline of the burnt area on the map |
| 3 | the `Producto` list | find the line of the vegetation height of the first coverage: it has the words `Vegetación`, `MDSnV2,5` and `1ª cobertura`; choose it | the product is chosen |
| 4 | the same panel | press `Ver en mapa` | a list of files under the map |
| 5 | list of files, row `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif`, column `Descarga` | press the `Descargar` arrow | a file of about 161 MB downloads |
| 6 | list of files, row `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif`, column `Descarga` | press the `Descargar` arrow | a file of about 141 MB downloads |

Now the second survey. The outline of the burnt area is already uploaded; we change only the product:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | the `Producto` list | find the line of the vegetation height of the second coverage: the words `Vegetación` and `2ª cobertura`; choose it | the product is chosen |
| 2 | the same panel | press `Ver en mapa` | a new list of files under the map |
| 3 | list of files, row `NDSM-VEGETACION-H29-0026-COB2.tif`, column `Descarga` | press the `Descargar` arrow | a file of about 153 MB downloads |
| 4 | list of files, row `NDSM-VEGETACION-H29-0050-COB2.tif`, column `Descarga` | press the `Descargar` arrow | a file of about 137 MB downloads |

And we put the files in place:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | Finder (Windows: File Explorer; Linux: the file manager) | in the folder `bustantigo/data/` create the folder `mdsnv_<date>`, for example `mdsnv_2026-12-18` | a new empty folder |
| 2 | Finder | move the four downloaded files into it from the downloads folder | four `.tif` files in the folder |

The site may also show neighbouring sheets in the list, for example 0025 or 0027. We do not need them: our square does not reach them. If they have been downloaded, let them stay in the folder – we will load only four files into the project, by name.

How to read the file name:

| Part of the name | What it means |
|---|---|
| `NDSM` | normalized digital surface model: height above the ground, not above sea level |
| `Vegetacion` | vegetation only |
| `ETRS89` | coordinate reference system (the names of the second survey do not have this part) |
| `H29` | UTM zone 29 |
| `0026`, `0050` | sheet number |
| `COB1`, `COB2` | first or second coverage, that is, the first or the second survey |

**Check.** The folder `data/mdsnv_<date>/` has four files: two end in `COB1.tif`, two in `COB2.tif`; each pair has the numbers `0026` and `0050`.

**What we saw and what it means.** The height map comes in sheets, like the terrain model. The main difference between the two files of one sheet is three letters at the end of the name: `COB1` and `COB2`. They are easy to mix up. So in the next step every layer gets a short name in which the survey comes first.

### Step 2. We load the four sheets into the project and give them short names

**What we do and why.** We load at once everything we will work with in this lesson. We load one file at a time: we load it and rename the layer straight away. This way we know for certain which name belongs to which file.

Renaming a layer does not touch the file. The file on the disk keeps its CNIG name, so it can be checked against the source. The short name lives only in the QGIS project.

First we prepare the workplace: the project already has many layers from the earlier lessons, and they will be in the way.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open the project `bustantigo/project_qgis/bustantigo.qgz` | the project is open |
| 2 | `View` menu | `Hide All Layers` | the map is empty; all layers in the `Layers` panel are unticked; the layers themselves are in place |
| 3 | `Layers` panel | tick two layers: `square_10km` and `land_10km` | the square and the land of the study on the map |
| 4 | `Layers` panel | right-click `square_10km` → `Zoom to Layer(s)` | the square fills the screen |

The first file – first survey, sheet 0026:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` → `Add Layer` | `Add Raster Layer…` | the `Data Source Manager` window on the `Raster` tab |
| 2 | `Source Type` | `File` is selected; leave it | |
| 3 | the `Raster dataset(s)` field, the `…` button | open the folder `bustantigo/data/mdsnv_<date>/` and choose one file, `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif` → `Open` | the field shows the path to that file |
| 4 | window | `Add`, then `Close` | a new layer `NDSM-Vegetacion-ETRS89-H29-0026-COB1` in the `Layers` panel |
| 5 | `Layers` panel | right-click that layer → `Rename Layer`, type `h2012_0026`, `Return` (Windows and Linux: `Enter`) | the layer is called `h2012_0026` |

The second file – first survey, sheet 0050:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` → `Add Layer` | `Add Raster Layer…` | the `Data Source Manager` window on the `Raster` tab |
| 2 | `Source Type` | `File` is selected; leave it | |
| 3 | the `Raster dataset(s)` field, the `…` button | in the same folder choose one file, `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif` → `Open` | the field shows the path to that file |
| 4 | window | `Add`, then `Close` | a new layer `NDSM-Vegetacion-ETRS89-H29-0050-COB1` in the `Layers` panel |
| 5 | `Layers` panel | right-click that layer → `Rename Layer`, type `h2012_0050`, `Return` | the layer is called `h2012_0050` |

The third file – second survey, sheet 0026:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` → `Add Layer` | `Add Raster Layer…` | the `Data Source Manager` window on the `Raster` tab |
| 2 | `Source Type` | `File` is selected; leave it | |
| 3 | the `Raster dataset(s)` field, the `…` button | in the same folder choose one file, `NDSM-VEGETACION-H29-0026-COB2.tif` → `Open` | the field shows the path to that file |
| 4 | window | `Add`, then `Close` | a new layer `NDSM-VEGETACION-H29-0026-COB2` in the `Layers` panel |
| 5 | `Layers` panel | right-click that layer → `Rename Layer`, type `h2021_0026`, `Return` | the layer is called `h2021_0026` |

The fourth file – second survey, sheet 0050:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` → `Add Layer` | `Add Raster Layer…` | the `Data Source Manager` window on the `Raster` tab |
| 2 | `Source Type` | `File` is selected; leave it | |
| 3 | the `Raster dataset(s)` field, the `…` button | in the same folder choose one file, `NDSM-VEGETACION-H29-0050-COB2.tif` → `Open` | the field shows the path to that file |
| 4 | window | `Add`, then `Close` | a new layer `NDSM-VEGETACION-H29-0050-COB2` in the `Layers` panel |
| 5 | `Layers` panel | right-click that layer → `Rename Layer`, type `h2021_0050`, `Return` | the layer is called `h2021_0050` |

The result of the step in one table – it is handy for checking:

| File in `data/mdsnv_<date>/` | Layer name in the project |
|---|---|
| `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif` | `h2012_0026` |
| `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif` | `h2012_0050` |
| `NDSM-VEGETACION-H29-0026-COB2.tif` | `h2021_0026` |
| `NDSM-VEGETACION-H29-0050-COB2.tif` | `h2021_0050` |

And we save the project: menu `Project` → `Save`.

**Check.** We move the mouse over the layer `h2012_0026` in the `Layers` panel and hold it for a second. A tooltip with the path to the file appears: it must end in `0026-COB1.tif`. We check the other three layers in the same way: `h2012_0050` – `0050-COB1.tif`, `h2021_0026` – `0026-COB2.tif`, `h2021_0050` – `0050-COB2.tif`.

**What we saw and what it means.** There are four grey pictures with white specks on the map. The 0026 sheets lie in the north, the 0050 sheets in the south, and our square falls on both. The sheets of one survey lie exactly on the sheets of the other: the upper layer hides the lower one. To see the lower one, we untick the upper one.

Grey and white is height: the lighter, the higher the vegetation. Places without colour, where the background shows through, are empty cells, NoData.

![Figure 1. Four sheets of MDSnV2,5 in the project under the short names h2012_0026, h2012_0050, h2021_0026, h2021_0050; the blue outline is the 2026 burnt area.](../../images/ch07-01-01-four-sheets.jpg)

*Figure 1. The four sheets in the project. The 0026 sheets are in the north, the 0050 sheets in the south; the burnt area lies at their join. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 3. We check the four sheets: the passport

**What we do and why.** Before computing anything, we read what is in each file. We need four things:

- **the coordinate reference system** – whether it is the same for all four sheets;
- **the cell size** – whether the grid is the same;
- **the bounds of the sheet** – whether the square really falls on both sheets;
- **the code of empty cells** – with what number "no data" is written.

If even one of the four differs between the two surveys, they cannot be compared cell by cell, and we must learn this now and not at the end.

We read the passport of the first layer:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `h2012_0026` → `Properties…` | the `Layer Properties` window |
| 2 | window, the list on the left | the `Information` tab | the passport of the layer |
| 3 | section `Coordinate Reference System (CRS)` | read the line `Name` | `EPSG:25829 - ETRS89 / UTM zone 29N` |
| 4 | section `Information from provider` | read `Extent` | `673426.2500000000000000,4800011.2500000000000000 : 701033.7500000000000000,4819378.7500000000000000` |
| 5 | the same section | read `Width` and `Height` | `11043` and `7747` |
| 6 | the same section | read `Data type` | `Float32 - Thirty two bit floating point` |
| 7 | the same section | read `Pixel Size` | `2.5,-2.5` |
| 8 | window, the list on the left | the `Transparency` tab; section `NoData Value`, line `Use original source NoData value` | the number `-32767` next to the tick box |
| 9 | window | `Cancel` | the window is closed, nothing changed |

We do the same for the other three layers: `h2012_0050`, `h2021_0026`, `h2021_0050`. This is what each must have:

| Layer | System | `Width` × `Height` | `Pixel Size` | `Extent`: west, south : east, north | NoData |
|---|---|---|---|---|---|
| `h2012_0026` | `EPSG:25829` | 11043 × 7747 | `2.5,-2.5` | 673426.25, 4800011.25 : 701033.75, 4819378.75 | −32767 |
| `h2012_0050` | `EPSG:25829` | 11073 × 7747 | `2.5,-2.5` | 673901.25, 4781501.25 : 701583.75, 4800868.75 | −32767 |
| `h2021_0026` | `EPSG:25829` | 11043 × 7747 | `2.5,-2.5` | 673426.25, 4800011.25 : 701033.75, 4819378.75 | −32767 |
| `h2021_0050` | `EPSG:25829` | 11073 × 7747 | `2.5,-2.5` | 673901.25, 4781501.25 : 701583.75, 4800868.75 | −32767 |

What these lines mean:

- **`EPSG:25829`** – the system `ETRS89 / UTM zone 29N`. These are metres in the same zone 29 as our project (`EPSG:32629`). On our area the two systems differ by less than a metre, and QGIS overlays the layers on the screen by itself.
- **`Width` and `Height`** – how many columns and rows of cells the sheet has.
- **`Pixel Size` `2.5,-2.5`** – a cell of 2.5 m by 2.5 m. The minus of the second number only means that rows are counted from top to bottom, from north to south.
- **`Extent`** – the edges of the sheet: first the west and the south, after the colon the east and the north.
- **`Float32`** – numbers with fractions: the height is written with fractions of a metre.
- **`-32767`** – the cells without data are marked with this number. QGIS knows this and does not draw them.

**Check by arithmetic.** Let us check that the width of the sheet agrees with its edges. We take `h2012_0026`: west edge 673426.25; 11043 columns; cell 2.5 m.

673426.25 + 11043 × 2.5 = 673426.25 + 27607.5 = 701033.75.

This is the east edge from `Extent`. It agrees.

Now let us check why we need two sheets. The centre of the burnt area is at y = 4801954. The square goes 5 km up and down from the centre: from y = 4796954 to y = 4806954. The south edge of sheet 0026 is at y = 4800011. It is above the lower side of the square. So the lower part of the square, from 4796954 to 4800011, does not fall on sheet 0026: it lies on sheet 0050.

**What we saw and what it means.** Everything coincides in the two surveys: the system, the grid, the edges of the sheets, the code of empty cells. Sheet 0026 of the first survey lies on sheet 0026 of the second cell by cell. This is good news: to compare the two surveys we will not have to resample the rasters to a common grid.

Sheets 0026 and 0050 overlap a little: the north edge of sheet 0050 (4800868.75) is above the south edge of sheet 0026 (4800011.25). This is the usual margin at a join, and it does not get in our way.

### Step 4. When the aircraft flew

**What we do and why.** We find in which months the three surveys were flown over Asturias and write it down before reading the heights. There are two reasons. First: the date decides which fires the survey has already "seen" and which happened after it. Second: in summer grass and bracken are higher than in winter, and a summer survey must be compared with a winter one with care.

We write it down before reading the heights so that the date cannot be fitted to the result afterwards. We have done so with every rule in this study.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open <https://pnoa.ign.es/web/portal/pnoa-lidar/primera-cobertura> | the page of the first coverage |
| 2 | table `Información detallada de lotes` | find the row `AST`, `Asturias` | `Fecha inicio vuelo` — `may-12`; `Fecha fin vuelo` — `oct-12`; `Densidad (p/m2)` — `0,5`; `RMSE z (m)` — `0,2` |
| 3 | browser | open <https://pnoa.ign.es/web/portal/pnoa-lidar/segunda-cobertura> | the page of the second coverage |
| 4 | table `Información detallada de lotes` | find the row `AST` | `Fecha inicio vuelo`: November 2020; `Fecha fin vuelo`: July 2021; density 1 point per m²; `RMSE z`: 0.15 m |
| 5 | browser | open <https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura> | the page of the third coverage |
| 6 | the table on the page | find the row `Principado de Asturias` | `Fecha inicio vuelo` — `may-24`; `Fecha fin vuelo` — `feb-26` |

All three pages also open from the general page of the project, <https://pnoa.ign.es/pnoa-lidar/estado-del-proyecto>, by the links `PRIMERA COBERTURA`, `SEGUNDA COBERTURA`, `TERCERA COBERTURA`. If a link there does not work, we take the direct address from the table.

In the table of the first coverage the months are written in short: `may-12` is May 2012, `oct-12` is October 2012.

Now the log:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | Finder | open the file `bustantigo/log.txt` in a text editor | the project log |
| 2 | end of the file | add the block that stands below; put today's date in place of `<date>` | a new entry |
| 3 | editor | save the file | |

```
## Laser surveys over Asturias: flight months — <date>
- source: pnoa.ign.es, PNOA-LiDAR, pages of the first, second and third coverage
- first coverage: May-October 2012, 0.5 points per m2, RMSE z 0.2 m
- second coverage: November 2020 - July 2021, 1 point per m2, RMSE z 0.15 m
- third coverage: May 2024 - February 2026, 5 points per m2
- the months are written before any vegetation height is read
```

**What we saw and what it means.** The first survey is the warm half of 2012. The second ran through the winter, from November 2020 to July 2021. In which month exactly our sheets were flown, the page does not say. So we call the second survey "2020–21" and draw no conclusions that depend on the month. The third survey ended in February 2026 – before the fire of April 2026. So all three surveys saw our slope before the last fire.

### Step 5. We join the two sheets of each survey into one layer

**What we do and why.** Our square lies on two sheets. Working with two pieces is awkward: every tool would have to be run twice and the results stitched afterwards. So we join the two sheets of one survey into one layer.

We do not glue the files together. The `Build virtual raster` tool makes a small text file, `.vrt` – a table of contents. It records where the sheets lie and how they are placed. QGIS reads the table of contents as one raster without seams. We did this with the four sheets of the terrain model.

There will be two tables of contents: one for the first survey, one for the second. Sheets of different surveys must not be mixed in one layer – we want to compare them, after all.

First survey: `h2012_0026` and `h2012_0050`.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `virtual`; in the `GDAL` → `Raster miscellaneous` group, double-click `Build virtual raster` | the `Build Virtual Raster` window |
| 2 | `Input layers`, the `…` button on the right | in the list tick `h2012_0026` and `h2012_0050`, and only them → `OK` | the field says `2 input(s) selected` |
| 3 | `Resolution` | leave `Average` | both sheets have 2.5 m cells; the average is the same 2.5 m |
| 4 | `Place each input file into a separate band` | untick it if it is ticked | the sheets lie side by side in one band, not as two bands one above the other |
| 5 | `Allow projection difference` | not ticked; leave it | both sheets are in one system |
| 6 | `Virtual`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `mdsnv_2012`, type `VRT files (*.vrt)` → `Save` | the field shows the path to `work/mdsnv_2012.vrt` |
| 7 | window | `Run`, then `Close` | a new layer `mdsnv_2012` in the `Layers` panel |

Second survey: `h2021_0026` and `h2021_0050`.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Build virtual raster` | the `Build Virtual Raster` window |
| 2 | `Input layers`, the `…` button on the right | in the list tick `h2021_0026` and `h2021_0050`, and only them → `OK` | the field says `2 input(s) selected` |
| 3 | `Resolution` | leave `Average` | |
| 4 | `Place each input file into a separate band` | untick it if it is ticked | |
| 5 | `Allow projection difference` | not ticked; leave it | |
| 6 | `Virtual`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `mdsnv_2021`, type `VRT files (*.vrt)` → `Save` | the field shows the path to `work/mdsnv_2021.vrt` |
| 7 | window | `Run`, then `Close` | a new layer `mdsnv_2021` in the `Layers` panel |

The four sheet layers are no longer needed on the map. We do not remove them from the project, we only switch them off:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | untick `h2012_0026`, `h2012_0050`, `h2021_0026`, `h2021_0050` | the sheets are not drawn; the layers stay in the project |

**Check.** Right-click `mdsnv_2012` → `Properties…` → the `Information` tab: `Width` is `11263`, `Height` is `15151`, `Pixel Size` is `2.5,-2.5`. `Cancel`. `mdsnv_2021` has the same numbers.

Let us check the width by arithmetic. The westernmost edge of the two sheets is 673426.25 (sheet 0026). The easternmost is 701583.75 (sheet 0050). Between them there are 701583.75 − 673426.25 = 28157.5 m. We divide by the cell: 28157.5 / 2.5 = 11263 columns. It agrees.

**What we saw and what it means.** Two layers, each covering both sheets without a seam. A table of contents weighs a few kilobytes: the data stay in the four files in `data/`. So the sheet files must not be moved or renamed – the table of contents would stop finding them.

![Figure 2. The mdsnv_2012 layer: the two sheets of the first survey as one layer.](../../images/ch07-01-02-mdsnv-2012.jpg)

*Figure 2. The first survey, two sheets in one layer. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

![Figure 3. The mdsnv_2021 layer: the two sheets of the second survey as one layer.](../../images/ch07-01-03-mdsnv-2021.jpg)

*Figure 3. The second survey, two sheets in one layer. There is no seam between the sheets. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 6. We cut out the square

**What we do and why.** The two sheets together are a strip 28 km wide and 38 km high. We need only our 10 × 10 km square. We cut it out with the `Clip raster by mask layer` tool: it keeps the part of the raster that lies inside a mask polygon. The mask is the layer `square_10km`.

We save the result to a real GeoTIFF file, not to a temporary layer: all the further study of height stands on these two rasters.

Three parameters matter here, and this is why:

- **We leave `Source CRS` and `Target CRS` empty.** Then the tool does not convert the raster to another system: it stays in `EPSG:25829`, with 2.5 m cells. The tool starts the new grid at the edge of the square, on lines that are multiples of 2.5 m. The lines of the sheets run 1.25 m aside, so each new cell takes the value of the nearest sheet cell: the values shift by no more than half a cell. Both surveys shift in the same way. This grid becomes the grid of all our height computations [1].
- **`Keep resolution of input raster` – we tick it.** Otherwise the tool may recompute the cell size in its own way.
- **We do not touch NoData.** Empty cells stay empty, with the same code, −32767.

First survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `clip raster`; in the `GDAL` → `Raster extraction` group, double-click `Clip raster by mask layer` | the `Clip Raster by Mask Layer` window |
| 2 | `Input layer` | choose `mdsnv_2012` | |
| 3 | `Mask layer` | choose `square_10km` | |
| 4 | `Source CRS` | leave empty | |
| 5 | `Target CRS` | leave empty | |
| 6 | `Assign a specified NoData value to output bands` | leave `Not set` | |
| 7 | `Match the extent of the clipped raster to the extent of the mask layer` | ticked; leave it | the raster will have the size of the square |
| 8 | `Keep resolution of input raster` | tick the box | the cell stays 2.5 m |
| 9 | `Clipped (mask)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `veg_height_2012`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/veg_height_2012.tif` |
| 10 | window | `Run`, then `Close` | a new layer `veg_height_2012` in the `Layers` panel |

Second survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Clip raster by mask layer` | the `Clip Raster by Mask Layer` window |
| 2 | `Input layer` | choose `mdsnv_2021` | |
| 3 | `Mask layer` | choose `square_10km` | |
| 4 | `Source CRS` | leave empty | |
| 5 | `Target CRS` | leave empty | |
| 6 | `Assign a specified NoData value to output bands` | leave `Not set` | |
| 7 | `Match the extent of the clipped raster to the extent of the mask layer` | ticked; leave it | |
| 8 | `Keep resolution of input raster` | tick the box | |
| 9 | `Clipped (mask)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `veg_height_2021`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/veg_height_2021.tif` |
| 10 | window | `Run`, then `Close` | a new layer `veg_height_2021` in the `Layers` panel |

We switch off both tables of contents on the map; they have done their job:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | untick `mdsnv_2012` and `mdsnv_2021` | `veg_height_2012`, `veg_height_2021`, `square_10km`, `land_10km` remain on the map |
| 2 | `Project` menu | `Save` | the project is saved |

**Check.** Right-click `veg_height_2012` → `Properties…` → the `Information` tab: `Width` is `4001`, `Height` is `4001`, `Pixel Size` is `2.5,-2.5`, the system is `EPSG:25829`. `Cancel`. The same for `veg_height_2021`.

Where 4001 comes from: the side of the square is 10,000 m, the cell is 2.5 m, 10,000 / 2.5 = 4000. But the sides of the square do not coincide with the grid lines and cut the edge cells. A cut cell stays in the raster whole, so each side gets one cell more: 4001.

**What we saw and what it means.** Two rasters of the same size on the same grid. A cell of the first lies exactly on a cell of the second. This is the condition of a fair comparison: the same place, the same cell, two dates.

![Figure 4. The veg_height_2012 layer: the 10 × 10 km square, values only in patches, empty around the burnt area.](../../images/ch07-01-04-veg-height-2012.jpg)

*Figure 4. Vegetation height on the square, first survey. Where the base map shows through, there are no values. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

![Figure 5. The veg_height_2021 layer: the same square, values almost everywhere.](../../images/ch07-01-05-veg-height-2021.jpg)

*Figure 5. Vegetation height on the square, second survey. The same square, the same grid – and quite a different picture. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 7. We look with our eyes

**What we do and why.** Before counting, we look at the two surveys at one place. The eye often sees the main thing before the number does, and the number then shows how far the eye was right.

We look at two points. The first is on the slope a kilometre west of the centre of the burnt area. The second is the centre of the 2026 burnt area itself, familiar from the earlier lessons.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | drag `veg_height_2021` above `veg_height_2012`; both above `land_10km` | the second survey on top, the first under it |
| 2 | bottom line of the QGIS window, the `Coordinate` field | delete what is there, type `687410,4802490`, `Return` | the map is centred on this point |
| 3 | bottom line, the `Scale` field | type `1:5000`, `Return` | single cells are visible |
| 4 | `Layers` panel | untick and tick `veg_height_2021` several times | the first survey shows under the second; we compare the pictures |
| 5 | toolbar | switch on `Identify Features` (the icon with an arrow and the letter "i") | |
| 6 | `Layers` panel | click `veg_height_2012` so that it is selected; then click the centre of the map | in the `Identify Results` panel: `Band 1` is `2.075` |
| 7 | `Layers` panel | click `veg_height_2021`; then click the centre of the map | `Band 1` — `3.225` |
| 8 | the `Coordinate` field | type `688474,4801954`, `Return` | the point near the centre of the 2026 burnt area |
| 9 | `Layers` panel | click `veg_height_2012`; then click the centre of the map | `Band 1` — `no data` |
| 10 | `Layers` panel | click `veg_height_2021`; then click the centre of the map | `Band 1` — `no data` |

If the click at the centre of the map missed and the number is different, we put `1:1000` in the `Scale` field and click again: at a large scale it is easier to hit the cell.

**What we saw and what it means.** The pictures differ at first glance. In the 2012 layer the values stand in scattered patches with emptiness between them. In the 2020–21 layer there are many more patches, and in places they merge.

At the first point the vegetation was 2.1 m and became 3.2 m: a metre higher in nine years. For a bush or a young tree this is plausible.

At the second point neither survey found anything above the ground. What was really there – bare ground, grass or a low bush that the laser did not hit – these rasters cannot say. Let us remember this point: it shows that "empty" is the most frequent answer and the least clear one.

![Figure 6. The veg_height_2021 and veg_height_2012 layers over land_10km: green is the land of the study where the survey has no value.](../../images/ch07-01-06-both-on-land.jpg)

*Figure 6. The two surveys over the land of the study. Green is the land of the study showing through the empty cells. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 8. The raster "shrub: yes or no"

**What we do and why.** We turn height into the answer to the question "is this shrub?". The rule of the research plan: shrub is from 0.5 m to below 5 m [1].

We write this rule in the raster calculator. We already know how it works: a comparison gives 1 if the condition is true and 0 if not. `AND` requires both conditions to hold at once.

Let us check the rule by hand on three heights:

| Height | Not less than 0.5? | Less than 5? | Result | What it is |
|---|---|---|---|---|
| 2.075 m | yes, 1 | yes, 1 | 1 | shrub |
| 0.3 m | no, 0 | yes, 1 | 0 | low |
| 12 m | yes, 1 | no, 0 | 0 | tree |

And what about an empty cell? There is nothing to compare, and the calculator leaves it empty. This is what we need. The new raster will have three kinds of cells:

- **1** – the laser found vegetation, and it is shrub;
- **0** – the laser found vegetation, but it is below half a metre or five metres and more;
- **empty** – the laser found nothing above the ground.

First survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `raster calculator`; in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button on the right | tick only `veg_height_2012` → `OK` | one layer is chosen |
| 3 | `Expression` | type `("veg_height_2012@1" >= 0.5) AND ("veg_height_2012@1" < 5)` | `@1` is the first and only band of the layer |
| 4 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `shrub_2012`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/shrub_2012.tif` |
| 5 | window | `Run`, then `Close` | a new layer `shrub_2012` in the `Layers` panel |

Second survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button on the right | tick only `veg_height_2021` → `OK` | one layer is chosen |
| 3 | `Expression` | type `("veg_height_2021@1" >= 0.5) AND ("veg_height_2021@1" < 5)` | |
| 4 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `shrub_2021`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/shrub_2021.tif` |
| 5 | window | `Run`, then `Close` | a new layer `shrub_2021` in the `Layers` panel |

**Check.** We go back to the first point: in the `Coordinate` field we type `687410,4802490`, `Return`. `Identify Features`, we select the layer `shrub_2012` and click the centre of the map: `Band 1` is `1`. The height there is 2.075 m, it is shrub – the rule worked. On the layer `shrub_2021` at the same place: `1` (height 3.225 m). At the centre of the burnt area, `688474,4801954`, both layers show `no data`.

**What we saw and what it means.** Each raster now has two colours and gaps: white is shrub, black is vegetation of another height, transparent is where the laser found nothing. In this form area is counted by adding: as many ones, as many shrub cells.

Let us look at both rasters over the land of the study. We switch on `shrub_2012` and `land_10km` under it; then, instead of `shrub_2012`, we switch on `shrub_2021`.

In the first survey, white and black lie almost only where there is no land of the study, that is, where the forest map shows forest. The black strip along the east edge of the burnt area is just such a strip of forest. And all the open land, both inside the outline of the 2026 burnt area and around it, is almost clear: the green layer `land_10km` shows through the raster.

It is easy to read this as: "in 2012 nothing grew on the open land, and the forest grew well". But we switch on the second survey – and the same open land is all in small specks, white and black, inside the outline of the burnt area too. There can be two explanations. Either in nine years all the open land became covered with vegetation. Or the first instrument simply did not see the low vegetation of the open land, and did see the forest. The eye cannot tell them apart. We need numbers – we count them in the next step.

![Figure 7. The shrub_2012 layer over land_10km: white and black almost only outside the land of the study; empty inside the outline of the burnt area and around it.](../../images/ch07-01-07-shrub-2012.jpg)

*Figure 7. Shrub by the first survey. White is shrub, black is vegetation of another height, green is the land of the study without values. The open land is almost empty. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

![Figure 8. The shrub_2021 layer over land_10km: the open land in small white and black specks, also inside the outline of the burnt area.](../../images/ch07-01-08-shrub-2021.jpg)

*Figure 8. Shrub by the second survey. The same open land is now all in values. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 9. We count on the land of the study

**What we do and why.** We are interested not in the whole square but in the land of the study – the layer `land_10km`, 5,670.9 ha. This is the non-forest land from 400 to 1200 m inside the square; we outlined it when we chose the study area.

The `Zonal statistics` tool computes numbers of the raster inside each polygon. We ask it for two things:

- **`Count`** – how many cells with a value there are inside the polygon. It does not count empty cells. So `Count` is the cells where the laser found anything above the ground: ones and zeros together.
- **`Sum`** – the sum of the values. In a raster of zeros and ones the sum equals the number of ones, that is, the number of shrub cells.

The tool does not change the layer `land_10km`; it makes a copy of it with two new columns. `land_10km` has 34 polygons, so the copy will have 34 rows, each with its own `Count` and `Sum`. The `Statistics` panel can add them up over all rows.

First survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `zonal`; in the `Raster analysis` group, double-click `Zonal statistics` | the `Zonal statistics` window |
| 2 | `Input layer` | choose `land_10km` | the zones are the land of the study |
| 3 | `Raster layer` | choose `shrub_2012` | |
| 4 | `Raster band` | leave `Band 1` | |
| 5 | `Output column prefix` | delete `_`, type `s12_` | the new columns will be called `s12_count` and `s12_sum` |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count` and `Sum`; the `<` arrow at the top of the list | |
| 7 | `Zonal Statistics`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `land_shrub_2012`, type `GPKG files (*.gpkg)` → `Save` | the field shows the path to `work/land_shrub_2012.gpkg` |
| 8 | window | `Run`, then `Close` | a new layer `land_shrub_2012` in the `Layers` panel |
| 9 | menu `View` → `Panels` | `Statistics` | `Statistics` panel |
| 10 | `Statistics` panel, the top list | choose the layer `land_shrub_2012` | |
| 11 | `Statistics` panel, the list of fields under it | choose `s12_count` | |
| 12 | `Statistics` panel, line `Sum` | read it and write it down | `700004` |
| 13 | `Statistics` panel, the list of fields | choose `s12_sum` | |
| 14 | `Statistics` panel, line `Sum` | read it and write it down | `555415` |

Second survey:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Zonal statistics` | the `Zonal statistics` window |
| 2 | `Input layer` | choose `land_10km` | |
| 3 | `Raster layer` | choose `shrub_2021` | |
| 4 | `Raster band` | leave `Band 1` | |
| 5 | `Output column prefix` | delete `_`, type `s21_` | the new columns `s21_count` and `s21_sum` |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count` and `Sum`; the `<` arrow at the top of the list | |
| 7 | `Zonal Statistics`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `land_shrub_2021`, type `GPKG files (*.gpkg)` → `Save` | the field shows the path to `work/land_shrub_2021.gpkg` |
| 8 | window | `Run`, then `Close` | a new layer `land_shrub_2021` in the `Layers` panel |
| 9 | `Statistics` panel, the top list | choose the layer `land_shrub_2021` | |
| 10 | `Statistics` panel, the list of fields | choose `s21_count` | |
| 11 | `Statistics` panel, line `Sum` | read it and write it down | `5515673` |
| 12 | `Statistics` panel, the list of fields | choose `s21_sum` | |
| 13 | `Statistics` panel, line `Sum` | read it and write it down | `1213898` |

We have four numbers:

| | 2012 | 2020–21 |
|---|---|---|
| cells with a value (`Count`) | 700,004 | 5,515,673 |
| of them shrub (`Sum`) | 555,415 | 1,213,898 |

**Check.** Shrub is part of the cells with a value, so `Sum` cannot be greater than `Count`: 555,415 < 700,004 and 1,213,898 < 5,515,673. It agrees.

**What we saw and what it means.** The number of cells already shows the main thing: the second survey found something above the ground almost eight times more often than the first. To say it precisely, we turn cells into hectares and into shares of the land.

![Figure 9. The land_shrub_2012 layer over the shrub rasters: the 34 polygons of the land of the study inside which the cells are counted.](../../images/ch07-01-09-land-shrub.jpg)

*Figure 9. The zones of the count – the 34 polygons of the land of the study – over the shrub rasters. Screenshot by the author, QGIS. Data: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

![Figure 10. The Statistics panel: layer land_shrub_2012, field s12_count, Sum 700004.](../../images/ch07-01-10-statistics.jpg)

*Figure 10. The `Statistics` panel: the sum of the field `s12_count` over the 34 polygons – 700004 cells with a value. Screenshot by the author, QGIS.*

### Step 10. From cells to hectares and shares

**What we do and why.** The number of cells says nothing by itself: it must be compared with all the land of the study. We turn cells into hectares and divide by 5,670.9 ha.

One cell is 2.5 × 2.5 = 6.25 m². A hectare has 10,000 m². So hectares = cells × 6.25 / 10,000.

We compute on a calculator:

| No. | What we compute | Operation | Result |
|---|---|---|---|
| 1 | 2012: land where the laser found something, ha | 700,004 × 6.25 / 10,000 | 437.5 |
| 2 | 2012: its share of the land of the study | 437.5 / 5,670.9 | 0.077, that is, 7.7 % |
| 3 | 2012: shrub, ha | 555,415 × 6.25 / 10,000 | 347.1 |
| 4 | 2012: share of shrub in the land of the study | 347.1 / 5,670.9 | 0.061, that is, 6.1 % |
| 5 | 2020–21: land where the laser found something, ha | 5,515,673 × 6.25 / 10,000 | 3,447.3 |
| 6 | 2020–21: its share of the land of the study | 3,447.3 / 5,670.9 | 0.608, that is, 60.8 % |
| 7 | 2020–21: shrub, ha | 1,213,898 × 6.25 / 10,000 | 758.7 |
| 8 | 2020–21: share of shrub in the land of the study | 758.7 / 5,670.9 | 0.134, that is, 13.4 % |

**Check.** The area with a value cannot be greater than all the land: 437.5 ha and 3,447.3 ha are less than 5,670.9 ha. It agrees.

**What we saw and what it means.** This is the main result of the lesson, and we discuss it in the section "What we got and what it means". First we write down what was done.

### Step 11. We write it in the log and save

**What we do and why.** We write down which data we took, what we did with them and which numbers we got. In a month this entry will let us repeat the computation without relying on memory.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | text editor | open `bustantigo/log.txt` | the project log |
| 2 | end of the file | add the block that stands below; dates in place of `<date>`, your numbers in place of `...` | a new entry |
| 3 | editor | save the file | |
| 4 | QGIS, `Project` menu | `Save` | the project is saved |

```
## Vegetation height from the first two laser surveys — <date>
- MDSnV2,5 (CNIG, CC BY 4.0): data/mdsnv_<date>/, sheets 0026 and 0050, first coverage (COB1) and second coverage (COB2); EPSG:25829, cell 2.5 m, NoData -32767
- layers in the project: h2012_0026, h2012_0050, h2021_0026, h2021_0050
- Build virtual raster: work/mdsnv_2012.vrt, work/mdsnv_2021.vrt
- Clip raster by mask layer (square_10km, resolution kept): work/veg_height_2012.tif, work/veg_height_2021.tif, ... x ... cells
- shrub = height from 0.5 m to below 5 m: work/shrub_2012.tif, work/shrub_2021.tif
- Zonal statistics on land_10km (5670.9 ha): work/land_shrub_2012.gpkg, work/land_shrub_2021.gpkg
- 2012: cells with a value ..., shrub cells ...; 2020-21: cells with a value ..., shrub cells ...
- share of the land with a value: 2012 ... %, 2020-21 ... %; share of shrub: 2012 ... %, 2020-21 ... %
- conclusion: the two surveys do not see low vegetation alike; they are not compared directly before the limit of detectable change is measured
```

## What we got and what it means

| On the land of the study, 5,670.9 ha | 2012 | 2020–21 |
|---|---|---|
| Land where the survey found something above the ground | 437.5 ha — 7.7 % | 3,447.3 ha — 60.8 % |
| Shrub, from 0.5 to 5 m | 347.1 ha — 6.1 % | 758.7 ha — 13.4 % |

We read the table in order.

**The first survey hardly sees our land.** In the 2012 raster there is a value on only 7.7 % of the land of the study. The other 92.3 % is empty. In the second survey there is a value on 60.8 % and emptiness on 39.2 %. The difference in the first row is almost eightfold.

**On the map this is seen without counting.** In figure 7 the open land of the first survey is almost empty, and the values stand in the forest. In figure 8, in the second survey, the open land is all in specks. The 7.7 % against 60.8 % is the same picture, only measured.

**This is not growth of vegetation.** Could the land have grown over from 8 % to 61 % in nine years? Hardly. These are slopes that burn regularly: by the fire history we assembled, 4,495.1 ha of 5,670.9 ha, that is, 79 % of this land, burnt at least once since 1985. Such land does not grow over eightfold in nine years. But the expectation we wrote down at the start of the lesson does fit: an instrument with half a point per square metre seldom hits a low bush, an instrument with one point does so more often.

**So "there is twice as much shrub" is a wrong conclusion.** The numbers 6.1 % and 13.4 % cannot be subtracted from each other. Two things are mixed in their difference: what grew on the slope and what the first instrument simply did not notice. How much there is of each, we do not know yet.

**What this means for the study.** The question stays the same, and we will give the answer. What changes is what it rests on:

- We build the answer about the return of shrub on the second and third surveys and on the comparison of places with different numbers of years since fire inside one survey. Inside one survey the instrument is one, and it errs in the same way everywhere.
- Before comparing it with the second, we thin the third survey to the density of the second – this is written in the plan [1]. It is the same idea: only what was measured in the same way can be compared.
- The first survey enters a "before and after" comparison only after a check. The check is this: we find land that did not burn and did not change on the orthophotos. There the two surveys must show the same. The difference between them on such land is the difference between instruments, the limit below which a change cannot be told. If the first survey does not pass the check, we will say so, with the numbers.

**A second observation.** Even in the second survey, shrub above half a metre is on only 13.4 % of land that the forest map calls non-forest. There can be two reasons. Either after so many fires the shrub is below half a metre almost everywhere. Or a laser with one point per metre still misses low bushes. The third survey, five times denser, and a check against the orthophoto will help to tell them apart.

**Limits.** We computed the shares over all the land of the study and not by fire patches: this is a check of the surveys, not the answer to the research question. The month of the second survey over our sheets is not known. The height accuracy is 15–20 cm: the laser tells a bush of 40 cm from one of 60 cm unreliably, and the class limit, 0.5 m, runs exactly between them.

## Three questions

1. A cell of the MDSnV2,5 raster holds NoData. Does it mean there is bare ground there?

   :::{dropdown} Answer
   No. It means that no point assigned to vegetation fell into the cell. There may be ground or grass, or there may be a bush that no pulse hit. With half a point per square metre the second happens often.
   :::

2. Why do we compute the share of area and not the mean vegetation height?

   :::{dropdown} Answer
   The mean is computed only over the cells with a value. In 2012 these are 7.7 % of the land, and they are mostly tall bushes that the laser hit. The mean would come out large, although on nine tenths of the land the survey saw nothing. The share of area takes the empty cells into account too.
   :::

3. There is 6.1 % of shrub in 2012 and 13.4 % in 2020–21. Why can we not say that it doubled?

   :::{dropdown} Answer
   The surveys were made with different instruments. The second sees something above the ground on 60.8 % of the area, the first on 7.7 %. Most of the difference is what the first survey did not notice, not what grew.
   :::

## Why we can trust it

- **Data from the original source.** The sheets were downloaded from the CNIG page; the product and the licence are named.
- **The passport was read before the computation:** system, cell size, code of empty cells; the right edge of the sheet agreed with the arithmetic.
- **The expectation was written before the numbers:** the first survey must see less. The numbers confirmed it.
- **One grid.** Both rasters were cut with one mask without changing the cell size: 4001 × 4001 cells.
- **The shrub rule is taken from the plan** and checked by hand on three heights.
- **The numbers agree with each other:** shrub is less than the land with a value, and the land with a value is less than all the land.
- **What is not checked.** How much of the difference between the surveys comes from the instrument and how much from the slope. That is the next piece of work.

## Worth knowing

Lidar came into the PNOA project in 2009, and not for the sake of vegetation: the partners of the project needed a more accurate terrain model [3]. To get the ground, everything above it is removed from the point cloud: bushes, trees, houses. Vegetation height is made from exactly these "unwanted" points. What was a nuisance for the terrain model is the main measurement for us.

## Programmer's tips

- **A mask instead of a rectangle.** `Clip raster by mask layer` cuts a raster by any polygon. The tick box `Keep resolution of input raster` stops the tool from recomputing the grid.
- **The sum of a raster of zeros and ones is an area.** The number of ones multiplied by the cell area gives the area of the class. No separate tool for area is needed.
- **`Count` in `Zonal statistics` counts only cells with a value.** Empty cells are not included. So one tool also gives us "how much land the survey saw".

## New terms

| Term | What it is |
|---|---|
| lidar (LiDAR) | an instrument that measures distance by the time a laser pulse takes to come back |
| point cloud | all the points of a survey, each with coordinates and a height |
| return | one echo of a pulse; one pulse can give several, from the branches and from the ground |
| point class | what the software took the point for: ground, vegetation, building |
| survey density | how many points there are per square metre |
| MDSnV2.5 | a ready-made raster by IGN: vegetation height above the ground, 2.5 m cells |
| height above the ground (normalized height) | the height of the point minus the height of the ground under it |

## Possible mistakes

- **The `Input layers` window has a long list of layers, and it is not clear which to tick.** The list has all the rasters of the project. The ones we need have short names: `h2012_0026`, `h2012_0050` for the first survey, `h2021_0026`, `h2021_0050` for the second. If there are no such names, step 2 is not finished.
- **A layer has the wrong name.** We move the mouse over the layer in the `Layers` panel: the tooltip has the path to the file. We check it against the table at the end of step 2 and rename: right-click → `Rename Layer`.
- **The `Producto` list has no line with `Vegetación`.** The list is long. The vegetation height lines stand next to the surface models, after the terrain models. We look for the word `MDSnV`.
- **After `Clip raster by mask layer` the raster has not 4001 cells but another number.** The tick box `Keep resolution of input raster` is not ticked. We repeat step 6: in the save window we choose the same file and agree to replace it.
- **The clipped raster is cut off at the bottom or at the top.** One sheet (`h2012_0026` or another) was chosen in `Input layer`, not the layer of two sheets. We choose `mdsnv_2012` or `mdsnv_2021` and repeat step 6.
- **The raster calculator reports an error in the expression.** The layer name in quotes must match the name in the `Layers` panel and end in `@1`.
- **In `Statistics` the `Sum` of `s12_count` is far greater than 700004.** The height raster was chosen in `Zonal statistics` instead of `shrub_2012`, or another zone layer was computed. We repeat step 9.
- **The fields `s12_count` and `s12_sum` are empty.** The raster and the zone layer do not intersect: we check that `Input layer` is `land_10km`.

## Exercise

Compute the same two numbers for trees: what share of the land of the study is higher than 5 m in 2012 and in 2020–21? The expression for the raster calculator: `"veg_height_2012@1" >= 5`. Compare the two surveys. Do they differ for trees as much as for shrub, and why?

:::{dropdown} Answer
There are few trees on the land of the study at both dates – about 0.5 % in 2012 and about 0.7 % in 2020–21. The difference between the surveys is much smaller for trees than for shrub. The reason is size: many pulses hit a crown several metres wide even with half a point per metre, and a bush one metre wide is not always hit. The larger the object, the less the result depends on the density of the survey.
:::

## What we can do now

- Explain how a laser on an aircraft measures height and where vegetation height comes from.
- Read the MDSnV2,5 product: cell size, system, empty cells and what they mean.
- Load several similar files so that they cannot be mixed up: one by one, with a short name.
- Find the flight months of a survey in the original source.
- Cut a raster with a mask without changing the grid.
- Compute the share of area of a class with a raster of zeros and ones.
- Check whether two surveys are comparable before looking for change between them.

## What we saved

| File | Where |
|---|---|
| four sheets of MDSnV2,5 (`…0026-COB1`, `…0050-COB1`, `…0026-COB2`, `…0050-COB2`) | `bustantigo/data/mdsnv_<date>/` |
| `mdsnv_2012.vrt`, `mdsnv_2021.vrt` – tables of contents of the sheets | `bustantigo/work/` |
| `veg_height_2012.tif`, `veg_height_2021.tif` – vegetation height on the square | `bustantigo/work/` |
| `shrub_2012.tif`, `shrub_2021.tif` – shrub: yes or no | `bustantigo/work/` |
| `land_shrub_2012.gpkg`, `land_shrub_2021.gpkg` – the count on the land of the study | `bustantigo/work/` |
| the project with all the layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the flight months and the lesson entry | `bustantigo/log.txt` |

## Sources

1. Project repository: research plan, `research/analysis-plan.md`, section 8.3 and *Changes* of 27 December 2026.
2. CNIG, Centro de Descargas. Modelo Digital de Superficies Vegetación MDSnV2,5: first coverage – <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-mdsnv2_5-primera-cobertura> ; second coverage – <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-segunda-cobertura> . Licence CC BY 4.0. "MDSNV 2008-2015 CC-BY 4.0 scne.es"; "MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es".
3. Instituto Geográfico Nacional. PNOA-LiDAR: state of the project and technical specifications of the three coverages. <https://pnoa.ign.es/pnoa-lidar/estado-del-proyecto> ; <https://pnoa.ign.es/pnoa-lidar/especificaciones-tecnicas> ; <https://pnoa.ign.es/pnoa-lidar/presentacion> – checked on 27 December 2026.
