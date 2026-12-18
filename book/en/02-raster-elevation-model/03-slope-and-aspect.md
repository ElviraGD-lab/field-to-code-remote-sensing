---
title: "2.3 Slope and aspect"
---

> **Research route.** Stage 2 of 8 – the terrain. The terrain model is one layer. Today we derive slope and aspect from the heights. With them we will compare burnt and unburnt places on like slopes.

## Where we are

We have the working terrain window `work/dem_2m_window.tif`: 2,500 × 3,000 cells of 2 m, the whole burn scar and about a kilometre of slope around it. Each cell holds the height of the ground. But the research plan does not ask about height. We will compare burnt and unburnt places within similar slopes: equally steep and facing the same way. Fire, water, sun and shrubs behave differently on a steep south-facing slope than on a gentle north-facing one. The question of the lesson: how do we get the steepness of a slope and the direction it faces from heights?

## What we will have at the end

- `work/slope_2m_window.tif` – the slope layer: in each cell, the steepness of the slope in degrees. Later in the book we call it "the slope layer".
- `work/aspect_2m_window.tif` – the aspect layer: in each cell, the direction the slope faces, in degrees from north. Later in the book, "the aspect layer".
- `work/hillshade_2m_window.tif` – a hillshade: a picture of the slope lit from the north-west. Later in the book, "the hillshade".
- The ability to calculate slope and aspect by hand from nine cells, to get them with a tool and to check one against the other.

## Before we start

We open the project `bustantigo/project_qgis/bustantigo.qgz`. In the `Layers` panel two layers should be visible (ticked): `effis_294223` on top and `dem_2m_window` below it. The four MDT02 sheets and the virtual raster `mdt02_bustantigo` stay hidden, unticked.

## Research

**Why the project needs this.** The research plan, written down before any calculations, has slope classes [5]. Aspect: north (from 315° to 45°), east (45°–135°), south (135°–225°), west (225°–315°), and a separate class "flat", where the slope is less than 5°. Slope: under 15°, from 15° to 30°, over 30°. We will compare burnt with unburnt within these classes, because fire is not set by chance: people burn particular slopes. Later, from slope and aspect, we will also calculate the slope illumination at the moment of each satellite image. All of this rests on the two layers we make today.

**What is known.** A surveyor calculates the slope between two points as the height difference divided by the horizontal distance. On a grid of heights each cell has eight neighbours, and slope is calculated over a 3 × 3 window. The most widespread method is Horn's formula (Horn, 1981) [4]: it takes the height difference between the eastern and western columns of the window and between its northern and southern rows, with the middle cells weighted twice as much as the corner ones. The GDAL library uses Horn's method unless asked for another [2]. GDAL writes aspect as an azimuth: 0° is north, 90° east, 180° south, 270° west [1]. This is the direction down the slope – the way a ball would roll.

**The options.**

1. **The difference between two neighbouring cells.** The simplest: the height of the eastern neighbour minus the height of the western one. But only two to four heights go into the calculation, and one inaccurate height immediately spoils the slope.
2. **Horn's formula: eight neighbours with weights.** Each difference is taken over three rows or columns at once, and a random error in one height is damped by its neighbours. The GDAL documentation considers it better for rough terrain [1].
3. **The Zevenbergen–Thorne formula.** Also a 3 × 3 window, but calculated differently; according to the GDAL documentation it suits smooth terrain better [1].

**Our choice and why.** We have a mountain slope surveyed with a 2 m grid: it has ledges, tracks and rocky patches. This is rough terrain, so we take Horn's formula. We calculate with the tools of the `GDAL` group in QGIS (`Slope`, `Aspect`, `Hillshade`): their rules are written down in the documentation, and the same command can be repeated without QGIS. But first we calculate one cell by hand – so that the tool is not a black box, and so that we have something to check it against.

**What could mislead us, and how we will notice.**

