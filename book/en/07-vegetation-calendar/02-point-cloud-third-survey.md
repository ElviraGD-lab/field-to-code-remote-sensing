---
title: "7.2 The point cloud of the third survey"
site:
  hide_footer_links: true
---

> **Research route.** Stage 7 of 8 – the vegetation calendar. We have the vegetation height of two laser surveys, of 2012 and 2020–21, and we know that they cannot be compared directly: the first hardly sees low vegetation. Today we take the third survey. There is no ready-made height map for it – there are the points themselves. We compute the height ourselves, and we do it so that the third survey can fairly be put next to the second.

## Where we are

In the previous lesson we took the ready-made vegetation height rasters and found the main thing: on the land of the study the first survey found something above the ground on 7.7 % of the area, the second on 60.8 %. We decided that the answer about the return of shrub will stand on the second and third surveys.

The third survey was flown over Asturias from May 2024 to February 2026. It is five times denser than the second: five points per square metre instead of one. But there is no ready-made vegetation height raster for it yet. IGN has published what such rasters are made from – the point cloud.

The question of the lesson: **how do we get vegetation height from a point cloud ourselves, and how do we make a survey with five points per metre comparable with a survey with one?**

## Why this matters for the study

We need the shrub at the third date – as close as possible to the fire of 2026. It is the last thing the aircraft saw on the slope before the fire.

But the previous lesson taught us caution: the denser the survey, the more low vegetation it finds. If we simply compute shrub from five points per metre and compare it with the second survey, we will again take the difference between instruments for growth. So the plan says in advance: the points of the third survey are first thinned to the density of the second, one point per square metre, and only then is the height computed [1].

## What we will have at the end

- Thirteen sheets of the point cloud of the third survey in the folder `data/lidar3_<date>/`. In the lesson we work with one: `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`, which holds the centre of the burnt area.
- `work/pc3_crs.laz` – the same sheet with the coordinate reference system written in.
- `work/pc3_thin.laz` – the sheet thinned to one point per square metre.
- `work/pc3_hag.laz` – the thinned sheet in which every point has height above the ground instead of height above sea level.
- `work/n_veg_2024.tif`, `work/n_h05_2024.tif`, `work/n_h5_2024.tif` – three counter rasters on the 2.5 m grid: how many vegetation points there are in the cell, how many of them are at 0.5 m or higher and how many at 5 m or higher.
- `work/veg_class_2024.tif` – the class of every cell: no vegetation, low, shrub, trees.
- The date of the flight over our sheet, read from the points themselves.

What we learn: to read a point cloud, to compute height above the ground, to thin a survey and to turn points into a raster so that it lies on the grid of our earlier rasters.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project must have the layers of the previous lesson: `veg_height_2021`, `shrub_2021`, and also `square_10km`, `land_10km` and the outline of the burnt area, `effis_294223`.
- The file `work/effis_294223_wgs84.geojson` – the outline of the burnt area in degrees, for the search on the CNIG site.
- About 1.5 GB of disk space: 0.9 GB for the sheets and as much again for the working files.
- A calculator.
- Time: two and a half hours. Half an hour of it is the download, and for another twenty minutes or so the computer works by itself.

## Research

### What a point cloud is

In the previous lesson we saw how a laser on an aircraft measures height: pulse, return, travel time. Every return gives a point with three coordinates. All the points together are the point cloud.

The height raster we worked with is an already processed result: someone decided which points count as vegetation and wrote one number into each cell. In the cloud nothing has been decided for us. The points themselves lie there, millions of them, and each has, besides the coordinates, several properties. We need three:

| Property | What it is |
|---|---|
| `Z` | height of the point above sea level, in metres |
| `Classification` | class of the point: what the software took it for – ground, vegetation, a building |
| `GpsTime` | the moment the instrument caught the return. It tells the day of the flight |

### Point classes

A class is a number. What each number means is written in IGN's specifications for the third survey [2]:

| Class | Name | What goes into it |
|---|---|---|
| 1 | unclassified | what the software could not assign to any class with confidence |
| 2 | ground | points of the ground surface, including those under vegetation |
| 3 | low vegetation | below 1 m above the ground |
| 4 | medium vegetation | from 1 m to below 3 m |
| 5 | high vegetation | 3 m and more |
| 6 | buildings | buildings |
| 7 | noise | points that cannot exist: far below the ground or high in the air |

Two details that matter to us.

First: points closer than 15 cm to the ground do not count as vegetation [2]. Grass a hand high is ground for the laser. We have already seen the trace of this rule: in the rasters of the previous lesson the smallest height was 0.1 m, not zero.

Second: the class limits of IGN – 1 m and 3 m – are not ours, 0.5 m and 5 m. So the ready-made classes 3, 4, 5 cannot be used as "low, shrub, tree". We take only one thing from them: "this is vegetation". And we compute the height of every point ourselves.

### What NPC01 in the file name means

Our file is called `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`. `NPC01` is the first, automatic classification of the cloud. IGN calls it provisional: it is made quickly, by software, and serves as the basis for the final one [3]. There is no final one for Asturias yet.

This is a limitation, and we will write it down: the classes in our file were set by software; no person has checked them.

### Height above the ground

In the cloud a point has its height above sea level. A point on a branch of a bush on the slope is, for example, 912.4 m. We need another number: how much higher this point is than the ground under it.

It is done like this. The software takes only the points of class 2, ground, and stretches a surface of triangles over them: every three neighbouring ground points are the corners of one triangle. The result is a model of the ground without vegetation. Then, for every point of the cloud, the software looks over which triangle it lies and subtracts the height of the triangle at that place from the height of the point.

An example. A point of a bush: 912.4 m above sea level. The ground under it by the triangle: 911.1 m. Height above the ground: 912.4 − 911.1 = 1.3 m.

This quantity is called height above ground, HAG for short.

### Why thin

The second survey has one point per square metre. The third has five. A bush half a metre wide may not be touched at all by the second survey, and the third will almost certainly touch it. If we compare them as they are, the third will show more shrub even if nothing has changed on the slope.

So that the surveys see the slope equally sharply, we keep every fifth point of the third. There were five points per metre – there will be one.

The order matters. First we thin, then we compute height above the ground. Then both the ground and the vegetation are built from the same sparse points, as they would be in a survey with one point per metre.

### How to get the class of a cell from the points

The research plan says: the height of a cell is the height of the highest vegetation point in it [1]. Then the class is set by the height: below 0.5 m is low, from 0.5 to 5 m is shrub, from 5 m up is trees.

Let us notice a simple thing. "The highest point in the cell is not lower than 0.5 m" is the same as "the cell has at least one point not lower than 0.5 m". So we do not have to look for the greatest height itself. It is enough to count points. For every 2.5 × 2.5 m cell we count three numbers:

| Counter | What we compute |
|---|---|
| `n_veg` | how many vegetation points there are in the cell, any height |
| `n_h05` | how many of them are at 0.5 m or higher |
| `n_h5` | how many of them are at 5 m or higher |

And we read the class:

| `n_veg` | `n_h05` | `n_h5` | Class | What it is |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | no vegetation points |
| more than 0 | 0 | 0 | 1 | there is vegetation, all below 0.5 m – low |
| more than 0 | more than 0 | 0 | 2 | the highest point is between 0.5 and 5 m – shrub |
| more than 0 | more than 0 | more than 0 | 3 | there is a point at 5 m or higher – trees |

Look at the last column of numbers. The class is simply the number of counters that are greater than zero: none – class 0, one – class 1, two – class 2, three – class 3. We will use this in the raster calculator.

Class 0 here is the same as an empty cell in the rasters of the previous lesson: the laser found nothing more than 15 cm above the ground.

### One grid with the earlier rasters

The new raster must lie on the grid of the rasters `veg_height_2012` and `veg_height_2021`: cell on cell. Otherwise they cannot be compared cell by cell.

