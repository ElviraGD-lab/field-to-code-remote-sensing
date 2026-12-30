---
title: "2.2 Inside the raster"
---

> **Research route.** Stage 2 of 8 – the terrain. The sheets of the terrain model are downloaded. Today we read what the raster file says about itself, join the sheets into one layer and cut out a window. We will repeat these three techniques with every image.

## Where we are

On disk we have four sheets of the MDT02 elevation model – the heights of the ground on our slope with a 2 m grid, from the 2020 laser survey. In the project they lie under the burn scar, each in its own shade of grey, with steps at the joins. We cannot go on working with them like this. Slope and aspect in a cell are calculated from its neighbours, and for cells at the edge of a sheet some of the neighbours are in another file. Terrain statistics under the burn scar also have to be gathered from one layer, while the burn scar lies on four. We need one continuous surface of heights, cut to fit our slope. The question of the lesson: what is inside an elevation model file, and how do we make one working layer out of four sheets?

## What we will have at the end

- `work/mdt02_bustantigo.vrt` – a virtual raster: the four sheets as one surface, without seams.
- `work/dem_2m_window.tif` – a 5 × 6 km working window of terrain around the burn scar, 2,500 × 3,000 cells.
- The ability to read a raster's metadata and check it with arithmetic, to join sheets with a virtual raster and to cut a window exactly along the grid.

## Research

**Why the project needs this.** From the terrain we will calculate slope and aspect, and then sort them into the classes of the research plan under the burn scar and around it. For this we need one surface in which every cell has neighbours, and one frame that holds the whole burn scar and its surroundings.

**What is known.** So that a GIS can put the grid on the ground, the file stores metadata together with the numbers: the coordinates of the top left corner and the size of a cell [GI]. In the open GDAL library, on which QGIS's raster tools run, the origin of the grid is the top left corner of the top left cell, and the cell size in the vertical direction is written with a minus sign: rows run downwards [1]. For joining files, GDAL has the virtual raster: a small text file in XML format that describes a raster assembled from other files [2].

**The options.**

1. **Work with the sheets separately.** Nothing to do, but cells at the edge of each sheet will lack neighbours. Slope along the edges of the sheets will be wrong, and statistics under the burn scar will have to be assembled from four pieces.
2. **Join the sheets into a new large file.** We get one surface, but it is a copy of the same numbers. The four sheets together are 13,823 × 9,683 cells of 4 bytes each – more than half a gigabyte uncompressed.
3. **A virtual raster.** A text table of contents: which sheets there are and where they lie. QGIS and the tools read it as one raster, while the heights themselves stay in the sheets.

**Our choice and why.** We join the sheets with a virtual raster: one surface without a copy of the data. And from it we cut a working window – this time as a real file. We need the window for two reasons. The four sheets together cover almost 28 by 19 km, and we need the slope with the burn scar. And the window file does not depend on where the sheets are stored.

We take the window with a margin of about a kilometre around the burn scar. The margin is needed, first, so that the edge of the window, where cells have no neighbours, is far from the burn scar. Second, around the burn scar there are slopes that did not burn in 2026 – we will compare with them. A kilometre is a choice, not the result of a calculation: it is more than enough both for neighbours (one cell is 2 m) and for a strip of unburnt slope around. We will define the whole study area later, by the rule in the plan; if it needs new sheets, we will get them in the same way.

**What could mislead us, and how we will notice.**

- **The sheets do not match at the joins.** Neighbouring sheets overlap slightly. If the heights in the shared strip differ, a step will appear at the join. Check: the height at one point of the strip on two sheets.
- **The table of contents loses sheets.** A virtual raster remembers the path to each sheet. Rename or move the folder `data/mdt02_<date>/`, and it will not find them. Check: we do not touch the data folders; we save the working window as a real file.
- **The window cuts cells.** If the edge of the window falls in the middle of a cell, the program will expand the window to the nearest cell border, and instead of 2,500 columns we get 2,501. Check: we choose the edges of the window along cell borders and look at the window size in its metadata.
- **Two coordinate reference systems.** The sheets are in ETRS89 / UTM zone 29N, our project in WGS 84 / UTM zone 29N. This is the same UTM projection, zone 29, on two different datums. ETRS89 coincided with WGS 84 in 1989 and has since been moving with the Eurasian plate, by about 2.5 cm a year [3]. Today the difference between them is of the order of a metre – less than one of our cells – and QGIS aligns the layers itself. We do not reproject what we downloaded: every recalculation of the grid shifts and smooths the heights.