- **Units.** Slope is vertical metres over horizontal metres. If the heights are in metres but the grid is in degrees (as in `EPSG:4326`), the slope will come out as nonsense. We have both heights and grid in metres, so the ratio of units is 1. Check: the calculation by hand.
- **The edge of the window.** Cells at the edge of the window lack some neighbours. GDAL leaves a border one cell wide around the edge without a value [1]. The burn scar is a kilometre from the edge, so the border does not bother us. Check: we will see it on the map.
- **An angle on a circle.** 359° and 1° are almost the same direction, north. But in shades of grey 359 is white and 1 is black. So north-facing slopes on the aspect layer will look speckled. And the average of 359° and 1° is 180°, south. That is why aspect is sorted into classes rather than averaged. Check: we will look at the north-facing slopes.
- **Flat ground.** If the ground is completely flat, the slope has no direction. GDAL puts −9999 there – "no value" [1]. Our "flat" class is defined differently – by a slope of less than 5°.
- **A hillshade is a picture, not a measurement.** Its "sun" stands where it suits the eye, not where the real sun was on the day of an image.

## How to do it

### Step 1. The slope and aspect of one cell on paper

**Why.** To understand what the tool calculates and to get numbers we will check it against later.

**Data**

- The table of heights from the middle of the burn scar with which we began getting to know rasters: sheet 0026-4, 2 m grid, heights rounded to the centimetre.
- The cell we calculate for: row 2, column 2 of that table. Its centre is x = 688474, y = 4801954, height 844.32 m.
- Its eight neighbours – rows 1–3 and columns 1–3 of the table:

| | west | | east |
|---|---|---|---|
| **north** | 844.19 | 844.98 | 845.54 |
| | 843.44 | 844.32 | 845.01 |
| **south** | 842.90 | 843.70 | 844.43 |

**1. How much the ground rises to the east.** We add up the eastern column, counting the middle cell twice, and subtract the western column added up in the same way:

```
east = 845.54 + 2 * 845.01 + 844.43 = 3379.99
west = 844.19 + 2 * 843.44 + 842.90 = 3373.97
east - west = 6.02 m
```

To get the rise per metre, we divide the difference by 16. Why by 16? Each sum contains "four heights" (1 + 2 + 1), and between the eastern and western columns there are 4 m: two steps of 2 m. So for every metre to the east the ground rises by 6.02 / (4 · 4) = 0.376 m.

**2. How much the ground rises to the north.** The same for the northern and southern rows:

```
north = 844.19 + 2 * 844.98 + 845.54 = 3379.69
south = 842.90 + 2 * 843.70 + 844.43 = 3374.73
north - south = 4.96 m
```

For every metre to the north the ground rises by 4.96 / 16 = 0.310 m.

![Nine cells around one: on the left, the difference between the eastern and western columns; on the right, between the northern and southern rows; the middle cells are weighted twice as much as the corner ones, and the central cell does not enter the calculation. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-03-nine-cells.svg)

**3. Slope.** The steepest rise runs neither exactly east nor exactly north, but between them. Its steepness is given by Pythagoras' theorem:

```
rise per metre = sqrt(0.37625^2 + 0.310^2) = 0.4875
slope = arctan(0.4875) = 26.0 degrees
```

This is the slope a surveyor knows: 0.4875 is the rise per metre of horizontal distance, and 26.0° is the angle of inclination.

**4. Aspect.** The rise runs east and north, that is, north-east. Its azimuth is arctan(0.376 / 0.310) = 50.5° from north, clockwise. The slope faces the opposite way – where the ground falls: 50.5° + 180° = 230.5°, south-west.

![On the left, slope: a rise of 0.4875 m per 1 m of horizontal distance, an angle of 26.0°; on the right, aspect in plan: the rise towards azimuth 50.5°, the fall and the aspect at 230.5°, south-west; azimuth is measured from north, clockwise. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-03-slope-aspect.svg)

**Check.** Let us recall what we noticed when we first looked at this table: the height rises to the east and north, and the slope faces south-west. The calculation says the same, only as a number.

### Step 2. The slope layer

**Why.** To calculate the same thing for all 7.5 million cells of the window. The `Slope`, `Aspect` and `Hillshade` tools are described in the QGIS documentation [3].

**Data**

- Raster: `dem_2m_window` (`work/dem_2m_window.tif`).

