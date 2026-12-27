---
title: "2.1 Raster and terrain model"
---

> **Research route.** Stage 2 of 8 – the terrain. The place and the question are described. Today we meet the raster through the terrain model and download its sheets. All the images that follow are rasters too, and we need the terrain to compare like slopes with like.

## Where we are

So far we have worked only with outlines: the burn scar of 6 April 2026 with an area of 700.18 ha, the concejo boundaries, the units of the forest map, the outlines of past EFFIS fires. An outline tells us where things are, but nothing about the land itself: how high it is, how steep, and which way it faces. Without that the study cannot go further. In the plan we wrote down and registered before any calculations, places on the slope are compared only within the same aspect and slope classes, and the elevation is recorded for every cell of the study area. All these numbers are calculated from the heights of the ground. Heights do not come as an outline but as a grid of numbers – a raster. The question of the lesson: what is a raster, and which elevation model does our slope need?

## What we will have at the end

- Four sheets of the MDT02 elevation model in the folder `data/mdt02_<date>/`, open in the project under the burn scar.
- An understanding of a raster as a grid of measurements: cell, value, origin, cell size, coordinate reference system, NoData.
- The ability to choose an elevation model for the task and to find all the sheets needed in the CNIG catalogue using our own outline.

## Research

**Why the project needs this.** A slope turned towards the sun is brighter in an image than the same slope in shade. A steep slope loses soil faster than a gentle one. And people do not burn just anywhere, but on particular slopes. So everything we compare – burnt and unburnt, burnt once and burnt many times – we compare on similar terrain. For this we need three numbers at every point: elevation, steepness, and the direction the slope faces. Steepness and direction are calculated from heights. So today we need the heights of the ground over the whole slope.

**What is known.** A raster is a grid of identical square cells, and each cell holds one number that describes its own small piece of land [GI]. So that a GIS can put the grid in the right place, the coordinates of the top left corner and the size of a cell are stored together with the numbers [GI]. If the cells hold height above sea level, the raster is called an elevation model.

In Spain, elevation models are made by the Instituto Geográfico Nacional from the airborne laser survey PNOA-LiDAR. The laser is reflected by everything it meets – tree crowns, roofs, the ground – and the points are then divided into classes. From the points of the "ground" class, a model of the bare ground is built: the MDT (modelo digital del terreno). From the ground together with vegetation and buildings, a surface model is built: the MDS (modelo digital de superficies) [2]. The country has been surveyed by laser three times: the first coverage in 2008–2015, the second in 2015–2021, the third in 2022–2025 [2].

![A cross-section of a slope: laser pulses, shrubs and trees. The surface model (MDS) runs over the tops of everything standing on the ground; the ground model (MDT) runs along the ground itself, through the points of the "ground" class. Not to scale.](../../images/ch02-01-dtm-dsm.svg)

**The options.**

1. **MDT02, second coverage.** A ground model with a 2 m grid from the 2015–2021 laser survey [1].
2. **MDT50 cm, third coverage.** A ground model with a 0.5 m grid from the 2022–2025 survey [2]. For our slope, as of 8 December 2026, the catalogue has not a single file [3].
3. **MDT05, first coverage.** A 5 m grid, from the 2008–2015 survey [2].
4. **Copernicus DEM GLO-30.** An open model of the whole world with a 30 m grid, from radar imaging from space. But it is a surface model: it includes trees and buildings [4].

CNIG also has a ready-made slope map, MDP02 [2]. There is no ready-made aspect map, and we want to calculate slope and aspect in the same way and understand how they are calculated. So we take the heights.

**Our choice and why.** MDT02, second coverage. We need the steepness of the ground: water flows over it and light falls on it. So a ground model, not a surface model, and Copernicus DEM is ruled out. A 2 m grid is ample for our measurements: a 20 m satellite image pixel is 100 cells of 2 m, and the smallest fire patch, 5 hectares, is 12,500 cells. A 0.5 m grid would give 16 times more data with no benefit for slope classes, and for our slope it does not exist yet anyway. The first coverage is both coarser and older. We named this model in the research plan before any calculations [5]; today we have checked that the choice still holds: nothing more recent has been released for our slope.