## How to do it

### Step 1. We read the sheet's metadata

**Why.** Before joining the sheets, we look at what is recorded about the grid in the file itself, and check it with arithmetic.

**Data**

- The layer `MDT02-ETRS89-HU29-0026-4-COB2` – sheet 0026-4 from `data/mdt02_<date>/`.

1. In the `Layers` panel, right-click the layer `MDT02-ETRS89-HU29-0026-4-COB2` → `Properties…` → `Information` tab.

We read the `Information from provider` section:

| Line | Value | What it is |
|---|---|---|
| `Extent` | 687159…, 4800375… : 701033…, 4810125… | the corners of the sheet: x and y of the bottom left corner, then of the top right |
| `Width`, `Height` | 6937, 4875 | columns and rows in the grid |
| `Data type` | `Float32 - Thirty two bit floating point` | a decimal number, 4 bytes per cell |
| `Data layout` | `Cloud Optimized GeoTIFF (COG)` | how the file is arranged |
| `Compression` | `DEFLATE` | lossless compression |
| `Origin` | 687159…, 4810125… | the origin of the grid: the top left corner |
| `Pixel Size` | `2,-2` | 2 m to the right, 2 m down: rows run from top to bottom |

Tails like `687159.0000030335` are how the number is stored in the file: three thousandths of a millimetre, with no effect on the work. Below, in the `Coordinate Reference System (CRS)` section, it says `EPSG:3041 - ETRS89 / UTM zone 29N (N-E)`. This is the same projection as `EPSG:25829`, the one commonly used in Spain; in the EPSG registry they differ in the order of the axes – north first, then east. The sheets lay exactly in place in the project, so QGIS read them correctly.

The `More information` section has the line `AREA_OR_POINT=Point`. It means that the height in a cell is the height of the point at the centre of the cell, not the average over its area [1]. The same section gives the sizes of reduced copies of the grid, 3468 × 2437 and smaller: QGIS draws these when we look at the sheet from far away.

If the `Band 1` section has `STATISTICS_…` lines, they were calculated by a program that has already opened the sheet, and saved next to it, in the file `MDT02-ETRS89-HU29-0026-4-COB2.tif.aux.xml` (the `Sidecar file` line). These are the lowest and highest points of the sheet and other summaries; the heights themselves do not change.

QGIS shows the NoData code on the `Transparency` tab: in the `NoData Value` section, next to the `Use original source NoData value` box, it says −32767.

![The metadata of sheet 0026-4 in a diagram: the origin is the top left corner (687159, 4810125), 6,937 columns and 4,875 rows of 2 m, the bottom right corner (701033, 4800375). Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-02-passport.svg)

**Check with arithmetic.** An engineer does not trust numbers until they agree with each other.

```
x right  = 687159 + 6937 * 2 = 701033
y bottom = 4810125 - 4875 * 2 = 4800375
```

Both numbers match `Extent`. The origin, the cell size and the number of cells describe the grid consistently.

### Step 2. We check the join between two sheets

**Why.** To make sure that the steps at the joins are a matter of colouring, not of different heights. Sheets 0026-3 and 0026-4 overlap. The left edge of sheet 0026-4 we have just read in its passport: x = 687159. The right edge of sheet 0026-3 we read in the same way: right-click the layer of that sheet → `Properties…` → `Information` tab, the `Extent` line, the second x number: 687521. The width of the common strip: 687521 − 687159 = 362 m.

**Data**

- A point in the shared strip: x = 687340, y = 4802000. It lies on both sheets.

1. At the bottom of the QGIS window, in the `Coordinate` field, we delete what is written there, type `687340,4802000` and press Enter. The map centres on this point. Next to it, in the `Scale` field, we type `1:2000` and press Enter again.
2. We switch on the `Identify Features` tool. At the bottom of the `Identify Results` panel, the `Mode` list should say `Top Down`.
3. We click exactly in the centre of the map. While moving the cursor, we watch the `Coordinate` field: it should show about `687340, 4802000`.

**Check.** The `Identify Results` panel has two sheet blocks: `MDT02-ETRS89-HU29-0026-3-COB2` and `MDT02-ETRS89-HU29-0026-4-COB2`. Both have the same `Band 1`. Ours is 571.73 m. If your click landed in a neighbouring cell, the number will be slightly different, but it will be the same on the two sheets. The sheets were cut from one elevation model, and the seam is only in the colouring.

