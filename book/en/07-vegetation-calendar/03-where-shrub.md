---
title: "7.3 Where the shrub is"
---

> **Research route.** Stage 7 of 8 – the vegetation calendar. On a single sheet of the point cloud we worked out the method by which the points of the third laser survey become the class of a cell. In this lesson we apply it to the whole study area, bring the three surveys onto one scale of classes and measure how far the second and third surveys differ where there have been no fires.

## Where we are

In the previous lesson we went through the whole procedure on one square kilometre. We thinned a sheet of the point cloud to one point per square metre, calculated the height of the points above the ground, distributed the points among the cells of a 2.5 m grid and obtained the class of each cell. The method is described step by step and has been checked. It must now be applied to all the sheets that contain study land. There are one hundred and two such sheets.

The question of the lesson: **where on the study land are shrub, trees and low vegetation found on the three survey dates, and how far do the second and third surveys differ where there have been no fires?**

## Why this matters for the study

We shall judge the return of shrub by the difference between dates: what share of the area it occupied before and what share it occupies now. However, a difference between two surveys also appears where there has been no fire. The surveys were made with different instruments. Three and a half years passed between the flights, and the shrub grew during that time. In addition, people mow and clear the vegetation.

For this reason the study plan sets out an order of work [1]. First we must measure how far the surveys differ on unburnt land and record that number as the **limit of detectable change**. Only then may we examine changes on burn scars. A change smaller than the limit cannot be distinguished from the difference between the surveys themselves. In this lesson we obtain that number. We do not examine burnt land today: we turn to it when we answer the questions of the study.

## What we will have at the end

- All the sheets of the third survey that contain study land, in the folder `data/lidar3_<date>/`: 102 sheets.
- Three folders of working sheets: `work/lidar3_thin/` (thinned), `work/lidar3_crs/` (with the coordinate reference system written in), `work/lidar3_hag/` (with height above ground).
- `work/hag_2024.vpc` – a virtual point cloud combining all the sheets.
- `work/n_veg_all.tif`, `work/n_h05_all.tif`, `work/n_h5_all.tif` – three point-count rasters for the whole area.
- `work/class_2012.tif`, `work/class_2021.tif`, `work/class_2024.tif` – the class of each cell on three dates on a single scale.
- `work/unburnt_land_10km.gpkg` – the study land that has not burnt since 1985.
- The shares of the classes on unburnt land on three dates and the limit of detectable change, recorded in the log.

What we will learn: to run one tool on a hundred files in batch mode, to combine a hundred sheets into one layer, to calculate the shares of classes inside a polygon, and to assess how reliable a comparison of two surveys is.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project must contain the layers `veg_height_2012`, `veg_height_2021`, `land_10km`, `burnt_land_10km`, `square_10km`, `effis_294223` and the connection `IGN PNOA historico`, created when we connected the PNOA 2023 orthophoto.
- About 9 GB of free disk space: the sheets take up 5.6 GB, and the working files about another 3 GB.
- A calculator.
- Time. Our own work takes about an hour and a half. For another three or four hours the computer calculates on its own: these are three batch runs, of which the first is the longest. During that time you can do something else.

## Research

### Batch processing

In the previous lesson one sheet required three tool runs: thinning, writing the coordinate reference system, and calculating height above ground. There are now 102 sheets, so there would be three hundred and six runs. Doing them one by one takes a long time, and with so many repetitions typing errors are almost inevitable.

Every QGIS tool has a batch mode, `Run as Batch Process…`. In this mode the tool window becomes a table. Each row of the table describes one run, and each column one parameter. The table is filled in once: one hundred and two input files, the same parameter values, one hundred and two names for the results. QGIS then executes the rows one after another without our involvement.

In batch processing the order of work matters. First the method is checked on one file, with an understanding of every parameter; we did this in the previous lesson. Batch mode only repeats what has been checked. If an unchecked operation is run in batch mode, an error in a parameter will be repeated in all one hundred and two results.

### Why thinning is not reproduced exactly

QGIS performs the thinning in several threads, that is, in several parts of the program working at the same time; there are as many of them as the processor has cores. The threads read the sheet in parts and pass the points into a common sequence in the order in which they have managed to process them. From run to run this order changes slightly, and with it changes which point turns out to be "every fifth".

There is a second reason. If a sheet has been loaded into the project, QGIS reads not the original file but its copy in COPC format, a `.copc.laz` file created on loading. In this copy the points are ordered not along the flight line but by spatial blocks.

It follows that the thinned survey turns out slightly different on each run. In the same way, a real survey with a density of one point per square metre would also turn out slightly different if the aircraft flew over the slope once more. So if the lesson is repeated, the shares of the classes may differ from ours by tenths of a per cent. For the study this is immaterial: we compare shares of shrub over large areas, and differences in individual cells do not affect them.

### A single scale for three dates

In the previous lesson the class of a cell was determined by the number of point counters whose value is greater than zero:

| Class | What it means | Height of the highest vegetation point |
|---|---|---|
| 0 | no vegetation points | – (nothing higher than 15 cm) |
| 1 | low vegetation | below 0.5 m |
| 2 | shrub | from 0.5 m to 5 m |
| 3 | trees | 5 m and above |

For the first and second surveys we have no point clouds. We have the ready-made height rasters `veg_height_2012` and `veg_height_2021`, which record the height of the highest vegetation point in the cell. The class can be calculated from such a raster with one expression. We denote the height by the letter `h`:

```
1 + (h >= 0.5) + (h >= 5)
```

Each comparison in brackets gives 1 if it is true and 0 if it is false. We check the expression on three height values.

| Height `h` | `h >= 0.5` | `h >= 5` | 1 + sum | Class |
|---|---|---|---|---|
| 0.3 m | 0 | 0 | 1 | low vegetation |
| 2.075 m | 1 | 0 | 2 | shrub |
| 12 m | 1 | 1 | 3 | trees |

Class 0 remains. In the height rasters a cell with no vegetation points has no value. In the class raster it will also remain without a value, because the raster calculator does not compute a result where there are no input data. A cell without a value in 2012 and 2021 and class 0 in 2024 mean the same thing: the laser detected nothing higher than 15 cm above the ground.

### Unburnt land as the yardstick of comparison

The study land is 5,670.9 ha of open land not covered by forest in the 10 × 10 km square. Of this, 4,495.1 ha have burnt at least once since 1985. The remaining area, 5,670.9 − 4,495.1 = 1,175.8 ha, has never burnt. It serves as our yardstick for comparing two surveys.

On unburnt land we calculate the share of shrub from the second survey (2020–2021) and from the third (2024, after thinning). The difference between these shares is the limit of detectable change. It contains three components at once, and we cannot separate them:

- the difference between the instruments and the season of the survey, which thinning has not removed;
- real growth of the shrub over three and a half years;
- human activity: clearing, mowing, road building.

The study plan speaks of unburnt land "with no changes on the orthophotos" [1]. It is impossible to inspect all 1,175.8 ha on aerial photographs. So we calculate the limit over all the unburnt land, examine its largest piece on the 2020 and 2024 orthophotos, and record what has changed on it.

