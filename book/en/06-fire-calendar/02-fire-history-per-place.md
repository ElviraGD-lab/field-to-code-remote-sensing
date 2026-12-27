---
title: "6.2 How many times and when every place burnt"
---

> **Research route.** Stage 6 of 8 – the fire calendar. The ready-made ESFire30 fire history has been checked on Allande and Tineo: almost everything in it really did burn, and what it misses is mostly small fires. Today we add our 2026 fire to it and turn the list of fires into the history of every place: how many times it burnt and in which years. The next step is the patches and the boundary of the study area in which we will answer the questions.

## Where we are

We have two layers of fire. The first is `esfire30_search`: 2,669 fires of 1985–2025 from ESFire30 that touch Allande and Tineo. Each fire has a `year` field. The second is our 2026 burnt area map, `burn_rbr`: a raster in which a pixel of 1 is burnt and 0 is not burnt.

Both layers answer the question "where did it burn in such-and-such a year". Our question is different: what fire did to a place that burnt many times. For that we have to turn the data round: not "fire → where" but "place → when and how many times".

A simple example. The slope below Bustantigo burnt in 2017 and in 2026. In the ESFire30 layer this is one record – the 2017 fire. On the 2026 map it is burnt pixels. Nowhere is it written yet that this is the same place and that it burnt twice. Today we write it down.

The question of the lesson: **how many times, and in which years since 1985, has every place burnt?**

## Why this matters for the whole study

Each of the three questions of the study compares places with different fire histories:

- **Does shrub come back?** We need to know how many years have passed since the last fire.
- **Does pasture stay?** The same: what grows six or more years after a fire.
- **Does bare ground open up?** We need to compare places that burnt once, twice, and three or more times.

So every place must have three things recorded: the fire years, their number and the year of the last fire. Without this we can build neither the groups "0, 1, 2, 3 or more fires" nor the count of years since fire.

## What we will have at the end

- The file `work/fire_2026.gpkg`: the 2026 fire in the same form as the ESFire30 fires – an outline with the field `year` = 2026.
- The file `work/fires_1985_2026.gpkg`: all the fires of 1985–2026 in one layer.
- The file `work/fire_history.gpkg` – **the main result**: the land cut into pieces, each piece with its own set of fire years. Fields: `fire_years` (the years separated by commas), `n_fires` (how many times it burnt), `last_year` (the year of the last fire).
- The intermediate files of the steps – also in `work/`, listed at the end of the lesson.
- An answer to how much of the land under the 2026 fire had burnt before, and how many times.

Skill: laying many overlapping outlines on top of each other and gathering, for each place, what lies on it.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project needs the layers `esfire30_search` and `burn_rbr`.
- About 200 MB of disk space.
- Time: two hours. Two steps take a long time to calculate: the overlay about a minute, gathering the pieces two to three minutes.

## Research

### A fire and a place are different things

We look at the ESFire30 layer on the map. The outlines lie on top of each other like sheets of tracing paper: the 1995 fire, on top of it the 2005 fire, on top of that the 2017 one. Where three sheets lie on top of each other, the place burnt three times. Where there is one, once.

We need to cut this stack so that each little piece of land knows how many sheets lie over it and which sheets they are. That is the history of the place.

### How to cut the stack: the options

1. **A raster.** We could divide the land into cells and count, for each cell, how many outlines cover it. This is simple, but a cell is not a place: the boundary of a fire will run through the middle of a cell, and whether the cell burnt would have to be decided by a "more than half" rule. Above all, a raster does not say by itself which years lie in a cell, and we need the years: the time since a fire is calculated from them.
2. **Picking outlines one by one.** For each place we could select all the outlines that cover it. For one point this works – that is what we did in past lessons. For all the land of Allande and Tineo it does not: there are thousands of places.
3. **An overlay of outlines (Union).** The `Union` tool cuts every outline along the lines of all the others. What comes out is pieces, inside each of which the set of outlines is the same. This is exactly what we need, and with no loss of precision: the boundaries remain the boundaries of fires, not of cells.

We choose the overlay. We will need a raster too, but later: when we measure the height of vegetation on the laser-scanning grid, we will move the finished fire history onto the same grid.

### How an overlay of one layer works

Usually `Union` overlays two layers. If we give it one layer, it overlays that layer on itself. Here is what it does, in a simple example. There are two squares, the 1995 fire and the 2017 fire, overlapping at one corner. `Union` will give:

- a piece that burnt only in 1995 – with the record "1995";
- a piece that burnt only in 2017 – with the record "2017";
- and **two identical pieces** where they overlap: one with the record "1995" and the other with the record "2017".

The last point matters. The tool does not write "1995 and 2017" in one row. In the overlap it puts as many copies of the piece as there were outlines covering it, and gives each copy the data of its own outline. So after the overlay we need one more step: to gather identical pieces into one and write all their years together. The `Aggregate` tool does this.

### How to tell that pieces are identical

Copies of one piece coincide exactly: they have the same corners with the same coordinates. QGIS can write the shape of a feature as text – a list of the coordinates of its corners. This text is called WKT (Well-Known Text), and the expression that produces it is `geom_to_wkt($geometry)`. Identical pieces have identical text; different pieces have different text. So if we gather the pieces by this text, each group is one place with all its fires.