1. Menu `Processing` → `Toolbox`. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the `Processing Toolbox` panel we type `slope`. Two `Slope` tools are found: in the group `GDAL` → `Raster analysis` and in the group `Raster terrain analysis`. We need the first. We open `GDAL` → `Raster analysis` → `Slope` with a double click. The window `Raster Analysis - Slope` opens.
3. `Input layer`: we choose `dem_2m_window`.
4. `Band number`: we leave `Band 1 (Gray)`.
5. `Ratio of vertical units to horizontal`: we leave `1.0`. Heights in metres, grid in metres.
6. `Express slope as percent instead of degrees`: not ticked. We need degrees.
7. `Compute edges`: not ticked. At the edge of the window an honest "no value" is better than a guessed slope.
8. `Use ZevenbergenThorne formula instead of the Horn's one`: not ticked. We calculate by Horn.
9. `Slope`: we click `…` to the right of the field → `Save to File…` → folder `bustantigo/work/`, name `slope_2m_window.tif` → `Save`.
10. The box `Open output file after running algorithm` is ticked. We leave it.
11. `Run`, then `Close`.

On macOS QGIS may save the file under the name `slope_2m_window.tiff.tif`. This is a quirk of saving in QGIS on macOS. The file is fine, and the layer in the `Layers` panel is called `slope_2m_window`, as ours is. In the book we write file names with a single `.tif`.

![The Raster Analysis - Slope window: Input layer – dem_2m_window [EPSG:3041], Ratio of vertical units to horizontal – 1.0, percent, edges and ZevenbergenThorne not ticked, Slope – a file in work/ (on macOS named slope_2m_window.tiff.tif)](../../images/ch02-03-slope-dialog.jpg)

If you scroll down the parameters, the `GDAL/OGR console call` section shows the command `gdaldem slope …`. The GDAL program that calculates terrain is called `gdaldem`.

The layer `slope_2m_window` has appeared in the `Layers` panel. It is grey: the lighter, the steeper. Dark areas are flat ground, ridges and valley floors; light areas are the steep sides of valleys.

**Check.** We zoom in on any edge of the window: along the edge runs a border one cell wide without a value. These are the cells that did not have enough neighbours.

### Step 3. The aspect layer

**Why.** To get the direction of the slope for each cell.

**Data**

- Raster: `dem_2m_window`.

1. In the `Processing Toolbox` search field we type `aspect`. We open `GDAL` → `Raster analysis` → `Aspect` with a double click. The window `Raster Analysis - Aspect` opens.
2. `Input layer`: `dem_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Return trigonometric angle instead of azimuth`: not ticked. We need the azimuth: 0° north, clockwise.
4. `Return 0 for flat instead of -9999`: not ticked. Zero is north, and flat ground must not be confused with a north-facing slope.
5. `Compute edges`: not ticked. `Use ZevenbergenThorne formula instead of the Horn's one`: not ticked.
6. `Aspect`: `…` → `Save to File…` → `bustantigo/work/`, name `aspect_2m_window.tif` → `Save`.
7. `Open output file after running algorithm` is ticked. `Run`, then `Close`.

The layer `aspect_2m_window` has appeared. We look at the slopes that face north: they are speckled black and white. This is not an error: 359° is drawn white and 1° black, although both directions are north.

### Step 4. We check the tools against our calculation

**Why.** To make sure the tools calculate the same as we did on paper.

**Data**

- Point: the centre of our cell, x = 688474, y = 4801954.

1. At the bottom of the QGIS window, in the `Coordinate` field, we delete what is written there, type `688474,4801954` and press Enter. Next to it, in the `Scale` field, we type `1:2000` and press Enter again. The scale is needed so that QGIS reads the numbers from the grid itself and not from a reduced copy of it.
2. We switch on the `Identify Features` tool. At the bottom of the `Identify Results` panel, the `Mode` list should say `Top Down`.
3. We click exactly in the centre of the map.

**Check.** In the `Identify Results` panel we expand the layer blocks and read the `Band 1` line:

| Layer | `Band 1` | On paper |
|---|---|---|
| `dem_2m_window` | 844.318… | 844.32 m |
| `slope_2m_window` | 25.998… | 26.0° |
| `aspect_2m_window` | 230.438… | 230.5° |

For slope the tool and the paper agree to within hundredths of a degree, for aspect to within tenths. The small difference in aspect comes from our calculating with heights rounded to the centimetre.

### Step 5. The hillshade

**Why.** To see the slope with our own eyes: where the ridges are, where the valleys are, which slopes the burn scar lies on.