The grid lines of our rasters run along coordinates that are multiples of 2.5 m. Let us check: the west edge of the raster `veg_height_2021` is 683467.5. We divide by 2.5: 683467.5 / 2.5 = 273387, a whole number. The sheets of the point cloud are cut along whole kilometres: our sheet starts at x = 688000. 688000 / 2.5 = 275200, also whole. So if we start the new grid at the corner of the sheet, its lines will coincide with the lines of the earlier rasters. In step 9 we will tell this to the tool as a number.

### What could mislead us

- **The classes were set by software.** NPC01 is a provisional classification. It may take a rock or a post for vegetation, and a low bush for ground.
- **Thinning does not turn the third survey into the second.** We equalise the number of points, but the instruments differ: another laser, another flying height, another year. Thinning removes the main cause of the differences, but not all of them.
- **The season.** Our sheet was flown in summer; we will read this from the points. Bracken is tall in summer and gone in winter. In which month the second survey was flown over our sheet, we do not know.
- **One sheet is not the answer.** We work with one square kilometre in order to learn. The answer of the study is computed over all the patches of the study area.

## The whole path of the lesson as one story

The order is the same as in the previous lesson: download – load – check – work.

1. **We download** the sheets of the point cloud of the third survey that the outline of the burnt area touches: there are thirteen.
2. **We load** one sheet into the project, the one with the centre of the burnt area, and give the layer a short name.
3. **We check** it: how many points, which edges, which coordinate reference system, which classes.
4. **We write in the coordinate reference system** – the file turned out to have none.
5. **We look** at the cloud: the classes on the map, the slope in section and the day of the flight.
6. **We thin**: we keep every fifth point.
7. **We compute height above the ground** for every point.
8. **We make a table of contents** of the cloud – it is needed so that the raster lies on our grid.
9. **We count the points in the cells**: three counter rasters.
10. **We add the counters into the class** of every cell.
11. **We compute the areas** of the classes on the sheet.
12. **We write** what was done in the log.

The names of the layers in this lesson:

| Short layer name | What it is |
|---|---|
| `pc3_688_4802` | the point cloud sheet as downloaded. `pc3` – point cloud, third survey; `688_4802` – the sheet number |
| `pc3_crs` | the same sheet with the coordinate reference system written in |
| `pc3_thin` | the sheet thinned to one point per square metre |
| `pc3_hag` | the thinned sheet with height above the ground instead of height above sea level |
| `pc3_hag_vpc` | the table of contents for `pc3_hag` |
| `n_veg_2024` | how many vegetation points there are in the cell |
| `n_h05_2024` | how many of them are at 0.5 m or higher |
| `n_h5_2024` | how many of them are at 5 m or higher |
| `veg_class_2024` | class of the cell: 0, 1, 2 or 3 |

The names have 2024 in them: our sheet was flown in July 2024, as we will see in step 5.

## How to do it

All the tools are in QGIS, in the `Processing Toolbox` panel. If it is not visible: menu `Processing` → `Toolbox`.

One rule for the whole lesson. When we save a point cloud to a file, in the save window we always choose the file type with the extension `.laz` – not `.copc.laz`. We explain the reason in step 6.

### Step 1. We download the sheets of the point cloud

**What we do and why.** We take the point cloud from the original source – the same Centro de Descargas of CNIG. The path is familiar: we upload the outline of the burnt area, choose the product, and the site shows the sheets that the outline touches.

**Data**

- **PNOA-LiDAR point cloud, third coverage.** Points of a laser survey with classes. Density 5 points per square metre. The NPC01 classification is automatic and provisional [2, 3].
- **Where from:** Centro de Descargas of CNIG, map search; the product is the LiDAR point cloud of the third coverage.
- **When downloaded in the book:** 27 December 2026.
- **A sheet** is a square of 1 × 1 km. Format LAZ: the compressed LAS format, the usual one for point clouds.
- **Where it lies on our disk:** `bustantigo/data/lidar3_<date>/`, for example `lidar3_2026-12-27`.
- **How much:** thirteen sheets, about 0.9 GB together.
- **Licence:** CC BY 4.0, on the terms of CNIG. We take the exact attribution for this product from its page on the CNIG site.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | the map search page; the `Ámbito geográfico` panel on the left |
| 2 | `Ámbito geográfico` panel | press the icon with the tooltip `Cargar fichero` → `Examinar` → choose the file `bustantigo/work/effis_294223_wgs84.geojson` | the outline of the burnt area on the map |
| 3 | the `Producto` list | in the `Modelos Digitales de Elevaciones` group choose the line `LiDAR - 3ª Cobertura (2022-2025)` | the product is chosen |
| 4 | the same panel | press `Ver en mapa` | the page `LiDAR - 3ª Cobertura (2022-2025): 13 ficheros`: a table with the columns `Nombre`, `Formato`, `Fecha`, `Densidad`, `MB`, `Acciones`, `Descarga`; `2024` in the `Fecha` column, `5 ptos/m2` in the `Densidad` column |
| 5 | list of files, column `Descarga` | press the `Descargar` arrow of each of the thirteen files in turn | thirteen files in the downloads folder |
| 6 | Finder (Windows: File Explorer; Linux: the file manager) | in the folder `bustantigo/data/` create the folder `lidar3_<date>`, for example `lidar3_2026-12-27`; move the thirteen files into it | the files are in place |

On the site the names are written with hyphens, for example `PNOA-2024-AST-688-4802-H29-NPC01.LAZ`; the downloaded files have the same names, but with underscores. The size in the `MB` column on the site is a little smaller than in our table: the site counts megabytes of 1024 × 1024 bytes, and Finder counts megabytes of a million.

These are the thirteen files:

| No. | File | Size, MB |
|---|---|---|
| 1 | `PNOA_2024_AST_687-4801_H29_NPC01.LAZ` | 52.5 |
| 2 | `PNOA_2024_AST_687-4802_H29_NPC01.LAZ` | 40.0 |
| 3 | `PNOA_2024_AST_687-4803_H29_NPC01.LAZ` | 107.9 |
| 4 | `PNOA_2024_AST_687-4804_H29_NPC01.LAZ` | 107.1 |
| 5 | `PNOA_2024_AST_688-4800_H29_NPC01.LAZ` | 44.6 |
| 6 | `PNOA_2024_AST_688-4801_H29_NPC01.LAZ` | 55.0 |
| 7 | `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` | 29.4 |
| 8 | `PNOA_2024_AST_688-4803_H29_NPC01.LAZ` | 83.3 |
| 9 | `PNOA_2024_AST_688-4804_H29_NPC01.LAZ` | 82.1 |
| 10 | `PNOA_2024_AST_689-4801_H29_NPC01.LAZ` | 102.7 |
| 11 | `PNOA_2024_AST_689-4802_H29_NPC01.LAZ` | 53.4 |
| 12 | `PNOA_2024_AST_689-4803_H29_NPC01.LAZ` | 85.5 |
| 13 | `PNOA_2024_AST_689-4804_H29_NPC01.LAZ` | 62.8 |

How to read the file name:

| Part of the name | What it means |
|---|---|
| `PNOA_2024` | the PNOA project and the year; our sheet was flown in 2024, we check this in step 5 |
| `AST` | Asturias |
| `688-4802` | sheet number: the west edge of the sheet is x = 688 km, the north edge is y = 4802 km. The sheet runs from 688000 to 689000 in x and from 4801000 to 4802000 in y |
| `H29` | UTM zone 29 |
| `NPC01` | the first, automatic classification of the points |

The centre of the 2026 burnt area is the point 688474, 4801954. In x it is between 688000 and 689000, in y between 4801000 and 4802000. So it lies on sheet `688-4802`. That is the one we work with.

The files differ in size, although the sheets have the same area. This is not an error: the number of points differs from sheet to sheet. In forest one pulse gives several returns – from branches at different heights and from the ground – and there are more points. Our sheet is the smallest of the thirteen.

