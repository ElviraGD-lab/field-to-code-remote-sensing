---
title: "5.6 The difference before and after: dNBR and RBR"
---

> **Research route.** Stage 5 of 8 – method check. The answer key for the check is ready: the 225 squares have final labels, recorded before any index. NBR before and after the fire has been calculated in every pixel. Today we turn two images into one change map and measure the main thing: how much the slope "moves" on its own, without fire. Without this number we cannot honestly say where the fire is and where it is just spring.

## Where we are

The pair product holds two bands: `NBR_pre` (3 April 2026) and `NBR_post` (10 April). In a burnt pixel NBR fell from +0.33 to −0.44. On the unburnt slope it hardly changed: +0.39 → +0.43.

We have checked the cloud mask: there are no clouds, cloud shadows or water in our window on either date. So NBR has been calculated in all 75,000 pixels.

But two images are not yet a burn scar map. The map has to answer one question: **did this pixel change between 3 and 10 April, and did it change more than the land changes on its own?**

## Why this matters for the whole study

Our study asks what repeated fires do to a slope: whether shrub comes back, whether pasture stays, whether bare ground grows. To answer, we need to know for each place **how many times and when it burnt**. A ready-made fire history since 1985 will come from a dataset that scientists built from Landsat images – but we cannot trust it blindly. First we learn to find burnt ground in images ourselves and find out how far wrong we can be. Then we can check someone else's map too.

The main difficulty is one: the land changes without fire. In spring it turns green, in summer it dries out, a meadow is mown, a shadow passes over the slope. If we do not know how much NBR changes on its own, the map will start recording ordinary changes as "burnt" or missing weak burns. So today we measure the main number of the whole check – **the size of the noise**: how much NBR changes on land that certainly did not burn. We will later compare any change on the slope with it as well – both in images and in laser measurements of vegetation: a change smaller than the noise is not yet a change.

## What we will have at the end

- Two change maps in GeoTIFF format: `work/dnbr.tif` and `work/rbr.tif`.
- The layer `work/calib_areas.gpkg` – two calibration areas: unburnt land and the burn core, both without the 225 sample squares.
- A table: the mean and spread of dNBR and RBR on unburnt land and in the burn core.
- An entry in the project log.

Skill: calculating a new map from a formula of two rasters in QGIS, and measuring raster values inside outlines.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project contains the layers `strat_inside`, `strat_outside` and `ref_units`.
- The pair product saved with the NBR bands: the folder `bustantigo/work/work/s2_pair_20m_window.data/` holds the files `NBR_pre.img`, `NBR_pre.hdr`, `NBR_post.img`, `NBR_post.hdr`.
- SNAP is not needed in this lesson. If it is open, you can close it.
- A calculator.
- Time: about an hour.

## Research

### The first thought: just subtract

Fire brings NBR down. So burnt ground is where NBR after the fire is much lower than before. We subtract "after" from "before":

```
dNBR = NBR_pre - NBR_post
```

The letter d stands for *difference*. The order of subtraction is chosen so that burnt ground comes out positive: in our burnt pixel 0.3301 − (−0.4350) = **+0.7651**. On the unburnt slope: 0.3893 − 0.4255 = **−0.0362**, almost zero.

This is the method of Key and Benson that we talked about when we calculated NBR: the difference in NBR before and after the fire shows where it burnt and how severely [1].

### What is wrong with the simple difference

Picture two shrubs. The first is dense and green, with NBR 0.6 before the fire. The second is sparse, with ground showing between its branches, and NBR 0.1 before the fire. Both burnt completely, and after the fire the first has NBR −0.2 and the second −0.3.

- Dense: dNBR = 0.6 − (−0.2) = 0.8.
- Sparse: dNBR = 0.1 − (−0.3) = 0.4.

Both burnt equally – everything there was. Yet the dNBR of the sparse one is half as large. The reason is simple: the sparse shrub has less green, so it simply has less room to "fall". The simple difference measures **how much** was lost, not **what share** of what there was.

