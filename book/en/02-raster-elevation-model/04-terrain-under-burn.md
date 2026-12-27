---
title: "2.4 The terrain under the burn scar"
---

> **Research route.** Stage 2 of 8 – the terrain. We have slope and aspect. Today we work out what land lies under the burn scar and under the earlier fires. This is the first table of the study about the slope itself.

## Where we are

We have a slope layer and an aspect layer for the whole working window. And earlier, when we looked for this slope's past fires, we divided the 2026 burn scar into pieces by the last fire before it: burnt in 2022–2023, burnt in 2017, and not burnt according to the EFFIS database since 2016. That is a first look based on coarse EFFIS outlines, not the classes of the study itself. But it already raises an important question: if pieces with different histories lie on different land, any difference in vegetation between them could be wrongly put down to fire. The question of the lesson: what kind of land lies under the burn scar, and under each last-fire class?

## What we will have at the end

- `work/slope_class_2m_window.tif` – slope classes: 1 – under 15°, 2 – from 15° to 30°, 3 – over 30°. Later in the book, "the slope classes".
- `work/aspect4_2m_window.tif` – an intermediate raster: the four sides of a slope, without the "flat" class. Needed only for the next step.
- `work/aspect_class_2m_window.tif` – aspect classes: 1 – north, 2 – east, 3 – south, 4 – west, 5 – flat. Later in the book, "the aspect classes".
- `work/effis_294223_last_fire_terrain.gpkg` – the pieces of the burn scar by last fire, each with the number of cells of each terrain class under it. Later in the book, "the terrain by last-fire class".
- A table of the terrain under the burn scar and under each last-fire class.

## Before we start

We open the project `bustantigo/project_qgis/bustantigo.qgz`. In the `Layers` panel, we tick the layer `effis_294223_last_fire`: we will need it as outlines. The layers `slope_2m_window` and `aspect_2m_window` should be in the project; whether they are visible does not matter.

## Research

**Why the project needs this.** The research plan wrote down the slope classes before any calculation [4]. Aspect: north (from 315° to 45°), east (45°–135°), south (135°–225°), west (225°–315°), and "flat", where the slope is less than 5°. Slope: under 15°, from 15° to 30°, over 30°. We will compare burnt with unburnt within these classes. Today, for the first time, we look at how much of each class lies under the burn scar, and whether it is spread equally between pieces with different fire histories.

**What is known.** Aspect cannot be averaged: it is an angle on a circle, and the average of 350° and 10° is 180°, south. So the terrain under an outline is described not by an average but by the shares of classes: how many cells of each class fall under the outline. A cell is a 2 × 2 m square, that is, 4 m², so the number of cells gives the area directly. QGIS has two tools for this: `Reclassify by table` turns the numbers of a raster into classes by a table, and `Zonal histogram` counts how many cells of each value lie under each outline [1].

**The options.**

1. **The average over an outline.** One tool, and each piece gets a mean slope and a mean aspect. But mean aspect cannot be calculated, and mean slope hides the main thing: half of a piece may be gentle and half a cliff.
2. **Turn the raster into polygons and intersect them with the outlines.** We would get an exact map of the classes, but it means millions of small polygons, and intersecting them takes a long time.
3. **Raster classes and a count of cells under the outlines.** First we turn slope and aspect into the plan's classes, then we count the cells of each class under each piece of the burn scar.

**Our choice and why.** The third route: it answers exactly the plan's question – how much of each class – and works directly with the grid, without unnecessary conversions. We make the slope and aspect classes with the `Reclassify by table` tool, the "flat" class with the GDAL raster calculator, and the count with `Zonal histogram`.

**What could mislead us, and how we will notice.**