**Check.** The folder `data/lidar3_<date>/` has thirteen `.LAZ` files, among them `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`, about 29 MB.

**What we saw and what it means.** The third survey over our slope exists and is published. The thirteen sheets cover the 2026 burnt area and a strip around it, not the whole 10 × 10 km square: the site showed only the sheets that the outline of the burnt area touches.

![Figure 1. The CNIG page: LiDAR - 3ª Cobertura (2022-2025), 13 ficheros; the table of files with the year 2024 and the density 5 ptos/m2.](../../images/ch07-02-01-cnig-list.jpg)

*Figure 1. The thirteen sheets of the third survey touched by the outline of the burnt area. Screenshot by the author, Centro de Descargas of CNIG.*

### Step 2. We load the sheet into the project and give it a short name

**What we do and why.** In the lesson we work with one sheet, so we load one file. The other twelve stay in the folder. As in the previous lesson, we give the layer a short name at once; the file on the disk keeps its own.

First we prepare the workplace:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open the project `bustantigo/project_qgis/bustantigo.qgz` | the project is open |
| 2 | `View` menu | `Hide All Layers` | the map is empty; the layers are in place, unticked |
| 3 | `Layers` panel | tick the layer `effis_294223` | the outline of the burnt area on the map |
| 4 | `Layers` panel | right-click `effis_294223` → `Zoom to Layer(s)` | the outline of the burnt area fills the screen |

