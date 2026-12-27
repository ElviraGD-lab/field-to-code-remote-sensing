---
title: "1.5 The slope has burnt before"
---

> **Research route.** Stage 1 of 8 – the place and the question. We know where the burn scar is, whose land it is and what grew on it. Today we collect the earlier fires of the slope from a ready-made database. This is a draft history, only from 2016 on: the full history since 1985 we will later take from a ready-made dataset, ESFire30, and check it on this land.

## Where we are

We have the burn scar of 6 April 2026, `work/effis_294223.gpkg`, 700.18 ha. We know which concejos it is in and what grew on the slope before the series of fires, according to the official forest map. When we selected our burn scar in the EFFIS database, we saw outlines of past fires lying on top of it: the 2017 fire covered almost half of it. Today we deal with them. The question of the lesson: which fires have already passed over the slope, and when did each place in the 2026 burn scar last burn – and how much can we learn about this from the data we already have?

## What we will have at the end

- A list of the EFFIS fires that reached our slope before 2026, with their dates.
- The 2026 burn scar divided into "last fire" classes: `work/effis_294223_last_fire.gpkg`, and a map of these classes.
- An understanding of why these classes are a first look at the history of the slope, not the groups we will compare in the study.
- The ability to select features by location and to divide a site into parts with an "intersection – difference" chain.

## Research

**Why the project needs this.** Our questions rest on two numbers for each place on the slope: **how many years have passed since the last fire** – without it we cannot say in how many years the shrubs come back – and **how many times it has burnt** – without it we cannot say whether bare ground is exposed with each new fire. We will take the full fire history since 1985 from a ready-made burnt-area map built from Landsat images, and check it ourselves. To be able to check such a map, we will first learn to find burnt ground ourselves. What we can do now is look at how often the slope burns, using the data we already have. This is a first look: it will show whether the slope has places with different histories at all, and it will teach us the logic we will need for the real fire history.

**What is known.** The EFFIS database we downloaded consists of burn scars that the system mapped from MODIS images with a 250 m pixel, from about 30 hectares upwards; since 2018 EFFIS has also searched for fires in Sentinel-2 images and has started to find small ones [1]. The earliest burn scar in our copy of the file is from 7 February 2016.

**The options – where to get past fires.**

1. **The downloaded EFFIS file.** We already have it, and its outlines are ready. But it starts in 2016.
2. **The EFFIS archive for earlier years.** The system has it, but its records were made in different years with different "eyes": before 2018, from MODIS only. Splicing such a series together means not being able to tell where it burnt more often from where the system became sharper-sighted.
3. **The national fire statistics, EGIF.** A report with the date and cause is filled in for every fire, but there are no outlines [2].
4. **A ready-made burnt-area map from Landsat images** since 1985, one for the whole of Spain. This is the main route of the study, but to trust it we first have to learn how to check such maps.

**Our choice and why.** Today we take the downloaded EFFIS file: we already have it, and it has outlines. We take it as a first look, stating its limit honestly: everything we learn is valid only from 2016. We will build the groups of places to compare in the study from the checked fire history, not from these classes.

**How to find the "last" fire.** We could lay all the past fires over the burn scar at once with the `Union` tool, get small pieces with all the overlaps and choose the latest date for each piece. Or we can go in a chain: from newer fires to older ones, cutting out on each round what burnt in that period. We choose the chain: in it every step is visible and can be checked, and we have only two periods. And it uses tools we already know, plus one new one.

**What could mislead us, and how we will notice.**

- **Where the data start.** A place that "did not burn" according to the file may have burnt before 2016. Check: we sort the table by date and name the class honestly – "no EFFIS fire since 2016".
- **Our fire among the past ones.** The 2026 burn scar is in the same layer and intersects itself. If it gets into the tool, the intersection will return the whole burn scar and the difference nothing. Check: before each tool we select only the burn scars of the period we need and tick `Selected features only`.
- **The order of the chain.** If we start with the older fires, a place that burnt in 2017 and again in 2022 will end up in the 2017 class. Check: the sum of the classes equals the whole burn scar – every place has fallen into exactly one class.
- **Other features' areas.** The difference keeps all the fields of the 2026 burn scar, including its old areas. Check: we recalculate the areas for all the pieces.
- **Coarse outlines and missed fires.** Outlines from MODIS are off by hundreds of metres, and EFFIS may not have mapped a small burn. This is a limit of the data, and we will name it in the conclusions.