The scale matters here. Let us recall the reduced copies of the grid we saw on the `Information` tab. If the map is shown small, `Identify Features` reads the number from them, and each sheet has its own copies. Then the two sheets will show different heights, even though the grids themselves are the same. At the scale `1:2000` a cell is larger than a point on the screen, and QGIS reads the number from the grid itself.

### Step 3. We join the sheets with a virtual raster

**Why.** To get one surface of heights without a copy of the data.

**Data**

- The four sheet layers: `MDT02-ETRS89-HU29-0026-3-COB2`, `MDT02-ETRS89-HU29-0026-4-COB2`, `MDT02-ETRS89-HU29-0050-1-COB2`, `MDT02-ETRS89-HU29-0050-2-COB2`.

1. Menu `Processing` → `Toolbox`. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the `Processing Toolbox` panel we type `virtual`. In the group `GDAL` → `Raster miscellaneous` we open `Build virtual raster` with a double click [4]. The window `Raster Miscellaneous - Build Virtual Raster` opens.
3. `Input layers`: we click `…` to the right of the field. In the list of layers we tick the four layers `MDT02-ETRS89-HU29-…-COB2`, and only those. We click `OK`. The field now says `4 input(s) selected`.
4. `Resolution`: we leave `Average`. All the sheets have the same cell, 2 m, so the average cell size is the same 2 m.
5. `Place each input file into a separate band`: not ticked. If you tick it, you get not one surface but four layers of numbers stacked on top of each other.
6. `Allow projection difference`: not ticked. All the sheets are in the same coordinate reference system.
7. `Virtual`: we click `…` to the right of the field → `Save to File…` → folder `bustantigo/work/`, name `mdt02_bustantigo.vrt` → `Save`.
8. The box `Open output file after running algorithm` is ticked. We leave it.
9. `Run`, then `Close`.

If we scroll the parameters down, in the `GDAL/OGR console call` section we can see the command `gdalbuildvrt -overwrite -resolution average …`. This is what QGIS actually runs: the tools in the `GDAL` group are windows onto the programs of the GDAL library.

![The Build Virtual Raster window: Input layers – 4 input(s) selected, Resolution – Average, separate band and projection difference not ticked, Virtual – work/mdt02_bustantigo.vrt](../../images/ch02-02-build-virtual-raster.jpg)

The layer `mdt02_bustantigo` has appeared in the `Layers` panel. It is coloured with one grey scale across all four sheets, and there are no more steps at the joins. We untick the four sheet layers so that they do not get in the way: the layers stay in the project, they are just not drawn.

![A virtual raster is a table of contents: the four sheets lie in data/, the .vrt file in work/ holds only the paths to them and their positions, and QGIS reads it as one layer without seams](../../images/ch02-02-vrt.svg)

**Check.** Right-click the layer `mdt02_bustantigo` → `Properties…` → `Information` tab. `Width` is `13823`, `Height` is `9683`. The `Extent` line of the same window holds the edges of the whole raster: 673663…, 4790759… : 701309…, 4810125…. These are the westernmost and easternmost, the southernmost and northernmost edges of the four sheets. We check with arithmetic:

```
Width  = (701309 - 673663) / 2 = 13823
Height = (4810125 - 4790759) / 2 = 9683
```

It matches. The file `work/mdt02_bustantigo.vrt` weighs about 3 KB. We open it in any text editor: inside are four `<SourceFilename>` lines with the paths to the sheets.

### Step 4. We cut the working window along the grid

**Why.** To get a real terrain file cut to fit our slope: the burn scar and about a kilometre around it.

**Data**

- Raster: `mdt02_bustantigo` (`work/mdt02_bustantigo.vrt`).
- The rectangle around the burn scar (from the metadata of the layer `effis_294223`): x from 687016.5 to 689900.9; y from 4799920.3 to 4803890.9.
- Cell borders: the origin of the grid is 687159, 4810125, the cell size 2 m. So the cell borders run along odd metres: …, 685997, 685999, 686001, …
- Window: x from 685999 to 690999, y from 4798899 to 4804899. This is the burn scar rectangle pushed out by about a kilometre on each side, with its edges on cell borders: 5,000 m = 2,500 cells, 6,000 m = 3,000 cells.