Now the file:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` → `Add Layer` | `Add Point Cloud Layer…` | the `Data Source Manager` window on the `Point Cloud` tab |
| 2 | the `Point cloud dataset(s)` field, the `…` button | open the folder `bustantigo/data/lidar3_<date>/` and choose one file, `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` → `Open` | the field shows the path to that file |
| 3 | window | `Add`, then `Close` | a new layer `PNOA_2024_AST_688-4802_H29_NPC01` in the `Layers` panel; a progress bar runs at the bottom of the QGIS window |
| 4 | QGIS window | wait until the bar reaches the end | the layer is drawn as points |
| 5 | `Layers` panel | right-click that layer → `Rename Layer`, type `pc3_688_4802`, `Return` (Windows and Linux: `Enter`) | the layer is called `pc3_688_4802` |

| File in `data/lidar3_<date>/` | Layer name in the project |
|---|---|
| `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` | `pc3_688_4802` |

What that bar was. A LAZ file is written as a continuous list of points, in the order of the flight. To draw millions of points quickly, QGIS arranges them by cells once and saves a copy ending in `.copc.laz` next to our file. Our file does not change. We do not touch the copy: without it QGIS would have to arrange the points again next time.

There may be an icon with a question mark next to the layer name, and the layer may lie not on the burnt area but to one side. This is not a loading error but the first finding: the file has no coordinate reference system written in. We deal with it in the next two steps.

**Check.** We move the mouse over the layer `pc3_688_4802` and hold it for a second: the tooltip has the path to the file, and it ends in `688-4802_H29_NPC01.LAZ`.

**What we saw and what it means.** A point cloud is a layer like a raster or a vector, only it is drawn as separate points. The square looks like an aerial photograph, and not by chance: every point carries the colour that the camera of the aircraft took on the same flight, and QGIS paints the points with that colour. Light is grass and bare ground; dark green and bluish is bushes and shadow.

![Figure 2. The pc3_688_4802 layer inside the outline of the burnt area: a 1 × 1 km square drawn as points in the colour from the camera.](../../images/ch07-02-02-sheet-loaded.jpg)

*Figure 2. The sheet of the point cloud in the project. The blue line is the outline of the 2026 burnt area. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 3. We check the sheet: the passport of the cloud

**What we do and why.** As with a raster, we first read what is in the file. For a point cloud we need four things:

- **how many points** – the density depends on it;
- **the edges of the sheet** – whether it really is our square kilometre;
- **the coordinate reference system**;
- **which classes there are and how many points each has**.

The first three are given by the `Point cloud information` tool:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `point cloud information`; double-click `Point cloud information` | the tool window |
| 2 | `Input layer` | choose `pc3_688_4802` | |
| 3 | `Layer information` | leave `[Save to temporary file]` | a one-off report; no need to keep it |
| 4 | window | `Run`, then `Close` | the `Results Viewer` panel opens on the right, with the line `Layer information` |
| 5 | `Results Viewer` panel | click the line `Layer information` | the page with the passport opens |

On the page we read:

| Line | What it says | What it means |
|---|---|---|
| first line | `LAS 1.4` | version of the format |
| `count` | `5343324` | the sheet has 5,343,324 points |
| `extent` | `688000 4801000 714.048` and `688999.99 4801999.99 1081.733` | the south-westernmost and the north-easternmost points: x from 688000 to 689000, y from 4801000 to 4802000, height from 714 to 1082 m above sea level |
| `crs` | `(unknown)` | no coordinate reference system is written in the file |
| `Attributes` | the list of properties, among them `Z`, `Classification`, `GpsTime` | what is recorded for every point |

Now the classes. The layer properties window shows them:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `pc3_688_4802` → `Properties…` | the `Layer Properties` window |
| 2 | window, the list on the left | the `Statistics` tab | the table `Attribute Statistics` at the top, the table `Classification Statistics` below it |
| 3 | table `Classification Statistics` | read the columns `Count` and `%` | the numbers of the table below |
| 4 | window | `Cancel` | the window is closed |

| Class | Name in the window | `Count` | `%` |
|---|---|---|---|
| 1 | `Unclassified` | 89753 | 9.2 |
| 2 | `Ground` | 501507 | 51.6 |
| 3 | `Low Vegetation` | 368844 | 38.0 |
| 4 | `Medium Vegetation` | 8704 | 0.9 |
| 5 | `High Vegetation` | 155 | 0.02 |
| 7 | `Low Point (Noise)` | 2250 | 0.2 |

Under the table there is a small line: `Note: The displayed statistics are estimated based on sampling data from the dataset and it is not guaranteed to be accurate!` This matters. QGIS counted the classes not over all 5.3 million points but over a part of them – the part it picked for fast drawing: the `Count` column adds up to less than a million. So this is an estimate. It shows the shares approximately and does not give the exact number of points in a class. We will get the exact count of vegetation points ourselves in step 9.

**Check by arithmetic.** The sheet is a square of 1000 × 1000 m, that is, 1,000,000 m². There are 5,343,324 points. Density: 5,343,324 / 1,000,000 = 5.3 points per square metre. Five were promised – it agrees.

**What we saw and what it means.** Three things.

The sheet is ours: its edges agree with what we read in the file name.

The file has no coordinate reference system. We know it from the name: `H29` is UTM zone 29, and Spanish data are in the ETRS89 system. This is `EPSG:25829`, the same as the rasters of the previous lesson have. We write it in at the next step.

And the classes. About half of the points are ground, more than a third are low vegetation below a metre. Medium and high vegetation together are about one per cent. This table already shows what kind of slope it was before the fire of 2026: almost everything that grew on it was below a metre.

![Figure 3. The Layer Properties window, Statistics tab: the tables Attribute Statistics and Classification Statistics; at the bottom, the line saying that the numbers are an estimate from a sample.](../../images/ch07-02-03-statistics.jpg)

*Figure 3. The point classes as estimated by QGIS. The line at the bottom of the window warns: the numbers are computed over a part of the points. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 4. We write in the coordinate reference system

**What we do and why.** The points lie at the right coordinates, but the file does not say in which system these coordinates are. So QGIS does not know where to put the layer, and the rasters we make from it would be left without a system too.

The `Assign projection` tool recomputes nothing. It does not move the points; it only adds the name of the system to the file – like the note "metres, ETRS89, zone 29" in the margin of a drawing. We save the result as a new file in `work/`: the downloaded file stays as it came.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `assign projection`; in the list, under the point cloud heading, double-click `Assign projection` | the `Assign Projection` window with the field `Desired CRS` |
| 2 | `Input layer` | choose `pc3_688_4802` | |
| 3 | `Desired CRS`, the system selector icon on the right | type `25829` in the search, choose `ETRS89 / UTM zone 29N`, `EPSG:25829` → `OK` | the field shows `EPSG:25829 - ETRS89 / UTM zone 29N` |
| 4 | `Output layer`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `pc3_crs`, the file type with the extension `.laz` (not `.copc.laz`) → `Save` | the field shows the path to `work/pc3_crs.laz` |
| 5 | window | `Run`, wait about a minute, then `Close` | a new layer `pc3_crs` in the `Layers` panel |
| 6 | `Layers` panel | untick `pc3_688_4802` | `pc3_crs` remains on the map |

QGIS has two tools named `Assign projection`: one for rasters, one for point clouds. We need the one whose window has the field `Desired CRS` and whose `Input layer` accepts the layer `pc3_688_4802`. If the `Input layer` list has no point clouds, the wrong tool is open.

**Check.** Right-click `pc3_crs` → `Properties…` → the `Information` tab: the coordinate reference system section shows `EPSG:25829 - ETRS89 / UTM zone 29N`. `Cancel`. On the map the layer lies as a square on the outline of the burnt area: in the `Coordinate` field we type `688474,4801954`, `Return` – the centre of the burnt area is inside the square, near its north edge.

**What we saw and what it means.** The same sheet, the same points, but now the file itself says where it is. From here on we work only with `pc3_crs`.

![Figure 4. The pc3_crs layer on the outline of the burnt area; the yellow dot, the centre of the burnt area, is near the north edge of the sheet.](../../images/ch07-02-04-crs.jpg)

*Figure 4. The sheet with the coordinate reference system written in. The centre of the burnt area is the yellow dot near the north edge. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 5. We look at the cloud: classes, section and the day of the flight

**What we do and why.** Before computing, we look at the points in three ways. From above – where the ground is and where the vegetation. From the side – how the points lie over the slope. And we read the time of one point to learn when the aircraft flew over our very sheet.

The view from above:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `pc3_crs` → `Properties…` → the `Symbology` tab | the list of drawing modes at the top; `RGB` is chosen now – the colour from the camera |
| 2 | the list at the top of the tab | choose `Classification` → `OK` | the points are coloured by class |
| 3 | `Layers` panel | click the arrow to the left of `pc3_crs` to open the legend | the list of classes with colours: `Ground`, `Low Vegetation`, `Medium Vegetation`, `High Vegetation` and others |
| 4 | bottom line of the QGIS window, the `Coordinate` field | type `688474,4801954`, `Return` | the centre of the burnt area in the centre of the map |
| 5 | bottom line, the `Scale` field | type `1:500`, `Return` | single points are visible |

The view from the side:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `View` menu | `Elevation Profile` | the `Elevation Profile` panel opens at the bottom of the window |
| 2 | `Elevation Profile` panel, the list of layers on the left | tick only `pc3_crs` | |
| 3 | `Elevation Profile` panel, the buttons at the top | press `Capture Curve` | the cursor on the map becomes a cross |
| 4 | map | click to the left of the centre of the map, then further right, about fifty metres away; finish with the right mouse button | a line on the map; in the panel, the section of the slope along this line |

The time of the flight:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | click `pc3_crs` so that it is selected | |
| 2 | toolbar | switch on `Identify Features` (the icon with an arrow and the letter "i") | |
| 3 | map | click any point near the centre of the map | the properties of that point in the `Identify Results` panel |
| 4 | `Identify Results` panel | find the two lines `GpsTime` | the first has the date and time: `2024-07-22T16:54:…Z`; the second, a number near `405702442` |

QGIS has already turned the time of the point into a date: 22 July 2024, 16:54 universal time. The line below has the same time as a number, as it is written in the file. Let us check the conversion ourselves, to understand what this number is.

What this number is. Laser survey instruments count time in seconds by the clocks of the GPS satellites. The count starts at midnight of 6 January 1980, and, to make the numbers shorter, a billion has been subtracted from them [4]. We put the billion back and turn seconds into years:

| No. | What we compute | Operation | Result |
|---|---|---|---|
| 1 | seconds from 6 January 1980 | 405,702,443 + 1,000,000,000 | 1,405,702,443 |
| 2 | days (a day has 86,400 seconds) | 1,405,702,443 / 86,400 | 16,269.7 |
| 3 | years (a year has 365.25 days on average) | 16,269.7 / 365.25 | 44.54 |
| 4 | year | 1980.01 + 44.54 | 2024.55 |

2024.55 is the middle of 2024 plus another twentieth of a year: the second half of July. The exact count by the calendar gives 22 July 2024.

We add to `bustantigo/log.txt`:

```
## Third laser survey: flight date of sheet 688-4802 — <date>
- GpsTime of points near 688474, 4801954: about 405702442 (adjusted standard GPS time); Identify Results shows 2024-07-22T16:54Z
- 405702443 + 1000000000 s from 6 January 1980 = 22 July 2024
- the date is written before any vegetation height of this survey is read
```

**What we saw and what it means.**

From above: almost the whole sheet is two colours mixed together, ground and low vegetation. Medium and high vegetation are scattered points and small groups.

From the side: at the bottom there is a dense band of points – the ground; it runs at a slant: this is the slope. Above it, very close, is a scatter of vegetation points. There are almost no high points. This is how the laser sees the slope that we have so far looked at only from above.

The day of the flight: 22 July 2024. It is summer, with the vegetation fully grown. And it is a year and eight months before the fire of 6 April 2026. The third survey is the last look at the slope before the fire, but not on the eve of it: the vegetation kept growing in that time.

![Figure 5. At the top, the map with the section line; on the right, Identify Results with the line GpsTime 2024-07-22T16:54; at the bottom, the Elevation Profile panel: a slanting band of points, the slope.](../../images/ch07-02-05-profile-gpstime.jpg)

*Figure 5. A section of the slope and the time of a point. At the bottom, the slope from the side: a dense band of points rises from left to right. On the right, the properties of one point: class `2 (Ground)` and time `2024-07-22T16:54`. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 6. We thin: every fifth point

**What we do and why.** We make the third survey equal to the second in the number of points: there were 5.3 points per square metre, we keep one. The `Thin (by skipping points)` tool goes through the file in order and takes every fifth point, skipping the rest.

Why every fifth and not "a random 20 %". An ordinary cloud file keeps the points in the order in which the survey wrote them. Every fifth point in that order is an evenly thinned survey, roughly as if the instrument had pulsed five times less often. And such a selection repeats: whoever takes the same file gets the same points.

And here is the reason for the `.laz` rule. An ordinary `.laz` file keeps the points in the order of the survey. A `.copc.laz` file arranges them by cells for fast drawing, and the order comes out a little different each time it is saved. "Every fifth" from such a file is different points each time, and the numbers of the lesson stop repeating. We checked: from a `.laz` file thinning gave the same result three times, from `.copc.laz` two different results.

And an honest caveat. Even with a `.laz` file the numbers of different people may differ a little: the layer `pc3_crs` is made from a layer that QGIS had already arranged in its own way when loading it. For us, two runs of the lesson gave 12.0 % and 12.1 % of shrub. If your numbers in steps 9–11 differ from ours by tenths of a percentage point, it is not an error but a property of the "every fifth" method. We will write it into the limits of the result.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `thin`; double-click `Thin (by skipping points)` | the tool window |
| 2 | `Input layer` | choose `pc3_crs` | |
| 3 | `Number of points to skip` | delete `1`, type `5` | we take every fifth point |
| 4 | `Filter expression` | leave empty | we thin all the points, ground and vegetation |
| 5 | `Cropping extent` | leave empty | the whole sheet |
| 6 | `Thinned (by decimation)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `pc3_thin`, the file type with the extension `.laz` (not `.copc.laz`) → `Save` | the field shows the path to `work/pc3_thin.laz` |
| 7 | window | `Run`, wait, then `Close` | a new layer `pc3_thin` in the `Layers` panel |