### What could mislead us

- **Unburnt land is not necessarily untouched.** Shrub is removed without fire as well, by machinery. We shall see this on the orthophotos.
- **Unburnt land differs from burnt land.** It has not burnt for a reason: it has different slopes and a different use. In this lesson it serves only as a yardstick for comparing two surveys, not as a model of what the land would have been like without fires. The comparison with burn scars, taking aspect and slope into account, we make when we answer the questions of the study.
- **The attribute "has not burnt" refers to our fire calendar.** The calendar begins in 1985 and does not contain small fires.
- **The first survey.** From the ready-made height rasters we established that it hardly detects low vegetation. Today we express this as a number for unburnt land.
- **The point classes were assigned automatically** (classification NPC01). This limitation of the previous lesson remains.

## The whole path of the lesson as one story

1. **We download** the remaining sheets of the third survey. In the previous lesson there were thirteen, along the outline of the burn scar; now we need all the sheets that contain study land.
2. **We load** two orthophotos into the project, from 2020 and 2024, and check that the necessary layers are in place.
3. **We thin** all the sheets in batch mode.
4. **We write the coordinate reference system** in batch mode.
5. **We calculate height above ground** in batch mode.
6. **We combine** all the sheets into a virtual point cloud.
7. **We count the points in the cells** and obtain three point-count rasters.
8. **We calculate the class** of the cells of the third survey.
9. **We calculate the classes** of the first and second surveys on the same scale.
10. **We separate out the unburnt land.**
11. **We calculate the shares of the classes** on it for three dates.
12. **We obtain the limit of detectable change.**
13. **We examine** the largest unburnt piece on the 2020 and 2024 orthophotos.
14. **We record** the result in the log.

The order of the first steps differs from that of the previous lesson: there we first wrote the coordinate reference system and then thinned the sheet. Now we begin with thinning. A thinned file is five times smaller than the original, so the two following steps run faster and need less space. The order does not affect the result: writing the coordinate reference system changes only the description of the file and does not touch the points.

Layer names in this lesson:

| Short layer name | What it is |
|---|---|
| `ortho_2020` | the 2020 PNOA orthophoto, WMS service |
| `ortho_2024` | the 2024 orthophoto taken during the laser survey flight, WMS service |
| `hag_2024` | the virtual point cloud of all the sheets of the third survey: thinned, with height above ground |
| `n_veg_all`, `n_h05_all`, `n_h5_all` | three point-count rasters for the whole area |
| `class_2012`, `class_2021`, `class_2024` | the class of a cell on three dates |
| `unburnt_land_10km` | the unburnt study land, one feature |
| `unburnt_parts` | the same, each piece separately |
| `unburnt_class_2012`, `unburnt_class_2021`, `unburnt_class_2024` | tables: how many cells of each class lie on unburnt land |

The `veg_class_2024` layer from the previous lesson, which covers one sheet, stays in the project. The new layer for the whole area is called `class_2024`.

## How to do it

All the tools are in the `Processing Toolbox` panel. The rule of the previous lesson still holds: we save a point cloud with the extension `.laz`, not `.copc.laz`.

### Step 1. We download the remaining sheets

**What we do and why.** In the previous lesson the CNIG site showed thirteen sheets, that is, only those touched by the outline of the burn scar. The study area is the whole 10 × 10 km square, so this time we upload the outline of the square to the site.

**Data**

- **The PNOA-LiDAR point cloud, third coverage.** Laser survey points with classes, density 5 points per square metre, classification NPC01.
- **Source:** Centro de Descargas CNIG, search by map; the product `LiDAR - 3ª Cobertura (2022-2025)`.
- **How much:** 102 sheets of 1 × 1 km, about 5.6 GB in total. The list of sheets with the size and checksum of each is given in the data register of the study [2].
- **Where we keep it:** `bustantigo/data/lidar3_<date>/`.
- **Licence:** CC BY 4.0; attribution `LiDAR-PNOA-cob3 2022-2025 CC-BY 4.0 scne.es`.

The site accepts an outline in geographic coordinates, in degrees. We obtain it from the `square_10km` layer:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click the `square_10km` layer → `Export` → `Save Features As…` | the save window |
| 2 | `Format` | choose `GeoJSON` | |
| 3 | `File name`, the `…` button | folder `bustantigo/work/`, name `square_10km_wgs84` → `Save` | the path to `work/square_10km_wgs84.geojson` |
| 4 | `CRS` | choose `EPSG:4326 - WGS 84` | degrees |
| 5 | `Add saved file to map` | untick | the file is not needed in the project |
| 6 | window | `OK` | the file is in the `work/` folder |

Then we work on the site. The sequence of actions is the same as when we downloaded sheets in the previous lesson:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | the map search page |
| 2 | the `Ámbito geográfico` panel | the `Cargar fichero` icon → `Examinar` → the file `bustantigo/work/square_10km_wgs84.geojson` | the square on the map |
| 3 | the `Producto` list | in the `Modelos Digitales de Elevaciones` group choose `LiDAR - 3ª Cobertura (2022-2025)` | the product is selected |
| 4 | the same panel | `Ver en mapa` | the page `LiDAR - 3ª Cobertura (2022-2025): 121 ficheros` |
| 5 | below the list of files | click `Descargar todos los ficheros con Open Web Start` and follow the CNIG instructions, link below | the files in the downloads folder |
| 6 | Finder | move the files to `bustantigo/data/lidar3_<date>/`, next to the thirteen earlier ones | all the sheets in one folder |

More than a hundred files are awkward to download one at a time. The button below the list passes the whole list to a small program that runs on our computer and performs the download by itself. This requires an account on the site and the Open Web Start program installed: without an account, CNIG allows no more than twenty files to be downloaded [4]. The set-up is described in detail, with illustrations, in the CNIG manual, so we do not repeat it here: `ManualDescargaAutomatica_ES.pdf` [4]. For us the download took about two hours.

The square touches 121 sheets. Study land is present on 102 of them; the other nineteen are covered by forest or lie at the edge of the square, where there is none of our land. You may also download all 121 sheets: the extra sheets do not affect the result and only lengthen the calculation. The thirteen sheets of the previous lesson are among the one hundred and two; there is no need to keep two identical files in the folder.

**Check.** In Finder we open the folder `data/lidar3_<date>/` and select all the `.LAZ` files: there are 102 of them, about 5.6 GB in total. Next to the sheet `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` lies its copy `PNOA_2024_AST_688-4802_H29_NPC01.copc.laz`, which QGIS created in the previous lesson. It is not a sheet. We move it to the folder `bustantigo/archive/`. Only the 102 `.LAZ` files should remain in the data folder: then in the third step we can select the whole contents of the folder. QGIS will create the copy again when it needs it.

**What we saw and what it means.** The sheets differ in size: the smallest takes up 29 MB, the largest more than 100 MB. More reflected pulses return from sheets with forest, so they contain more points.

### Step 2. We open the project and load two orthophotos