This matters for our study. A repeated fire comes where the shrub has not yet had time to grow back after the last one: the vegetation there is sparse and NBR before the fire is low. The simple difference may underestimate such burns, or even miss them. And repeated fires are the main thing we study.

### The relative difference: RBR

In 2014 Parks, Dillon and Miller proposed dividing the difference by how much there was before the fire [2]:

```
RBR = dNBR / (NBR_pre + 1.001)
```

RBR stands for *relativized burn ratio*. We check it on the same two shrubs:

- Dense: 0.8 / (0.6 + 1.001) = 0.8 / 1.601 = 0.50.
- Sparse: 0.4 / (0.1 + 1.001) = 0.4 / 1.101 = 0.36.

In dNBR the sparse shrub lagged behind by half (0.8 against 0.4). In RBR the gap is now less than one and a half times (0.50 against 0.36). Sparse vegetation that burnt completely is no longer "lost".

**Why add 1.001?** NBR ranges from −1 to +1. If we divided simply by NBR before the fire, then with NBR near zero we would be dividing by almost zero, and the numbers would shoot off to infinity. Adding 1.001 keeps the denominator always above zero: even at the lowest possible NBR, −1, it equals 0.001. The authors write that larger additions agreed less well with field observations, and that they did not try smaller ones, so that the formula would never break whatever the data [2, section 2.2]. Our lowest NBR before the fire is −0.3381; we saw it in the `Statistics` window. So our denominator is never below 0.66.

Does it work in practice? The authors compared dNBR, RBR and another relative index on 18 fires with field descriptions. On average RBR agreed with the field best of all, but not on every fire: on 13 out of 18 [2, sections 3.1 and 3.3].

### Our choice: both maps, and the labels decide

This is written in the study plan [3]: we build **both** maps, dNBR and RBR, and then check each against the 225 labels. We keep the one with the higher accuracy for the "burnt" class. If the difference is smaller than one standard error, we keep RBR – because it was designed precisely for places with sparse vegetation before the fire, which is where repeated fires happen. We do not choose the index "by eye": the check and a rule written in advance will choose it.

### Noise: how much the land changes without fire

Even on a slope where there was no fire, dNBR will not be exactly zero. We have already seen this in the numbers when we checked the class map: on 10 April vegetation pixels are on average brighter in the near infrared than on 3 April (`B8A` 0.2637 → 0.2902), and the NBR of the unburnt pixel rose from 0.39 to 0.43. In a week the living leaves became slightly greener. That is spring, not fire. There are other causes as well: the light fell slightly differently, the air was slightly different, a meadow was mown somewhere.

All this together we call **noise** – change that has nothing to do with the fire. To know where the noise ends and the burnt ground begins, we have to measure the noise as a number. For that we need land that we are sure did not burn, and many pixels on it.

Key and Benson give an example: unburnt land usually gives a dNBR of roughly −0.100 to +0.099 [1, Table LA-2, p. LA-39]. But they warn straight away that the limits are flexible and depend on the pair of images; shifts of up to 0.1 occur. So we do not take someone else's numbers but measure our own – on our own pair.

### Where to measure: calibration areas

We already have suitable layers. When we prepared the sample for the check, we divided the area checked into three strata:

- `strat_outside` – "outside": everything more than 60 m beyond the EFFIS burn scar outline. By the EFFIS outline, this land did not burn.
- `strat_inside` – "inside": everything more than 60 m inside the outline. This is the burn core.
- `strat_edge` – the edge, 120 m wide, where the boundary is uncertain. We do not use it.

But these strata also contain the 225 squares of our sample. We cannot use them. Why?

Picture an exam. The 225 labelled squares are the answers we will use to check the map. If we chose the "burnt" line using the same squares, the map would pass the check well simply because it had been fitted to it. The check would be checking itself. So the study plan requires that the noise and the threshold are taken only from the calibration areas – that is, from "outside" and "inside" **without** the 225 squares – and that the labels of the squares are not opened meanwhile [3].