## How to do it

### Step 1. We bring the EFFIS database back into the project

**Why.** All the EFFIS burn scars are in the layer `modis.ba.poly`, which we downloaded together with the outline of our fire. At the time we removed this large layer from the project, but the file itself stayed in `data/`, untouched. We take it from there again.

**Data**

- File: `data/effis_<date>/effis_layer/modis.ba.poly.shp` – the EFFIS burnt areas database [3].
- Our copy of 2 December 2026 has 109,555 burn scars. System: WGS 84, EPSG:4326.
- Licence: CC BY 4.0, © European Union, EFFIS [4].

1. Menu `Layer` → `Add Layer` → `Add Vector Layer…`
2. In the `Source` field we click `…` and choose `data/effis_<date>/effis_layer/modis.ba.poly.shp`. We click `Add`, then `Close`.

**Check.** The layer `modis.ba.poly` has appeared in the `Layers` panel. Right-click → `Show Feature Count`: `[109555]`. The map may take a few seconds to draw: the layer covers the whole of Europe.

Now we find out which year the data start in. Right-click `modis.ba.poly` → `Open Attribute Table`. We click the header of the `FIREDATE` column: the table is sorted by date, earliest at the top. For us that is `2016-02-07`. **The downloadable EFFIS database starts in 2016.** It has no fires before 2016, even if there were some. This is the limit of our data, and it runs through the whole lesson. We close the table.

### Step 2. Which fires touched the slope

**Why.** To find all the burn scars that reach into the 2026 burn scar anywhere.

For this there is **selection by location**: QGIS selects the features of one layer by how they lie relative to the features of another.

1. Menu `Processing` → `Toolbox`. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the `Processing Toolbox` panel we type `location`. In the `Vector selection` group we open `Select by location` with a double click.
3. `Select features from`: `modis.ba.poly`.
4. `Where the features (geometric predicate)`: `intersect` is ticked. We leave it.
5. `By comparing to the features from`: `effis_294223`.
6. `Modify current selection by`: `creating new selection`.
7. `Run`, then `Close`.

![The Select by location window: select from modis.ba.poly the features that intersect effis_294223](../../images/ch01-05-select-by-location.jpg)

`intersect` means that two features have at least one point in common. A burn scar that reaches our slope even at its edge will be selected.

We look at what has been selected. Right-click `modis.ba.poly` → `Open Attribute Table`. At the bottom left of the table there is a list, `Show All Features`; we choose `Show Selected Features` in it. Only the selected burn scars stay in the table.

![The attribute table of modis.ba.poly, showing only the selected burn scars](../../images/ch01-05-selected-fires.jpg)

**Check.** 5 burn scars are selected. We got:

| `id` | `FIREDATE` | `AREA_HA` | `COMMUNE` |
|---|---|---|---|
| 10242 | 2017-04-20 | 758 | Allande |
| 11461 | 2017-10-15 | 46 | Tineo |
| 201504 | 2022-01-02 | 29 | Allande |
| 214237 | 2023-03-29 | 1178 | Allande |
| 294223 | 2026-04-06 | 700 | Allande |

The last row is our 2026 fire: of course it intersects itself. So since 2016 **four** more EFFIS fires have passed over the slope: two in 2017, and one each in 2022 and 2023. EFFIS's `FIREDATE` also holds a time, for example `2017-04-20 00:00:00`; what matters to us is the date.

The area in `AREA_HA` is the whole burn scar, not its part on our slope. The 2023 fire, 1,178 ha, only touched the edge of our slope. How much of each fire fell on our slope, we will calculate ourselves.

### Step 3. The first round of the chain: 2022–2023

**Why.** To separate the places where the last fire before 2026 was in 2022–2023, and to get the remainder for the next round.