**What we do and why.** We prepare in advance everything the lesson will need. The rasters and polygons are already in the project. What is missing are two orthophotos, which we shall need in the thirteenth step: one is close in time to the second laser survey, the other to the third.

**Data**

- **PNOA 2020.** The 2020 orthophoto, the IGN WMS service "PNOA histórico", layer `PNOA2020` [3]. The second laser survey was flown between November 2020 and July 2021.
- **The orthophoto of the 2024 laser survey flight.** The same service, layer `OrtoExpeditaLIDAR2024` [3]. To judge by its name, it is a rapid orthophoto taken by a camera on the same flight as the laser survey of the third coverage.
- **Licence:** CC BY 4.0, attribution "PNOA CC-BY 4.0 scne.es".

We prepare the project:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open `bustantigo/project_qgis/bustantigo.qgz` | the project is open |
| 2 | menu `View` | `Hide All Layers` | the map is empty |
| 3 | `Layers` panel | find the layers `veg_height_2012`, `veg_height_2021`, `land_10km`, `burnt_land_10km`, `square_10km`, `effis_294223` | all six are in place |
| 4 | `Layers` panel | tick `square_10km` and `effis_294223`; right-click the `square_10km` layer → `Zoom to Layer(s)` | the square and the outline of the burn scar |