**Data**

- Raster: `dem_2m_window`.

1. In the `Processing Toolbox` search field we type `hillshade`. We open `GDAL` → `Raster analysis` → `Hillshade` with a double click. The window `Raster Analysis - Hillshade` opens.
2. `Input layer`: `dem_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Z factor (vertical exaggeration)`: `1.0` – we do not exaggerate the relief.
4. `Scale (ratio of vertical units to horizontal)`: `1.0`.
5. `Azimuth of the light`: `315.0` – light from the north-west. `Altitude of the light`: `45.0` – the sun 45° above the horizon.
6. `Compute edges`, `Use ZevenbergenThorne formula instead of the Horn's one`, `Combined shading`, `Multidirectional shading`: not ticked.
7. `Hillshade`: `…` → `Save to File…` → `bustantigo/work/`, name `hillshade_2m_window.tif` → `Save`.
8. `Open output file after running algorithm` is ticked. `Run`, then `Close`.

What does a hillshade calculate? How directly the light falls on the slope. This is the cosine of the angle between the ray and the perpendicular to the slope – the slope illumination, cos(i). A ray falling straight onto the slope gives 1; a slope turned away from the light gives 0 or less. GDAL converts this into whole numbers from 1 to 255: 1 + 254 · cos(i), and everything in its own shadow gets 1 [2]. Zero is kept for "no value".

![A ridge in cross-section: light from the north-west at 45° altitude; the western slope is light, the eastern slope dark; hillshade = 1 + 254 · cos(i)](../../images/ch02-03-hillshade.svg)

**Check with a number.** We calculate the hillshade of our cell by hand. Slope 26.0°, aspect 230.4°, light from azimuth 315° at 45° altitude:

```
cos(i) = sin(45) * cos(26.0) + cos(45) * sin(26.0) * cos(315 - 230.4)
       = 0.7071 * 0.8988 + 0.7071 * 0.4384 * 0.0941
       = 0.6355 + 0.0292 = 0.6647
hillshade = 1 + 254 * 0.6647 = 169.8, rounded to 170
```

We click with `Identify Features` at the same point at a scale of `1:2000`: the layer `hillshade_2m_window` shows `170` in `Band 1`.

**Reading the hillshade.** We untick the layers `slope_2m_window`, `aspect_2m_window` and `dem_2m_window`: only the hillshade and the burn scar outline are visible. We drag `effis_294223` to the very top of the `Layers` panel if it is not there already. We right-click `effis_294223` → `Zoom to Layer(s)`.

Now the slope reads like a relief model. The burn scar lies on a ridge that runs from south to north and descends towards the north. To the west and east it is flanked by two valleys that run off to the north. The western side of the ridge is light – it faces the light. The eastern side is dark – it is turned away from the light. The fire swept over both sides of the ridge, not just one. This is exactly why we compare burnt and unburnt within aspect classes: on this slope, places lit in completely different ways lie side by side.

![QGIS: the hillshade under the outline of the 2026 burn scar – a ridge running from south to north, valleys to the west and east. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-03-hillshade-burn.jpg)