Let us imagine that the burn scars are layers of paint, and each new fire is painted over the older ones. Whatever is visible from above at each place is the last fire. So we go from newer fires to older ones. Each round is two operations on the same "remainder":

- **intersection** (`Intersection`) – the part of the remainder that burnt in this period; this is a class;
- **difference** (`Difference`, a new tool) – the remainder minus what burnt in this period; this is the new remainder.

**We select the burn scars of the period.**

1. In the `Layers` panel we select `modis.ba.poly`.
2. Menu `Edit` → `Select` → `Select Features by Expression…` In the left field we write:

```
"id" IN ('201504', '214237')
```

3. We click `Select Features`, then `Close`.

`IN` means "one of the list": the expression selects the burn scars numbered 201504 or 214237. The numbers are in single quotes because the EFFIS `id` field is text.

**Intersection – the class.**

1. In the `Processing Toolbox` search field we type `intersection`. In the `Vector overlay` group we open `Intersection` with a double click.
2. `Input layer`: `effis_294223`.
3. `Input fields to keep`: we click `…`, tick only `id`, `OK`.
4. `Overlay layer`: `modis.ba.poly`, and below it we tick **`Selected features only`**.
5. `Overlay fields to keep`: we click `…`, tick `id` and `FIREDATE`, `OK`.
6. `Intersection`: we leave `[Create temporary layer]`.
7. `Run`, then `Close`.
8. The layer `Intersection` has appeared in the `Layers` panel. Right-click → `Rename Layer`, type `last_2022_2023`, `Enter`. This changes only the name of the layer in the project.

The table of the new layer has two number fields: `id` is 294223, the number of the 2026 burn scar, and `id_2` is the number of the past fire. QGIS renamed the second `id` itself, because the fields in the two layers have the same name.

**Difference – the new remainder.**

1. In the `Processing Toolbox` search field we type `difference`. In the `Vector overlay` group we open `Difference` with a double click.
2. `Input layer`: `effis_294223`.
3. `Overlay layer`: `modis.ba.poly`, with **`Selected features only`** ticked.
4. `Difference`: we leave `[Create temporary layer]`.
5. `Run`, then `Close`.
6. We rename the layer `Difference`: right-click → `Rename Layer`, type `rest_1`, `Enter`.

The `Selected features only` box matters most here. Without it QGIS will take all the burn scars in `modis.ba.poly`, including burn scar 294223 itself. The intersection will then return the whole burn scar, and the difference an empty layer.

**Check.** Right-click → `Show Feature Count`: `last_2022_2023` has 2 features (one for each burn scar), `rest_1` has 1 feature.

### Step 4. The second round of the chain: 2017

**Why.** From what did not burn in 2022–2023, to separate the places where the last fire was in 2017. The input is now the remainder from the first round, `rest_1`, not the whole burn scar.

**We select the burn scars of the period.**

1. In the `Layers` panel we select `modis.ba.poly`.
2. Menu `Edit` → `Select` → `Select Features by Expression…` In the left field we write:

```
"id" IN ('10242', '11461')
```

3. We click `Select Features`, then `Close`.

**Intersection – the class.**

1. In `Processing Toolbox` we open `Intersection`.
2. `Input layer`: `rest_1`.
3. `Input fields to keep`: we click `…`, tick only `id`, `OK`.
4. `Overlay layer`: `modis.ba.poly`, we tick **`Selected features only`**.
5. `Overlay fields to keep`: we click `…`, tick `id` and `FIREDATE`, `OK`.
6. `Intersection`: `[Create temporary layer]`.
7. `Run`, then `Close`.
8. We rename the layer `Intersection` to `last_2017`.

**Difference – what is left.**

1. In `Processing Toolbox` we open `Difference`.
2. `Input layer`: `rest_1`.
3. `Overlay layer`: `modis.ba.poly`, with **`Selected features only`** ticked.
4. `Difference`: `[Create temporary layer]`.
5. `Run`, then `Close`.
6. We rename the layer `Difference` to `no_fire_since_2016`.