If the parameters `Filter expression` and `Cropping extent` are not visible in the window, they are hidden in the `Advanced Parameters` section. There is no need to open it: they are empty by default.

**Check.** We run `Point cloud information` for the layer `pc3_thin`, as in step 3. The line `count` says `1068665`. We compute it ourselves: 5,343,324 / 5 = 1,068,664.8. Every fifth point, rounded up – it agrees. Density: 1,068,665 / 1,000,000 = 1.07 points per square metre.

**What we saw and what it means.** We switch `pc3_crs` and `pc3_thin` on in turn at the scale `1:500`: the same slope, but the points stand noticeably further apart. This is how a survey with one point per metre would see it. A small bush slips through such a sparse net easily – we will soon see this as a number.

![Figure 6. The pc3_thin layer close up: the same sheet, the points stand further apart.](../../images/ch07-02-06-thinned.jpg)

*Figure 6. The thinned sheet: one point per square metre. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 7. Height above the ground

**What we do and why.** For every point we replace the height above sea level by the height above the ground. The `Height above ground (using triangulation)` tool does what we saw at the start: it builds triangles over the ground points and subtracts the height of the ground from the height of every point.

We give it the thinned cloud as input. The ground is thinned too, as in a survey with one point per metre.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `height above ground`; double-click `Height above ground (using triangulation)` | the tool window |
| 2 | `Input layer` | choose `pc3_thin` | |
| 3 | `Replace Z values with height above ground` | ticked; leave it | the `Z` field of every point will hold the height above the ground |
| 4 | `Number of ground neighbors for terrain construction` | leave `10` | how many of the nearest ground points the tool takes to build the triangle under the point |
| 5 | `Height above ground`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `pc3_hag`, the file type with the extension `.laz` (not `.copc.laz`) → `Save` | the field shows the path to `work/pc3_hag.laz` |
| 6 | window | `Run`, wait, then `Close` | a new layer `pc3_hag` in the `Layers` panel |

The list has a second tool with a similar name, simply `Height above ground`. It takes the height of the nearest ground points without triangles. We take the one with `using triangulation` in brackets: on a slope it is more accurate, because it takes the slant of the ground between the points into account.

**Check.** `Point cloud information` for the layer `pc3_hag`. The line `count` has the same `1068665`: not a single point is lost. In the line `extent` the third number is now not 714 and 1082 but about `-1.8` and `162.3`: it is no longer height above sea level but height above the ground, the smallest and the greatest.

Let us check on a point. `Identify Features`, with the layer `pc3_hag` selected, we click a point near the centre of the burnt area: `Z` is a small number, from zero to a few tenths. The class of the point is in the line `Classification`: for ground points (`2`) `Z` is almost zero.

**What we saw and what it means.** Ground points have a height near zero – as it should be: the ground is not higher than itself.

Two strange numbers in the passport need an explanation. Minus 1.8 m: a point below the ground. Plus 162 m: a point high in the air. These are not bushes or trees. They are points of class 7, noise, and chance returns – from a bird, from dust, from an error of the instrument. They will not get in our way: from here on we take only the points of classes 3, 4 and 5, vegetation.

![Figure 7. The pc3_hag layer and the Identify Results panel: a point of class 2 (Ground) with Z equal to 0.](../../images/ch07-02-07-hag-identify.jpg)

*Figure 7. Height above the ground. For a ground point `Z` is zero. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 8. The table of contents of the cloud

**What we do and why.** This is a preparation step, and it is needed for the sake of the grid.

The tool that counts points in cells behaves in two ways. If we give it one file, it starts the grid at the first point it meets, for example at x = 687999.8. Such a grid will not coincide with our earlier rasters. If we give it a table of contents – a virtual point cloud – it cuts the work into squares and starts the grid where we say.

A virtual point cloud (VPC) is the same idea as a virtual raster: a small file that remembers where the sheets lie. Our table of contents has one sheet. When there are thirteen sheets, all of them go into the table of contents, and the tool processes them as one cloud.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `virtual point cloud`; double-click `Build virtual point cloud (VPC)` | the tool window |
| 2 | `Input layers`, the `…` button | tick only `pc3_hag` → `OK` | `1 input(s) selected` |
| 3 | `Calculate boundary polygons` | do not tick | |
| 4 | `Calculate statistics` | do not tick | |
| 5 | `Build overview point cloud` | do not tick | |
| 6 | `Convert individual files to COPC format` | do not tick | our file stays as it is |
| 7 | `Virtual point cloud`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `pc3_hag_vpc`, type `VPC files (*.vpc)` → `Save` | the field shows the path to `work/pc3_hag_vpc.vpc` |
| 8 | window | `Run`, then `Close` | a new layer `pc3_hag_vpc` in the `Layers` panel |

Red lines with the words `not recognized as being in a supported file format` or `Unable to load mesh` may appear in the log of the tool. If the layer `pc3_hag_vpc` has appeared, all is well: it is QGIS trying to open the file as a raster and as a mesh before it understands that it is a point cloud.

**Check.** The file `pc3_hag_vpc.vpc`, a few kilobytes in size, has appeared in the folder `bustantigo/work/`.

**What we saw and what it means.** Nothing has changed on the map: the table of contents shows the same points. The next step will change – the raster will land on the right grid.

### Step 9. We count the points in the cells

**What we do and why.** We make the three counter rasters that we devised at the start of the lesson: `n_veg`, `n_h05`, `n_h5`. The `Point cloud density` tool counts how many points fell into each cell. Which points to count is said by the condition in the `Filter expression` field.

Four parameters are the same in all three runs:

| Parameter | Value | Why |
|---|---|---|
| `Resolution of the density raster` | `2.5` | 2.5 m cell, as in the rasters of the previous lesson |
| `Tile size for parallel runs` | `1000` | the tool works in squares of 1000 m; our sheet is exactly one such square |
| `X origin of a tile for parallel runs` | `688000` | the west edge of the sheet; the number is a multiple of 2.5 – the grid lines will coincide with those of the earlier rasters |
| `Y origin of a tile for parallel runs` | `4801000` | the south edge of the sheet; also a multiple of 2.5 |

Only the condition and the file name change:

| Raster | Condition in `Filter expression` | What it counts |
|---|---|---|
| `n_veg_2024` | `Classification >= 3 AND Classification <= 5` | all vegetation points |
| `n_h05_2024` | `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` | vegetation points at 0.5 m or higher |
| `n_h5_2024` | `Classification >= 3 AND Classification <= 5 AND Z >= 5` | vegetation points at 5 m or higher |

`Z` here is already height above the ground: we replaced it in step 7.

If the parameters `Tile size…`, `Filter expression`, `X origin…`, `Y origin…` are not visible in the window, we open the `Advanced Parameters` section.