1. In the `Processing Toolbox` search field we type `clip raster`. In the group `GDAL` → `Raster extraction` we open `Clip raster by extent` with a double click [5]. The window `Raster Extraction - Clip Raster by Extent` opens.
2. `Input layer`: we choose `mdt02_bustantigo [EPSG:3041]` in the list.
3. `Clipping extent`: we click in the field, delete what is written there and type exactly `685999,690999,4798899,4804899 [EPSG:32629]`. The order of the numbers: x left, x right, y bottom, y top. In square brackets is the system in which the numbers are written: our project's system.
4. `Override the projection for the output file`: not ticked.
5. `Assign a specified NoData value to output bands`: we leave `Not set`.
6. `Clipped (extent)`: we click `…` → `Save to File…` → folder `bustantigo/work/`, name `dem_2m_window.tif` → `Save`.
7. The box `Open output file after running algorithm` is ticked. We leave it.
8. `Run`, then `Close`.

![The working window: the 2026 burn scar, the rectangle around it and the 5 × 6 km window with a margin of 1,008 to 1,098 m on each side; the edges of the window run along cell borders – along odd metres. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-02-window.svg)

**Check.** Right-click the layer `dem_2m_window` → `Properties…` → `Information` tab:

- `Width` is `2500`, `Height` is `3000`. Exactly what we set: the edges of the window fell on cell borders.
- `Extent` runs from 685999 to 690999 in x and from 4798899 to 4804899 in y (with the same microscopic tails as the sheets).
- The `Coordinate Reference System (CRS)` section says `EPSG:3041`: the window has kept the sheets' system.
- The `More information` section says `AREA_OR_POINT=Area`, not `Point` as for the sheets. The virtual raster does not keep this line, and the new file got the default one. The grid has not moved because of it – the corners are the ones we set – and the numbers are the same: heights of points at the centres of the cells. We note it: here this line in the window's metadata is not accurate.
- `Size` is 28.63 MB. We check: 2,500 × 3,000 cells × 4 bytes = 30,000,000 bytes; QGIS, like the CNIG catalogue, counts a megabyte as 1,048,576 bytes, and that is 28.61 MB. The rest is metadata. The window is not compressed, and that is normal for a working file.

On the map the burn scar outline lies entirely inside the window, with a strip of slope around it.

![QGIS: the working terrain window dem_2m_window under the outline of the 2026 burn scar – one grey scale, no seams; the sheets and the virtual raster are hidden. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-02-window-map.jpg)

### Step 5. We write it down

We untick the layer `mdt02_bustantigo`: from now on we work with the window. We open `bustantigo/log.txt` and add at the end:

```
## Raster inside — <today's date>
- passport of sheet 0026-4: 6937 x 4875 cells, pixel 2 m, Float32, NoData -32767, EPSG:3041 (ETRS89 / UTM 29N, N-E), AREA_OR_POINT=Point
- check: 687159 + 6937 * 2 = 701033; 4810125 - 4875 * 2 = 4800375
- overlap 0026-3 / 0026-4 at 687340, 4802000: same height on both sheets
- work/mdt02_bustantigo.vrt: 13823 x 9683 cells, x 673663-701309, y 4790759-4810125
- work/dem_2m_window.tif: 2500 x 3000 cells, x 685999-690999, y 4798899-4804899 (burn + about 1 km)
```

We save the project: `Project` → `Save` (`Cmd+S`; Windows and Linux – `Ctrl+S`).

## What we got and what it means

We have looked inside a raster. The file is a table of numbers with metadata attached: the origin of the grid, the cell size, the number of rows and columns, the number type, the NoData code, the coordinate reference system. The metadata agree with themselves, and neighbouring sheets agree with each other. From four sheets we made one surface of heights without a copy of the data, and cut from it a 5 × 6 km working window: the whole burn scar and about a kilometre of slope around it, exactly along the grid.

For the study this is a ready basis for the terrain. From the window we will calculate slope and aspect: every cell of the burn scar now has neighbours on all sides.

The limit of the result: the window covers the burn scar and its surroundings, but not the whole future study area. We will define that later, and if necessary enlarge the window in the same way.

## Three questions

1. Why do we join the sheets with a virtual raster rather than saving one large file?

   :::{dropdown} Answer
   A virtual raster is a table of contents: it gives one surface without a copy of the data, weighs kilobytes and is read by the tools as one raster. A large file would repeat the same heights once more – more than half a gigabyte uncompressed.
   :::