![The Difference window in the second round: Input layer – rest_1, Overlay layer – modis.ba.poly, selected features only, output – temporary layer](../../images/ch01-05-difference.jpg)

We rename the layers straight away: otherwise, five minutes later, we cannot tell which is which.

**Check.** `Show Feature Count`: `last_2017` has 2 features, `no_fire_since_2016` has 1.

### Step 5. We merge the classes into one layer and recalculate the areas

**Why.** To get one file with the classes and the real area of each piece.

1. In the `Processing Toolbox` search field we type `merge`. In the `Vector general` group we open `Merge vector layers` with a double click.
2. `Input layers`: we click `…`, tick `last_2022_2023`, `last_2017`, `no_fire_since_2016`, `OK`.
3. We leave `Destination CRS` alone.
4. `Merged`: we click `…` → `Save to File…`, folder `work/`, name `effis_294223_last_fire.gpkg`.
5. `Run`, then `Close`.

![The Merge vector layers window: three class layers, output – work/effis_294223_last_fire.gpkg](../../images/ch01-05-merge.jpg)

`Merge vector layers` puts the features of all the layers into one and adds a field `layer` by itself – the name of the layer each feature came from. That is why we renamed the layers: now the `layer` field is the last-fire class.

We open the table of `effis_294223_last_fire`. There are many columns: each layer brought its own fields. The layer `no_fire_since_2016` came from a difference, and a difference keeps all the fields of the 2026 burn scar. So its row has `area_ell_ha` 700.18 and `area_utm_ha` – the areas of the **whole** burn scar. In the other rows these fields are empty. These numbers have nothing to do with the pieces. We recalculate both fields for all the pieces.

First we check the project settings: menu `Project` → `Properties…` → `General` tab → `Measurements` section. It should say `Ellipsoid`: `WGS 84`, `Units for area measurement`: `Hectares`. `OK`.

1. Right-click the layer `effis_294223_last_fire` → `Open Attribute Table`.
2. We switch on editing: menu `Layer` → `Toggle Editing`.
3. On the table toolbar we click `Open Field Calculator`. At the top right we tick **`Update existing field`**. Below it is a drop-down list of fields: we choose `area_ell_ha` in it. In the expression box on the left we write only `$area` and nothing else. We click `OK`.
4. `Open Field Calculator` again. We tick `Update existing field` and choose `area_utm_ha` in the drop-down list. In the expression box we write `area($geometry) / 10000`. We click `OK`.
5. We save: menu `Layer` → `Toggle Editing` → `Save`.

The drop-down list says which field to update, and the expression box says what to fill it with. We do not write the field into the expression box: a double click on a field in the middle list inserts its name into the expression, it does not choose the field to write to. `Update existing field` writes the new value into a field that already exists. `$area` is the area on the ellipsoid, the main one; `area($geometry) / 10000` is on the UTM 29N plane, the check.

**Data**

- classes: `work/effis_294223_last_fire.gpkg`, 5 features, EPSG:32629;
- ellipsoid: WGS 84; plane: UTM 29N;
- the whole burn scar: 700.18 ha on the ellipsoid, 700.23 ha on the plane.

**Check.** We got:

| `layer` | Pieces (`id_2`), ha | Class on the ellipsoid, ha | On the UTM 29N plane, ha | Share of the burn scar |
|---|---|---|---|---|
| `last_2022_2023` | 27.90 (201504) + 3.95 (214237) | 31.85 | 31.85 | 4.5% |
| `last_2017` | 283.05 (10242) + 37.07 (11461) | 320.12 | 320.14 | 45.7% |
| `no_fire_since_2016` | 348.21 | 348.21 | 348.23 | 49.7% |
| total | | 700.18 | 700.23 | 100% |

`31.85 + 320.12 + 348.21 = 700.18` – the whole burn scar: nothing was lost and nothing was counted twice. This is also the check that the rounds went in the right order: every place has fallen into exactly one class.

The temporary layers `last_2022_2023`, `rest_1`, `last_2017` and `no_fire_since_2016` are no longer needed: right-click each → `Remove Layer…`. We also remove `modis.ba.poly` from the project; the file stays in `data/`.