### The 2026 fire must become an outline like the others

ESFire30 is outlines. Our 2026 map is a raster. To overlay them together, we turn the raster into outlines and then do what the study plan says: the 2026 fire enters the history as burnt patches of at least 5 hectares. Five hectares is the smallest fire ESFire30 draws. If we kept smaller patches for 2026, that year would "see better" than the others, and places that burnt in 2026 would get extra fires compared with places that burnt in 1990.

A patch is burnt pixels that touch each other. They can touch by a side or by a corner. By the plan we count corners too – this is called 8-connectedness: a pixel has eight neighbours, four along its sides and four at its corners.

A pixel of our map is 20 × 20 m, that is, 400 m². Five hectares is 50,000 m². 50,000 / 400 = 125 pixels. A 2026 patch stays in the history if it has at least 125 burnt pixels.

### What could mislead us

- **Invalid geometry.** Patches built with 8-connectedness can touch themselves at a corner, and for programs such a shape is "invalid": its boundary crosses itself at one point. Overlay tools stop on such a shape. We will notice this from the error message and fix it with the `Fix geometries` tool.
- **Overlay slivers.** The outlines of different years were drawn on slightly different pixel grids, and when they are converted to the coordinate reference system of our project, their edges shift by fractions of a metre. In such places the overlay produces sliver pieces smaller than a square metre, and sometimes even lines with no area at all. We remove the lines and the empty shapes straight away: they are not places. We keep the small pieces – what counts as a patch will be decided next, by the 5 hectare rule.
- **The same year twice.** If two outlines of the same year overlap, the place did not burn twice. So we count not the number of outlines but the number of **different** years.
- **The order of the years.** The years of a piece are written in the order in which the tool met the copies. One place may get "2026,2017", and its neighbour with the same history "2017,2026". For the program these are two different texts. So at the end we sort the years in ascending order.

## The whole path of the lesson as one story

First we turn the 2026 burnt area map into outlines. Each patch of burnt ground and each patch of unburnt land becomes a separate polygon; we count as neighbours pixels that touch by a side as well as by a corner.

Of these polygons we keep only the burnt ground, and only patches of at least 125 pixels – at least 5 hectares. That way 2026 enters the history by the same rule by which ESFire30 draws its years. The remaining patch touches itself at a corner, and programs consider its geometry invalid; we fix it. Then we give the patch its year – 2026. Now the 2026 fire looks exactly like an ESFire30 fire: an outline with a `year` field.

We put it together with all the ESFire30 fires in one layer. The result is a stack of 2,670 outlines from 1985–2026.

We cut the stack with the `Union` tool, overlaying it on itself. In each overlap there appear as many identical pieces as there were fires covering it, each piece with the year of its own fire. The overlay leaves rubbish – lines with no area, empty shapes and a couple of invalid geometries. We fix the geometries and throw away everything that has no area.

We gather identical pieces into one by the text of their shape. For each gathered piece we write three fields: all the different years separated by commas, the number of different years, and the latest year. Finally we sort the years in ascending order, so that identical histories are written identically.

We check the result in two ways. The first is arithmetic: if we multiply each piece by its number of fires and add them up, we should get the sum of the areas of all the original fires, since each fire has been cut into pieces with nothing left over. The second is a point we know from past lessons: on the slope below Bustantigo the history should show the 2017 fire known from EFFIS, and the 2026 fire.

## How to do it

### Step 1. The 2026 burnt area map – into outlines

**What we do and why.** The `Polygonize (raster to vector)` tool draws round each patch of identical pixels and makes a polygon of it. In a field that we will call `DN` it writes the value of the patch's pixels: 1 – burnt, 0 – not burnt. We tick 8-connectedness because the plan requires it: pixels that touch at a corner are one patch.

**Data**

- `burn_rbr` – the 2026 burnt area map from RBR with a threshold of 0.04; 250 × 300 pixels of 20 m; 17,701 burnt pixels.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Project` | `Save` | the project is saved |
| 2 | menu `Processing` | `Toolbox` (macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`) | the `Processing Toolbox` panel |
| 3 | the panel's search field | type `polygonize`; in the `GDAL` → `Raster conversion` group, double-click `Polygonize (raster to vector)` | the `Polygonize (Raster to Vector)` window |
| 4 | `Input layer` | choose `burn_rbr` | |
| 5 | `Band number` | leave `Band 1` | |
| 6 | `Name of the field to create` | leave `DN` | |
| 7 | `Use 8-connectedness` | tick it | |
| 8 | `Vectorized`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `rbr_polygons`, type `GPKG files (*.gpkg)` → `Save` | the field shows the path to `rbr_polygons.gpkg` |
| 9 | window | `Run`; wait for the completion message at the bottom of the window, then `Close` | the layer `rbr_polygons` |
| 10 | `Layers` panel | right-click `rbr_polygons` → `Show Feature Count` | `[71]` |

**Check.** Right-click `rbr_polygons` → `Open Attribute Table`. The `DN` column holds the values 0 and 1. Menu `Edit` → `Select` → `Select Features by Expression…`, expression `"DN" = 1` → `Select Features`, `Close`. The table title shows `Selected: 37`. Clear the selection: menu `Edit` → `Select` → `Deselect Features from All Layers`.