We load the orthophotos:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Layer` | `Add Layer` → `Add WMS/WMTS Layer…` | the window `Data Source Manager | WMS/WMTS` |
| 2 | list of connections | choose `IGN PNOA historico` → `Connect` | the table of layers has filled in |
| 3 | search field above the table | type `PNOA2020`; click the row whose `Name` column shows `PNOA2020` | the row is selected |
| 4 | bottom of the window | `Image Encoding`: `JPEG`; coordinate reference system – that of the project → `Add` | a new layer in the `Layers` panel |
| 5 | search field | delete, type `OrtoExpeditaLIDAR2024`; click the row with that `Name` → `Add` → `Close` | a second new layer |
| 6 | `Layers` panel | right-click the 2020 layer → `Rename Layer` → `ortho_2020`; the same for the 2024 layer → `ortho_2024` | two layers with short names |
| 7 | `Layers` panel | drag both layers to the very bottom of the list; untick both | the images lie under all the layers and are hidden for now |

**Check.** We tick the `ortho_2024` layer, type `688474,4801954` in the `Coordinate` field, press `Return` and set the scale to `1:5000`. The screen shows the slope near the centre of the burn scar, photographed before the fire. After the check we untick it.

**What we saw and what it means.** The WMS service delivers the image at the scale of the screen, as it did with the PNOA 2023 orthophoto. There is no need to download the orthophotos: we shall look at them, not take measurements from them.

### Step 3. We thin all the sheets in batch mode

**What we do and why.** We use the same tool, `Thin (by skipping points)`, with the same value `5`, but on all the sheets at once. We take the input files directly from the folder without loading them into the project.

First we create three folders for the results. In Finder, inside the folder `bustantigo/work/`, we create the folders `lidar3_thin`, `lidar3_crs` and `lidar3_hag`.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `thin`; double-click `Thin (by skipping points)` | the tool window |
| 2 | window, bottom left | click `Run as Batch Process…` | the window `Batch Processing - Thin (by skipping points)`: a table whose first row of columns holds the parameter names |
| 3 | the `Input layer` column, the `Autofill…` button below the column name | `Select Files…` → open the folder `bustantigo/data/lidar3_<date>/` | the file selection window |
| 4 | file selection window | select all the files: click the first, hold `Shift` and click the last → `Open` | the table has 102 rows, each with the path to one sheet |
| 5 | the `Number of points to skip` column, first row | delete `1`, type `5` | |
| 6 | the same column, the `Autofill…` button below its name | `Fill Down` | `5` in all rows |
| 7 | the `Thinned (by decimation)` column, first row, the `…` button | `Select File/Folder…` → folder `bustantigo/work/lidar3_thin/`, name `thin_`, a file type with the extension `.laz` → `Save` | the `Autofill settings` window |
| 8 | `Autofill settings` window, the `Autofill mode` list | choose `Fill with numbers` → `OK` | the column holds the names `thin_1.laz`, `thin_2.laz`, … `thin_102.laz` |
| 9 | bottom of the window, `Load layers on completion` | untick | the results are not loaded into the project |
| 10 | window | `Run` | QGIS executes the rows one after another; a progress bar at the bottom |
| 11 | window, when the bar has reached the end | `Close` | |

Three actions in this table need explanation.

The `Fill Down` command copies the value of the first row into all the others. This is how parameters that are the same for all the sheets are set.

The `Fill with numbers` mode gives the result files numbers in the order of the rows. The sheet name is not kept in the name of the result, but we do not need it: from here on all the sheets are combined into one virtual point cloud. The `Fill with parameter values` mode, which inserts the name of the input file, inserts the full path to the file for point clouds, and the result name becomes unusable. That is why we use numbers.

The `Load layers on completion` box must be unticked. Otherwise QGIS will load 102 layers into the project and start creating a display copy for each of them, which takes a long time.

While the batch is running, QGIS creates `.copc.laz` copies of the sheets next to them in the data folder. This is neither an error nor a result of the calculation: it is how the program prepares the sheets for reading. When the step is finished, the copies can be moved to the archive.

On running time. For us one sheet took about a minute and a half, all the sheets about two and a half hours. This is the longest step of the lesson: the sheets are large, and QGIS first prepares each of them for reading. If one of the rows ends with an error, QGIS moves on to the next row and at the end reports which row was not executed.

**Check.** In Finder the folder `work/lidar3_thin/` contains 102 files, from `thin_1.laz` to `thin_102.laz`. Their total size is about 1.1 GB, that is, five times less than the original 5.6 GB.

**What we saw and what it means.** One hundred and two runs were completed in two and a half hours without our involvement. The batch table can be saved to a file with the `Save` icon above the table and opened another time with the `Open` icon. The saved table serves as a record of exactly what was run.

### Step 4. We write the coordinate reference system in batch mode

**What we do and why.** In some of the CNIG sheets the coordinate reference system is written in the file, in others it is not; the sheet of the previous lesson did not have it. We write `EPSG:25829` into all the sheets without exception: for the sheets that already have it, this does no harm.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `assign projection`; under the point cloud heading double-click `Assign projection` | a window with the `Desired CRS` field |
| 2 | window, bottom left | `Run as Batch Process…` | a table |
| 3 | the `Input layer` column, the `Autofill…` button below the column name | `Select Files…` → folder `bustantigo/work/lidar3_thin/` → select all 102 files → `Open` | 102 rows |
| 4 | the `Desired CRS` column, first row, the system selector icon | search for `25829`, choose `ETRS89 / UTM zone 29N`, `EPSG:25829` → `OK` | `EPSG:25829` in the first row |
| 5 | the same column, the `Autofill…` button | `Fill Down` | the system in all rows |
| 6 | the `Output layer` column, first row, the `…` button | `Select File/Folder…` → folder `bustantigo/work/lidar3_crs/`, name `crs_`, type `.laz` → `Save` → `Fill with numbers` → `OK` | `crs_1.laz` … `crs_102.laz` |
| 7 | `Load layers on completion` | untick | |
| 8 | window | `Run`, wait for the end, `Close` | |

This step runs faster than the third, because the files are five times smaller.

**Check.** The folder `work/lidar3_crs/` contains 102 files. We check one of them with the `Point cloud information` tool: in the `Input layer` field, with the `…` button → `Select File…`, we choose `work/lidar3_crs/crs_1.laz` and click `Run`. In the `Results Viewer` panel the `crs` line shows `ETRS89 / UTM zone 29N (EPSG:25829)`.

**What we saw and what it means.** The same number in the folders `lidar3_thin` and `lidar3_crs` may refer to different sheets, because the file selection window sorts the names in its own way: `thin_1`, `thin_10`, `thin_100` and so on. This is not an error. All that matters is that each sheet has gone through the step exactly once and there are still 102 files.

### Step 5. We calculate height above ground in batch mode

**What we do and why.** This is the third and last batch run: the `Height above ground (using triangulation)` tool for each sheet. It replaces the height of a point above sea level with its height above the ground surface built from the points of the "ground" class.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `height above ground`; double-click `Height above ground (using triangulation)` | the tool window |
| 2 | window, bottom left | `Run as Batch Process…` | a table |
| 3 | the `Input layer` column, the `Autofill…` button below the column name | `Select Files…` → folder `bustantigo/work/lidar3_crs/` → select all 102 files → `Open` | 102 rows |
| 4 | the `Replace Z values with height above ground` column | the first row shows `Yes`; the `Autofill…` button → `Fill Down` | `Yes` in all rows |
| 5 | the `Number of ground neighbors for terrain construction` column | `10` in the first row; `Autofill…` → `Fill Down` | `10` in all rows |
| 6 | the `Height above ground` column, first row, the `…` button | `Select File/Folder…` → folder `bustantigo/work/lidar3_hag/`, name `hag_`, type `.laz` → `Save` → `Fill with numbers` → `OK` | `hag_1.laz` … `hag_102.laz` |
| 7 | `Load layers on completion` | untick | |
| 8 | window | `Run`, wait for the end, `Close` | |

The running time is about the same as in the fourth step, or slightly longer.

The height is calculated for each sheet separately. At the edge of a sheet the ground surface is built only from the points of that sheet, without the points of the neighbouring one. We record this limitation: in a strip a few metres wide along the sheet boundaries the height is determined less reliably.

**Check.** The folder `work/lidar3_hag/` contains 102 files, about 1.5 GB in total.

**What we saw and what it means.** In three batch runs all 102 sheets have gone through the same path that one sheet went through in three steps in the previous lesson.

### Step 6. We combine the sheets into a virtual point cloud

**What we do and why.** We combine the 102 files into one layer, a virtual point cloud (VPC). This is a small file that lists the sheets and their boundaries. In the previous lesson it held one sheet; with one hundred and two sheets its purpose becomes obvious: the next tool receives the whole area as a single layer.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `virtual point cloud`; double-click `Build virtual point cloud (VPC)` | the tool window |
| 2 | `Input layers`, the `…` button | in the layer selection window click `Add File(s)…` → folder `bustantigo/work/lidar3_hag/` → select all 102 files → `Open` → `OK` | `102 inputs selected` |
| 3 | four boxes: `Calculate boundary polygons`, `Calculate statistics`, `Build overview point cloud`, `Convert individual files to COPC format` | tick none of them | |
| 4 | `Virtual point cloud`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `hag_2024`, type `VPC files (*.vpc)` → `Save` | the path to `work/hag_2024.vpc` |
| 5 | window | `Run`, then `Close` | a new layer `hag_2024` in the `Layers` panel |

In the layer selection window, point clouds from the previous lesson may be ticked. These boxes must be unticked: only the 102 files from the `lidar3_hag` folder should be ticked in the list.

**Check.** Right-click the `hag_2024` layer → `Zoom to Layer(s)`: the layer covers the whole `square_10km` square and extends slightly beyond it.

**What we saw and what it means.** The file `hag_2024.vpc` takes up tens of kilobytes, because it contains only the list of sheets and their boundaries. The points themselves remain in the files of the `lidar3_hag` folder.

### Step 7. We count the points in the cells

**What we do and why.** We build the same three point-count rasters as in the previous lesson, but for the whole area. The tool divides the work into squares a kilometre across and processes them in parallel; that is why it needs the virtual point cloud.

We set the origin of the grid at the point with coordinates `683000`, `4796000`. It lies south-west of all our sheets, and both coordinates are divisible without remainder by both 1000 and 2.5. So the calculation squares will coincide with the sheets, and the grid lines with the lines of the rasters `veg_height_2012` and `veg_height_2021`.

In all three runs the following parameters are the same:

| Parameter | Value |
|---|---|
| `Input layer` | `hag_2024` |
| `Resolution of the density raster` | `2.5` |
| `Tile size for parallel runs` | `1000` |
| `X origin of a tile for parallel runs` | `683000` |
| `Y origin of a tile for parallel runs` | `4796000` |

What differs is the point selection condition and the name of the result:

| Raster | Condition in `Filter expression` |
|---|---|
| `n_veg_all` | `Classification >= 3 AND Classification <= 5` |
| `n_h05_all` | `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` |
| `n_h5_all` | `Classification >= 3 AND Classification <= 5 AND Z >= 5` |

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `density`; double-click `Point cloud density` | the tool window |
| 2 | the five parameters from the first table | fill them in; if some of the parameters are not visible, open `Advanced Parameters` | |
| 3 | `Filter expression` | type the condition for `n_veg_all` | |
| 4 | `Density`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `n_veg_all`, type `TIF files (*.tif)` → `Save` | |
| 5 | window | `Run`; do not close the window | the layer `n_veg_all` in the `Layers` panel |
| 6 | the same window, the `Parameters` tab | in `Filter expression` add ` AND Z >= 0.5` at the end; in `Density` change the name to `n_h05_all` → `Run` | the layer `n_h05_all` |
| 7 | the same window | in `Filter expression` replace `0.5` with `5`; name – `n_h5_all` → `Run`, then `Close` | the layer `n_h5_all` |

Each run takes a few minutes.

**Check of the grid.** Right-click the `n_veg_all` layer → `Properties…` → `Information`. `Pixel Size` is `2.5,-2.5`, `Width` is `4400`, `Height` is `4400`. In the `Extent` line all four numbers are whole kilometres: `683000, 4796000 : 694000, 4807000`. We recalculate: (694,000 − 683,000) / 2.5 = 4,400 cells across and (4,807,000 − 4,796,000) / 2.5 = 4,400 cells up.

**Check on cells.** We check the same two cells as in the previous lesson. The `Identify Features` tool, `Top Down` mode:

| Place | `n_veg_all` | `n_h05_all` | `n_h5_all` |
|---|---|---|---|
| `688668.75,4801603.75` | 3 | 1 | 0 |
| `688474,4801954`, centre of the burn scar | 2 | 0 | 0 |

In the previous lesson these cells held the values `4`, `1`, `0` and `2`, `0`, `0`. The numbers may differ by one or two, because thinning has kept different points. For us the first cell gave `3`, `1`, `0`: one vegetation point fewer, but the same class – shrub.

**What we saw and what it means.** The rasters look almost black, as in the previous lesson, so we read the values with the `Identify Features` tool rather than judging them from the image. Outside the sheets the cells have no values.

### Step 8. We calculate the class of the cells of the third survey

**What we do and why.** We apply the same expression as in the previous lesson: the class of a cell equals the number of counters whose value is greater than zero.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `raster calculator`; in the `Raster analysis` group double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button | tick `n_veg_all`, `n_h05_all`, `n_h5_all` → `OK` | `3 inputs selected` |
| 3 | `Expression` | type `("n_veg_all@1" > 0) + ("n_h05_all@1" > 0) + ("n_h5_all@1" > 0)` | |
| 4 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `class_2024`, type `TIF files (*.tif)` → `Save` | |
| 5 | window | `Run`, then `Close` | the layer `class_2024` |

We give the layer the same colours as in the previous lesson: right-click the `class_2024` layer → `Properties…` → `Symbology` → `Render type`: `Paletted/Unique values` → `Classify`; colours: `0` – grey, `1` – light yellow, `2` – orange, `3` – dark green → `OK`.

**Check.** We compare the result with the sheet of the previous lesson. We tick the layers `class_2024` and `veg_class_2024`, zoom in to the centre of the burn scar and alternately untick and tick the upper layer. The pattern coincides; individual cells differ.

Then we compare the numbers. We ran the `Raster layer unique values report` tool for the `veg_class_2024` layer in the previous lesson. Alongside are the values for the same sheet in the new raster:

| Class | Previous lesson, sheet 688-4802 | Today, the same sheet |
|---|---|---|
| 0 | 40,085 | 39,997 |
| 1 | 100,657 | 100,753 |
| 2 | 19,240 | 19,234 |
| 3 | 18 | 16 |

**What we saw and what it means.** Shrub occupies 19,240 cells of the sheet in the previous lesson and 19,234 cells today; in both cases this is 12.0% of the sheet. The numbers are close but not equal. This is a consequence of thinning not being reproduced exactly: the difference amounts to tenths of a per cent.

The map of the whole area is read in the same way as the map of one sheet, but now the overall picture is visible: dark green areas of forest along the edges of the square, orange strips of shrub, yellow areas of low vegetation, and grey areas where the laser detected nothing higher than 15 cm.

### Step 9. We calculate the classes of the first and second surveys

**What we do and why.** We bring the ready-made height rasters of the first and second surveys onto the same scale of classes, so that the three dates can be compared.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Raster calculator` | open it, as in step 8 | |
| 2 | `Input layers`, the `…` button | tick only `veg_height_2021` → `OK` | `1 inputs selected` |
| 3 | `Expression` | type `1 + ("veg_height_2021@1" >= 0.5) + ("veg_height_2021@1" >= 5)` | |
| 4 | `Calculated`, the `…` button | `Save to File…` → `bustantigo/work/`, name `class_2021`, type `TIF files (*.tif)` → `Save` | |
| 5 | window | `Run`; do not close the window | the layer `class_2021` |
| 6 | the same window, the `Parameters` tab | in `Input layers` replace the layer with `veg_height_2012`; in the expression replace `2021` with `2012` both times; file name – `class_2012` → `Run`, then `Close` | the layer `class_2012` |