2. Why do the edges of the window coincide with cell borders?

   :::{dropdown} Answer
   A cell cannot be cut in half. If an edge of the window lies inside a cell, the program expands the window to the cell's border, and the window size is not what was intended. With the edges on cell borders the window is exactly 2,500 × 3,000 cells, and every cell of the window is the same cell as in the sheet, without recalculation.
   :::

3. Why did we not transform the terrain into the project's system, `EPSG:32629`?

   :::{dropdown} Answer
   Both systems are UTM, zone 29, in metres; the difference between the ETRS89 and WGS 84 datums today is of the order of a metre, less than one cell, and QGIS aligns the layers itself. Reprojecting would recalculate the grid: each height would be derived from its neighbours, and the terrain would shift and smooth slightly.
   :::

## Why we can trust it

- **The metadata are checked with arithmetic.** The origin, the cell size and the number of cells give the same corners as recorded in `Extent` – for the sheet, for the virtual raster and for the window.
- **The joins are checked.** At a point in the shared strip the two sheets give the same height, and the virtual raster has no steps at any of the seams: the seam was only in the colouring.
- **The window is checked.** Its size, corners and weight matched the calculation on paper: 2,500 × 3,000 cells, 30,000,000 bytes of numbers. The margin around the burn scar is also calculated from the metadata: on the left 687016.5 − 685999 = 1017.5 m, on the right 690999 − 689900.9 = 1098.1 m; the narrowest is at the top, 4804899 − 4803890.9 = 1008.1 m.
- **What has not been checked.** How accurate the model itself is under the shrubs these data cannot tell us; we named this limit when we chose the model.

## Worth knowing

The sheet's metadata contain the line `AREA_OR_POINT=Point`. It is a small but honest admission by the producer: the number in a cell is the height of one point, the centre of the cell, not the average height of a 2 × 2 m square [1]. The model was built from laser points on the ground, and at each node of the grid the height was calculated from the points around it. So when we read the height of a 30 × 30 m plot from the model, we are not taking "the height of the plot" but the heights of 225 points inside it – and we decide ourselves how to reduce them to one number.

## Programmer's tips

- **A virtual raster is a table of contents, not a copy.** It weighs kilobytes and is read as one raster. But it remembers paths: do not rename or move the data folders.
- **Window edges go along cell borders.** Look at the origin of the grid in the metadata: if it is odd and the cell size is 2 m, the cell borders run along odd metres. Then the window will come out exactly as you intended.
- **The order in `Clipping extent`:** x left, x right, y bottom, y top – and the system in square brackets.
- **`GDAL/OGR console call` is the real command.** It can be copied and run in a terminal without QGIS: this way the same step can be repeated on a server or in a script.
- **Hide rather than delete.** Unticking a layer in the `Layers` panel hides it but keeps it in the project.

## New terms

| Term | What it is |
|---|---|
| Extent | the corners of a raster: bottom left and top right |
| Width, Height | the number of columns and rows of the grid |
| Origin | the origin of the grid – the top left corner |
| Pixel Size | the size of a cell in x and in y; a minus in y means that rows run from top to bottom |
| Float32 | a decimal number, 4 bytes per cell |
| AREA_OR_POINT | a metadata entry: the number in a cell is the average over its area (`Area`) or the point at its centre (`Point`) |
| Sidecar file, `.aux.xml` | a file next to a raster where programs save the statistics they have calculated; the data themselves do not change |
| GDAL | an open library for reading and processing rasters; QGIS's raster tools run on it |
| Virtual raster, VRT | a text table of contents of several rasters, read as one raster |
| Build virtual raster | the tool that builds such a table of contents |
| Clip raster by extent | the tool that cuts a rectangle out of a raster |
| Clipping extent | the clipping rectangle: x left, x right, y bottom, y top, and the system |
| `EPSG:3041` | ETRS89 / UTM zone 29N with the axis order "north – east"; the same projection as `EPSG:25829` |

## Possible mistakes

**The layer `mdt02_bustantigo` has disappeared or is drawn empty after a folder was moved.** The virtual raster did not find the sheets at the old paths. Put the folder back or build the virtual raster again.

**The virtual raster has 4 layers of numbers (`Band 1` … `Band 4`).** `Place each input file into a separate band` was ticked. Build it again without it.

**The window has `Width` 2501 or `Height` 3001.** An edge of the window fell in the middle of a cell, and the program expanded the window. Check the numbers in `Clipping extent`: the edges should be odd, like 685999.