**What we saw and what it means.** The map fell apart into 71 patches: 37 patches of burnt ground and 34 patches of unburnt land. The unburnt patches are the land around the fire and the islands inside it. There are 37 burnt patches although there is only one fire: next to the large patch lie single pixels and small groups – edges where the threshold ran through the noise, or scraps that the fire reached separately.

### Step 2. We keep burnt patches of at least 5 hectares

**What we do and why.** Of the 71 polygons we choose those that are both burnt and at least 125 pixels.

How do we count the pixels of a polygon? We divide its area in square metres by the area of one pixel, 400 m². We take the area with the expression `area($geometry)` – the area on the plane, in the metres of our project, in which the pixels themselves are drawn. There is a similar expression, `$area`, but it calculates the area on the Earth's ellipsoid, and for a 20 × 20 m square it will come out not exactly 400 m² but slightly more or less. To count pixels we need the flat area. We round the result of the division with the `round` function: a fraction like 124.99999 is calculation noise, not a quarter of a pixel.

An example by hand. A patch has 17,581 pixels. Its area is 17,581 × 400 = 7,032,400 m². We divide back: 7,032,400 / 400 = 17,581 ≥ 125 – the patch stays. A single pixel: 400 / 400 = 1 < 125 – it goes.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group, double-click `Extract by expression` | the `Extract by Expression` window |
| 2 | `Input layer` | choose `rbr_polygons` | |
| 3 | `Expression` | type `"DN" = 1 AND round(area($geometry) / 400) >= 125` | |
| 4 | `Matching features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fire_2026_patches`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | leave `[Skip output]` | |
| 6 | window | `Run`, then `Close` | the layer `fire_2026_patches` |
| 7 | `Layers` panel | right-click `fire_2026_patches` → `Show Feature Count` | `[1]` |

**Check.** The `Statistics` panel (menu `View` → `Panels` → `Statistics`): in the top list, the `fire_2026_patches` layer; in the second list, the `ε` button on the right, and in the expression window type `area($geometry)` → `OK`. The `Sum` row shows `7032400` m²: 17,581 pixels × 400 m² = 703.24 ha.

**What we saw and what it means.** One patch remains – the fire itself. The other 36 burnt patches together are 120 pixels: 17,701 − 17,581 = 120, which is 4.8 ha. They will not enter the history: ESFire30 does not draw such small fires in any year, and we keep 2026 under the same rule.

### Step 3. We fix the geometry of the patch

**What we do and why.** The patch has a place where two of its parts touch each other only at the corner of a pixel. 8-connectedness said: this is one patch. But at this point the boundary of the polygon passes through itself, like a figure eight. By the rules of geometry such a shape is invalid. If we give it to an overlay tool, the tool will stop with a message that the feature `has invalid geometry`.

The `Fix geometries` tool rewrites an invalid shape according to the rules without changing its area. The `Structure` repair method keeps the shape as an area: out of the "figure eight" it makes several parts of one feature, touching at a point. The other method, `Linework`, rebuilds the shape from the lines of its boundary – it is needed when the lines themselves are broken, and our lines are fine.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `fix geometries`; in the `Vector geometry` group, double-click `Fix geometries` | the `Fix Geometries` window |
| 2 | `Input layer` | choose `fire_2026_patches` | |
| 3 | `Repair method` | choose `Structure` | |
| 4 | `Fixed geometries`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fire_2026_valid`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | window | `Run`, then `Close` | the layer `fire_2026_valid` |

**Check.** The `Statistics` panel, layer `fire_2026_valid`, the `ε` button, expression `area($geometry)` → `OK`: `Sum` is still `7032400`. Then `Identify Features`, a click inside the `fire_2026_valid` patch, open `(Derived)`: the `Parts` line shows `4`.

**What we saw and what it means.** The area is the same to the square metre – so the repair cut nothing off and added nothing. The patch has become one feature of four parts: the parts that touched only at a corner are now recorded separately but remain one fire.

### Step 4. We give the patch its year

**What we do and why.** The ESFire30 fires have a `year` field. For the 2026 fire to go into one stack with them without losing its year, we give it the same field with the same name. We use `Field calculator` from the `Processing Toolbox`: it saves the result straight into a new file.

In this window the field types have different names from those in the field calculator of the attribute table. Here a whole number is called `Integer (32 bit)`. It is the same as `Whole Number (integer)` in the attribute table: a whole number with no fractional part. Do not choose `Integer List` – that is a list of numbers in one cell, and a year will not be written into it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `field calculator`; in the `Vector table` group, double-click `Field calculator` | the `Field Calculator` window |
| 2 | `Input layer` | choose `fire_2026_valid` | |
| 3 | `Field name` | type `year` | |
| 4 | `Result field type` | choose `Integer (32 bit)` | |
| 5 | `Result field length` | leave `0` | |
| 6 | `Formula` | type `2026` | |
| 7 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fire_2026`, type `GPKG files (*.gpkg)` → `Save` | |
| 8 | window | `Run`, then `Close` | the layer `fire_2026` |

**Check.** Right-click `fire_2026` → `Open Attribute Table`: one row, the fields `fid`, `DN`, `year`; `year` holds `2026`.