Each MDT02 sheet comes in two versions: in the UTM projection of its own zone, where the grid is in metres, and in WGS84 geographic coordinates, where the grid is in degrees [1]. Steepness is the change in height divided by the distance. In metres this division makes sense; metres divided by degrees do not. We take the UTM version, zone 29, where our slope lies.

**How to find the sheets.** CNIG distributes the model in pieces – by the sheets of the MTN25 map [1]. The catalogue can search for a sheet by number, by municipality, by point and by a file with an outline [3]. Our burn scar lies on the corner where four sheets meet: a search by point would find one of them, a search by municipality would also return all the unnecessary sheets of the two concejos. So we will query the catalogue with our own outline: it will return all the sheets the burn scar touches, and only those. This method works for any site.

![Four MDT02 sheets and the 2026 burn scar in real coordinates: the burn scar lies where sheets 0026-3, 0026-4, 0050-1 and 0050-2 meet; neighbouring sheets overlap slightly. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-01-sheets-burn.svg)

**What could mislead us, and how we will notice.**

- **The wrong model.** A surface model instead of a ground model would give the steepness of the tree crowns. Check: the file name contains `MDT02`.
- **The wrong version.** A grid in degrees. Check: the file name contains `ETRS89-HU29`.
- **Not all the sheets.** Then part of the burn scar would have no heights. Check: in QGIS the whole burn scar lies on the sheets.
- **The file did not download in full.** Check: the file size in bytes matches the size in the catalogue.
- **The limit of the data.** The laser flew over our slope in 2020. Under dense shrubs fewer laser pulses reach the ground, and the ground in the model is less reliable there. The shape of a slope hardly changes in a few years, so the 2020 model is good enough for slope and aspect even after the fires of 2022–2026. This is an assumption, and we will name it in the conclusions.

## How to do it

### Step 1. A raster on paper: a small piece of our slope

**Why.** Before opening the files, we look at what is in them. We take a real piece of the MDT02 model from the middle of the burn scar – 4 by 4 cells – and read it by hand.

**Data**

- MDT02 sheet 0026-4, second coverage, 2020 data [1].
- Coordinate reference system: ETRS89 / UTM zone 29N, coordinates in metres. Cell size: 2 m.
- Top left corner of the piece: x = 688471, y = 4801957.
- Values: heights of the ground in metres above sea level, rounded to the centimetre.

| | column 1 | column 2 | column 3 | column 4 |
|---|---|---|---|---|
| row 1 | 844.19 | 844.98 | 845.54 | 846.21 |
| row 2 | 843.44 | 844.32 | 845.01 | 845.61 |
| row 3 | 842.90 | 843.70 | 844.43 | 845.17 |
| row 4 | 842.30 | 843.20 | 843.84 | 844.63 |

![The same table as a grid: the origin is the top left corner (x0, y0), the cell size is 2 m, columns run east, rows run south; the blue dot is the centre of the cell in row 2, column 1. The higher the ground, the lighter the cell. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-01-raster-grid.svg)

We read the table piece by piece.

- **Cell** – a 2 × 2 m square on the ground. One number describes the whole square: the height of the ground, calculated from the laser points of the "ground" class around it [1].
- **Value** – the height in metres. The table has centimetres, but that is not the accuracy of the measurement; it is how the numbers are stored in the file.
- **Origin** – the top left corner. Rows run down, that is, south; columns run right, to the east. So the centre of the cell in row `r` and column `c` is:

  ```
  x = 688471 + 2 * (c - 1) + 1
  y = 4801957 - 2 * (r - 1) - 1
  ```

  Here `2` is the cell size in metres, and `+ 1` and `- 1` are half a cell: from the corner of the cell to its centre. For example, row 2, column 1: x = 688471 + 0 + 1 = 688472, y = 4801957 − 2 − 1 = 4801954. The height there is 843.44 m.