### Step 6. We colour the classes

**Why.** To see how the classes lie on the slope.

1. Right-click `effis_294223_last_fire` → `Properties…` → `Symbology` tab.
2. In the list at the top of the window we choose `Categorized` instead of `Single Symbol`.
3. `Value`: `layer`.
4. We click `Classify`, then `OK`.

![The 2026 burn scar coloured by last fire: purple, 2017; blue, 2022–2023; green, no EFFIS fire since 2016. Outlines © European Union, EFFIS.](../../images/ch01-05-last-fire-map.jpg)

**Check.** The map has three colours, and the `Layers` panel shows a legend of three classes under the layer.

### Step 7. We write it down

**Why.** So that a month from now we know where the numbers came from and from which year they are valid.

In `log.txt` we add:

```
## The slope has burnt before — <today's date>
- EFFIS burnt areas, data/effis_<date>/effis_layer/modis.ba.poly.shp: 109555 features, first FIREDATE 2016-02-07
- fires touching the 2026 burn: 10242 (2017-04-20), 11461 (2017-10-15), 201504 (2022-01-02), 214237 (2023-03-29)
- last fire classes (Intersection / Difference, newest first): work/effis_294223_last_fire.gpkg, 5 pieces
- 2022-2023: 31.85 ha (4.5 %) | 2017: 320.12 ha (45.7 %) | no EFFIS fire since 2016: 348.21 ha (49.7 %) | sum 700.18 ha
- screening only: valid from 2016; the study groups come from the ESFire30 fire history (1985-2025) and our 2026 burn map
```

In place of `<date>` and `<today's date>` we put our own dates. We save the project: menu `Project` → `Save` (macOS – `Cmd+S`, Windows and Linux – `Ctrl+S`).

## What we got and what it means

**The slope burns often.** Half of the 2026 burn scar, 50.3%, had burnt before – within the last ten years alone. 45.7% last burnt in 2017, eight or nine years before the new fire; 4.5% only three or four years before. And part of the slope burnt both in 2017 and again in 2022–2023: the map shows that a piece of `last_2022_2023` lies inside the 2017 burn scar.

**This is good news for the study.** One slope, the same shrubland on the forest map – and places with different times since the last fire and different numbers of fires. So the slope offers something to compare: how the shrubs come back year by year, and what changes with each new fire. Such a comparison is called a **natural experiment**: the experiment was set up not by a researcher but by the life of the slope itself.

**Why these classes are not the groups to compare.**

- **Only from 2016.** The class `no_fire_since_2016` does not mean "did not burn". It means that the downloaded EFFIS database has no fires here, and the database starts in 2016.
- **EFFIS's eyes changed.** Since 2018 the system has also searched for fires in Sentinel-2 images and finds small ones it did not map before. The 2017 fire was mapped from one kind of image, the 2022 fire from another.
- **The outlines are coarse.** The burn scars were mapped from MODIS images with a 250 m pixel; a class boundary may be off by hundreds of metres.
- **Missed fires.** EFFIS maps fires from about 30 hectares upwards; a small burn inside the slope may not have made it into the database.

So we will build the groups of places to compare from the checked fire history since 1985, and EFFIS will be one of the checks. The rules by which we will answer the study's questions were written down before any calculation; today's map does not change them. What it gives is something else: confidence that the slope has places with different histories, and the chain logic we will need for the real fire history.

## Three questions

1. Why do the rounds of the chain go from newer fires to older ones?

   :::{dropdown} Answer
   We are looking for the last fire. If the newer fires are cut out first, each place falls into the class of the newest fire it had, and only what had no newer fires goes into the remainder. If we start with the older ones, a place that burnt in 2017 and again in 2022 would wrongly end up in the 2017 class.
   :::

2. What does the class `no_fire_since_2016` mean, and what does it not mean?

   :::{dropdown} Answer
   It means that the downloaded EFFIS database has no fires that reached this place. It does not mean that it did not burn here: the database starts in 2016, and EFFIS may miss small fires, under about 30 ha.
   :::