**What we saw and what it means.** The 2026 fire is now recorded in the same way as each ESFire30 fire: an outline and a year. We no longer need the `DN` field with its one, but it does no harm either.

### Step 5. All the fires of 1985–2026 in one layer

**What we do and why.** We put the 2,669 ESFire30 fires and the 2026 fire into one layer. We already know the `Merge vector layers` tool. One difference: we untick `Add source layer information`. The `esfire30_search` layer already has the fields `layer` and `path` – they were written by this same tool when we merged the ESFire30 years, and they hold the name of the source file of each year. If we left the box ticked, the tool would overwrite them with the name `esfire30_search` for all the fires at once, and this useful name would be lost.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `merge`; in the `Vector general` group, double-click `Merge vector layers` | the `Merge Vector Layers` window |
| 2 | `Input layers`, the `…` button | in the list, tick `esfire30_search` and `fire_2026`, and nothing else | |
| 3 | the same window | `OK` | the field shows `2 input(s) selected` |
| 4 | `Destination CRS`, the system selector icon on the right | find `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | the field shows `EPSG:32629` |
| 5 | `Add source layer information (layer name and path)` | untick it | |
| 6 | `Merged`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fires_1985_2026`, type `GPKG files (*.gpkg)` → `Save` | |
| 7 | window | `Run`, then `Close` | the layer `fires_1985_2026` |
| 8 | `Layers` panel | right-click `fires_1985_2026` → `Show Feature Count` | `[2670]` |

**What we saw and what it means.** 2,669 + 1 = 2,670: all the fires are in place. In the layer table the ESFire30 fires have an empty `DN` field (`NULL`), and the 2026 fire has empty `layer` and `path` fields. Only one field matters to us – `year` – and it is filled in for all of them.

### Step 6. We cut the stack: overlaying the layer on itself

**What we do and why.** The `Union` tool cuts each fire along the lines of all the others. We do not set a second layer (`Overlay layer`) – then the tool overlays the layer on itself. In each overlap there will appear as many identical pieces as there were fires covering it, and each piece will have the year of its own fire.

**Data**

- `fires_1985_2026` – 2,670 fires of 1985–2026.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `union`; in the `Vector overlay` group, double-click `Union` | the `Union` window |
| 2 | `Input layer` | choose `fires_1985_2026` | |
| 3 | `Overlay layer [optional]` | leave empty | |
| 4 | `Union`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fires_union`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | window | `Run`; wait about a minute until the completion message appears at the bottom of the window; then `Close` | the layer `fires_union` |
| 6 | `Layers` panel | right-click `fires_union` → `Show Feature Count` | `[52092]` |

**What we saw and what it means.** The 2,670 fires have become 52,092 pieces. There are so many because, first, each overlap is recorded several times – one copy for each fire – and second, the edges of fires of different years almost coincide and, when cut, give a great many tiny pieces. We will now put this in order.

### Step 7. We fix the geometries after the overlay

**What we do and why.** When cutting almost coinciding edges, the program sometimes produces shapes that are not proper polygons: a few of them are invalid, as our patch was, and some have shrunk into a line or become empty. The next tool, `Extract by expression`, will stop on an invalid shape, so we fix first.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `fix geometries`; in the `Vector geometry` group, double-click `Fix geometries` | the `Fix Geometries` window |
| 2 | `Input layer` | choose `fires_union` | |
| 3 | `Repair method` | choose `Structure` | |
| 4 | `Fixed geometries`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fires_union_valid`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | window | `Run`, then `Close` | the layer `fires_union_valid` |
| 6 | `Layers` panel | right-click `fires_union_valid` → `Show Feature Count` | `[52092]` |

**What we saw and what it means.** The number of pieces is the same: the repair removes nothing, it only corrects how the shapes are recorded. The lines and empty shapes are still there – we remove them in the next step.

### Step 8. We throw away what has no area

**What we do and why.** A place on the land is a polygon with an area greater than zero. A line or an empty shape is not a place but a trace of the calculation. We keep only polygons with an area.