**The window is not where the burn scar is, or it is empty.** The order of the numbers in `Clipping extent` is mixed up: first both x, then both y.

**After restarting QGIS the window layer is gone.** The result was saved to a temporary file: `Save to File…` was not chosen in `Clipped (extent)`. Cut it again, saving to `work/`.

**At a join, `Identify Results` shows only one sheet.** `Mode` says `Current Layer`. Choose `Top Down`.

**At a join, the two sheets give different heights.** The map is shown small, and QGIS read the numbers from the reduced copies of the sheets. Set `1:2000` in the `Scale` field and click again.

## Try it on your own data

Open the metadata of your own sheet and check it with arithmetic: the origin plus the number of cells times the cell size should give the opposite corner. Find a point in the overlap strip between two of your sheets and compare the heights. Build a virtual raster and cut a window around your site with its edges on cell borders.

## Three exercises

1. Check the metadata of sheet 0050-2: the origin of the grid is 687415, 4800869; `Width` is 6947, `Height` is 4875. What are the right and bottom edges of the sheet?

   :::{dropdown} Answer
   X right = 687415 + 6947 · 2 = 701309; y bottom = 4800869 − 4875 · 2 = 4791119. 701309 is the right edge of the virtual raster: sheet 0050-2 is the easternmost. Its bottom edge, 4791119, lies above the bottom edge of the raster, 4790759: that one comes from sheet 0050-1, which reaches 360 m further south.
   :::

2. (On areas in hectares.) What is the area of the working window, and how many times larger is it than the 700.18 ha burn scar?

   :::{dropdown} Answer
   5,000 m × 6,000 m = 30,000,000 m² = 3,000 ha. 3,000 / 700.18 ≈ 4.3 times.
   :::

3. (On the raster on paper.) In the table of heights from the middle of the burn scar, the centre of the cell in row 2, column 1 is x = 688472, y = 4801954, height 843.44 m. In which column and row of the window `dem_2m_window` does this cell lie, counting from zero as QGIS does?

   :::{dropdown} Answer
   The origin of the window is 685999, 4804899. Column: (688472 − 685999) / 2 = 1236.5 – cell number 1236 (the half means the point is in the middle of the cell). Row: (4804899 − 4801954) / 2 = 1472.5 – cell 1472. Bring the map there with the `Coordinate` field, set the scale to `1:2000` and click with `Identify Features` in the centre of the map: `(Derived)` will show `Column` 1236 and `Row` 1472, and `Band 1` 843.44.
   :::

## What we can do now

- Read a raster's metadata: origin, cell size, number of rows and columns, number type, NoData, coordinate reference system.
- Check the metadata with arithmetic and compare neighbouring sheets in their overlap strip.
- Join sheets with a virtual raster without a copy of the data.
- Cut a window from a raster exactly along cell borders.

## What we saved

| File | Where |
|---|---|
| `mdt02_bustantigo.vrt` – virtual raster of the four sheets, 13,823 × 9,683 cells | `bustantigo/work/` |
| `dem_2m_window.tif` – 2 m terrain, a 2,500 × 3,000 cell window around the burn scar | `bustantigo/work/` |
| the project with the terrain window | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading [GI]: QGIS Documentation. A Gentle Introduction to GIS, 6. Raster Data (6.3 Georeferencing). <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/raster_data.html> – accessed 8 December 2026.

1. GDAL. Raster Data Model: geotransform (grid origin, cell size), `AREA_OR_POINT`. <https://gdal.org/en/stable/user/raster_data_model.html> – accessed 8 December 2026.
2. GDAL. VRT – GDAL Virtual Format. <https://gdal.org/en/stable/drivers/raster/vrt.html> – accessed 8 December 2026.
3. Ordnance Survey. A guide to coordinate systems in Great Britain: European Terrestrial Reference System 1989 (ETRS89). <https://docs.os.uk/more-than-maps/a-guide-to-coordinate-systems-in-great-britain/modern-gnss-coordinate-systems/european-terrestrial-reference-system-1989-etrs89> – accessed 8 December 2026.
4. QGIS Documentation. Processing algorithms, GDAL: Raster miscellaneous → Build virtual raster. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html> – accessed 8 December 2026.
5. QGIS Documentation. Processing algorithms, GDAL: Raster extraction → Clip raster by extent. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rasterextraction.html> – accessed 8 December 2026.