3. Why can the EFFIS last-fire classes not be used as the groups to compare in the study?

   :::{dropdown} Answer
   They are valid only from 2016, the outlines were drawn with a 250 m pixel, small fires may have been missed, and since 2018 the system itself has become sharper-sighted – fires from different years were mapped with different "eyes". The groups to compare must be built from a history assembled with one method over all the years. Such a history exists: a ready-made burnt-area map from Landsat images since 1985, which we will check ourselves.
   :::

## Why we can trust it

- **Data.** The outlines come from the official EFFIS database; our dated copy is in `data/`, unchanged. We checked for ourselves, from the table, which year it starts in.
- **The sum.** The classes add up to exactly the area of the whole burn scar: every place has fallen into exactly one class, so the chain went in the right order.
- **What has not been checked.** Where the boundaries of past fires really ran, and whether there were fires before 2016 or small fires after, these data cannot tell us. That is exactly why this map is a first look and not a basis for conclusions.

## Worth knowing

We look at the months in the table of fires: April, October, January, March – and April 2026. Four of the five fires came in January–April, when the new grass has not yet grown and last year's stands dry. Our slope lives by the same calendar as the whole of Asturias: the main fire season here runs from January to mid-April, when there is little rain and the wind is dry; a second, smaller peak runs from July to October [5].

## Programmer's tips

- **Find out which year the data start in.** Sort the table by date – the first row tells you where the database begins. Without checking, it is easy to conclude that there were no fires before.
- **The order of the chain is the logic.** The "last" fire is found from newer to older; the "first" fire the other way round. A sum of classes equal to the whole is the check that every place fell into exactly one class.
- **`Selected features only` is the first suspect.** If an intersection or a difference gives a strange result, first check this box and what is selected in the layer.
- **Name temporary layers straight away.** `Intersection`, `Difference`, `Difference (2)` – five minutes later you cannot tell them apart. And `Merge vector layers` writes the layer names into the `layer` field, so the name of a layer becomes data.
- **Recalculate other features' areas.** Any area field that came from another layer belongs to that feature, not to your piece.

## New terms

| Term | What it is |
|---|---|
| Select by location | selecting the features of one layer by how they lie relative to the features of another |
| Geometric predicate | a rule of position: intersects, contains, lies within, and so on |
| Intersect | two features have at least one point in common |
| Difference | everything covered by the features of another layer is cut out of the features of the input layer |
| Union | an overlay of layers that keeps all the pieces with all the overlaps |
| Selected features only | a box in a tool: take only the selected features from the layer |
| Rename Layer | rename a layer in the project; the file does not change |
| Merge vector layers | a tool that puts the features of several layers into one |
| Update existing field | in the field calculator: write new values into a field that already exists |
| Categorized | colouring a layer by the values of a field, one colour per value |
| "Last fire" class | the part of the slope where the last fire before 2026 was in a given period |
| Natural experiment | a comparison set up by life itself: similar places with different histories |
| First look (screening) | a quick assessment from ready-made data, to see whether it is worth looking further; conclusions are not built on it |

## Possible mistakes

**`modis.ba.poly` is not in the layer lists.** The layer was not brought back into the project. Do step 1.

**The intersection returned the whole burn scar, and the difference an empty layer.** `Selected features only` is not ticked for `Overlay layer`, and QGIS took all the burn scars in `modis.ba.poly`, including burn scar 294223 itself. Tick the box and repeat the round.

**`Select Features by Expression…` selected 0 features.** The layer selected in the `Layers` panel is not `modis.ba.poly`, or the numbers are written without single quotes.

**The `layer` field says `Intersection` and `Difference`.** The layers were not renamed before `Merge vector layers`. Rename them and merge again.

**The `no_fire_since_2016` class has an area of 700.18 ha.** This is the old area of the whole burn scar, which came with the difference. Recalculate the fields as in step 5.

**The sum of the classes is more than 700.18 ha.** The second round took the whole burn scar `effis_294223` as input instead of `rest_1`. Then places that burnt twice fall into two classes. Check `Input layer` in the second round.