The expression `geometry_type($geometry)` returns the type of a shape as a word: `Polygon` – a polygon, `Line` – a line, `Point` – a point. The second condition, `area($geometry) > 0`, discards polygons that have shrunk to zero.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group, double-click `Extract by expression` | the `Extract by Expression` window |
| 2 | `Input layer` | choose `fires_union_valid` | |
| 3 | `Expression` | type `geometry_type($geometry) = 'Polygon' AND area($geometry) > 0` | |
| 4 | `Matching features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fires_union_clean`, type `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | leave `[Skip output]` | |
| 6 | window | `Run`, then `Close` | the layer `fires_union_clean` |
| 7 | `Layers` panel | right-click `fires_union_clean` → `Show Feature Count` | `[50780]` |

**What we saw and what it means.** 52,092 − 50,780 = 1,312 shapes have gone: 281 lines, 165 empty shapes and 866 polygons of zero area. Their total area is zero, so we have not lost a single square metre of land.

### Step 9. We gather the copies into one piece

**What we do and why.** Now the main thing. The `Aggregate` tool gathers features into groups and, for each group, calculates whatever we ask. We will group by the text of the shape, `geom_to_wkt($geometry)`: the copies of one place will fall into one group. For each group we ask for three things:

- **`years`** – all the different years separated by commas. The `concatenate_unique` function joins values into one string and takes each value once. It can join only text, so we first turn the year into text: `to_string("year")`.
- **`n_fires`** – how many times it burnt. The `count_distinct` function counts **different** values. Not `count`: if two outlines of the same year overlap, the place did not burn twice.
- **`last_year`** – the year of the last fire. The `maximum` function takes the largest value.

An example by hand. After the overlay, a place on the slope below Bustantigo lies in two copies: one has `year` = 2017, the other `year` = 2026. There is one group. `years` = "2026,2017" or "2017,2026" – depending on how the tool meets the copies. `n_fires` = 2. `last_year` = 2026.

In the `Aggregate` window the `Aggregates` table is filled in beforehand – one row for each field of the input layer. We do not need these rows: we delete them and create three of our own. Each row of the table is one future field: the `Source Expression` column says what we take, `Aggregate Function` what we do with it, `Output field name` what we call the result, and `Type` what type the field will be.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `aggregate`; in the `Vector geometry` group, double-click `Aggregate` | the `Aggregate` window |
| 2 | `Input layer` | choose `fires_union_clean` | the `Aggregates` table fills with rows for the fields of the layer |
| 3 | `Group by expression` | delete `NULL`, type `geom_to_wkt($geometry)` | |
| 4 | `Aggregates` table, first row | click it | the row is selected |
| 5 | `Aggregates` table, last row | click it while holding `Shift` | all rows are selected |
| 6 | buttons to the right of the table | `Delete selected field` (the minus icon) | the table is empty |
| 7 | buttons to the right of the table | `Add new field` (the plus icon) | a new empty row |
| 8 | new row, `Source Expression` column | double-click, type `to_string("year")`, Enter | |
| 9 | the same row, `Aggregate Function` | choose `concatenate_unique` | |
| 10 | the same row, `Delimiter` | type a comma `,` with no space | |
| 11 | the same row, `Output field name` | type `years` | |
| 12 | the same row, `Type` | choose `Text (string)` | |
| 13 | buttons to the right of the table | `Add new field` | a second empty row |
| 14 | second row, `Source Expression` | double-click, type `"year"`, Enter | |
| 15 | second row, `Aggregate Function` | choose `count_distinct` | |
| 16 | second row, `Output field name` | type `n_fires` | |
| 17 | second row, `Type` | choose `Whole Number (integer)` | |
| 18 | buttons to the right of the table | `Add new field` | a third empty row |
| 19 | third row, `Source Expression` | double-click, type `"year"`, Enter | |
| 20 | third row, `Aggregate Function` | choose `maximum` | |
| 21 | third row, `Output field name` | type `last_year` | |
| 22 | third row, `Type` | choose `Whole Number (integer)` | |
| 23 | `Aggregated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fire_history_raw`, type `GPKG files (*.gpkg)` → `Save` | |
| 24 | window | `Run`; wait two to three minutes until the completion message appears at the bottom of the window; then `Close` | the layer `fire_history_raw` |
| 25 | `Layers` panel | right-click `fire_history_raw` → `Show Feature Count` | `[17077]` |

**What we saw and what it means.** The 50,780 pieces have become 17,077 places. Each place is one row with three fields. The table shows that in the `years` field the years stand in different orders: here "2026,2017", there "1995,2017,2005". This is not a fault of the tool but what we talked about: the order depends on the order in which the tool met the copies. We fix this in the last step.

![Figure 1. Table of the fire_history_raw layer: in the years field the years stand in the order in which the tool met the copies, for example "2017,1985" and "2023,2018,2…".](../../images/ch06-02-years-unsorted.jpg)

*Figure 1. The years of a piece stand in the order in which the tool met them. Screenshot by the author, QGIS.*

### Step 10. We sort the years

**What we do and why.** Two identical histories must be written identically – otherwise, when we next join pieces into patches, the program will not understand that neighbouring pieces have the same history and will not join them into one patch. We sort the years in ascending order and write them into a new field, `fire_years`.

The expression is built from three functions, from the inside out:

1. `string_to_array("years", ',')` – cuts the string at the commas and makes a list of it: "2026,2017" → ["2026", "2017"].
2. `array_sort(…)` – sorts the list in ascending order: ["2017", "2026"]. The years here are text, not numbers, but they all have four digits, so alphabetical order is the same as numerical order.
3. `array_to_string(…, ',')` – joins the list back into a string with commas: "2017,2026".

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `field calculator`; in the `Vector table` group, double-click `Field calculator` | the `Field Calculator` window |
| 2 | `Input layer` | choose `fire_history_raw` | |
| 3 | `Field name` | type `fire_years` | |
| 4 | `Result field type` | choose `Text (string)` | |
| 5 | `Result field length` | leave `0` | |
| 6 | `Formula` | type `array_to_string(array_sort(string_to_array("years", ',')), ',')` | |
| 7 | `Calculated`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `fire_history`, type `GPKG files (*.gpkg)` → `Save` | |
| 8 | window | `Run`, then `Close` | the layer `fire_history`, `[17077]` |

**Check 1 – the number of years matches `n_fires`.** We select the `fire_history` layer, menu `Edit` → `Select` → `Select Features by Expression…`, expression `array_length(string_to_array("fire_years", ',')) <> "n_fires"` → `Select Features`, `Close`. The title of the attribute table shows `Selected: 0`. So every place has exactly as many years in its list as `n_fires` records.

**What we saw and what it means.** In each of the 17,077 places the years stand in ascending order, and one history is written as one text. This is the fire history of every place.

### Step 11. We check on a familiar place

**What we do and why.** We take the point on the slope below Bustantigo at which we looked at the spectrum before and after the 2026 fire. We know two things about this place: it burnt in 2026, and EFFIS draws an outline of an April 2017 fire here. The history should show both.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | bottom of the QGIS window, the `Coordinate` field | delete what is written, type `688474,4801954`, Enter | the map is centred on the point |
| 2 | next to it, the `Scale` field | type `1:5000`, Enter | |
| 3 | `Layers` panel | select the `fire_history` layer | |
| 4 | toolbar | `Identify Features` | |
| 5 | map | click in the centre of the map | the `Identify Results` window |
| 6 | `Identify Results` window | read the fields | `fire_years` = `2017,2026`; `n_fires` = `2`; `last_year` = `2026`; the `years` field holds `2026,2017` |

**What we saw and what it means.** The history agrees with what we know: 2017 and 2026. The piece around the point is 132 ha of land with the same history. And here we can also see why the last step was needed: in the raw `years` field the years stand in reverse order, "2026,2017".

![Figure 2. The Identify Results window at point 688474, 4801954 on the slope below Bustantigo: years – 2026,2017, fire_years – 2017,2026, n_fires – 2, last_year – 2026.](../../images/ch06-02-identify-point.jpg)

*Figure 2. The history of a place on the slope below Bustantigo: fires of 2017 and 2026. Screenshot by the author, QGIS.*

### Step 12. Does the area add up?

**What we do and why.** This is a check by arithmetic. Each fire has been cut into pieces with nothing left over. If a piece burnt three times, its area was part of three fires. So if we multiply the area of each place by `n_fires` and add them up, we should get the sum of the areas of all 2,670 fires. The `Statistics` panel will calculate both sums: it can add up not only a field but also an expression.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `View` → `Panels` | `Statistics` | the `Statistics` panel |
| 2 | `Statistics` panel, top list | choose `fires_1985_2026` | |
| 3 | second list, the `ε` button on the right | in the expression window type `area($geometry) / 10000` → `OK` | |
| 4 | the panel's table | the `Sum` row | `95126.6` (ha; the last digits may differ in the hundredths) |
| 5 | top list | choose `fire_history` | |
| 6 | second list, the `ε` button | type `area($geometry) * "n_fires" / 10000` → `OK` | |
| 7 | the panel's table | the `Sum` row | `95140.0` |
| 8 | second list, the `ε` button | type `area($geometry) / 10000` → `OK` | |
| 9 | the panel's table | the `Sum` row | `52679.4` |

**What we saw and what it means.** The two sums – 95,126.6 and 95,140.0 ha – differ by 13.4 ha, which is 0.014%. The difference does not come from lost or extra fires: a whole fire is hectares, not hundredths of a per cent. It comes from the slivers on almost coinciding edges: when cut, neighbouring little pieces sometimes overlap each other very slightly, by centimetres, and over all the land this adds up to 13 hectares. For the fire history it is nothing.

The last sum, 52,679.4 ha, is all the land that has burnt at least once since 1985, together with the parts of fires that extend beyond Allande and Tineo.

### Step 13. We look at the history on the map

**What we do and why.** We colour the places by the number of fires, to see the history with our own eyes: where it burnt often and where rarely.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `fire_history` → `Properties…` → the `Symbology` tab | |
| 2 | top list | choose `Categorized` | |
| 3 | `Value` | choose `n_fires` | |
| 4 | `Color ramp` | choose `Reds` | |
| 5 | button at the bottom | `Classify` | rows 1, 2, 3… 10 |
| 6 | window | `OK` | the places are coloured: the darker, the more fires |
| 7 | menu `Project` | `Save` | the project is saved |

**What we saw and what it means.** Almost all the land is in patches: some places burnt once, some many times. The dark places gather on the same slopes – where fires return time after time. And the darkest places have one striking feature: they are tiny. That will be our next question.

![Figure 3. The fire_history layer coloured by the number of fires, between Pola de Allande and Tineo: the darker, the more times the place has burnt since 1985.](../../images/ch06-02-fire-history-map.jpg)

*Figure 3. How many times every place has burnt since 1985. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); base map © OpenStreetMap contributors.*

### Step 14. We write it in the log

**What we do and why.** The log is the memory of the project: what we took, what we did and what we got.

We open `bustantigo/log.txt` and add at the end, with the date and our own numbers instead of `...`:

```
## Fire history of every place, 1985-2026 — <date>
- 2026 burn: burn_rbr polygonized (8-connectedness): work/rbr_polygons.gpkg, ... polygons; burnt patches of at least 125 pixels (5 ha): work/fire_2026.gpkg, ... patch, ... ha, year 2026
- all fires 1985-2026: work/fires_1985_2026.gpkg, ... polygons
- Union of the layer with itself: ... pieces; fixed, lines and empty shapes removed: ... pieces
- Aggregate by geom_to_wkt($geometry): work/fire_history.gpkg, ... places; fields fire_years (sorted), n_fires (distinct years), last_year
- checks: years in fire_years equal n_fires in all places; sum of fire areas ... ha, sum of place area x n_fires ... ha; point 688474, 4801954: fire_years ...
- land of the 2026 burn that had burnt before: ... of ... ha
- limit: fires missed by ESFire30 are not in the history; the number of fires is a lower bound
```

## What we got and what it means

Fire from 1985 to 2026 cut the land into 17,077 places with different histories. How much land burnt how many times (together with the parts of fires that extend beyond Allande and Tineo):

| How many times it burnt | Places | Area, ha |
|---|---|---|
| 1 | 2,315 | 27,242.3 |
| 2 | 4,679 | 14,222.3 |
| 3 | 4,642 | 7,076.1 |
| 4 | 3,101 | 2,897.5 |
| 5 | 1,545 | 898.6 |
| 6 | 583 | 278.0 |
| 7 | 164 | 50.0 |
| 8 | 40 | 8.7 |
| 9–10 | 8 | 6.0 |
| total | 17,077 | 52,679.4 |

This can be calculated like this: the `Statistics` panel, the `fire_history` layer, the expression `area($geometry) / 10000` and the `Selected features only` box, after selecting with the expression `"n_fires" = 1`, then `"n_fires" = 2`, and so on.

**The land of the 2026 fire.** Of the 703.3 ha of the 2026 burnt area (the sum of the pieces; the patch itself is 703.24 ha, the difference is the rounding of the pieces):

| History before 2026 | Area, ha |
|---|---|
| had not burnt since 1985 | 56.4 |
| burnt once | 230.7 |
| burnt twice | 238.5 |
| burnt 3 times | 139.7 |
| burnt 4 times | 37.8 |
| burnt 5 times | 0.2 |

646.9 of the 703.3 ha – 92% – had burnt at least once before. The 2026 fire did not come to new land but to a slope that is burnt again and again. That is exactly why the question of repeated fires makes sense here. And we keep in mind that ESFire30 misses some fires, so there were at least this many real fires, and perhaps more.

**What the lesson does not give.** For now this is a history of pieces, not an answer. First, the pieces extend beyond Allande and Tineo and include forest, meadows and fields, while the study looks only at natural non-forest land between 400 and 1,200 m. Second, of the 17,077 places, 15,036 are smaller than 5 hectares. Most of them are those very slivers on the edges, where the fires of different years almost coincide. How many real patches we have and whether there are enough of them for the answers – that is the next question.

## Three questions

1. Why did we calculate `n_fires` with the `count_distinct` function and not `count`?

   :::{dropdown} Answer
   `count` counts the copies of a piece, and there are as many copies as there were outlines covering the place. If two outlines of the same year overlap, `count` would give two fires, although the place burnt once that year. `count_distinct` counts the different years – which is the number of fires.
   :::

2. Why did we take the 2026 fire only as patches of at least 5 hectares, although our map also sees smaller patches?

   :::{dropdown} Answer
   ESFire30 does not draw fires smaller than 5 hectares in any year. If 2026 entered the history with small patches, it would "see better" than all the other years, and places that burnt in 2026 would get extra fires compared with places that burnt in other years. One rule for all the years makes the count honest.
   :::

3. What would have happened if we had skipped the last step, sorting the years?

   :::{dropdown} Answer
   One and the same history could have been written as different texts, for example "2017,2026" and "2026,2017". When we next join neighbouring pieces with the same history into patches, such pieces would not be joined, and the patches would split into parts. There would be more patches than there really are, and the rule of the plan – at least eight patches in each group – would deceive us.
   :::

## Why we can trust it

- **The data.** The fires of 1985–2025 come from ESFire30, version 3, the Universidad de Alcalá dataset that we checked on Allande and Tineo [2]. The 2026 fire is our map, which we checked at 225 points.
- **The arithmetic of area.** The area of the places multiplied by the number of fires agreed with the sum of the areas of all the fires to within 0.014% (step 12). So the overlay cut the fires with no losses and nothing extra.
- **A familiar point.** On the slope below Bustantigo the history showed 2017 and 2026 – the same 2017 fire that EFFIS outlines, and our 2026 fire (step 11).
- **The area of the 2026 patch** before and after the repair is 7,032,400 m², exactly 17,581 pixels of 400 m² (steps 2 and 3).
- **The number of years in the list** agreed with `n_fires` in all 17,077 places (step 10).
- **What has not been checked.** The fires that ESFire30 missed are absent from the history. The number of fires at each place is a lower bound.

## Worth knowing

The cutting of outlines in QGIS is done not by the program itself but by the GEOS library – an open-source geometry library written in C++. The PostGIS database and the Shapely library in Python use it too. So the overlay that we did with a button would give the same pieces in PostGIS or Python [3].

## Programmer's tips

**The history of tools.** Menu `Processing` → `History` keeps every run of a tool with all its parameters. Double-clicking a row opens the tool window with the same settings. If the lesson has to be repeated – for example, when a new version of ESFire30 comes out – there is no need to fill in the `Aggregate` table again: we open it from the history and change only the input layer.

## New terms

| Term | What it is |
|---|---|
| Overlay (union) | cutting outlines along each other's lines so that inside each piece the set of outlines is the same. |
| WKT (Well-Known Text) | the shape of a feature written as text, a list of the coordinates of its corners. |
| Aggregation (aggregate) | gathering features into groups and calculating something for each group: a sum, a count, the largest value, joining into a string. |
| 8-connectedness | the rule by which eight pixels count as neighbours of a pixel: four along its sides and four at its corners. |
| Invalid geometry | a shape that breaks the rules of geometry, for example a boundary that crosses itself. Many tools stop on it. |
| Fire history of a place | the fire years, their number and the year of the last fire for one piece of land. |

## Possible mistakes

- **The tool stopped with the message `has invalid geometry`.** The input has an invalid shape. Pass the layer through `Fix geometries` (method `Structure`) and run the tool again on the fixed layer.
- **`fires_1985_2026` has more or fewer than 2,670 features.** The wrong layers were ticked in the `Merge vector layers` window. Open the window again and check the boxes: only `esfire30_search` and `fire_2026`.
- **`Aggregate` produced as many features as there were at the input (50,780).** Most likely `NULL` was left in `Group by expression`, or the expression has a mistake. It must be `geom_to_wkt($geometry)`.
- **`n_fires` for some places is greater than the number of years in `fire_years`.** In the second row of the `Aggregates` table the function `count` was chosen, but `count_distinct` is needed.
- **The `year` field of the 2026 fire is empty.** In `Field calculator` the type `Integer List` was chosen or the formula is empty. You need `Integer (32 bit)` and the formula `2026`.
- **More than one patch remained in step 2.** Most likely `Use 8-connectedness` was not ticked in step 1: then the parts of the fire that touch at a corner became separate patches. Repeat step 1 with the box ticked.
- **The number of pieces or places differs slightly from the lesson (for example, 52,480 pieces after the overlay and 17,144 places instead of 52,092 and 17,077).** This is not a mistake. The overlay cuts the almost coinciding edges of fires into slivers, and exactly how it cuts them depends on the order of the features in the layer. If the `esfire30_search` layer was made again or in a different order, the slivers come out slightly different. The areas by number of fires then change by tens of hectares out of tens of thousands, and the history of the familiar point below Bustantigo is the same: 2017 and 2026.

## Exercise

Find the place that has burnt most often. The selection expression: `"n_fires" = maximum("n_fires")`. How many times did it burn, in which years, and how large is it? What does this say about the "hottest" places in our table?

:::{dropdown} Answer
Two places with 10 fires each are selected. One has the years 1989, 1991, 1996, 2000, 2005, 2009, 2011, 2016, 2018, 2021 and an area of 0.18 ha, less than a fifth of a hectare (the `Area (Cartesian)` field in the `Identify Results` window: about 1797 m²). The second is a sliver of almost zero area. Neither of them is a slope. Such pieces are edges where many fires meet, not slopes on which vegetation can be measured. If we look only at places of at least 5 hectares, the most is 6 fires. The "hottest" rows of the table are mostly slivers on the edges, and that is why the next step needs a threshold for patch size.
:::

## What we can do now

- Turn a raster into outlines with 8-connectedness and select patches by their number of pixels.
- Fix invalid shapes and remove the rubbish left by an overlay.
- Overlay a layer on itself and gather copies of pieces by the text of their shape.
- Record for each place the fire years, their number and the year of the last fire.
- Check an overlay with the arithmetic of areas.

## What we saved

In the folder `bustantigo/work/`:

- `rbr_polygons.gpkg` – the 2026 burnt area map as outlines: 71 patches of burnt ground and unburnt land.
- `fire_2026_patches.gpkg` – 2026 burnt patches of at least 5 hectares: one patch, 703.24 ha.
- `fire_2026_valid.gpkg` – the same patch with its geometry fixed.
- `fire_2026.gpkg` – the 2026 fire with the `year` field.
- `fires_1985_2026.gpkg` – all 2,670 fires of 1985–2026.
- `fires_union.gpkg` – the overlay: 52,092 pieces.
- `fires_union_valid.gpkg` – the overlay with fixed geometries.
- `fires_union_clean.gpkg` – the overlay without lines and empty shapes: 50,780 pieces.
- `fire_history_raw.gpkg` – the gathered places, years not yet sorted: 17,077 places.
- `fire_history.gpkg` – **the fire history of every place**: 17,077 places with the fields `fire_years`, `n_fires`, `last_year`.

The project `bustantigo.qgz` is saved with the `fire_history` layer coloured by the number of fires.

## Sources

1. Background reading: QGIS 4.4 documentation, the tools `Union`, `Aggregate`, `Fix geometries`, `Polygonize (raster to vector)`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (accessed 26 December 2026).
2. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035 ; data: ESFire30, version 3 (26 May 2026), Zenodo, CC BY 4.0, https://doi.org/10.5281/zenodo.20257001
3. GEOS – Geometry Engine, Open Source: <https://libgeos.org/> (accessed 26 December 2026).

The 2026 burnt area map was built from Sentinel-2 images: Contains modified Copernicus Sentinel data (2026).