- **Coordinate reference system** – what these x and y are written in. Without it the numbers 688471 and 4801957 mean nothing. With it they are metres in zone 29 of the UTM projection – the same zone as our project.
- **NoData** – a special number put in a cell where there is no measurement. In MDT02 it is −32767. Our four sheets have no such cells: every cell has a height.

Now we look at the table with a surveyor's eye. To the right, to the east, the height rises by 0.6–0.9 m from cell to cell. Upwards, to the north, by 0.4–0.8 m. The ground rises to the north-east, so the slope here faces south-west. How steep it is we will calculate from these same numbers when we get to slope and aspect.

**Check.** We calculate the centre of the cell in row 4, column 4 ourselves and find its height in the table. The answer is in the first exercise at the end of the lesson.

An elevation model file is the same kind of table, only large. Sheet 0026-4 has 4,875 rows and 6,937 columns: almost 34 million heights. The file comes with its metadata – origin, cell size, coordinate reference system, NoData code. We will read the metadata when we assemble the sheets into one working layer.

### Step 2. We prepare the outline for the search

**Why.** The CNIG catalogue accepts a search outline only in WGS 84 geographic coordinates (`EPSG:4326`) and only as a zipped Shapefile, KML, GPX or GeoJSON [3]. Our burn scar is stored in GeoPackage and in UTM metres. We save a copy of it in the required form.

GeoJSON is a simple text format for outlines: the coordinates are written straight into the file as numbers. It is the most convenient format for exchange with websites.

**Data**

- The layer `effis_294223` – the burn scar of 6 April 2026, `work/effis_294223.gpkg`, system `EPSG:32629`.

1. In the `Layers` panel, right-click the layer `effis_294223` → `Export` → `Save Features As…`
2. `Format`: we choose `GeoJSON` in the list.
3. `File name`: we click `…`, choose the folder `bustantigo/work/`, type the name `effis_294223_wgs84` and click `Save`. QGIS adds the `.geojson` extension itself.
4. `CRS`: we click the CRS selector icon to the right of the field and find `EPSG:4326 - WGS 84`. We click `OK` in the CRS selector window.
5. We leave the other fields alone. The `Add saved file to map` box at the bottom of the window is ticked – we leave it so. `OK`.

![The Save Vector Layer as window: format GeoJSON, file work/effis_294223_wgs84.geojson, system EPSG:4326 - WGS 84](../../images/ch02-01-save-geojson.jpg)

**Check.** The layer `effis_294223_wgs84` has appeared in the `Layers` panel, and it lies exactly on the burn scar. Right-click it → `Properties…` → `Information` tab: the `Coordinate Reference System (CRS)` section says `EPSG:4326 - WGS 84`, and the `Feature count` line `1`. We close the window. This layer is no longer needed in the project: right-click → `Remove Layer…`. The file stays in `work/`.

### Step 3. We query the CNIG catalogue with our outline

**Why.** To find all the MDT02 sheets the burn scar touches.

**Data**

- Centro de Descargas CNIG, map search: <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> [3].
- Search file: `work/effis_294223_wgs84.geojson`.

1. We open the address in a browser. On the left is the `Ámbito geográfico` panel: a search field, and below it a row of icons.
2. We hover the mouse over the icons one by one: each shows a tooltip. We click the icon with the tooltip `Cargar fichero`. The `Carga un fichero` block appears in the panel.
3. We click `Examinar` and choose the file `bustantigo/work/effis_294223_wgs84.geojson`. Its name appears next to the button.
4. Below, in the `Producto` list, we choose `MDT02 - 2ª cobertura`. The list is long; the elevation models are in the middle, after the `LiDAR` lines.
5. We click `Ver en mapa`.

![The Centro de Descargas website: the Carga un fichero block with the uploaded file effis_294223_wgs84.geojson and the product MDT02 - 2ª cobertura selected](../../images/ch02-01-cnig-upload.jpg)