The first raster – all vegetation points:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `density`; double-click `Point cloud density` | the tool window |
| 2 | `Input layer` | choose `pc3_hag_vpc` | the table of contents, not `pc3_hag` |
| 3 | `Resolution of the density raster` | delete `1`, type `2.5` | |
| 4 | `Tile size for parallel runs` | leave `1000` | |
| 5 | `Filter expression` | type `Classification >= 3 AND Classification <= 5` | |
| 6 | `Cropping extent` | leave empty | |
| 7 | `X origin of a tile for parallel runs` | type `688000` | |
| 8 | `Y origin of a tile for parallel runs` | type `4801000` | |
| 9 | `Density`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `n_veg_2024`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/n_veg_2024.tif` |
| 10 | window | `Run`, then `Close` | a new layer `n_veg_2024` in the `Layers` panel |

The second raster – points at 0.5 m or higher:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Point cloud density` | the tool window |
| 2 | `Input layer` | choose `pc3_hag_vpc` | |
| 3 | `Resolution of the density raster` | type `2.5` | |
| 4 | `Tile size for parallel runs` | leave `1000` | |
| 5 | `Filter expression` | type `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` | |
| 6 | `Cropping extent` | leave empty | |
| 7 | `X origin of a tile for parallel runs` | type `688000` | |
| 8 | `Y origin of a tile for parallel runs` | type `4801000` | |
| 9 | `Density`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `n_h05_2024`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/n_h05_2024.tif` |
| 10 | window | `Run`, then `Close` | a new layer `n_h05_2024` in the `Layers` panel |

The third raster – points at 5 m or higher:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | double-click `Point cloud density` | the tool window |
| 2 | `Input layer` | choose `pc3_hag_vpc` | |
| 3 | `Resolution of the density raster` | type `2.5` | |
| 4 | `Tile size for parallel runs` | leave `1000` | |
| 5 | `Filter expression` | type `Classification >= 3 AND Classification <= 5 AND Z >= 5` | |
| 6 | `Cropping extent` | leave empty | |
| 7 | `X origin of a tile for parallel runs` | type `688000` | |
| 8 | `Y origin of a tile for parallel runs` | type `4801000` | |
| 9 | `Density`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `n_h5_2024`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/n_h5_2024.tif` |
| 10 | window | `Run`, then `Close` | a new layer `n_h5_2024` in the `Layers` panel |

**Check of the grid.** Right-click `n_veg_2024` → `Properties…` → the `Information` tab: `Width` is `400`, `Height` is `400`, `Pixel Size` is `2.5,-2.5`, `Extent` is `688000…, 4801000… : 689000…, 4802000…`, the system is `EPSG:25829`. `Cancel`. We compute: 1000 m / 2.5 m = 400 cells. The edges are exactly the edges of the sheet. The other two rasters are the same.

If `Width` came out as `401` and the edges are fractional numbers like 687999.8, then `pc3_hag` was chosen in `Input layer`, not `pc3_hag_vpc`. We repeat the run with the table of contents and agree to replace the file.

**Check on cells.** We look at two cells. In the `Identify Results` panel, at the bottom, in the `Mode` list we choose `Top Down`, so that one click shows all three layers.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | the `Coordinate` field | type `688668.75,4801603.75`, `Return`; in the `Scale` field, `1:200`, `Return` | a cell in the middle of the sheet |
| 2 | map, `Identify Features` | click the centre of the map | `n_veg_2024` — `4`; `n_h05_2024` — `1`; `n_h5_2024` — `0` |
| 3 | the `Coordinate` field | type `688474,4801954`, `Return` | the centre of the burnt area |
| 4 | map, `Identify Features` | click the centre of the map | `n_veg_2024` — `2`; `n_h05_2024` — `0`; `n_h5_2024` — `0` |

**What we saw and what it means.** The first cell has four vegetation points, and one of them is at half a metre or higher: the highest point is not lower than 0.5 m and is below 5 m – this is shrub. The centre of the burnt area has two vegetation points, both below half a metre: low.

Let us recall the previous lesson: in this same cell at the centre of the burnt area neither of the earlier surveys found anything. Now there are two points of low vegetation. Let us keep this for the section "What we got".

On the map all three rasters are almost black, and this does not mean they are empty. QGIS stretches the shades from the smallest number to the greatest, and the greatest is tens of points in a few cells. Ordinary cells with two to five points look black next to them. So we read the numbers with the `Identify Features` tool, not by eye.

The raster `n_veg_2024` shows thin light stripes running from north to south. These are most probably traces of the flight: where neighbouring flight strips overlap, there are more points.

![Figure 8. The n_veg_2024 layer: an almost black square with thin light stripes from north to south.](../../images/ch07-02-08-n-veg.jpg)

*Figure 8. The counter of vegetation points. The raster is almost black: most cells have a few points, and the scale is stretched to tens. The light stripes are places with more points. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 10. We add the counters into the class

**What we do and why.** From the three counters we make one raster of classes. We have already noticed: the class is the number of counters that are greater than zero. In the raster calculator a comparison gives 1 if it is true and 0 if not. So the three comparisons can simply be added.

Let us check by hand on our two cells and on two more:

| Cell | `n_veg` > 0 | `n_h05` > 0 | `n_h5` > 0 | Sum | Class |
|---|---|---|---|---|---|
| 4, 1, 0 | 1 | 1 | 0 | 2 | shrub |
| 2, 0, 0 | 1 | 0 | 0 | 1 | low |
| 0, 0, 0 | 0 | 0 | 0 | 0 | no vegetation points |
| 9, 6, 2 | 1 | 1 | 1 | 3 | trees |

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `raster calculator`; in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button on the right | tick three layers: `n_veg_2024`, `n_h05_2024`, `n_h5_2024` → `OK` | `3 input(s) selected` |
| 3 | `Expression` | type `("n_veg_2024@1" > 0) + ("n_h05_2024@1" > 0) + ("n_h5_2024@1" > 0)` | |
| 4 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `veg_class_2024`, type `TIF files (*.tif)` → `Save` | the field shows the path to `work/veg_class_2024.tif` |
| 5 | window | `Run`, then `Close` | a new layer `veg_class_2024` in the `Layers` panel |

**Check.** `Identify Features` on the layer `veg_class_2024`: in the cell `688668.75,4801603.75` it is `2`; at the centre of the burnt area, `688474,4801954`, it is `1`. It agrees with the table.

**What we saw and what it means.** A raster of four shades of grey, from black (0) to white (3). To read it by eye it is handier to colour it. Right-click `veg_class_2024` → `Properties…` → the `Symbology` tab → in the `Render type` list choose `Paletted/Unique values` → the `Classify` button → the values `0`, `1`, `2`, `3` appear in the list → double-click the colour of each and choose its own: grey for `0`, light yellow for `1`, orange for `2`, dark green for `3` → `OK`.

Now the map reads at a glance. Most of the sheet is light yellow: low. Orange patches and bands of shrub run across it. Grey lies in large patches, most of all in the middle of the sheet. The grey patches are places where the laser found nothing more than 15 cm high: there may be a track, rock, bare ground or grass lower than a hand. Dark green is almost impossible to find.

Let us switch on `shrub_2021` of the previous lesson under it and compare by eye, unticking and ticking `veg_class_2024` in turn. See whether the places of shrub coincide in the two surveys. We will compare them by numbers in the next lesson, at three dates at once.

![Figure 9. The veg_class_2024 layer in four colours: grey – no vegetation points, yellow – low, orange – shrub.](../../images/ch07-02-09-veg-class.jpg)

*Figure 9. The class of every cell of the sheet, 22 July 2024. Grey is no vegetation points, yellow is low, orange is shrub. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

![Figure 10. The veg_class_2024 layer over shrub_2021: around the sheet, the black-and-white raster of the second survey.](../../images/ch07-02-10-class-over-shrub-2021.jpg)

*Figure 10. The same sheet over the shrub raster of the second survey. Around it: white is shrub of 2020–21, black is another height. Data of the second survey: MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es. Screenshot by the author, QGIS. Data: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; base map © OpenStreetMap contributors.*

### Step 11. We compute the areas of the classes

**What we do and why.** We count how many cells there are in each class. In the previous lesson we counted inside the polygons of the land of the study. Here it is simpler: we count over the whole sheet, and there is a ready-made tool for that – `Raster layer unique values report`. It lists all the values of the raster and says how many cells have each.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `unique values report`; in the `Raster analysis` group, double-click `Raster layer unique values report` | the tool window |
| 2 | `Input layer` | choose `veg_class_2024` | |
| 3 | `Band number` | leave `Band 1` | |
| 4 | `Unique values report` | leave `[Save to temporary file]` | |
| 5 | `Unique values table` | leave `[Skip output]` | |
| 6 | window | `Run`, then `Close` | the line `Unique values report` in the `Results Viewer` panel |
| 7 | `Results Viewer` panel | click the line `Unique values report` | the page with the table |