Each square is exactly one 20 × 20 m pixel. A familiar tool, `Difference`, will cut them out of the strata. From the `ref_units` layer we need only the shape of the squares. We do not open its table of labels in this lesson.

### How to measure: the mean and the spread

For each area we calculate five numbers:

- **the number of pixels** (`Count`) – how many values went into the calculation;
- **the mean** (`Mean`) – where the values lie on average;
- **the standard deviation** (`St dev`) – how widely the values are spread around the mean. Small means all pixels are close to the mean; large means they differ a lot. For noise, this is its "size";
- **the minimum** and **the maximum** (`Minimum`, `Maximum`) – the most extreme values.

For areas given as outlines, the easiest way to do this is in QGIS: the `Zonal statistics` tool calculates the raster values inside each outline.

### Why QGIS and not SNAP in this lesson

We calculated NBR in SNAP, and SNAP saved it in the `.data` folder as ordinary raster files: `NBR_pre.img` with a text metadata file `NBR_pre.hdr`, which records the size, the grid and the coordinate reference system. QGIS opens such files directly. From here on we need three things: arithmetic on two ready rasters, work with outlines, and saving the result as GeoTIFF – and we keep the results of the study in GeoTIFF [3]. QGIS does all this by itself, without moving from one program to another.

### What could mislead us

- **The order of subtraction reversed.** `NBR_post - NBR_pre` makes burnt ground negative. We check on the burnt pixel: dNBR should be about +0.77.
- **The wrong calculator.** QGIS has two tools called `Raster calculator`. We need the one in the `Raster analysis` group.
- **Sample squares in the calibration areas.** We check the number of pixels: it should be smaller than in the original strata by exactly the number of squares in the stratum.
- **An inaccurate EFFIS outline.** The outline was drawn from images of another satellite. If somewhere it drew the boundary inaccurately, burnt pixels will end up in "outside" and unburnt ones in "inside". This shows in the extreme values, and we will discuss them.

## How to do it

Each row of a table is one action. We go from top to bottom and compare with the column "What you should get".

### Step 1. We open NBR in QGIS

**Why.** The formula needs both NBR rasters as layers of the project.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open the project `bustantigo/project_qgis/bustantigo.qgz` | the layers of the project in the `Layers` panel |
| 2 | Finder (Windows – File Explorer, Linux – your file manager) | open the folder `bustantigo/work/work/s2_pair_20m_window.data/` | a long list of `.img` and `.hdr` files |
| 3 | Finder | find the file `NBR_pre.img` and drag it with the mouse into the `Layers` panel in QGIS | a new layer `NBR_pre` in the `Layers` panel; a grey image of the window on the map |
| 4 | Finder | drag `NBR_post.img` in the same way | a new layer `NBR_post`; a dark patch where the burn scar is |
| 5 | `Layers` panel | check the layer names | exactly `NBR_pre` and `NBR_post`. These names will go into the formula |

There is no need to drag the `.hdr` files: QGIS reads the metadata file next to the `.img` by itself.

### Step 2. The dNBR map