- **A value exactly on a boundary.** Where does a slope of exactly 15° go – into the first class or the second? We take one rule for all the tables: the lower boundary belongs to the class, the upper does not. 15° is already the second class. Check: we choose the rule in the tool window, the same one for both tables.
- **North lies on both sides of zero.** The north class is from 315° to 360° and from 0° to 45°. In the table this is two rows with the same code. Check: the aspect table has five rows, not four.
- **"Flat" is decided by slope, not aspect.** A gentle place has an aspect, but for the plan it does not matter: a slope under 5° is the "flat" class, whichever way it faces. Check: a separate step with the calculator.
- **Perfectly flat ground.** Where the slope is exactly 0°, a cell has no direction, and GDAL writes "no data" (−9999) for its aspect. Where an input is "no data", the calculator returns "no data", not class 5. Check: the cell sums by slope and by aspect under the burn scar must match; ours do, so there are no such cells.
- **The "no data" code.** If "no data" coincides with a class code, the class disappears. The classes are 1 to 5, "no data" is 0.
- **A cell at the edge of an outline.** A cell either goes into the count whole or not at all. So the area by cells is close to the area of the outline but need not match it to the hundredth. Check: we compare the sum of cells under the burn scar with the area of the outline.
- **Coarse EFFIS outlines.** The pieces by last fire were built from EFFIS outlines. This is a first look, not the classes of the study: we will take the real fire history of the slope later from a ready-made dataset built on Landsat images, and check it. Check: we say so in the conclusions.

![The classes of the research plan: slope – codes 1, 2, 3 (under 15°, 15–30°, over 30°); aspect – north 1, east 2, south 3, west 4, "flat" 5 when the slope is under 5°; north takes up 315°–360° and 0°–45°; 0 means no data](../../images/ch02-04-class-key.svg)

## How to do it

### Step 1. Slope classes

**Why.** To turn slope in degrees into the plan's three classes.

**Data**

- Raster: `slope_2m_window` (the slope layer).
- Class table:

| Minimum | Maximum | Value |
|---|---|---|
| 0 | 15 | 1 |
| 15 | 30 | 2 |
| 30 | 90 | 3 |

Slope is never more than 90°, so the upper boundary of the last class is 90.

1. Menu `Processing` → `Toolbox`. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the `Processing Toolbox` panel we type `reclassify`. In the `Raster analysis` group we open `Reclassify by table` with a double click.
3. `Raster layer`: `slope_2m_window`. `Band number`: `Band 1 (Gray)`.
4. `Reclassification table`: we click `…` to the right of the field. The `Reclassification table` panel opens right inside the window, with the columns `Minimum`, `Maximum`, `Value`. We click `Add Row` three times. With a double click on a cell we enter the numbers from the table above. We click `OK` – the panel closes, and the field now says `Fixed table (3x3)`.
5. If the fields below are not visible, we expand `Advanced Parameters` at the top of the window.
6. `Output NoData value`: `0`. Zero is not used by any class.
7. `Range boundaries`: `min <= value < max` – the lower boundary belongs to the class, the upper does not.
8. The box `Use NoData when no range matches value` – we tick it. If a number falls into no class, let it be "no data" rather than the old value.
9. `Output data type`: `Byte` – whole numbers from 0 to 255. That is enough for codes from 1 to 5, and the file is four times smaller.
10. `Reclassified raster`: `…` → `Save to File…` → folder `bustantigo/work/`, name `slope_class_2m_window.tif` → `Save`.
11. `Run`, then `Close`.

The layer `slope_class_2m_window` has appeared in the `Layers` panel: three shades of grey instead of a smooth scale.

### Step 2. The four sides of a slope

**Why.** To turn aspect into four sides: north, east, south, west.

**Data**

- Raster: `aspect_2m_window` (the aspect layer).
- Class table – five rows, because north lies on both sides of zero:

| Minimum | Maximum | Value |
|---|---|---|
| 0 | 45 | 1 |
| 45 | 135 | 2 |
| 135 | 225 | 3 |
| 225 | 315 | 4 |
| 315 | 361 | 1 |

Why 361? Aspect can be exactly 360° – that is north too. Under the rule "the upper boundary does not belong", with a boundary of 360 such a cell would fall into no class.

1. In `Processing Toolbox` we open `Raster analysis` → `Reclassify by table` again.
2. `Raster layer`: `aspect_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Reclassification table`: `…` → `Add Row` five times → we enter the table above → `OK`. The field says `Fixed table (5x3)`.

![The Reclassification table panel: five rows – 0–45 → 1, 45–135 → 2, 135–225 → 3, 225–315 → 4, 315–361 → 1](../../images/ch02-04-fixed-table.jpg)