We give both layers the same colours as the `class_2024` layer: `1` – light yellow, `2` – orange, `3` – dark green. The simplest way is to copy the style: right-click the `class_2024` layer → `Styles` → `Copy Style`; right-click the `class_2021` layer → `Styles` → `Paste Style`; the same for the `class_2012` layer.

**Check.** We take the point that we checked on the ready-made height rasters: `687410,4802490`. The height there was 2.075 m in 2012 and 3.225 m in 2020–2021. The `Identify Features` tool shows the value `2` in the `class_2012` layer and the value `2` in the `class_2021` layer. Near the centre of the burn scar, at the point `688474,4801954`, neither layer has a value (`no data`), just like the height rasters.

**What we saw and what it means.** We have three layers for three dates with a single scale and the same colours. We turn them on one at a time. The `class_2012` layer is almost empty on open land; this agrees with what we established from the ready-made height rasters. The `class_2021` and `class_2024` layers have a similar pattern. Comparing them from the image is premature: first we need a yardstick of comparison.

### Step 10. We separate out the unburnt land

**What we do and why.** From the study land we subtract everything that has burnt at least once and combine the remainder into one feature.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `difference`; in the `Vector overlay` group double-click `Difference` | the tool window |
| 2 | `Input layer` | choose `land_10km` | what we subtract from |
| 3 | `Overlay layer` | choose `burnt_land_10km` | what we subtract |
| 4 | `Difference` | leave `[Create temporary layer]` | an intermediate layer |
| 5 | window | `Run`, then `Close` | the temporary layer `Difference` |
| 6 | search field | type `dissolve`; in the `Vector geometry` group double-click `Dissolve` | the tool window |
| 7 | `Input layer` | choose `Difference` | |
| 8 | `Dissolve field(s)` | leave empty | everything merges into one feature |
| 9 | `Dissolved`, the `…` button | `Save to File…` → `bustantigo/work/`, name `unburnt_land_10km`, type `GPKG files (*.gpkg)` → `Save` | |
| 10 | window | `Run`, then `Close` | the layer `unburnt_land_10km` |
| 11 | `Layers` panel | right-click the temporary layer `Difference` → `Rename Layer` → `difference_tmp`; untick it | the temporary layer is hidden and labelled |

Combining into one feature is needed for the next step: the cell count gives one table row for each feature. With one feature there is one row, and no values have to be added up.

**Check.** The `Identify Features` tool, a click on any part of the `unburnt_land_10km` layer. In the `Identify Results` panel, in the `(Derived)` section, the `Area (Cartesian)` line shows about `11 758 000 m²`, that is, 1,175.8 ha. The result agrees with the subtraction of areas: 5,670.9 − 4,495.1 = 1,175.8.

**What we saw and what it means.** The unburnt land is not one piece but hundreds of pieces of different sizes, from large ones to narrow strips along the boundaries of fires. The largest piece lies in the west of the square. We shall return to it in the thirteenth step.

### Step 11. We calculate the shares of the classes on unburnt land