The site shows a list: `MDT02 - 2ª cobertura : 8 ficheros`.

| Nombre | Fecha | MB |
|---|---|---|
| `MDT02-ETRS89-HU29-0026-3-COB2.TIF` | 2020 | 141.01 |
| `MDT02-ETRS89-HU29-0026-4-COB2.TIF` | 2020 | 140.31 |
| `MDT02-ETRS89-HU29-0050-1-COB2.TIF` | 2020 | 139.12 |
| `MDT02-ETRS89-HU29-0050-2-COB2.TIF` | 2020 | 133.71 |
| `MDT02-WGS84-0026-3-COB2.TIF` | 2020 | 154.83 |
| `MDT02-WGS84-0026-4-COB2.TIF` | 2020 | 153.69 |
| `MDT02-WGS84-0050-1-COB2.TIF` | 2020 | 152.77 |
| `MDT02-WGS84-0050-2-COB2.TIF` | 2020 | 147.24 |

![The catalogue's answer: eight MDT02 files – four sheets in two versions, ETRS89-HU29 and WGS84, all dated 2020](../../images/ch02-01-cnig-results.jpg)

We read the file name part by part: `MDT02` – a ground model with a 2 m grid; `ETRS89-HU29` – the version in the UTM projection, zone 29, or `WGS84` – the version in degrees; `0026-3` – the sheet number: sheet 26 of the MTN50 map (four times the size of an MTN25 sheet) and its quarter, an MTN25 sheet; `COB2` – second coverage. The quarters are numbered like lines of text: 1 – north-west, 2 – north-east, 3 – south-west, 4 – south-east. Our burn scar lies where the southern quarters of sheet 26 meet the northern quarters of sheet 50. The `Fecha` column is the year of the sheet's data: 2020.

**Check.** The list has eight files: four sheets, each in two versions.

### Step 4. We download the four sheets in metres

**Why.** To take the four `ETRS89-HU29` versions out of the eight files and put them in the project so that a year from now it is clear what they are and when they were downloaded.

**Data**

- Licence: the terms of Orden FOM/2807/2015, compatible with CC BY 4.0. On maps and tables made from these data we write: "Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es" [1].

1. In the row `MDT02-ETRS89-HU29-0026-3-COB2.TIF`, in the `Descarga` column, we click the down arrow (tooltip `Descargar`). The browser starts downloading a file of about 141 MB into the downloads folder.
2. In the row `MDT02-ETRS89-HU29-0026-4-COB2.TIF`, in the `Descarga` column, we click the `Descargar` arrow.
3. In the row `MDT02-ETRS89-HU29-0050-1-COB2.TIF`, in the `Descarga` column, we click the `Descargar` arrow.
4. In the row `MDT02-ETRS89-HU29-0050-2-COB2.TIF`, in the `Descarga` column, we click the `Descargar` arrow.
5. We wait until the browser has downloaded all four files. If the browser asks where to save a file, we choose the folder from the next item straight away.
6. In the folder `bustantigo/data/` we create the folder `mdt02_<date>` with today's date, for example `mdt02_2026-12-08`. The date in the name tells us which version of the product we worked with.
7. We move the four files from the downloads folder to `bustantigo/data/mdt02_<date>/`: on macOS, drag them in Finder from `Downloads`. Windows: in File Explorer, select the files in `Downloads`, `Ctrl+X`, open the new folder, `Ctrl+V`. Linux: the same in the file manager.

We do not need the basket buttons (`Añadir a la cesta`): the basket downloads files with a separate Java program, which is convenient for a hundred sheets, not for four.

In the catalogue list the extension is written in capitals, `.TIF`. On our disk the files arrived as `.tif`. The case of the extension changes nothing: it is the same format.

**Check.** The folder `data/mdt02_<date>/` holds four files, all with `ETRS89-HU29` in the name.

### Step 5. We check that the files are complete

**Why.** An interrupted download often looks like a normal file, only shorter. We compare the size of each file with the catalogue.

**Data**

- The sizes in the CNIG catalogue (step 3).
- The catalogue counts a megabyte as 1,048,576 bytes. So `MB = bytes / 1048576`.

1. We find the exact size of the file in bytes. macOS: select the file in Finder → menu `File` → `Get Info` (`Cmd+I`); the `Size` line gives bytes. Windows: right-click the file → `Properties`; in the `Size` line, the number in brackets, in bytes. Linux: right-click → `Properties`.
2. We divide by 1,048,576 and compare with the catalogue.

| Sheet | Bytes | Bytes / 1,048,576 | In the catalogue, MB |
|---|---|---|---|
| 0026-3 | 147,858,865 | 141.01 | 141.01 |
| 0026-4 | 147,125,178 | 140.31 | 140.31 |
| 0050-1 | 145,873,278 | 139.12 | 139.12 |
| 0050-2 | 140,209,396 | 133.71 | 133.71 |

**Check.** All four numbers match the catalogue. For sheet 0026-3, Finder on macOS also shows `147.9 MB`: it counts a megabyte as a million bytes. It is the same number of bytes, only in a different unit.

### Step 6. We open the sheets in QGIS

**Why.** To see that the sheets lie in the right place and cover the whole burn scar, and to read the height in a cell, this time in the program.

**Data**

- The four files `data/mdt02_<date>/MDT02-ETRS89-HU29-*-COB2.tif`.

1. Menu `Layer` → `Add Layer` → `Add Raster Layer…` With keys: macOS – `Cmd+Shift+R`; Windows and Linux – `Ctrl+Shift+R`. The `Data Source Manager` window opens on the `Raster` tab.
2. `Source Type`: `File` is ticked. We leave it.
3. In the `Raster dataset(s)` field we click `…`, open the folder `bustantigo/data/mdt02_<date>/` and select all four files: macOS – `Cmd+A`; Windows and Linux – `Ctrl+A`. We click `Open`.
4. We click `Add`, then `Close`.

Four layers named after the files have appeared in the `Layers` panel, for example `MDT02-ETRS89-HU29-0026-4-COB2`. Each is drawn in shades of grey: the higher the ground, the lighter. We drag the layer `effis_294223` to the very top of the `Layers` panel so that the burn scar outline is visible over the sheets.

The sheets will come out in different shades, and the joins between them will be visible. This is not an error in the data: QGIS stretches each sheet's grey scale over the heights of that same sheet. Colour is only display. The data are the numbers in the cells.

Now we read a number. We switch on the `Identify Features` tool – the button with an arrow and the letter "i" on the top toolbar. At the bottom of the `Identify Results` panel, in the `Mode` list, we choose `Top Down`: this way the panel shows all the layers under the click, from top to bottom. We bring the map to a point in the eastern half of the burn scar: at the bottom of the window, in the `Coordinate` field, we delete what is there, type `688790,4801894` and press Enter. Next to it, in the `Scale` field, we type `1:2000` and press Enter again. The scale matters: at this scale a 2 × 2 m cell is larger than a point on the screen, and QGIS reads the number from the grid itself. If the map is shown small, QGIS takes the number from a reduced copy of the sheet that it keeps for fast drawing, and the height comes out slightly different. We click exactly in the centre of the map. Two blocks appear in the panel: `effis_294223` – the fields of the burn scar – and the block of a sheet, for example `MDT02-ETRS89-HU29-0026-4-COB2`. We expand the sheet's block: the `Band 1` line is the height of the ground in the cell, in metres. Below, in the `(Derived)` section, are the coordinates of the click and the column and row number of the cell (`Column`, `Row`). QGIS counts them from zero, not from one as we did in the table on paper.

Our click landed at the point x = 688790, y = 4801894: height 988.55 m, column 815, row 4115 of sheet 0026-4. We check with the same rule as on paper: the cell number is the distance from the corner of the sheet divided by the cell size. The top left corner of sheet 0026-4 is x = 687159, y = 4810125. Column: (688790 − 687159) / 2 = 815.5, cell 815; row: (4810125 − 4801894) / 2 = 4115.5, cell 4115. The half means that the point lies in the middle of the cell. The rule is the same as on paper.

![QGIS: four MDT02 sheets under the burn scar outline; each sheet is coloured by its own heights, so stripes show at the joins. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-01-qgis-sheets.jpg)

**Check.**

- The whole burn scar lies on the sheets: there is no empty space inside the outline.
- The name of every layer contains `ETRS89-HU29`.
- `Identify Results` shows the height in metres and the column and row number – as in our table on paper.

If you click near the join between two sheets, both show a height: the sheets overlap slightly. How to put them together into one layer without seams we will work out when we read the raster's metadata.

### Step 7. We write it down

**Why.** A month from now we will not remember which product, which sheets and which version are in the folder. The diary will.

We open `bustantigo/log.txt` and add at the end:

```
## Raster and terrain model — <today's date>
- MDT02 2nd coverage (CNIG): ground model, 2 m grid, LiDAR data 2020, ETRS89 / UTM zone 29N, heights in metres above sea level
- search by outline: work/effis_294223_wgs84.geojson (EPSG:4326) -> 8 files = 4 sheets x 2 variants
- downloaded to data/mdt02_<date>/: 0026-3, 0026-4, 0050-1, 0050-2 (variant ETRS89-HU29)
- bytes: 147858865 | 147125178 | 145873278 | 140209396 = 141.01 | 140.31 | 139.12 | 133.71 MB in the CNIG list
- MDT50 cm 3rd coverage for the burn: 0 files on <today's date>
- licence: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es
```

We save the project: `Project` → `Save` (`Cmd+S`; Windows and Linux – `Ctrl+S`).

## What we got and what it means

For the first time the project has a raster – the heights of the ground on our slope with a 2 m grid, from the 2020 laser survey. We know what is in it: a grid of cells, each with a height in metres, the grid tied to the ground by its top left corner, its cell size and its coordinate reference system. The burn scar lies where four sheets meet, and all four are on our disk, complete.

For the study this is the basis of the terrain. From these heights we will calculate slope and aspect, sort them into the classes of the plan, and compare burnt and unburnt places only within the same class. Even a piece of 4 by 4 cells has shown that the slope in the middle of the burn scar faces south-west.

There is one limit to the result, and we keep it in mind: the model shows the ground as it was in 2020, and under dense shrubs it is less reliable.

## Three questions

1. Why do we need a ground model for the steepness of the slope, and not a surface model like Copernicus DEM?

   :::{dropdown} Answer
   A surface model records the top of everything standing on the ground: in a forest, the crowns; in a village, the roofs. Steepness from it is the steepness of the canopy, and it depends on the height of the trees. We need the slope that water flows over and light falls on – that is the ground, the MDT.
   :::

2. Why do we take the `ETRS89-HU29` version and not `WGS84`, even though the heights in them are the same?

   :::{dropdown} Answer
   Steepness is the change in height divided by the horizontal distance. In `ETRS89-HU29` both height and distance are in metres, and the division gives the correct slope. In `WGS84` the distance between cells is in degrees, and metres divided by degrees are nonsense.
   :::

3. Why did we search for the sheets using the burn scar outline and not a single point at its centre?

   :::{dropdown} Answer
   The burn scar lies where four sheets meet. A point always falls in one sheet, and we would not have found the other three – part of the burn scar would have been left without heights. The outline touches all four sheets, and the catalogue returns all four.
   :::

## Why we can trust it

- **Data.** The elevation model is an official product of the Instituto Geográfico Nacional, from a laser survey, with an open licence. `data/` holds what we downloaded, unchanged.
- **The choice of sheets.** We did not guess the sheets but found them by querying the catalogue with our own outline. The catalogue returned four sheets, and in QGIS the whole burn scar lies on them.
- **Completeness.** The size of each file in bytes matched the catalogue to a hundredth of a megabyte.
- **What has not been checked.** How accurately the model fits the ground under the shrubs of our slope these data cannot tell us: that would need points measured on the ground.

## Worth knowing

The laser flew over our slope in 2020 – after the 2017 fires and before the 2022–2023 fires. The point cloud from that survey holds more than the ground: points reflected from bushes are recorded in separate vegetation classes [2]. So the same survey can tell us how tall the shrubs on the slope were in 2020. We will use this to the full: with the vegetation height of the three laser surveys we will measure where the shrub is on the slope and how it comes back after fire.

## Programmer's tips

- **Query the catalogue with your own outline.** If a site lies where sheets meet, a search by point will find only one sheet. A file with the outline will find all of them – and not a single extra one.
- **Megabytes come in different sizes.** The CNIG catalogue and QGIS count a megabyte as 1,048,576 bytes, Finder on macOS as a million bytes. Compare files by the number of bytes: there is only one.
- **The date goes in the folder name.** Products get updated. A folder called `mdt02_2026-12-08` will tell you a year from now which version you worked with.
- **A file's fingerprint.** Write down the checksum of a sheet: macOS terminal – `shasum -a 256 MDT02-ETRS89-HU29-0026-4-COB2.tif`; Windows, PowerShell – `Get-FileHash MDT02-ETRS89-HU29-0026-4-COB2.tif`; Linux – `sha256sum MDT02-ETRS89-HU29-0026-4-COB2.tif`. An MDT02 sheet does not change every day like the EFFIS database, so the same file will have the same checksum.
- **The colour of a raster is not data.** The grey scale is stretched separately for each layer. Layers cannot be compared by colour; we compare numbers.

## New terms

| Term | What it is |
|---|---|
| Raster | a grid of identical cells, each holding one number |
| Cell (pixel) | one square of the grid; one value for the whole square |
| Cell size | the size of a cell on the ground; for MDT02, 2 m |
| Origin | the coordinates of the top left corner of the raster |
| NoData | a special value for a cell without a measurement; in MDT02, −32767 |
| DEM, elevation model | a raster of heights |
| MDT, DTM | a model of the bare ground: trees and buildings removed |
| MDS, DSM | a model of the top surface: tree crowns, roofs |
| LiDAR | laser survey: the instrument measures the time light takes to travel to an object and back |
| PNOA-LiDAR | Spain's national airborne laser survey |
| Cobertura, coverage | one complete laser survey of the country |
| MTN25, MTN50 | sheets of the topographic map of Spain; MDT02 is cut into MTN25 sheets |
| COG, Cloud Optimized GeoTIFF | a GeoTIFF arranged so that a program can read it in pieces |
| GeoJSON | a text format for outlines; convenient for exchange with websites |
| Band 1 | the first (here the only) layer of numbers in a raster |
| Identify Features | a QGIS tool that shows the values of the feature or cell under the click |

## Possible mistakes

**The catalogue does not accept the file, or there are no results after `Ver en mapa`.** The file is not in `EPSG:4326`, or not in one of the formats ZIP with Shapefile, KML, GPX, GeoJSON. Save the outline again, as in step 2.

**The search by coordinates on the product page (`Ámbito` → `Coordenadas`) keeps spinning.** That is what happened to us on 8 December 2026. Search through `Cargar fichero` on the map search page.

**The `WGS84` version was downloaded.** The grid is in degrees, and steepness calculated from it will be meaningless. You need the `ETRS89-HU29` version.

**The file is smaller than in the catalogue, or QGIS says it cannot read the file.** The download was interrupted or is still in progress. Wait for it to finish or download the file again.

**The sheets are different shades of grey, and stripes are visible at the joins.** This is not an error: each layer is coloured by its own heights. The numbers in the cells do not change.

**`Identify Results` shows only the fields of the burn scar.** The `Mode` list says `Current Layer`, and the burn scar layer is selected in the `Layers` panel. Choose `Top Down`, or select a sheet and click again.

**The height in `Identify Results` is not ours (988.55 m).** The map is shown small, and QGIS read the number from a reduced copy of the sheet. Check the `Scale` field: it should say `1:2000`.

## Try it on your own data

In Spain: save your outline as GeoJSON in `EPSG:4326`, upload it through `Cargar fichero` and choose `MDT02 - 2ª cobertura`. Take the version for your UTM zone: in the west of Asturias, 29; in the east, 30. Compare the size of each file with the catalogue.

Outside Spain, an elevation model comes from the national mapping agency. If there is none, there is the open global Copernicus DEM with a 30 m grid [4]. But remember: it is a surface model, and in a forest it measures the tops of the trees, not the ground.

## Three exercises

1. Using the table from step 1, find the coordinates of the centre of the cell in row 4, column 4, and its height.

   :::{dropdown} Answer
   X = 688471 + 2 · (4 − 1) + 1 = 688478; y = 4801957 − 2 · (4 − 1) − 1 = 4801950. The height is 844.63 m.
   :::

2. (On UTM zones.) Oviedo lies at 5.85° west. Which version of the MDT02 sheets would you take for work around Oviedo? Use the zone number formula: `zone = floor((lon + 180) / 6) + 1`.

   :::{dropdown} Answer
   `floor((-5.85 + 180) / 6) + 1 = floor(29.025) + 1 = 30`. Zone 30, so the `ETRS89-HU30` version.
   :::

3. (On file fingerprints, as with the EFFIS database.) Calculate the checksum of the sheet `MDT02-ETRS89-HU29-0026-4-COB2.tif` and compare it with ours.

   :::{dropdown} Answer
   Our checksum begins with `01500d2cea70674d`. If yours is the same, you have the same file, byte for byte. If it is different, CNIG has released a new version of the sheet: compare the size with the catalogue and write your checksum in `log.txt`.
   :::

## What we can do now

- Read a raster as a grid of measurements – cell, value, origin, cell size, coordinate reference system, NoData – and find the centre of any cell.
- Choose an elevation model for the task: ground or surface, cell size, coverage, version in metres.
- Search the CNIG catalogue with our own outline and take all the sheets needed, and not a single extra one.
- Check by the number of bytes that a file downloaded in full.
- Open a raster in QGIS and read the value of a cell.

## What we saved

| File | Where |
|---|---|
| `effis_294223_wgs84.geojson` – the burn scar outline in `EPSG:4326` for searching catalogues | `bustantigo/work/` |
| the four sheets `MDT02-ETRS89-HU29-0026-3-COB2.tif`, `…-0026-4-…`, `…-0050-1-…`, `…-0050-2-…` | `bustantigo/data/mdt02_<date>/` |
| the project with the four sheets under the burn scar | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading [GI]: QGIS Documentation. A Gentle Introduction to GIS, 6. Raster Data (6.1 Overview, 6.3 Georeferencing, 6.5 Spatial Resolution). <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/raster_data.html> – accessed 8 December 2026.

1. CNIG. Centro de Descargas. MDT02 – 2ª cobertura: description, coordinate reference system, unit of distribution, licence and attribution. <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-terreno-mdt02-segunda-cobertura> – accessed 8 December 2026.
2. CNIG. Centro de Descargas. Modelos Digitales de Elevaciones: LiDAR point clouds of the three coverages, ground and surface models, derived products. <https://centrodedescargas.cnig.es/CentroDescargas/modelos-digitales-elevaciones> – accessed 8 December 2026.
3. CNIG. Centro de Descargas. Buscar en mapa, `Cargar fichero`: formats and coordinate reference system of the search file; search with the burn scar outline: MDT02 – 8 files, MDT50 cm – 0 files. <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> – accessed 8 December 2026.
4. Copernicus Data Space Ecosystem. Copernicus DEM – Global and European Digital Elevation Model. <https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM> – accessed 8 December 2026.
5. The project's research plan, registered before any calculations: aspect and slope classes from the MDT02 elevation model. https://doi.org/10.17605/OSF.IO/7MDUA – registered 7 December 2026.