4. `Output NoData value`: `0`. `Range boundaries`: `min <= value < max`. The box `Use NoData when no range matches value` is ticked. `Output data type`: `Byte`.
5. `Reclassified raster`: `…` → `Save to File…` → `bustantigo/work/`, name `aspect4_2m_window.tif` → `Save`.
6. `Run`, then `Close`.

The layer `aspect4_2m_window` has appeared. This is an intermediate raster: it does not yet have the "flat" class.

### Step 3. The "flat" class

**Why.** Where the slope is under 5°, to put code 5 instead of the side of the slope.

**Data**

- Raster A: `aspect4_2m_window` – the four sides.
- Raster B: `slope_2m_window` – slope in degrees.
- Formula: `A*(B>=5)+5*(B<5)`.

How to read the formula. `(B>=5)` is 1 where the slope is 5° or more, and 0 where it is less. `(B<5)` is the opposite. So on a slope the side `A` stays, and on flat ground we get 5. This is how conditions are written in `Raster calculator` [2]: it is the syntax of the `gdal_calc` program [3].

1. In the `Processing Toolbox` search field we type `raster calculator`. We open `GDAL` → `Raster miscellaneous` → `Raster calculator` with a double click.
2. `Input layer A`: `aspect4_2m_window`. `Number of raster band for A`: `Band 1 (Gray)`.
3. `Input layer B`: `slope_2m_window`. `Number of raster band for B`: `Band 1 (Gray)`.
4. We leave the fields for layers C, D, E, F empty.
5. `Calculation in gdalnumeric syntax using +-/* or any numpy array functions (i.e. logical_and())`: we delete what is written there (`A*2`) and type exactly `A*(B>=5)+5*(B<5)`.
6. `Set output NoData value`: `0`.
7. `Output raster type`: `Byte`.
8. `Calculated`: `…` → `Save to File…` → `bustantigo/work/`, name `aspect_class_2m_window.tif` → `Save`.
9. `Run`, then `Close`.

![The Raster Calculator window: formula A*(B>=5)+5*(B<5), Set output NoData value – 0, Output raster type – Byte, output – aspect_class_2m_window in work/](../../images/ch02-04-raster-calculator.jpg)

The layer `aspect_class_2m_window` has appeared – the aspect classes. Under the burn scar we see what we read from the hillshade: a ridge from south to north and slopes facing west and east.

![QGIS: the aspect classes in shades of grey under the outline of the 2026 burn scar. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-04-aspect-classes.jpg)

**Check.** We go back to the cell for which we calculated slope and aspect by hand: slope 26.0°, aspect 230.4°. In the `Coordinate` field we type `688474,4801954`, Enter; in the `Scale` field, `1:2000`, Enter. `Identify Features` → a click in the centre of the map. `slope_class_2m_window` has `2` in `Band 1` (from 15° to 30°), and `aspect_class_2m_window` has `4` (west, from 225° to 315°). That is as it should be.

### Step 4. We count the cells under the pieces of the burn scar

**Why.** To find out how many cells of each class lie under each piece of the burn scar.

**Data**

- Outlines: `effis_294223_last_fire` – the 2026 burn scar divided by last fire. Five pieces; the `layer` field holds the class: `last_2022_2023`, `last_2017` or `no_fire_since_2016`.
- Rasters: `slope_class_2m_window` and `aspect_class_2m_window`.

`Zonal histogram` adds fields to each outline – one for each code of the raster. Each field records how many cells with that code fall under the outline. A cell is counted if its centre lies inside the outline.

![Counting cells under an outline: a cell is counted if its centre is inside the outline; Zonal histogram adds a field for each code (slope_1, slope_2, slope_3); area = number of cells × 4 m²](../../images/ch02-04-zonal-count.svg)

**The first count – slope classes.**

1. In the `Processing Toolbox` search field we type `zonal histogram`. In the `Raster analysis` group we open `Zonal histogram` with a double click.
2. `Raster layer`: `slope_class_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Vector layer containing zones`: `effis_294223_last_fire`.
4. `Output column prefix`: we delete `HISTO_` and type `slope_`. The fields will be called `slope_1`, `slope_2`, `slope_3`.
5. `Output zones`: we leave `[Create temporary layer]` – this is an intermediate result.
6. `Run`, then `Close`.