**What we do and why.** The `Zonal histogram` tool counts how many cells with each raster value lie inside a polygon. We run it three times, once for each date.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `zonal histogram`; in the `Raster analysis` group double-click `Zonal histogram` | the tool window |
| 2 | `Raster layer` | choose `class_2024` | |
| 3 | `Band number` | leave `Band 1` | |
| 4 | `Vector layer containing zones` | choose `unburnt_land_10km` | |
| 5 | `Output column prefix` | leave `HISTO_` | |
| 6 | `Output zones`, the `…` button | `Save to File…` → `bustantigo/work/`, name `unburnt_class_2024`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | window | `Run`; do not close the window | the layer `unburnt_class_2024` |
| 8 | the same window, the `Parameters` tab | `Raster layer` → `class_2021`; file name → `unburnt_class_2021` → `Run` | the layer `unburnt_class_2021` |
| 9 | the same window | `Raster layer` → `class_2012`; file name → `unburnt_class_2012` → `Run`, then `Close` | the layer `unburnt_class_2012` |
| 10 | `Layers` panel | right-click the `unburnt_class_2024` layer → `Open Attribute Table`; likewise for the other two | three tables of one row each |

In the attribute table, the columns `HISTO_0`, `HISTO_1`, `HISTO_2`, `HISTO_3` contain the number of cells of each class, and the `HISTO_NODATA` column the number of cells without a value. The 2012 and 2021 tables have no `HISTO_0` column: cells with no vegetation points have no value in these rasters and are counted in the `HISTO_NODATA` column.

We write down the values:

| Class | 2012 | 2020–21 | 2024 |
|---|---|---|---|
| no vegetation points | 1,694,771 | 731,848 | 449,746 |
| 1 – low vegetation | 16,102 | 769,215 | 894,404 |
| 2 – shrub | 152,820 | 355,132 | 477,039 |
| 3 – trees | 17,773 | 25,271 | 60,277 |
| total cells | 1,881,466 | 1,881,466 | 1,881,466 |

**Check.** The column total is the same for all three dates: 1,881,466 cells. The corresponding area is 1,881,466 × 6.25 m² = 1,175.9 ha. It agrees with the area of unburnt land, 1,175.8 ha, to within the cells on the boundary.

We convert the numbers of cells into shares: the number of cells of a class is divided by 1,881,466.

| Class | 2012 | 2020–21 | 2024 |
|---|---|---|---|
| no vegetation points | 90.1% | 38.9% | 23.9% |
| low vegetation | 0.9% | 40.9% | 47.5% |
| shrub | 8.1% | 18.9% | 25.4% |
| trees | 0.9% | 1.3% | 3.2% |

**What we saw and what it means.** The shares have been obtained for three dates on a single scale. Their analysis is the subject of the next step.

### Step 12. We obtain the limit of detectable change

**What we do and why.** We subtract the share of shrub in the second survey from the share of shrub in the third survey on land where there have been no fires.

| | 2020–21 | 2024 | Difference |
|---|---|---|---|
| shrub on unburnt land | 18.9% | 25.4% | +6.5 pp |

The abbreviation "pp" stands for percentage points: this is the name for the difference between two shares expressed as percentages.

**The limit of detectable change in the share of shrub between the second and third surveys is 6.5 percentage points.** The third survey, even thinned to one point per square metre, detects shrub on a larger share of the unburnt land than the second. The difference is large.

We turn to the first row of the table of shares. Cells with no vegetation points make up 38.9% in the second survey and 23.9% in the third. Consequently, the third survey still detects vegetation where the second detects nothing. Thinning has equalised the point density but not the surveys themselves. What part of these 6.5 pp is due to the instrument and the season, what part to the growth of shrub over three and a half years, and what part to human activity, cannot be established from our data.

From this follows a rule: a change in the share of shrub between the second and third surveys that does not exceed 6.5 pp is not regarded as a change.

Now the first survey. On the same unburnt land it detected shrub in 8.1% of the cells, and the second in 18.9%. The difference is 10.8 pp. It is greater than that between the second and third surveys, and the reason is visible in the first row of the table: according to the first survey, 90.1% of the unburnt land has no vegetation points. The decision taken on the basis of the ready-made height rasters is confirmed by a number: the first survey cannot be compared directly with the later ones.

We record the result in the file `bustantigo/log.txt` at once, before examining anything on the burn scars. The text of the entry is given in the fourteenth step.

### Step 13. We examine an unburnt piece on the orthophotos

**What we do and why.** The number has been obtained. Now we need to understand what it corresponds to on the ground. We take the largest unburnt piece and compare two orthophotos and two class rasters on it. We choose the piece by a rule, the largest by area, so that the choice does not depend on what has caught our attention on the map.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `multipart to singleparts`; double-click `Multipart to singleparts` | the tool window |
| 2 | `Input layer` | choose `unburnt_land_10km` | |
| 3 | `Single parts`, the `…` button | `Save to File…` → `bustantigo/work/`, name `unburnt_parts`, type `GPKG files (*.gpkg)` → `Save` → `Run` → `Close` | the layer `unburnt_parts`: each piece is a separate feature |
| 4 | `Layers` panel | click `unburnt_parts` to make the layer active | |
| 5 | menu `Edit` → `Select` | `Select Features by Expression…` | the expression window |
| 6 | expression field | type `$area = maximum($area)` → `Select Features` → `Close` | one feature is selected, in yellow |
| 7 | menu `View` | `Zoom to Selection` | the largest unburnt piece fills the screen |
| 8 | `Layers` panel | right-click the `unburnt_parts` layer → `Properties…` → `Symbology` → click `Simple Fill` → `Fill style`: `No Brush`; `Stroke color` – red; `Stroke width` – `0.6` → `OK` | only the outline of the pieces remains |

![Figure 1. Unburnt pieces on the orthophoto: red patches across the whole square, the largest piece in the west selected in yellow, in the middle the blue outline of the 2026 burn scar.](../../images/ch07-03-01-unburnt-land.jpg)

*Figure 1. The unburnt study land: the `unburnt_parts` layer before its style was changed, the largest piece selected in yellow. The blue outline is the 2026 burn scar. Screenshot by the author, QGIS. Ortofoto PNOA CC-BY 4.0 scne.es.*

We determine the area of the selected piece: the `Identify Features` tool, a click on the piece → the `(Derived)` section → the `Area (Cartesian)` line shows about `2 744 000 m²`. That is 274.4 ha, almost a quarter of all the unburnt land.

Then, under the outline of the piece, we turn on the layers in the following order:

| No. | What to turn on | What to look at |
|---|---|---|
| 1 | `ortho_2020`, then `ortho_2024`, several times back and forth | what has changed on the ground in four years |
| 2 | `ortho_2020` and `class_2021` on top of it; for `class_2021` set `Opacity` to `50 %` in the `Layer Styling` panel (the `F7` key) | whether the orange coincides with the dark patches of shrub on the image |
| 3 | `ortho_2024` and `class_2024` on top, also at `50 %` | the same for the third survey |

We zoom in to the point `685450,4800650` and set the scale to `1:5000`.

**What we saw and what it means.** The largest unburnt piece is a ridge with wind turbines: roads have been built here, platforms laid out for the turbines, and a substation constructed. Both orthophotos show short grass and sparse dark patches of shrub along the streams.