**The field calculator says "Expression is invalid", and the expression reads `"area_ell_ha" $area`.** The field name got into the expression through a double click in the middle list. Delete the expression, leave `$area`, and choose the field in the drop-down list under `Update existing field`.

**After restarting QGIS there are no `rest_1` or `last_2017` layers.** These are temporary layers; they exist until the program is closed. The result is in `work/effis_294223_last_fire.gpkg`.

## Try it on your own data

Take your own burn scar from EFFIS and use selection by location to find all the fires that touched it. Sort them by `FIREDATE` from newest to oldest and divide your burn scar into last-fire classes with the same chain: as many rounds as there are periods. Check by the sum, and do not forget to name the limit: the downloadable database starts in 2016.

## Three exercises

1. Select burn scar `"id" = '10242'` (20 April 2017) in `modis.ba.poly` and run `Select by location`: `Select features from` – `effis_294223_last_fire`, `By comparing to the features from` – `modis.ba.poly` with `Selected features only` ticked. Which pieces are selected, and why is there a `no_fire_since_2016` piece among them?

   :::{dropdown} Answer
   We got three pieces selected, one from each class. The `last_2017` piece with `id_2` 10242 is the part of the 20 April 2017 burn scar on our slope itself. One of the `last_2022_2023` pieces lies inside the 2017 burn scar: this place burnt in 2017 and again in 2022–2023. And the `no_fire_since_2016` piece only borders burn scar 10242. A shared boundary means shared points, and `intersect` selects everything that has at least one point in common.
   :::

2. (On the area of a piece and an area in another layer's field.) In the table of fires, the 2023 fire has an `AREA_HA` of 1,178, but in our `last_2022_2023` class its piece is less than 4 ha. Why?

   :::{dropdown} Answer
   `AREA_HA` is the area of the whole 2023 burn scar according to EFFIS, while the intersection kept only the part of it that lies on the 2026 burn scar. The 2023 fire touched the edge of our slope. We always calculate the area of any piece ourselves (`$area`) rather than taking it from fields.
   :::

3. (On coordinate reference systems when overlaying layers.) `modis.ba.poly` is in EPSG:4326, the 2026 burn scar in EPSG:32629. Which system did the classes end up in, and why?

   :::{dropdown} Answer
   In EPSG:32629. The result of `Intersection` and `Difference` is in the system of the `Input layer`, and the input of each round was the 2026 burn scar or its remainder, that is, EPSG:32629. `Merge vector layers` merged the layers in the same system.
   :::

## What we can do now

- Bring previously downloaded data back into the project and check which year they start in.
- Select features by location: which burn scars touch our site.
- Divide a site into classes with an intersection – difference chain, and check the classes by their sum.
- Rename layers, merge several layers into one, recalculate fields that came from other layers and colour a layer by categories.
- Tell a first look from ready-made data apart from a basis for conclusions.

## What we saved

| File | Where |
|---|---|
| `effis_294223_last_fire.gpkg` – the last-fire classes, fields `layer`, `id_2`, `FIREDATE`, `area_ell_ha`, `area_utm_ha` | `bustantigo/work/` |
| the project with the coloured classes | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. User Manual, Processing algorithms: Vector selection → Select by location; Vector overlay → Difference, Intersection, Union; Vector general → Merge vector layers. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/index.html> – accessed 6 December 2026.

1. EFFIS. Data and services: how the burnt areas database is compiled (MODIS, Sentinel-2 since 2018); `readme.txt` in the archive `effis_layer.zip`. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> – accessed 2 December 2026.
2. MITECO. Estadística General de Incendios Forestales (EGIF): estadísticas y datos. <https://www.miteco.gob.es/es/biodiversidad/temas/incendios-forestales/estadisticas-datos.html> – accessed 6 December 2026.
3. EFFIS. Burnt areas, `effis_layer.zip`. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> – downloaded 2 December 2026.
4. EFFIS. Data license. <https://forest-fire.emergency.copernicus.eu/about-effis/data-license> – accessed 6 December 2026.
5. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data for 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519> – accessed 6 December 2026.