A temporary layer, `Output zones`, has appeared.

**The second count – aspect classes, added to the same layer.**

1. We open `Raster analysis` → `Zonal histogram` again.
2. `Raster layer`: `aspect_class_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Vector layer containing zones`: `Output zones` – the layer from the first count.
4. `Output column prefix`: `aspect_`.
5. `Output zones`: `…` → `Save to File…` → `bustantigo/work/`, name `effis_294223_last_fire_terrain.gpkg` → `Save`.
6. `Run`, then `Close`.

The layer `effis_294223_last_fire_terrain` has appeared. The temporary `Output zones` is no longer needed: right-click it → `Remove Layer…` → `OK`.

### Step 5. We read the table and add up by class

**Why.** To get the answer to the question of the lesson.

1. Right-click the layer `effis_294223_last_fire_terrain` → `Open Attribute Table`.
2. We look at the columns `layer`, `slope_1`, `slope_2`, `slope_3`, `aspect_1` … `aspect_5`.

We have five rows (your rows may be in a different order):

| `layer` | `slope_1` | `slope_2` | `slope_3` | `aspect_1` | `aspect_2` | `aspect_3` | `aspect_4` | `aspect_5` |
|---|---|---|---|---|---|---|---|---|
| last_2017 | 1732 | 34595 | 56348 | 12291 | 55282 | 25084 | 7 | 11 |
| last_2017 | 90262 | 394357 | 223059 | 168740 | 88444 | 91810 | 349676 | 9008 |
| last_2022_2023 | 0 | 3384 | 6488 | 0 | 0 | 166 | 9706 | 0 |
| last_2022_2023 | 1614 | 35048 | 33078 | 51094 | 150 | 0 | 18496 | 0 |
| no_fire_since_2016 | 38339 | 306938 | 525318 | 213150 | 221287 | 203253 | 229259 | 3646 |

The 2017 and 2022–2023 classes have two pieces each: we add their rows together. For example, for 2017 in slope class 1: 1,732 + 90,262 = 91,994 cells. The area is cells × 4 m²: 91,994 × 4 = 367,976 m², that is, 36.80 ha.

Then we divide each number by the total of its row – on a calculator or in an Excel table – and get the shares. This is what we got:

**Slope, share of cells:**

| Last-fire class | Area, ha | under 15° | 15°–30° | over 30° |
|---|---|---|---|---|
| 2022–2023 | 31.84 | 2.0% | 48.3% | 49.7% |
| 2017 | 320.14 | 11.5% | 53.6% | 34.9% |
| no EFFIS fire since 2016 | 348.24 | 4.4% | 35.3% | 60.3% |
| whole burn scar | 700.22 | 7.5% | 44.2% | 48.2% |

**Aspect, share of cells:**

| Last-fire class | north | east | south | west | flat |
|---|---|---|---|---|---|
| 2022–2023 | 64.2% | 0.2% | 0.2% | 35.4% | 0.0% |
| 2017 | 22.6% | 18.0% | 14.6% | 43.7% | 1.1% |
| no EFFIS fire since 2016 | 24.5% | 25.4% | 23.3% | 26.3% | 0.4% |
| whole burn scar | 25.4% | 20.9% | 18.3% | 34.7% | 0.7% |

![The terrain under the 2026 burn scar by the last fire before it: the shares of slope and aspect classes for 2017, 2022–2023, "no EFFIS fire since 2016" and the whole burn scar. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch02-04-terrain-by-class.svg)

**Check.** We add up all the cells of one terrain property – for example, `slope_1` + `slope_2` + `slope_3` over all five rows. We get 1,750,560 cells × 4 m² = 7,002,240 m² = 700.22 ha. The same table has the field `area_utm_ha`, with the areas of the pieces from their outlines; their sum is 700.23 ha. The difference of a hundredth of a hectare comes from the cells at the edge of an outline, which are counted whole or not at all.