At the southern edge, already on a neighbouring unburnt piece, near the point `685450,4800650`, a light rectangle with straight edges, roughly 280 × 280 m, appeared between 2020 and 2024. On the 2020 orthophoto this place shows dark greenery; on the 2024 orthophoto, a light mown surface. There was no fire here: the vegetation was removed by machinery.

The class rasters reflect this change. Inside the rectangle the `class_2021` layer has noticeably more yellow and orange cells than the `class_2024` layer, where almost all the cells are grey, that is, the laser detected nothing higher than 15 cm.

This confirms the warning recorded in the plan: unburnt land does not remain unchanged. Such clearings are included in our limit and reduce the share of shrub in it.

On the 2024 orthophoto the shadows are long and point east, so the image was taken in the evening. The shadows of the wind turbines reach a hundred metres. Shadows do not affect the laser survey, because the laser itself is the source of the radiation. But on an orthophoto a shadow is easily mistaken for dark shrub.

### Step 14. We record the result in the log and save the project

**What we do and why.** We record the result of the lesson in the project log before examining the classes on the burn scars. The entry records with which tools and parameters the rasters were obtained and what value of the limit was found.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | text editor | open `bustantigo/log.txt` | the project log |
| 2 | end of the file | add the block below; replace `<date>` and `...` with your own dates and numbers | a new entry |
| 3 | editor | save the file | |
| 4 | QGIS, menu `Project` | `Save` | the project is saved |

```
## Vegetation classes at three laser dates and the limit of detectable change — <date>
- third coverage: 102 sheets with study land, data/lidar3_<date>/ (list in research/data-register.md)
- batch, files read from the folder: Thin (by skipping points), every 5th point: work/lidar3_thin/thin_1..102.laz; Assign projection EPSG:25829: work/lidar3_crs/crs_1..102.laz; Height above ground (using triangulation), Z replaced: work/lidar3_hag/hag_1..102.laz
- Build virtual point cloud: work/hag_2024.vpc
- Point cloud density, 2.5 m, tile 1000 m, origin 683000 / 4796000, classes 3-5: work/n_veg_all.tif; with Z >= 0.5: work/n_h05_all.tif; with Z >= 5: work/n_h5_all.tif
- class 2024 = (n_veg > 0) + (n_h05 > 0) + (n_h5 > 0): work/class_2024.tif; class 2012, 2021 = 1 + (h >= 0.5) + (h >= 5): work/class_2012.tif, work/class_2021.tif
- unburnt land = land_10km minus burnt_land_10km, dissolved: work/unburnt_land_10km.gpkg, 1175.8 ha
- Zonal histogram on unburnt land, cells (none / low / shrub / trees): 2012 ...; 2020-21 ...; 2024 ...
- shrub share on unburnt land: 2012 ... %, 2020-21 ... %, 2024 ... %
- limit of detectable change of the shrub share, second against thinned third coverage: ... percentage points
- seen on orthophotos 2020 and 2024: the largest unburnt piece (274.4 ha) is a ridge with wind turbines, short grass on both dates; on the neighbouring unburnt piece, near 685450, 4800650, vegetation was cleared by machine between the two dates
- written before any class on burnt land is read
```

## What we got and what it means

Shares of the classes on the 1,175.8 ha of unburnt study land, from three surveys on a single scale:

| Class | 2012 | 2020–21 | 2024, thinned |
|---|---|---|---|
| no vegetation points | 90.1% | 38.9% | 23.9% |
| low vegetation, below 0.5 m | 0.9% | 40.9% | 47.5% |
| shrub, 0.5–5 m | 8.1% | 18.9% | 25.4% |
| trees, from 5 m | 0.9% | 1.3% | 3.2% |

**The limit of detectable change in the share of shrub between the second and third surveys is 6.5 percentage points.** Where there have been no fires, the third survey shows 6.5 pp more shrub than the second. A smaller difference on a burn scar cannot be distinguished from the difference between the surveys themselves.

**Thinning has not equalised the surveys.** We expected that at the same density, one point per square metre, the two surveys would give a similar picture. This did not happen: the third survey detects vegetation on 76.1% of the unburnt land, the second on 61.1%. We have not separated the causes of the difference: it includes the instrument, the season, the growth of vegetation and human activity.

**The first survey is unsuitable for comparison.** Between the first and second surveys the share of shrub on the same unburnt land differs by 10.8 pp, and according to the first survey nine tenths of this land has no vegetation points.

**Unburnt land changes even without fires.** Next to the largest unburnt piece, vegetation was removed by machinery between 2020 and 2024.

**What this gives the study.** We have class maps on three dates for the whole area and a number that shows how far a comparison of dates can be trusted. The study plan sets a tolerance of 10 pp for the conclusion "shrub has come back". The limit of 6.5 pp is smaller than the tolerance but comparable to it in size. Consequently, a "before and after" comparison between the second and third surveys will reliably show only large changes. A comparison of burnt and unburnt patches within one survey does not depend on this limit: it involves one instrument and one flight. The main answer of the study will be based on that comparison.

**Limitations.**

- The limit was measured over the unburnt land as a whole. It contains at once the difference between the instruments, the growth of vegetation over three and a half years, and clearings. We cannot separate these components.
- Unburnt land differs from burnt land in its slopes and use. The limit characterises the comparability of two surveys and is not a model of the state of the land without fires for each slope. Such a model, taking aspect and slope into account, is established when we answer the questions of the study.
- Thinning is not reproduced exactly down to the cell: the results of two runs differ by tenths of a per cent. This is much smaller than the limit.
- Height above ground was calculated for each sheet separately, so near the sheet boundaries it is determined less reliably.
- The point classes of the third survey are provisional (NPC01).
- Only one unburnt piece out of many was examined on the orthophotos.
- The flight day of the third survey has been established exactly for only one sheet: 22 July 2024. The survey over the whole area took more than one day. The flight days of the sheets are entered in the data register before the number of years since the fire is calculated for the answers.

## Three questions

1. Why is the limit measured on unburnt land and not on all the study land?

   :::{dropdown} Answer
   On a burn scar the difference between dates is exactly what we want to find out. If the difference between the surveys were measured there too, it could not be separated from the effect of the fire. Unburnt land answers a different question: what "change" two surveys will show where there has been no fire.
   :::

2. On one of the burnt patches the share of shrub changed between 2021 and 2024 by less than the limit. What conclusion do we draw?

   :::{dropdown} Answer
   That no change has been detected. We do not claim that the shrub has not changed; we claim that the two surveys do not allow this change to be distinguished from their own difference.
   :::

3. Why is the `Load layers on completion` box unticked in batch processing?

   :::{dropdown} Answer
   We need the results as files for the next step, not as layers on the map. If 102 point clouds were loaded into the project, QGIS would start creating a display copy for each of them, and the work would come to a halt for a long time.
   :::

## Why we can trust it