On the page:

| What it says | What it means |
|---|---|
| `Width in pixels: 400`, `Height in pixels: 400` | a raster of 400 × 400 cells |
| `Total pixel count: 160000` | 160,000 cells in all |
| `NoData pixel count: 0` | no empty cells: every cell has a class |

| `Value` | `Pixel count` | `Area (m2)` |
|---|---|---|
| 0 | 40085 | 250531.25 |
| 1 | 100657 | 629106.25 |
| 2 | 19240 | 120250 |
| 3 | 18 | 112.5 |

We turn them into hectares and shares. The sheet is 1 km², that is, 100 ha; a hectare has 10,000 m².

| No. | Class | Hectares: area / 10,000 | Share: cells / 160,000 |
|---|---|---|---|
| 1 | 0 – no vegetation points | 250,531.25 / 10,000 = 25.1 | 40,085 / 160,000 = 0.251 → 25.1 % |
| 2 | 1 – low, below 0.5 m | 629,106.25 / 10,000 = 62.9 | 100,657 / 160,000 = 0.629 → 62.9 % |
| 3 | 2 – shrub, from 0.5 to 5 m | 120,250 / 10,000 = 12.0 | 19,240 / 160,000 = 0.120 → 12.0 % |
| 4 | 3 – trees, 5 m and more | 112.5 / 10,000 = 0.01 | 18 / 160,000 = 0.0001 → 0.01 % |

**Check.** Cells: 40,085 + 100,657 + 19,240 + 18 = 160,000. Shares: 25.1 + 62.9 + 12.0 + 0.01 = 100.0 %. It agrees. The area of one cell: 250,531.25 / 40,085 = 6.25 m² – that is, 2.5 × 2.5.

**What we saw and what it means.** We discuss it in the next section.

![Figure 11. The Unique values report page: 160000 cells, the values 0, 1, 2, 3 and the number of cells of each.](../../images/ch07-02-11-report.jpg)

*Figure 11. The report on the values of the raster `veg_class_2024`. Screenshot by the author, QGIS.*

### Step 12. We write it in the log and save

**What we do and why.** We write down the data, the operations and the numbers.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | text editor | open `bustantigo/log.txt` | the project log |
| 2 | end of the file | add the block that stands below; dates in place of `<date>`, your numbers in place of `...` | a new entry |
| 3 | editor | save the file | |
| 4 | QGIS, `Project` menu | `Save` | the project is saved |

```
## Third laser survey: vegetation classes from the point cloud, sheet 688-4802 — <date>
- PNOA-LiDAR third coverage, point cloud NPC01 (CNIG, CC BY 4.0): data/lidar3_<date>/, 13 sheets of 1 km x 1 km; used here: PNOA_2024_AST_688-4802_H29_NPC01.LAZ
- sheet 688-4802: ... points (... per m2), no CRS in the file; classes: 1 ..., 2 ..., 3 ..., 4 ..., 5 ..., 7 ...
- Assign projection EPSG:25829: work/pc3_crs.laz
- Thin (by skipping points), every 5th point, input in .laz order: work/pc3_thin.laz, ... points
- Height above ground (using triangulation), Z replaced: work/pc3_hag.laz
- Build virtual point cloud: work/pc3_hag_vpc.vpc
- Point cloud density, 2.5 m, tile origin 688000 / 4801000, classes 3-5: work/n_veg_2024.tif; with Z >= 0.5: work/n_h05_2024.tif; with Z >= 5: work/n_h5_2024.tif; 400 x 400 cells
- class = (n_veg > 0) + (n_h05 > 0) + (n_h5 > 0): work/veg_class_2024.tif
- cells by class: 0 ..., 1 ..., 2 ..., 3 ...; shares ... %, ... %, ... %, ... %
- limits: NPC01 is an automatic, provisional classification; one sheet only
```

## What we got and what it means

One square kilometre around the centre of the burnt area, 22 July 2024, the survey thinned to one point per square metre:

| Class | Area | Share of the sheet |
|---|---|---|
| no vegetation points | 25.1 ha | 25.1 % |
| low, below 0.5 m | 62.9 ha | 62.9 % |
| shrub, from 0.5 to 5 m | 12.0 ha | 12.0 % |
| trees, 5 m and more | 0.01 ha | 0.01 % |

**A year and eight months before the fire this was a low slope.** Almost two thirds of the sheet is vegetation below half a metre. Shrub above half a metre is on one eighth. There are no trees: eighteen cells per hundred hectares.

**The laser sees three quarters of the sheet.** In three cells out of four at least one vegetation point was found. Let us recall the previous lesson: at the centre of the burnt area neither of the earlier surveys found anything, and here there are two points of low vegetation in the cell. The slope was not bare. It was low.

**This is not yet a comparison with the second survey.** We have one sheet and one class at one date. How much shrub there was on this same sheet in the second survey and how much in the first, we will compute in the next lesson – in one way at three dates and, first, on land that did not burn.

**What this gives the study.** We have a method that is checked on one sheet and written down step by step: coordinate reference system, thinning, height above the ground, count of points on the common grid, class. All the other sheets of the study area are computed in the same way, with the same numbers in the windows. One thing changes: all the sheets go into the table of contents at once.

**Limits.**

- The point classes were set by software: NPC01 is a provisional classification. When IGN publishes the final one, the computation will have to be repeated.
- Points closer than 15 cm to the ground do not count as vegetation. "No vegetation points" means "nothing above 15 cm", not "bare ground".
- Thinning equalises the number of points, but not the instruments.
- "Every fifth point" depends on the order of the points. Two runs gave 12.0 % and 12.1 % of shrub: a tenth of a percentage point is the precision of the method; we do not read differences smaller than that.
- The survey is a summer one. The season of the second survey over this sheet is not known.
- The shrub limit, 0.5 m, is close to what the laser tells apart with confidence: by the requirements of the third survey the height error of a point is up to 10 cm. The laser tells a bush of 45 cm from one of 55 cm unreliably.

## Three questions

1. Why did we thin the survey? More points give a more accurate result.

   :::{dropdown} Answer
   More accurate, but not comparable. We need to put the third survey next to the second, and the second has one point per square metre. A dense survey finds a low bush where a sparse one misses it, and the difference in density would look like growth of shrub. We equalised the number of points so that both surveys see the slope equally sharply.
   :::

2. Why can the ready-made classes 3, 4 and 5 not be taken as "low, shrub, tree"?

   :::{dropdown} Answer
   IGN's limits are different – 1 m and 3 m – and those of our plan are 0.5 m and 5 m. A bush of 70 cm is "low vegetation" for IGN and shrub for us. So we take only "this is vegetation" from the classes and compute the height of every point ourselves.
   :::

3. A cell has four vegetation points: at heights of 0.2 m, 0.3 m, 0.3 m and 0.8 m. What is its class, and why was counting points enough?

   :::{dropdown} Answer
   Shrub. The highest point is at 0.8 m, which is between 0.5 and 5 m. Counters: `n_veg` = 4, `n_h05` = 1, `n_h5` = 0; two counters are greater than zero – class 2. We did not need to look for the greatest height itself: "the highest point is not lower than 0.5 m" and "there is at least one point not lower than 0.5 m" are the same thing.
   :::

## Why we can trust it