**Why.** The difference between NBR before and after in each of the 75,000 pixels.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Processing` | `Toolbox` | the `Processing Toolbox` panel on the right |
| 2 | `Processing Toolbox`, search field | type `raster calculator` | several tools in the list |
| 3 | list | in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window. The tool with the same name in the `GDAL` group is a different one; we do not use it |
| 4 | `Input layers`, the `…` button on the right | tick `NBR_pre` and `NBR_post`, click `OK` | the field shows that two layers are selected |
| 5 | `Expression` field | delete whatever is there and type `"NBR_pre@1" - "NBR_post@1"` | |
| 6 | `Output extent`, `Output cell size`, `Output CRS` | leave empty | QGIS will take the extent, pixel size and coordinate reference system from the NBR layers |
| 7 | `Calculated`, the `…` button on the right | `Save to File…` | the save window |
| 8 | save window | folder `bustantigo/work/`, name `dnbr`, file type GeoTIFF (`.tif`) → `Save` | the `Calculated` field shows the path to `dnbr.tif` |
| 9 | window | `Run` | a completion message at the bottom of the window |
| 10 | window | `Close` | a new layer `dnbr` in the `Layers` panel; on the map the burn scar is light, grey around it |

What `"NBR_pre@1"` means: the layer name in quotation marks, and `@1` is its first band. Our rasters have one band.

![Figure 1. The Raster calculator window: Input layers — 2 input(s) selected; Expression "NBR_pre@1" - "NBR_post@1"; Output extent, Output cell size and Output CRS empty; the Calculated field shows the path to the file dnbr in the folder bustantigo/work](../../images/ch05-06-dnbr-calculator.jpg)

*Figure 1. Calculating the dNBR map. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 3. The RBR map

**Why.** The relative difference – the second map we will check.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `raster calculator` | |
| 2 | list | in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window |
| 3 | `Input layers`, the `…` button | tick `NBR_pre` and `NBR_post`, `OK` | two layers selected |
| 4 | `Expression` field | delete everything and type `("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)` | |
| 5 | `Output extent`, `Output cell size`, `Output CRS` | leave empty | |
| 6 | `Calculated` → `…` → `Save to File…` | folder `bustantigo/work/`, name `rbr`, file type GeoTIFF (`.tif`) → `Save` | the path to `rbr.tif` |
| 7 | window | `Run`, then `Close` | a new layer `rbr` |

The brackets in the RBR formula must not be left out. Without them QGIS divides first and subtracts afterwards, and the result is a completely different number.

![Figure 2. The Raster calculator window: Expression ("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)](../../images/ch05-06-rbr-calculator.jpg)

*Figure 2. Calculating the RBR map: both pairs of brackets are in place. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 4. We check on the burnt pixel

**Why.** To make sure the program calculated the same as we did by hand.

First the calculator, with the NBR numbers we already know:

- dNBR = 0.3301 − (−0.4350) = 0.7651;
- RBR = 0.7651 / (0.3301 + 1.001) = 0.7651 / 1.3311 = 0.5748.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | bottom bar of the QGIS window, the `Coordinate` field | click in the field, delete, type `688550,4802050`, press `Return` (Windows and Linux: `Enter`) | the map has moved: this point is now in the centre of the map |
| 2 | bottom bar, the `Scale` field | delete, type `1:500`, `Return` | the pixels on the map are large squares |
| 3 | `Layers` panel | click the name of the `dnbr` layer | the layer is selected |
| 4 | top toolbar | turn on `Identify Features` (the button with an arrow and the letter "i") | |
| 5 | map | click exactly in the centre of the map | the `Identify Results` panel on the right |
| 6 | `Identify Results` | open the `(Derived)` section and look at the coordinates of the click | `X` about `688550`, `Y` about `4802050`, no more than 10 m off. If more, click closer to the centre |
| 7 | `Identify Results` | read the band value (the `Band 1` line) | about `0.7652` |
| 8 | `Layers` panel | click the name of the `rbr` layer | |
| 9 | map | click in the same place | `Identify Results` shows a value of about `0.5748` |

The last digit may differ by one: the calculator worked with rounded NBR values, the program with full ones.

### Step 5. We look at the two maps

**Why.** Before measuring with numbers, to see what the change looks like.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | untick all layers except `dnbr` | only `dnbr` on the map |
| 2 | `Layers` panel | right-click `dnbr` → `Zoom to Layer(s)` | the whole 5 × 6 km window is visible |
| 3 | map | look | the burn scar is a large light patch; the unburnt slope is an even grey; inside the burn scar there are grey islands |
| 4 | `Layers` panel | tick `rbr` (it is above `dnbr`) and untick `dnbr` | the same shape of burn scar, only the shades are slightly different |

Both maps show one patch. Where exactly to draw the "burnt" line we do not decide yet: for that we first need the noise number.

![Figure 3. The dNBR map in QGIS: the burnt area is a large light patch, the unburnt slope around it is grey, and there are grey islands inside the burnt area](../../images/ch05-06-dnbr-map.jpg)

*Figure 3. The dNBR map. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

![Figure 4. The RBR map in QGIS: the same shape of the burnt area, with slightly different shades](../../images/ch05-06-rbr-map.jpg)

*Figure 4. The RBR map. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 6. The calibration areas

**Why.** To get unburnt land and the burn core without the 225 sample squares.

The "outside" area:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `Difference`; in the `Vector overlay` group, double-click `Difference` | the `Difference` window |
| 2 | `Input layer` | `strat_outside` | |
| 3 | `Overlay layer` | `ref_units` | |
| 4 | `Difference` | leave `[Create temporary layer]` | |
| 5 | window | `Run`, then `Close` | a new layer `Difference` |
| 6 | `Layers` panel | right-click `Difference` → `Rename Layer`, type `calib_outside`, `Return` | the layer `calib_outside` |

The "inside" area:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Difference` | the `Difference` window |
| 2 | `Input layer` | `strat_inside` | |
| 3 | `Overlay layer` | `ref_units` | |
| 4 | `Difference` | leave `[Create temporary layer]` | |
| 5 | window | `Run`, then `Close` | a new layer `Difference` |
| 6 | `Layers` panel | right-click `Difference` → `Rename Layer`, type `calib_inside`, `Return` | the layer `calib_inside` |

**Check by eye.** We turn on only `calib_outside` and zoom in anywhere: the ring shows small square holes of 20 × 20 m – these are the sample squares that were cut out.

![Figure 5. The Difference window: Input layer strat_outside, Overlay layer ref_units, Difference — [Create temporary layer]](../../images/ch05-06-difference.jpg)

*Figure 5. We cut the sample squares out of the ring of unburnt land. Screenshot by the author, QGIS.*

### Step 7. Both areas in one file

**Why.** One table with two rows is more convenient than two tables. And the file will be needed when we choose the threshold.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `merge`; in the `Vector general` group, double-click `Merge vector layers` | the `Merge vector layers` window |
| 2 | `Input layers`, the `…` button | tick only `calib_outside` and `calib_inside`, `OK` | two layers selected |
| 3 | `Destination CRS` | leave empty | |
| 4 | the `Add source layer information (layer name and path)` box | must be ticked | a column with the name of the source layer will be added to the table |
| 5 | `Merged` → `…` → `Save to File…` | folder `bustantigo/work/`, name `calib_areas`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | a new layer `calib_areas` |
| 7 | `Layers` panel | right-click `calib_outside` → `Remove Layer…`; the same for `calib_inside` | the temporary layers are removed; both areas are in the file `calib_areas.gpkg` |

![Figure 6. The Merge Vector Layers window: Input layers — 2 input(s) selected; Destination CRS empty; the box Add source layer information (layer name and path) ticked; Merged — calib_areas.gpkg in the folder bustantigo/work](../../images/ch05-06-merge.jpg)

*Figure 6. Both areas in one file. Screenshot by the author, QGIS.*

### Step 8. We calculate dNBR and RBR inside the areas

**Why.** To get the mean and the spread of each map on unburnt land and in the burn core.

The `Zonal statistics` tool does not change the layer of areas but makes a copy of it with new columns. So we calculate in two passes: the first time dNBR over the areas, the second time RBR over the copy produced by the first pass. Then all the numbers end up in one table.

First dNBR:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `zonal`; in the `Raster analysis` group, double-click `Zonal statistics` | the `Zonal statistics` window |
| 2 | `Input layer` | `calib_areas` | |
| 3 | `Raster layer` | `dnbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | delete what is there (`_`), type `dnbr_` | |
| 6 | `Statistics to calculate`, the `…` button on the right | tick only `Count`, `Mean`, `St dev`, `Minimum`, `Maximum`; untick `Sum` and the rest; go back to the window with the `<` arrow at the top of the list | the field shows: `Count,Mean,St dev,Minimum,Maximum` |
| 7 | `Outputs` → `Zonal Statistics` | leave `[Create temporary layer]` | |
| 8 | window | `Run`, then `Close` | a new temporary layer `Zonal Statistics` in `Layers` |

Now RBR – over this temporary layer:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal statistics` | the `Zonal statistics` window |
| 2 | `Input layer` | `Zonal Statistics` – the temporary layer from the first pass, **not** `calib_areas` | |
| 3 | `Raster layer` | `rbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | delete, type `rbr_` | |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count`, `Mean`, `St dev`, `Minimum`, `Maximum`; the `<` arrow | the same five items in the field |
| 7 | `Outputs` → `Zonal Statistics` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `calib_stats`, type `GPKG files (*.gpkg)` → `Save` | |
| 8 | window | `Run`, then `Close` | a new layer `calib_stats` in `Layers` |
| 9 | `Layers` panel | right-click the temporary `Zonal Statistics` → `Remove Layer…` | the temporary layer is removed; all the numbers are in `calib_stats` |

### Step 9. We read the table

**Why.** To read the main numbers of the lesson: how much each map "is noisy" on unburnt land and how strongly it changes in the burn core. The farther apart these two clouds of numbers are, the more confidently we can draw a line between them.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `calib_stats` → `Open Attribute Table` | a table of two rows |
| 2 | table | scroll right to the end | the last columns: `layer`, `path`, then `dnbr_count`, `dnbr_mean`, `dnbr_stdev`, `dnbr_min`, `dnbr_max`, `rbr_count`, `rbr_mean`, `rbr_stdev`, `rbr_min`, `rbr_max` |
| 3 | `layer` column | see which row is which | `calib_outside` – unburnt land, `calib_inside` – the burn core |
| 4 | table | write down all ten numbers of each row, to four decimal places | |
| 5 | table | close | |
| 6 | menu `Project` | `Save` | the project is saved with the layers `dnbr`, `rbr`, `calib_areas`, `calib_stats` |

**Check.** `dnbr_count` and `rbr_count` in the same row are equal: both maps were calculated over the same pixels.

### Step 10. We write it in the log

**Why.** To record the noise and the burn core before we choose the threshold. That way it is clear that the threshold was later chosen from these numbers and not fitted to the labels.

We open `bustantigo/log.txt` and add at the end, putting the date and our own numbers in place of `...`:

```
## Change maps dNBR and RBR — <date>
- dNBR = NBR_pre - NBR_post; RBR = dNBR / (NBR_pre + 1.001); QGIS Raster calculator
- files: work/dnbr.tif, work/rbr.tif (GeoTIFF, 250 x 300 pixels, 20 m)
- check, burn pixel 688550, 4802050: dNBR ..., RBR ... (calculator 0.7651, 0.5748)
- calibration areas (analysis plan, 8.1): strat_outside and strat_inside without the 225 sample units (ref_units, shape only; labels not opened); work/calib_areas.gpkg
- unburnt land (calib_outside), ... pixels: dNBR mean ..., st dev ..., min ..., max ...; RBR mean ..., st dev ..., min ..., max ...
- burn core (calib_inside), ... pixels: dNBR mean ..., st dev ..., min ..., max ...; RBR mean ..., st dev ..., min ..., max ...
```

## What we got and what it means

This is what we got:

| | Unburnt land (`calib_outside`) | Burn core (`calib_inside`) |
|---|---|---|
| Pixels | 34,299 | 15,145 |
| dNBR, mean | −0.0526 | 0.6243 |
| dNBR, standard deviation | 0.0656 | 0.2100 |
| dNBR, minimum and maximum | −0.3891 … 0.3112 | −0.0736 … 0.9431 |
| RBR, mean | −0.0429 | 0.4486 |
| RBR, standard deviation | 0.0545 | 0.1414 |
| RBR, minimum and maximum | −0.3514 … 0.2319 | −0.0930 … 0.6461 |

We go through it row by row.

**Unburnt land turned slightly greener on average.** The mean dNBR is −0.05, which means NBR on 10 April is on average slightly higher than on 3 April. This is the same spring green that we saw when we calculated the mean `B8A` of vegetation (0.2637 → 0.2902). Now it is measured as a number over all the unburnt land. The mean lies inside the Key and Benson example for unburnt land (from −0.100 to +0.099) [1, p. LA-39].

**The noise is about 0.07.** The standard deviation of dNBR on unburnt land is 0.0656. This is the "size" of change without fire on our pair of images.

**Burnt ground changes much more than the noise.** The mean dNBR in the burn core is 0.62. It is separated from the mean of unburnt land by 0.6243 − (−0.0526) = 0.6769 – more than ten "noise sizes" (0.6769 / 0.0656 = 10.3). For RBR it is similar: (0.4486 + 0.0429) / 0.0545 = 9.0. On our slopes fire changes NBR so strongly that it cannot be mistaken for spring. So burnt ground shows up confidently in the before and after images. How accurate the burn scar map will turn out, we will learn when we check it against the 225 labels made before any index.

**But the extreme values are a reminder to be careful.** On unburnt land there are pixels with dNBR up to +0.31, and in the burn core down to −0.07. So "outside" has places that changed strongly, and "inside" has places that did not change at all. Inside the burn scar these are islands of unburnt slope – we saw them on the `dnbr` map as grey patches. What changed outside we do not know yet: perhaps an inaccuracy of the EFFIS outline, perhaps another change on the ground. So the "burnt" line cannot simply be drawn "between the minimum and the maximum". To find it, we have to look at how all the values are distributed, not just the extreme ones. That is the next step.

**dNBR or RBR?** All the RBR numbers are smaller, because the difference is divided by a number from 0.66 to 1.8: our NBR before the fire ranges from −0.34 to 0.80, plus 1.001. Both maps separate burnt ground from noise well. Which one to keep, the labels will decide, by the rule written in advance.

Limits. We measured the noise on one pair of images a week apart. On a pair a year apart the noise will be different: over a year a slope changes more than over a week. So for any other pair of dates – both images and laser measurements – the noise is measured again, on its own data.

## Three questions

1. Why is dNBR calculated as "before minus after" and not "after minus before"?

   :::{dropdown} Answer
   So that burnt ground comes out positive. Fire brings NBR down, so "before" is larger than "after" and the difference is above zero. This is how Key and Benson write it [1], and how it is in our study plan [3].
   :::

2. Why does the RBR denominator add 1.001 instead of using just NBR before the fire?

   :::{dropdown} Answer
   NBR can be near zero and even −1. Dividing by almost zero would give huge numbers. With 1.001 added, the denominator is always above zero.
   :::

3. Why can the noise not be measured over all the "outside" pixels, sample squares included?

   :::{dropdown} Answer
   The 225 squares are the check of the map. If we chose the noise and the threshold from them, the map would be fitted to the check, and the check would no longer be honest.
   :::

## Why we can trust it

- **The formulas come from the study plan** [3]: dNBR follows the method of Key and Benson [1], RBR follows Parks and co-authors [2].
- **Checked on the calculator:** in the burnt pixel QGIS gave the same dNBR and RBR as we got by hand.
- **Calibration areas without the sample:** the squares were cut out and the labels were not opened. The procedure was written in the study plan before the indices were calculated.
- **The count adds up:** the number of dNBR and RBR pixels in each area is the same.
- **What has not been checked.** Whether all the "outside" land really did not burn. The extreme values say there are strongly changed pixels there. We will look at them when we build the distribution of values.

## Worth knowing

RBR was not the first index of its kind. Before it there was RdNBR – the difference divided by the square root of the absolute value of NBR before the fire. It also helped with sparse vegetation, but it broke down when NBR before the fire was near zero: the numbers shot off to infinity, and at zero the formula could not be calculated at all. RBR solved this with a simple addition of 1.001 [2]. A small engineering decision – and the formula works on any data.

## Programmer's tips

- **QGIS reads SNAP rasters directly.** In the `.data` folder each band is a separate `.img` file with a `.hdr` metadata file. Drag the `.img` into QGIS and work, with no export.
- **`Zonal statistics` does not touch the layer of areas** but makes a copy with new columns. Feed the copy into a second pass with a different prefix (`rbr_`) – more columns appear next to the first, all in one table.
- **A column prefix** saves you from confusion: `dnbr_mean` and `rbr_mean` show at once which map a number belongs to.

## New terms

| Term | What it is |
|---|---|
| dNBR (differenced NBR) | the difference in NBR before and after the fire: `NBR_pre − NBR_post`; burnt ground is positive |
| RBR (relativized burn ratio) | the relative difference: `dNBR / (NBR_pre + 1.001)`; takes into account how much vegetation there was before the fire |
| noise | change in values that has nothing to do with the fire: spring, light, air, work on the land |
| calibration area | land used to set the noise and the threshold; for us, "outside" and "inside" without the sample squares |
| standard deviation (St dev) | a number that shows how widely values are spread around the mean |
| `Zonal statistics` | QGIS tool: raster numbers inside each outline of a layer |

## Possible mistakes

- **An error in the expression in `Raster calculator`.** The layer name is not written as in the `Layers` panel, or the quotation marks are missing. It must be exactly `"NBR_pre@1"`, with double quotation marks.
- **dNBR of about −0.77 in the burnt pixel.** The order of subtraction is reversed. Delete the layer and the file and calculate again with `"NBR_pre@1" - "NBR_post@1"`.
- **RBR in the burnt pixel is not 0.57.** The brackets are missing. Check the expression: `("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)`.
- **A different `Raster calculator` opened, with the fields `Input layer A`, `Input layer B`.** This is the tool from the `GDAL` group. Close it and open the one in the `Raster analysis` group.
- **`dnbr_count` equals the number of pixels of the whole `strat_outside` layer, with nothing subtracted for the squares.** In `Difference`, the `Overlay layer` was not `ref_units`. Repeat step 6.
- **The table columns are called `_count`, `_mean`.** The `_` prefix was not replaced with `dnbr_` or `rbr_`. It is simplest to remove `calib_stats` from the project and do step 8 again.

## Exercise

For your own pair of images, calculate dNBR and RBR. Choose unburnt land well away from the burn scar and a burn core, without touching the points you will use to check the map. Measure the mean and the standard deviation of both maps in both areas.

:::{dropdown} Answer
The sign that it worked is that in a burnt pixel dNBR and RBR agree with the calculator; on unburnt land the mean dNBR is close to zero; and the mean in the burn core lies many noise standard deviations away from the mean of unburnt land. If it lies only one or two away, fire on your pair is hard to tell from noise, and this should be written down.
:::

## What we can do now

- Calculate a new map from a formula of two rasters in QGIS.
- Explain why the relative difference RBR is better than the simple dNBR for sparse vegetation.
- Measure noise – change without fire – on land where there was certainly no fire.
- Keep the check sample apart from the data the map is built from.

## What we saved

- `bustantigo/work/dnbr.tif` and `bustantigo/work/rbr.tif` – two change maps;
- `bustantigo/work/calib_areas.gpkg` – two calibration areas;
- `bustantigo/work/calib_stats.gpkg` – the same areas with the dNBR and RBR numbers;
- the project `bustantigo.qgz` with the layers `NBR_pre`, `NBR_post`, `dnbr`, `rbr`, `calib_areas`, `calib_stats`;
- `bustantigo/log.txt` – the entry on the change maps and the noise.

## Sources

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> – Table LA-2 on p. LA-39 accessed 23 December 2026.
2. Parks S.A., Dillon G.K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827 (open access) – accessed 23 December 2026.
3. Project repository: study plan, `research/analysis-plan.md`, sections 8.1 and 11.