- **The method was checked on one sheet** before batch processing: this was done in the previous lesson.
- **Batch processing was checked by counting files:** 102 files at the input and 102 files after each step.
- **The grid was checked from the raster properties:** the raster boundaries are whole kilometres, the cell is 2.5 m, the grid lines coincide with the rasters of the first two surveys.
- **One sheet was compared with the previous lesson:** the difference amounts to tenths of a per cent, and its cause is known.
- **The area of unburnt land was obtained in two ways,** by subtracting areas and by counting cells, and the results agreed.
- **The limit was recorded before the answers:** we did not examine burnt land in this lesson.
- **The piece for inspection was chosen by a rule,** the largest by area, before we looked at it.
- **What has not been checked.** How accurate the NPC01 point classes are; what has changed on the other unburnt pieces; the flight days of the third survey for all the sheets.

## Worth knowing

On the 2024 orthophoto the wind turbines cast shadows more than a hundred metres long. The time of the image can be estimated from the shadow without consulting the metadata. The shadow points east, so the Sun was in the west and the image was taken in the evening. The shadow is several times longer than the tower, so the Sun stood low above the horizon.

## Programmer's tips

- **First one file, then a hundred.** Batch mode repeats a checked operation. An error in a parameter that went unnoticed on one file will be repeated one hundred and two times in the batch.
- **The batch table serves as a record.** The saved table file shows exactly what was run, even a month later, when the details have been forgotten.
- **Parallel execution does not guarantee order.** A program working in several threads is faster, but the order of its results may change from run to run. Anything that depends on the order must be checked by running it again.
- **Intermediate results are kept in separate folders.** The hundred files of each step lie in their own folder, and a step that is no longer needed can be moved to the archive as a whole.
- **One feature gives one row.** Before counting by zone, the polygons are combined, and hundreds of rows do not have to be added up.

## New terms

| Term | Meaning |
|---|---|
| batch processing | running one tool on many files according to a table filled in beforehand |
| `Fill Down` | a command that copies the value of the first row of the batch table into all the other rows |
| thread | one of the parts of a program that run at the same time |
| virtual point cloud (VPC) | a file listing the sheets of a point cloud and their boundaries; it allows the sheets to be handled as one layer |
| limit of detectable change | the difference between two surveys where no change is expected; a smaller difference cannot be distinguished from the difference between the surveys |
| percentage point (pp) | the difference between two shares expressed as percentages: 15% − 12% = 3 pp |
| `Zonal histogram` | a tool that counts the number of cells of each raster value inside a polygon |
| unburnt land | study land on which, according to our fire calendar, there have been no fires since 1985 |

## Possible mistakes

- **The batch table has more than 102 rows.** `.copc.laz` copies were left in the folder of sheets and got into the selection. Click the extra row on the left and press the `Remove row(s)` icon above the table. If the batch has already run, remove the extra result from the `lidar3_thin` folder: it should contain 102 files.
- **Empty rows remain in the table.** Select them and delete them with the `Remove row(s)` icon.
- **The result names are long paths with slashes.** The `Fill with parameter values` mode was chosen in the `Autofill settings` window. Choose the name again in the `Fill with numbers` mode.
- **The batch runs for a very long time, and dozens of layers appear in the `Layers` panel.** The `Load layers on completion` box was not unticked. Wait for it to finish, then gather the layers into a group and hide it; the result files are usable.
- **One of the batch rows ended with an error.** At the end QGIS reports the row number. Run the tool in the ordinary way for that one file and give it the same result name.
- **The boundaries of the point-count raster do not fall on whole kilometres.** A layer other than `hag_2024` was chosen in the `Input layer` field, or the `X origin` and `Y origin` fields were not filled in.
- **The `Zonal histogram` table has more columns than expected.** The class raster was calculated with a different expression. Check the expression of the eighth or ninth step.
- **The area of unburnt land differs from 1,175.8 ha.** In the tenth step `Input layer` and `Overlay layer` were swapped.

## Exercise

In the thirteenth step the largest unburnt piece was selected. Calculate the shares of the classes for 2020–2021 and 2024 for it alone: in the `Zonal histogram` window, in the `Vector layer containing zones` field, choose `unburnt_parts` and tick `Selected features only`; leave the result as a temporary layer. Did the shrub increase or decrease on this piece, and does this agree with what you saw on the orthophotos?

:::{dropdown} Answer
On the largest piece, 274.4 ha (439,008 cells), shrub occupied 5.7% in 2020–2021 (24,939 cells) and 8.9% in 2024 (39,044 cells). Its share grew by 3.2 pp, that is, less than over all the unburnt land. This agrees with the orthophotos: on the ridge with wind turbines, roads and short grass there is little shrub on both dates. The clearing we saw lies on the neighbouring piece and is not included in this count.
:::

## What we can do now

- Run a tool in batch mode on a hundred files and check that all of them have been processed.
- Combine a hundred sheets of a point cloud into one layer.
- Bring three surveys onto a single scale of classes.
- Calculate the shares of classes inside a polygon.
- Measure the limit of detectable change and record it before the answers are obtained.
- Compare the number obtained with orthophotos of two dates.

## What we saved

| File | Where |
|---|---|
| 102 point cloud sheets of the third survey | `bustantigo/data/lidar3_<date>/` |
| `square_10km_wgs84.geojson` – the outline of the square in degrees | `bustantigo/work/` |
| `thin_1…102.laz`, `crs_1…102.laz`, `hag_1…102.laz` – working sheets | `bustantigo/work/lidar3_thin/`, `lidar3_crs/`, `lidar3_hag/` |
| `hag_2024.vpc` – the virtual point cloud | `bustantigo/work/` |
| `n_veg_all.tif`, `n_h05_all.tif`, `n_h5_all.tif` – point-count rasters | `bustantigo/work/` |
| `class_2012.tif`, `class_2021.tif`, `class_2024.tif` – classes on three dates | `bustantigo/work/` |
| `unburnt_land_10km.gpkg`, `unburnt_parts.gpkg` – unburnt land | `bustantigo/work/` |
| `unburnt_class_2012.gpkg`, `unburnt_class_2021.gpkg`, `unburnt_class_2024.gpkg` – cell counts | `bustantigo/work/` |
| the project with all the layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the lesson entry | `bustantigo/log.txt` |

Once the result has been checked, the `lidar3_thin` and `lidar3_crs` folders can be moved to the archive: from here on only the sheets in the `lidar3_hag` folder are needed.

## Sources

1. Project repository: study plan, `research/analysis-plan.md`, section 8.3 and the table of checks (comparability of laser surveys).
2. Project repository: data register, `research/data-register.md`, section on the third laser survey – 102 sheets, sizes and checksums.
3. Instituto Geográfico Nacional. WMS service "PNOA histórico", layers `PNOA2020` and `OrtoExpeditaLIDAR2024`: <https://www.ign.es/wms/pnoa-historico> – checked over the study area on 28 December 2026.
4. Centro Nacional de Información Geográfica. Centro de Descargas: manual for automatic download, <https://centrodedescargas.cnig.es/CentroDescargas/txtInfoDesc/ManualDescargaAutomatica_ES.pdf> ; questions and answers (registration is required from the twenty-first file onwards), <https://centrodedescargas.cnig.es/CentroDescargas/faqs> – accessed 28 December 2026.