### Step 6. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Slope and aspect — <today's date>
- by hand, 9 cells around 688474, 4801954 (Horn): east-west 6.02 m, north-south 4.96 m -> 0.376 and 0.310 m per m
- slope 26.0 deg, aspect 230.5 deg (south-west)
- GDAL Slope (Horn, degrees): work/slope_2m_window.tif; at 688474, 4801954: 26.00
- GDAL Aspect (azimuth from north, flat = -9999): work/aspect_2m_window.tif; at 688474, 4801954: 230.44
- GDAL Hillshade (light 315 deg, 45 deg high): work/hillshade_2m_window.tif; at 688474, 4801954: 170 = 1 + 254 * 0.665
- all three layers: 1-cell border without data at the edge of the window
```

We save the project: `Project` → `Save` (`Cmd+S`; Windows and Linux – `Ctrl+S`).

## What we got and what it means

From heights we have obtained two new properties of the slope. Slope – how steep it is. Aspect – which way it faces, that is, the direction in which the ground falls. Both are calculated over a 3 × 3 window: the height difference to the east and to the north with weights of 1–2–1. We calculated one cell by hand, and the tool gave the same number. The hillshade showed the whole slope: the burn scar lies on a ridge stretching from south to north and runs down both its sides – western and eastern.

For the study these are ready layers for the classes of the plan. Sorting the burn scar into these classes is the next step.

The limit of the result: slope belongs to a 2 × 2 m cell. A rock wall or the edge of a track gives a very steep slope in its own cell, even if the slope as a whole is gentle. Slope always depends on the cell size of the grid it was calculated from.

## Three questions

1. Why is slope calculated from eight neighbours and not from the difference between two neighbouring cells?

   :::{dropdown} Answer
   The difference between two cells includes only two heights, and an error in one of them passes entirely into the slope. With Horn's method each difference is taken over three rows or columns, and an error in one height is damped by the others.
   :::

2. Why can aspect not be averaged like height?

   :::{dropdown} Answer
   It is an angle on a circle. 359° and 1° are almost the same direction, but their average, 180°, is the opposite one. So aspect is sorted into classes.
   :::

3. Why is a hillshade not used as data for analysis?

   :::{dropdown} Answer
   Its sun is a convention – in the north-west, 45° above the horizon. The real sun on the day of an image stands somewhere else. A hillshade is for the eye; illumination for images is calculated from the real sun.
   :::

## Why we can trust it

- **Two independent routes gave the same number.** The paper calculation with the formula from the documentation and the tool agreed: slope 26.0° against 25.998°, aspect 230.5° against 230.44°.
- **The hillshade is checked with the formula.** The calculation of illumination by hand gave 170, as did the layer.
- **The direction matched the eye.** Even before any calculation, the table of heights showed that the slope faces south-west. The calculation gave south-west.
- **What has not been checked.** How accurately the elevation model represents the ground under dense shrubs these data cannot tell us; this is a limit of the model, which we discussed when we chose it.

## Worth knowing

Horn's formula does not use the height of the cell itself. The slope of a cell is calculated only from its eight neighbours, and its own height does not enter the calculation [2]. If the model is wrong by half a metre in one cell, that cell's own slope does not change – the slopes of its neighbours do. And the hillshade formula is the very one with which the research plan calculates slope illumination at the moment of each satellite image. The only difference is the sun: for the hillshade it is a convention, in the north-west, while for an image we will take the real one – its azimuth and altitude on the day and hour of acquisition.

## Programmer's tips

- **Weights of 1–2–1.** Horn's formula is two weighted differences. Remember the picture of the 3 × 3 window, and the formula will come back by itself.
- **The ratio of units is 1 only if everything is in metres.** Before calculating slope, look at the raster's metadata: what the grid is in and what the heights are in.
- **Angles are not averaged.** The average of 350° and 10° is 180°. Aspect is sorted into classes or calculated through sine and cosine.
- **`-9999` in aspect is not a number.** It means "no direction". Do not take it for a slope.
- **Check at a scale of `1:2000`.** `Identify Features` reads the grid at the resolution at which the map is shown on screen.

## New terms

| Term | What it is |
|---|---|
| Slope | the steepness of a slope: the angle between the slope and the horizontal, in degrees |
| Aspect | which way a slope faces: the azimuth of the direction down the slope, from north, clockwise |
| Azimuth | the angle from north, clockwise: 0° north, 90° east, 180° south, 270° west |
| Horn's formula | slope from a cell's eight neighbours with weights of 1–2–1 (Horn, 1981) |
| Zevenbergen–Thorne | another 3 × 3 window formula, for smooth terrain |
| Hillshade | a picture of terrain lit by a conventional sun |
| Slope illumination, cos(i) | the share of direct light an inclined surface receives; 1 means the ray is perpendicular to the slope |
| `gdaldem` | the GDAL program that calculates slope, aspect and hillshade |

## Possible mistakes

**The tool window has the fields `Elevation layer` and `Z factor`, not `Input layer`.** The tool from the `Raster terrain analysis` group is open. Close it and open `GDAL` → `Raster analysis` → `Slope`.

**The slope at our point is 48.77, not 26.** `Express slope as percent instead of degrees` was ticked: this is the slope in per cent (0.4875 · 100). Calculate again without it.

**The slope is about 90° or about 0° almost everywhere.** `Ratio of vertical units to horizontal` was changed. Set it back to `1.0`.

**The numbers in `Identify Results` are not those in the table.** The map is shown at a small scale, or the click landed in another cell. Set `1:2000` in the `Scale` field, type the point into the `Coordinate` field again and click in the centre of the map.

**North-facing slopes on the aspect layer are black and white, speckled.** This is not an error: 359° and 1° are both north, but they are drawn white and black.

**After restarting QGIS the new layer is gone.** The result was saved to a temporary file. Calculate again and choose `Save to File…`.

## Try it on your own data

Choose a cell on your own slope, write out the heights of its eight neighbours and calculate the slope and aspect with Horn's formula. Compare with the tool at a scale of `1:2000`. Look at the hillshade and find which slopes your site lies on.

## Three exercises

1. Calculate by hand the slope and aspect of a neighbouring cell – row 3, column 3 of the table (centre x = 688476, y = 4801952). Its neighbours:

   | | | |
   |---|---|---|
   | 844.32 | 845.01 | 845.61 |
   | 843.70 | 844.43 | 845.17 |
   | 843.20 | 843.84 | 844.63 |

   :::{dropdown} Answer
   East − west = (845.61 + 2 · 845.17 + 844.63) − (844.32 + 2 · 843.70 + 843.20) = 5.66 m → 0.354 m per metre. North − south = (844.32 + 2 · 845.01 + 845.61) − (843.20 + 2 · 843.84 + 844.63) = 4.44 m → 0.278 m per metre. Slope: arctan(√(0.354² + 0.278²)) = arctan(0.450) = 24.2°. The rise is towards azimuth arctan(0.354 / 0.278) = 51.9°, the aspect is 231.9°. At this point the tool gives 24.23° and 231.93°.
   :::

2. What would the slope of our first cell be in per cent?

   :::{dropdown} Answer
   0.4875 · 100 ≈ 48.75%. The tool with the per cent box ticked gives 48.77.
   :::

3. Which aspect class of the research plan does our cell with an aspect of 230.4° fall into?

   :::{dropdown} Answer
   The "west" class – from 225° to 315°. In words we called it south-west, but the classes of the plan are four 90° sectors, and 230.4° lies in the western one, right at its border.
   :::

## What we can do now

- Calculate the slope and aspect of a cell by hand with Horn's formula.
- Make slope, aspect and hillshade layers with the GDAL tools in QGIS.
- Check a tool against a calculation by hand.
- Read a hillshade: see the ridges, the valleys and the slopes a site lies on.

## What we saved

| File | Where |
|---|---|
| `slope_2m_window.tif` – the slope layer, degrees | `bustantigo/work/` |
| `aspect_2m_window.tif` – the aspect layer, degrees from north; −9999 means flat | `bustantigo/work/` |
| `hillshade_2m_window.tif` – the hillshade, light from the north-west | `bustantigo/work/` |
| the project with the terrain layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. QGIS Training Manual, 7.3 Lesson: Terrain Analysis. <https://docs.qgis.org/latest/en/docs/training_manual/rasters/terrain_analysis.html> – accessed 9 December 2026.

1. GDAL. gdaldem: Tools to analyze and visualize DEMs (slope, aspect, hillshade; the Horn and Zevenbergen–Thorne formulas; the border without a value at the edge; −9999 for flat ground). <https://gdal.org/en/stable/programs/gdaldem.html> – accessed 9 December 2026.
2. GDAL. Source code `apps/gdaldem_lib.cpp`: Horn's formula by default, hillshade 1 + 254 · cos(i). <https://github.com/OSGeo/gdal/blob/master/apps/gdaldem_lib.cpp> – accessed 9 December 2026.
3. QGIS Documentation. Processing algorithms, GDAL: Raster analysis → Aspect, Hillshade, Slope. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rasteranalysis.html> – accessed 9 December 2026.
4. Horn, B. K. P. (1981). Hill shading and the reflectance map. *Proceedings of the IEEE* 69(1): 14–47. https://doi.org/10.1109/PROC.1981.11918
5. Research plan, version 2.1: aspect and slope classes; slope illumination cos(i). Project repository, `research/analysis-plan.md`. https://doi.org/10.17605/OSF.IO/7MDUA