### Step 6. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Terrain under the burn — <today's date>
- classes from the research plan; rule min <= value < max; no data = 0; Byte
- work/slope_class_2m_window.tif: 1 = below 15, 2 = 15-30, 3 = above 30 deg
- work/aspect_class_2m_window.tif: 1 N, 2 E, 3 S, 4 W, 5 flat (slope below 5 deg); GDAL calc A*(B>=5)+5*(B<5)
- check at 688474, 4801954: slope class 2, aspect class 4
- Zonal histogram on effis_294223_last_fire -> work/effis_294223_last_fire_terrain.gpkg
- whole burn: 1750560 cells = 700.22 ha (outlines 700.23 ha); slope 7.5 / 44.2 / 48.2 %; aspect N 25.4, E 20.9, S 18.3, W 34.7, flat 0.7 %
- no EFFIS fire since 2016: slope above 30 deg 60.3 %, aspects about equal; 2017: west 43.7 %; 2022-2023: north 64.2 %
```

We save the project: `Project` → `Save` (`Cmd+S`; Windows and Linux – `Ctrl+S`).

## What we got and what it means

We turned slope and aspect into the classes of the research plan and counted how much of each class lies under the burn scar and under each last-fire class. The 2026 burn scar is a steep slope: almost half its area is steeper than 30°, and less than a tenth is gentler than 15°. There is almost no flat ground – 0.7%. The slopes of the burn scar most often face west.

The main thing is that pieces with different histories lie on different land. The part where EFFIS saw no fires since 2016 is the steepest – 60% steeper than 30° – and faces all directions about equally. The part that burnt in 2017 is gentler and more often faces west. The small 2022–2023 piece faces mostly north. If the vegetation in these pieces later turns out to differ, part of the difference may come from the terrain, not from fire. That is why the research plan compares burnt and unburnt within the same slope class.

The limit of the result: the pieces were built from EFFIS outlines – this is a first look, not the classes of the study. The numbers describe these outlines. We will later take the fire history of the slope from a ready-made dataset built on Landsat images and then calculate the terrain for the real classes.

## Three questions

1. Why did we not calculate the mean aspect of each piece of the burn scar?

   :::{dropdown} Answer
   Aspect is an angle on a circle. The average of 350° and 10° is 180°, south, although both directions are northern. So we calculate the shares of classes.
   :::

2. Why is the "flat" class defined by slope and not by aspect?

   :::{dropdown} Answer
   A gentle place has an aspect, but it hardly affects the sun, water and fire. The research plan separates such places by a slope of under 5°, whichever way they face.
   :::

3. Why does the difference in terrain between the last-fire classes matter for the study?

   :::{dropdown} Answer
   If pieces with different histories lie on different slopes, the terrain rather than fire may produce a difference in vegetation. So we compare within the same slope class.
   :::

## Why we can trust it

- **The classes were written down in advance.** The class boundaries come from the research plan, registered before any calculations. We did not choose them to suit the numbers.
- **The cell is checked.** Our cell with a slope of 26.0° and an aspect of 230.4° fell into slope class 2 and aspect class 4 – exactly where the plan's boundaries put it.
- **The area matches.** The cells under the burn scar give 700.22 ha, the outlines 700.23 ha.
- **The rows match.** In each row the sum of the `slope_` fields equals the sum of the `aspect_` fields: these are the same cells, sorted in two ways. We check it on any row.
- **What has not been checked.** How well the EFFIS outlines divide the burn scar by last fire these data cannot tell us; the fire history since 1985 will show that.

## Worth knowing

Looking at these tables, it is tempting to move the class boundaries. Almost half the burn scar is steeper than 30° – why not set the boundary at 35°, so that the classes are more even? That is exactly why the classes were written into the plan before the calculations and registered: boundaries adjusted to the data can create a difference that is not there, or hide one that is. Scientists call this researcher degrees of freedom: choices made after the numbers are visible make it possible to "find" almost any difference [5].

## Programmer's tips

- **One boundary rule for all tables.** `min <= value < max` – the lower boundary belongs, the upper does not.
- **Circular quantities take two rows.** North from 315° to 45° is written as two rows with the same code.
- **"No data" goes outside the codes.** If the classes are 1 to 5, "no data" is 0.
- **`Byte` for classes.** Whole codes from 0 to 255 take one byte instead of four.
- **The field prefix.** In `Zonal histogram`, set your own prefix: `slope_`, `aspect_`. Otherwise, after the second count, you cannot tell which field means what.
- **Cells are area.** Number of cells × cell area = area of the class.

## New terms

| Term | What it is |
|---|---|
| Reclassification | replacing the numbers of a raster with class codes according to a table of boundaries |
| Class, class code | a group of values and its number: for example, a slope from 15° to 30° is code 2 |
| `Reclassify by table` | a QGIS tool: raster classes by a `Minimum` – `Maximum` – `Value` table |
| Boundary rule, `Range boundaries` | which boundary of a class belongs to the class and which does not |
| Raster calculator, `Raster calculator` | a GDAL tool: a new raster from a formula using other rasters |
| `Byte` | a raster number type: whole numbers from 0 to 255, one byte per cell |
| `Zonal histogram` | a QGIS tool: the number of cells of each raster value under each outline |
| Researcher degrees of freedom | choosing the method or the boundaries after the results are already visible |

## Possible mistakes

**The fields are called `HISTO_1`, `HISTO_2`…** No prefix was set. Count again with the prefix `slope_` or `aspect_`.

**The aspect classes have "no data" patches in the north.** The last row of the table has a boundary of 360, not 361: an aspect of exactly 360° fell into no class.

**The calculator reports an error in the formula.** The formula must be written exactly, with the Latin letters `A` and `B` and the signs `>=` and `<`: `A*(B>=5)+5*(B<5)`.

**The row totals do not add up to 700 ha.** The wrong layer of outlines was used for the count. You need `effis_294223_last_fire`, and the same set of pieces for the first and second counts.

## Try it on your own data

Turn the slope and aspect of your own site into classes and run `Zonal histogram` under your own outlines. Compare the area by cells with the area of the outlines. See whether the land is the same under the parts of the site you intend to compare.

## Three exercises

1. How many hectares of the burn scar are steeper than 30°?

   :::{dropdown} Answer
   `slope_3` over all rows: 56,348 + 223,059 + 6,488 + 33,078 + 525,318 = 844,291 cells × 4 m² = 3,377,164 m² = 337.72 ha.
   :::

2. Which last-fire class has the most north-facing slopes – by share and by area?

   :::{dropdown} Answer
   By share, 2022–2023 (64.2%). By area, "no EFFIS fire since 2016": 213,150 cells = 85.26 ha, against 20.44 ha for 2022–2023 and 72.41 ha for 2017. Share and area answer different questions.
   :::

3. Which aspect class will a cell with a slope of 4.9° and an aspect of 180° fall into?

   :::{dropdown} Answer
   Class 5, "flat". The slope is under 5°, and the side of the slope no longer matters.
   :::

## What we can do now

- Turn a raster into classes by a table of boundaries.
- Handle a circular quantity: north in two rows, no averaging of angles.
- Build a new raster from a formula using two rasters.
- Count the cells of each class under outlines and turn them into areas and shares.

## What we saved

| File | Where |
|---|---|
| `slope_class_2m_window.tif` – slope classes 1–3 | `bustantigo/work/` |
| `aspect4_2m_window.tif` – intermediate: four sides | `bustantigo/work/` |
| `aspect_class_2m_window.tif` – aspect classes 1–5 | `bustantigo/work/` |
| `effis_294223_last_fire_terrain.gpkg` – the terrain by last-fire class | `bustantigo/work/` |
| the project | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. QGIS Training Manual, 7.3 Lesson: Terrain Analysis (7.3.10 Reclassifying the Raster). <https://docs.qgis.org/latest/en/docs/training_manual/rasters/terrain_analysis.html> – accessed 9 December 2026.

1. QGIS Documentation. Processing algorithms, QGIS: Raster analysis → Reclassify by table, Zonal histogram. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/rasteranalysis.html> – accessed 9 December 2026.
2. QGIS Documentation. Processing algorithms, GDAL: Raster miscellaneous → Raster calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html> – accessed 9 December 2026.
3. GDAL. gdal_calc: command line raster calculator with numpy syntax. <https://gdal.org/en/stable/programs/gdal_calc.html> – accessed 9 December 2026.
4. Research plan, version 3.0: aspect and slope classes. Project repository, `research/analysis-plan.md`. https://doi.org/10.17605/OSF.IO/7MDUA
5. Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). False-positive psychology: undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science* 22(11): 1359–1366.