- **Data from the original source:** the sheets were downloaded from the CNIG site, and the file names are written down.
- **The passport was read before the computation:** number of points, edges of the sheet, coordinate reference system, classes. The density agreed with the promised one.
- **The day of the flight was read from the points themselves** and written in the log before the height was computed.
- **The thinning rule was written in the plan in advance** [1], before we saw the data.
- **Thinning was checked for repeatability:** two independent runs of the lesson gave 12.0 % and 12.1 % of shrub.
- **The grid was checked by numbers:** 400 × 400 cells, the edges are the edges of the sheet, the lines are multiples of 2.5 m, as in the earlier rasters.
- **The class rule was checked by hand** on four cells and on two cells of the sheet.
- **The numbers agree:** the cells of the classes add up to 160,000.
- **What is not checked.** How correct the NPC01 classes are on our slope. A check against the orthophoto will show.

## Worth knowing

The clock of a laser instrument runs on the time of the GPS satellites, and that is not the same as ordinary time. Ordinary time is corrected by a second now and then, so that it does not drift from the rotation of the Earth. GPS time is never corrected. Since 1980 eighteen such corrections have built up, and the GPS clock has run eighteen seconds ahead. For our count of the day this does not matter. But let us compute: if the aircraft flies sixty metres a second, in eighteen seconds it covers more than a kilometre. So in the survey itself the time of the points and the position of the aircraft are measured by one clock.

## Programmer's tips

- **The order of the points in a file is data too.** "Every fifth point" depends on the order in which the points are written. A format that rearranges the points for fast drawing changes the result. Before taking "every Nth", we ask ourselves what stands behind the order.
- **A count instead of the maximum.** The question "is the maximum not below the threshold?" is replaced by the question "is there at least one not below the threshold?". Counting is simpler and has no trouble with empty cells.
- **The sum of comparisons is the class.** When the thresholds go in increasing order, the class number equals the number of thresholds passed. One short expression instead of nested conditions.
- **The table of contents sets the grid.** A tool that gets one file starts the grid at the data. One that gets a table of contents starts it at the number we gave. So all the sheets land on one grid without seams.

## New terms

| Term | What it is |
|---|---|
| LAS, LAZ | the file format of point clouds and its compressed variant |
| COPC | a variant of LAZ in which the points are arranged by cells for fast drawing |
| point class (classification) | the number with which the software marked what the point is: ground, vegetation, building |
| NPC01 | the first, automatic classification of the cloud of the third survey; provisional |
| height above ground (HAG) | the height of the point minus the height of the ground under it |
| triangulation | a surface of triangles stretched over the ground points |
| thinning | reducing the number of points; here, every fifth is kept |
| virtual point cloud (VPC) | a table of contents: a file that remembers where the sheets of the cloud lie |
| GPS time (GpsTime) | the moment of the return in seconds by the clocks of the GPS satellites |

## Possible mistakes

- **The layer `pc3_688_4802` did not land on the burnt area, or has a question mark next to it.** The file has no coordinate reference system. Step 4 fixes this; after it we work with the layer `pc3_crs`.
- **In the `Assign projection` window the `Input layer` list has no point clouds.** The tool for rasters is open. We need the one with the field `Desired CRS`.
- **After thinning `count` is not `1068665`.** `Number of points to skip` is not `5`, or the input is not `pc3_crs`.
- **The numbers in steps 9–11 differ from ours by tenths of a percentage point.** This is not an error: "every fifth point" depends on the order of the points in the file. If the difference is more than one per cent, we look into the folder `work/`: the working files must be called `pc3_crs.laz` and `pc3_thin.laz`; if QGIS saved only `.copc.laz`, we repeat steps 4 and 6 with the type `.laz`, then steps 7–11.
- **A counter raster came out 401 × 401, with fractional edges.** `pc3_hag` was chosen in `Input layer`, not the table of contents `pc3_hag_vpc`. We repeat step 9.
- **The raster `n_h05_2024` is the same as `n_veg_2024`.** The part `AND Z >= 0.5` is missing in the condition, or the input is a cloud without step 7, in which `Z` is still height above sea level: then all points are "above half a metre".
- **The raster calculator reports an error in the expression.** The layer names in quotes must match the names in the `Layers` panel and end in `@1`.
- **The computer takes a long time.** Height above the ground and thinning take a minute or two per sheet. If it is more than ten minutes, we look at the log in the tool window: the `Log` tab.

## Exercise

Measure for yourself how much shrub a sparse survey "hides". Repeat steps 7–11 without thinning: in step 7 choose `pc3_crs` instead of `pc3_thin` in `Input layer`. Give these names: `pc3_full_hag`, `pc3_full_hag_vpc`, `n_veg_full`, `n_h05_full`, `n_h5_full`, `veg_class_full`. Compare the shares of the classes with the thinned survey. What has changed, and what does it say about the conclusion of the previous lesson?

:::{dropdown} Answer
With all the points, 5.3 per square metre, we get this.
:::

| Class | One point per m² | All points, 5.3 per m² |
|---|---|---|
| no vegetation points | 40,085 cells — 25.1 % | 12,947 cells — 8.1 % |
| low | 100,657 — 62.9 % | 112,116 — 70.1 % |
| shrub | 19,240 — 12.0 % | 34,915 — 21.8 % |
| trees | 18 — 0.01 % | 22 — 0.01 % |

This is one and the same slope, one and the same flight, one and the same day. Only the number of points differs. And there is almost twice as much shrub: 21.8 % against 12.0 %. And the places where "there is nothing" are a third as many: 8.1 % against 25.1 %.

This is the price of density, measured directly. In the previous lesson we only supposed that a sparse survey misses low vegetation – now we see it as a number. And it is the answer to the question of why to thin: without thinning the third survey shows almost twice as much shrub as it does itself with one point per metre – on the same slope, on the same day.

Density hardly touches the trees: 18 and 22 cells. A large object is seen by any survey.

## What we can do now

- Read a point cloud: number of points, density, classes, coordinate reference system.
- Write a coordinate reference system into a file that has none.
- Find the day of the flight from the time of the points.
- Thin a survey and check whether the result repeats.
- Compute the height of points above the ground.
- Turn points into a raster on a given grid.
- Set the class of a cell by counting points.

## What we saved

| File | Where |
|---|---|
| thirteen sheets of the point cloud `PNOA_2024_AST_…_H29_NPC01.LAZ` (the list is in step 1) | `bustantigo/data/lidar3_<date>/` |
| `pc3_crs.laz` – sheet 688-4802 with the coordinate reference system | `bustantigo/work/` |
| `pc3_thin.laz` – the thinned sheet | `bustantigo/work/` |
| `pc3_hag.laz` – the thinned sheet with height above the ground | `bustantigo/work/` |
| `pc3_hag_vpc.vpc` – the table of contents | `bustantigo/work/` |
| `n_veg_2024.tif`, `n_h05_2024.tif`, `n_h5_2024.tif` – the counter rasters | `bustantigo/work/` |
| `veg_class_2024.tif` – class of the cell | `bustantigo/work/` |
| the project with all the layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the day of the flight and the lesson entry | `bustantigo/log.txt` |

## Sources

1. Project repository: research plan, `research/analysis-plan.md`, section 8.3, items 2 and 4.
2. Instituto Geográfico Nacional. Especificaciones técnicas de la clasificación de datos LiDAR 3ª cobertura, Anexo A2: definición de clases. <https://pnoa.ign.es/resources/archivos/EspTec/Definicion_Clases_241004-LID3-SPC-LID-00122-IGN_Ed_2.0_NP.pdf> – checked on 27 December 2026.
3. Instituto Geográfico Nacional. Especificaciones técnicas de la clasificación datos LiDAR 3ª cobertura (NPC01: nube de puntos clasificada automática inicial). <https://pnoa.ign.es/resources/archivos/EspTec/Especificaciones_tecnicas_clasificacion-LID3.pdf> ; state of the third coverage: <https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura> – checked on 27 December 2026.
4. American Society for Photogrammetry and Remote Sensing (ASPRS). LAS Specification 1.4, revision R15 (2019): the time of a point is Adjusted Standard GPS Time, GPS time minus 10⁹ seconds. Page of the standard: <https://asprs.org/?p=650> – checked on 28 December 2026.
