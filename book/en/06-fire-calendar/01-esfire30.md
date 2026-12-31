---
title: "6.1 ESFire30: a ready-made fire history"
---

> **Research route.** Stage 6 of 8 – the fire calendar. The method has been checked: the 2026 fire map found all the burnt ground among the check points, and of what it called burnt, 98.5% really did burn. Today we take a ready-made burnt area map of Spain for 1985–2025, ESFire30, and check it on our own land, in Allande and Tineo. The next step is to count how many times and when each place burnt.

## Where we are

We can find burnt ground from two images, and we know how far wrong we are when we do. But our question is about repeated fires. To answer it, we need a fire history over many years: where it burnt in 1989, where in 2005, where in 2017.

To make such a history ourselves would mean repeating the whole check of the method for every year since 1985: choosing Landsat images, putting them together, calculating the index, drawing the threshold, checking. That is forty maps. This work has already been done and published: the ESFire30 dataset, the burnt areas of peninsular Spain year by year [1, 2]. Our task today is not to take it on trust but to check how it sees our land.

## Why this matters for the whole study

All three answers of the study rest on the fire history. To understand whether shrub comes back, we need to know how many years have passed since the fire. To compare a place that burnt once with a place that burnt three times, we need to know how many times each place burnt.

If the history is wrong, so are the answers. A place where a fire was missed will end up among those "burnt once" instead of "twice", and the difference between the groups will blur. So before counting we have to know what the history misses, what it invents and how often.

## What we will have at the end

- The file `work/esfire30_search.gpkg`: all the ESFire30 fires of 1985–2025 that touch Allande and Tineo, with the field `year`. All the counting that follows rests on it.
- The check files: `effis_search.gpkg`, `effis_x_esfire.gpkg`, `effis_missed.gpkg`, `viirs_search.gpkg`, `viirs_far.gpkg`.
- An answer to what share of the EFFIS burnt areas of 2016–2025 ESFire30 found in the same year and in the same place.
- A list of the EFFIS burnt areas that are not in ESFire30, and the largest of them on images.
- The VIIRS fire points around which ESFire30 has no burnt area in any year.
- A decision on how to use the history from here on.
- An entry in the project log.

Skill: taking a ready-made dataset, reading it, putting it together in one layer and checking it against independent sources – another database, fire points and images.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project needs the layers `modis.ba.poly`, `ideas_concejos — concejos`, `viirs_spain`.
- A Copernicus Browser account (we have one).
- About 50 MB of disk space.
- Time: two hours.

## Research

### What ESFire30 is

ESFire30 was made at the Universidad de Alcalá [1]. It is a map of the burnt areas of the whole of peninsular Spain from Landsat images with a 30 m pixel, separately for each year from 1985 to 2025.

How it was made, in outline. For each pixel, out of the year's images, the cloud-free image where NBR is lowest is taken – the moment when the place looks most "burnt". An annual composite is put together from such images. A program trained on the fires of 2017 marks the burnt pixels on it. Neighbouring burnt pixels with dates within 16 days of each other are gathered into one patch – one fire. Patches smaller than 5 ha are discarded [1].

The principle is familiar to us: it is the same NBR and the same rule "we look for burnt ground by the drop", only over forty years and with one method for all the years. That last point matters most. If the history for different years had been made by different methods, we could not tell a real change in fires from a change in the method.

### What is already known about it

The authors checked the map on three areas of Spain for five years – 1985, 1994, 2002, 2017 and 2022 [1]. One area is in Galicia, the neighbour of Asturias, with the same small pasture fires. There the map missed 24% of the burnt area and drew 1.2% too much. For the three areas together: 29% missed, 0.6% too much.

From this comes the main point: almost everything that is drawn is real burnt ground, but a noticeable part of the burnt ground is not drawn. In Galicia the map agreed with the truth worst in 1985 and 2002, and best in 2017 and 2022 [1].

The authors also make an honest reservation: they have not yet checked each individual fire [1]. So how ESFire30 sees the fires of our own slopes is unknown. That is what we will check.

### What to check it against

We cannot check it against our own labels, as we did the 2026 map: forty years cannot be labelled by hand. There are three independent sources, and each has its own strength.

1. **EFFIS outlines.** The European database of burnt areas, made from other satellites and by another method. Our EFFIS file starts in February 2016. So we can compare 2016–2025: where EFFIS sees burnt ground and ESFire30 does not, and the other way round.
2. **VIIRS fire points** since 2012. These are not burnt areas but fire burning at the moment of the overpass. If VIIRS saw fire where ESFire30 has not drawn a single burnt area in all forty years, that is a reason to take a closer look.
3. **Images.** Where the sources disagree, Sentinel-2 images before and after are the judge.

Neither EFFIS nor VIIRS is the final truth. EFFIS has its own gaps and its own outline errors; a VIIRS point is the centre of a 375 m pixel. So a disagreement is not a verdict on ESFire30 but a place to look at.

### How to compare with EFFIS honestly

Three rules.

- **The same land.** We cut both layers along the boundary of Allande and Tineo. Otherwise a fire that lies half in a neighbouring concejo will not be compared in full.
- **The same year.** Our slopes burn again and again. If an EFFIS burnt area of 2021 lies where ESFire30 drew a burnt area of 2020, it is not the same fire. We count only the same year as a match.
- **The same measure.** We divide the area of EFFIS burnt ground covered by ESFire30 burnt areas of the same year by the whole area of the EFFIS burnt areas. This is the share that ESFire30 confirms.

One thing has to be kept in mind from the start. An EFFIS outline is a boundary drawn around a fire, together with the unburnt islands inside it. ESFire30 counts each 30 m pixel. So even a perfect ESFire30 would not cover EFFIS one hundred per cent.

### What to do with the disagreements we find

Redraw nothing. We record the disagreements and take them into account in the conclusions, but we take the history as it is.

Why not add the EFFIS outlines to ESFire30 where it missed something? Because only the years since 2016 could be added to. Then the history of the last ten years would be fuller than that of the first thirty, and in the recent years we would see "more fires" only because we looked better. One yardstick for all the years matters more.

### What could mislead us

- **Different files, different structure.** A ready-made dataset was put together over years, and its files may differ. We have to see this before merging, not after.
- **The year of the fire.** A fire at the end of December or the beginning of January may end up in the wrong year: the annual composite takes the most "burnt" image of the year.
- **Small fires.** By definition, ESFire30 has no patches smaller than 5 ha.
- **An EFFIS outline is also someone's map.** We may mistakenly blame its errors on ESFire30. So we look at disputed cases on images.

## The whole path of the lesson as one story

Before pressing any buttons, we go through the whole path in words. Then in each step it will be clear where we are on this path.

**First we take it and read it.** We download ESFire30 and, before anything else, look at how it is built. It is forty-one files, one per year. It turns out the files are not all the same: the old years are in metres of one coordinate reference system, the last two in degrees, and the area field has three different names. Had we not seen this, we might, for example, have added up areas from different fields and got a quiet mistake. A lesson for life: we read other people's data first and calculate afterwards.

**Then we put it together in one layer.** Forty-one files are awkward to compare one by one, so we gather them into one layer and at once convert it to the metres of our project. From the file name (`BA_1997`) we make a numeric field with the year – the axis of the whole history. We keep only the fires that touch Allande and Tineo: by the study plan, the study area will be chosen inside these two concejos. A fire that crosses the boundary we take whole, because it is one fire.

**The first check – against EFFIS.** EFFIS is another database of burnt areas, made by another method, and it exists from 2016. For the comparison to be honest, both databases must lie on the same land (we cut EFFIS along the boundary of Allande and Tineo), in the same units (we convert EFFIS to metres) and be compared within the same year (our slopes burn again and again, and burnt ground of another year in the same place is another fire). We cut each EFFIS burnt area with the ESFire30 burnt areas. Each piece learns both years: the year according to EFFIS and the year according to ESFire30. We keep the pieces where the years match and add up their area. Dividing by the whole area of the EFFIS burnt areas, we get the share that ESFire30 confirms: 73.5%.

Why not one hundred per cent? Partly because an EFFIS outline goes round a fire together with its unburnt islands, while ESFire30 draws only burnt pixels. Partly because ESFire30 really does miss things: the authors themselves counted 24% of the burnt area missed in Galicia. Our uncovered share, 26.5%, is of the same order.

**Then we look for fires missed entirely.** A share of area does not tell us whether the edges of large fires were missed or whole fires. So we make a list of the EFFIS burnt areas that ESFire30 found at least in part, match it against all the EFFIS burnt areas and see what does not match. There are 59 such of 210, but their area is only 2.2% – mostly small burnt areas, many smaller than 5 hectares, and ESFire30 does not draw those by its own rule.

**The second check – against VIIRS fire points.** EFFIS starts in 2016, and VIIRS in 2012, so the fire points check four more years. We look for fire where ESFire30 has no burnt area closer than 375 metres in all forty years. There are 25 such points out of 2,922, more than half of them on the days of the big wave of fires in March 2023. So ESFire30 rarely misses whole places where there was fire.

**The third check – images.** Where the databases disagree, images before and after decide. We look at three disputed cases and get three different answers. A 2016 fire that is not in EFFIS is there on the images – ESFire30 is right. An April 2021 burnt area is there on the images but not in ESFire30 – ESFire30 missed it. For a February 2019 burnt area, the EFFIS outline was drawn not on burnt ground, while the fire was nearby – EFFIS was wrong. So neither database is the final truth, and one cannot be repaired from the other.

**The decision.** We take the ESFire30 history as it is, one for all forty years, and redraw nothing. We will call the number of fires at each place "at least". This error works in one direction: it can only blur the difference between places that burnt once and places that burnt many times, but it cannot invent one. If we find a difference, it is real. On this file, `esfire30_search`, we will next count how many times and when each place burnt.

## How to do it

### Step 1. We download ESFire30

**What we do and why.** We take the dataset from its original source – the authors' page in the Zenodo archive. Not a copy from someone else's site: only the authors' page is sure to have the latest version and the correct licence. We will write the version and the date in the log, so that a year from now anyone can take exactly the same data.

**Data**

- ESFire30, version 3 of 26 May 2026, Ochoa, Khairoun, Rodado Coello, Chuvieco (Universidad de Alcalá). Licence CC BY 4.0: it may be used, and derived works may be published with attribution [2].

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open https://doi.org/10.5281/zenodo.20257001 | the ESFire30 dataset page, version v3 |
| 2 | page, the `Files` section | for the file `ESFire30_1985_2025.zip`, click `Download` | a 22.7 MB file is downloaded |
| 3 | file manager (macOS – Finder, Windows – File Explorer, Linux – your file manager) | create the folder `bustantigo/data/esfire30_<date>/`, where `<date>` is today's date in the form `2026-12-25` | an empty folder |
| 4 | file manager | move `ESFire30_1985_2025.zip` into it | the archive is in the folder |
| 5 | file manager | unpack the archive: macOS – double-click; Windows – right-click → `Extract All…`; Linux – right-click → `Extract Here` | the folder `ESFire30_1985_2025` next to the archive |

The second file on the same page, `ESFire30_2001_2025.zip`, holds the same burnt areas with dates from the MODIS satellite. The year is enough for us, so we do not need it.

**What we saw.** In the folder `ESFire30_1985_2025` each year has several files with the same name: `BA_1985.shp`, `BA_1985.dbf`, `BA_1985.shx` and others. This is the shapefile format: one layer is several files side by side, and they work only together. The years run from `BA_1985` to `BA_2025`, forty-one of them. So the history comes not as one layer but as forty-one, and we will have to put them together into one.

### Step 2. A new empty project and forty-one layers

**What we do and why.** We will merge the layers with the `Merge vector layers` tool, which we already know. In its window each layer has to be ticked. Our project has dozens of layers, and picking out forty-one among them takes long and invites mistakes. So we open a new empty project – a clean desk for one operation. It will hold only the ESFire30 layers, and they can be ticked with one button. We will save the result to a file and return to our project.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Project` | `Save` | the `bustantigo` project is saved |
| 2 | menu `Project` | `New` | an empty project with no layers |
| 3 | `Browser` panel (if it is not there: `View` → `Panels` → `Browser`) | go to the folder `bustantigo/data/esfire30_<date>/ESFire30_1985_2025` and open it with the arrow | a list of layers `BA_1985`, `BA_1986`… `BA_2025` |
| 4 | `Browser` panel | click `BA_1985`, then hold `Shift` and click `BA_2025` | all forty-one layers are selected |
| 5 | `Browser` panel | right-click the selection → `Add Selected Layers to Project` | forty-one layers in the `Layers` panel |
| 6 | if a window for choosing a coordinate transformation appears | `OK` | the window closes |

**What we saw.** The `Layers` panel has exactly forty-one layers named `BA_<year>` and nothing else. The `Browser` panel shows a shapefile as one line, although on disk it is several files – which is why it is convenient to select here and not in the file manager.

![Figure 1. A new QGIS project: the Layers panel holds the layers BA_1985 … BA_2025, the map shows ESFire30 burnt areas all over Spain](../../images/ch06-01-forty-one-layers.jpg)

*Figure 1. Forty-one years of fires in Spain in an empty project. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026).*

### Step 3. We read the dataset before merging

**What we do and why.** Before putting other people's files together, we look at whether they are built the same way: what coordinate reference system they are in and what fields they have. It is enough to open the first, the last and the second-to-last year. If the files differ, we find out now, not from strange numbers at the end of the work.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `BA_1985` → `Properties…` → the `Information` tab | information about the layer |
| 2 | `Information` tab | find the coordinate reference system and the number of features | `EPSG:25830`; `12672` features |
| 3 | the same tab, the fields section | read the fields | one field `area_ha` – the area of the fire in hectares |
| 4 | window | `OK` | the window is closed |
| 5 | `Layers` panel | right-click `BA_2025` → `Properties…` → the `Information` tab | information about the layer |
| 6 | `Information` tab | coordinate reference system, number of features, fields | `EPSG:4326`; `2428` features; one field `value1` |
| 7 | window | `OK` | the window is closed |
| 8 | `Layers` panel | the same for `BA_2024` | `EPSG:4326`; the field `area_ha1` |

**What we saw and what it means.** The files of 1985–2023 are in `EPSG:25830` – metres of UTM zone 30 – while the files of 2024 and 2025 are in degrees, `EPSG:4326`. The area field has three different names: `area_ha`, `area_ha1`, `value1`.

What do we do about it? Different coordinate reference systems are no problem: when merging, we will set one, and QGIS will convert all the layers into it. And we simply will not use the area fields from someone else: we always calculate areas ourselves, in one system and with one formula. Had we added up areas from `area_ha` and `value1` without knowing they were the same thing, the mistake would have passed quietly – reading the data before working is exactly what protects us from such mistakes.

### Step 4. We merge forty-one years

**What we do and why.** We gather all the years into one layer. At once we set the coordinate reference system of our project, `EPSG:32629` – metres of UTM zone 29, in which all our layers lie. Then areas and distances will be in metres, and ESFire30 will lie on the map exactly where EFFIS, the VIIRS points and our 2026 burn scar are. The tool will add a `layer` field with the file name by itself – we will later take the year from it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Processing` | `Toolbox` (macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`) | the `Processing Toolbox` panel |
| 2 | the panel's search field | type `merge`; in the `Vector general` group, double-click `Merge vector layers` | the `Merge Vector Layers` window |
| 3 | `Input layers`, the `…` button | `Select All` | all forty-one layers ticked |
| 4 | the same window | `OK` | the field shows `41 input(s) selected` |
| 5 | `Destination CRS`, the system selector icon on the right | find `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | the field shows `EPSG:32629` |
| 6 | `Add source layer information (layer name and path)` | the box is ticked; leave it | |
| 7 | `Merged` | leave `[Create temporary layer]` | |
| 8 | window | `Run`; wait for the completion message at the bottom of the window (a few seconds to a minute), then `Close` | a temporary layer `Merged` |
| 9 | `Layers` panel | right-click `Merged` → `Show Feature Count` | `[128685]` |

We leave the `Merged` layer temporary: it is the whole of Spain, and we have no reason to keep it. From it we will now cut out our own land and save that to a file.

**What we saw.** 128,685 fires across the whole of Spain over forty-one years. The table of the `Merged` layer has the fields `area_ha`, `area_ha1`, `value1`, `layer`, `path`. The tool put the three area fields side by side; for each fire only the field of its year is filled. The `layer` field holds the file name: `BA_1985`… `BA_2025`. Every fire now has a year – for the moment as text.

![Figure 2. The Merge Vector Layers window: Input layers — 41 input(s) selected; Destination CRS EPSG:32629 - WGS 84 / UTM zone 29N; the box Add source layer information (layer name and path) ticked; Merged — [Create temporary layer]](../../images/ch06-01-merge.jpg)

*Figure 2. We merge forty-one layers into one. Screenshot by the author, QGIS.*

### Step 5. The search boundary – Allande and Tineo

**What we do and why.** We do not need the whole of Spain. By the study plan, the study area for the answers is chosen inside Allande and Tineo, so we take the history for these two concejos in full. For the tool to take only them, we select them in the layer of concejo boundaries – the same way we have selected features by expression before.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Browser` panel | go to `bustantigo/data/ideas_<date>/ideas_concejos.gpkg`, open it, right-click `concejos` → `Add Layer to Project` | the layer `concejos` (it may be called `ideas_concejos — concejos`) |
| 2 | `Layers` panel | select the concejos layer | |
| 3 | menu `Edit` → `Select` | `Select Features by Expression…` | the expression window |
| 4 | left field of the window | type `"CONCEJO" IN ('ALLANDE', 'TINEO')` | |
| 5 | window | `Select Features`, then `Close` | two concejos are selected on the map |

`IN` means "one of those listed": the concejos selected are those whose `CONCEJO` field holds `ALLANDE` or `TINEO`. The names in this field are written in capitals, so we write them in capitals too.

**What we saw.** Right-click the concejos layer → `Open Attribute Table`: the title shows `Selected: 2`. The search boundary is ready.

![Figure 3. The Select by Expression window of the layer concejos: the expression "CONCEJO" IN ('ALLANDE', 'TINEO')](../../images/ch06-01-select-concejos.jpg)

*Figure 3. We select Allande and Tineo. Screenshot by the author, QGIS.*

![Figure 4. The table of the layer concejos: the title shows Selected: 2, the rows ALLANDE and TINEO are selected](../../images/ch06-01-two-concejos.jpg)

*Figure 4. Two concejos are selected. Screenshot by the author, QGIS.*

### Step 6. The fires that touch Allande and Tineo

**What we do and why.** Of all the fires in Spain we take those that lie at least partly in Allande or Tineo. We take them whole, without clipping them at the boundary: a fire that crosses into a neighbouring concejo is still one fire, and we will need its area and shape. This layer is the main result of the lesson, so we save it to a file straight away.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `extract by location`; in the `Vector selection` group, double-click `Extract by location` | the `Extract by Location` window |
| 2 | `Extract features from` | `Merged` | |
| 3 | `Where the features (geometric predicate)` | tick only `intersect` | |
| 4 | `By comparing to the features from` | the concejos layer; below it, tick `Selected features only` | only Allande and Tineo will be used |
| 5 | `Extracted (location)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `esfire30_search`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | a new layer `esfire30_search` |
| 7 | `Layers` panel | right-click `esfire30_search` → `Show Feature Count` | `[2669]` |

`intersect` means "intersects": a fire gets into the selection if it has at least one point in common with Allande or Tineo.

**What we saw.** 2,669 of the 128,685 fires across Spain touch our land. The layer is in `EPSG:32629`: right-click → `Properties…` → `Information`. This is the fire history of Allande and Tineo over forty-one years – not yet checked.

![Figure 5. The Extract by Location window: Extract features from Merged; only intersect ticked; By comparing to the features from ideas_concejos — concejos, with Selected features only ticked; Extracted (location) — esfire30_search.gpkg in the folder bustantigo/work](../../images/ch06-01-extract-by-location.jpg)

*Figure 5. We take the fires that touch our land. Screenshot by the author, QGIS.*

### Step 7. We return to our project

**What we do and why.** We no longer need the clean desk: the history is saved to a file. We close it without saving and open our project, which holds EFFIS, the VIIRS points and everything else we will check against.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Project` | `Close`; when asked about saving – `Discard` | an empty QGIS window; the file `esfire30_search.gpkg` stays on disk |
| 2 | menu `Project` → `Open Recent` | `bustantigo.qgz` | our project with all its layers |
| 3 | `Browser` panel | go to `bustantigo/work/esfire30_search.gpkg`, right-click the layer inside → `Add Layer to Project` | the layer `esfire30_search` in the project |

**What we saw.** The temporary `Merged` layer disappeared together with the working project, and this is intended: we do not need the whole of Spain, and the original files lie untouched in `data/`. Our project now has the fire history.

### Step 8. The year field

**What we do and why.** The year of a fire is now hidden in the text `BA_1997`. Text cannot be compared as "greater – smaller", and we cannot check whether it matches the EFFIS year. We turn it into a number in a separate field, `year`. This is the axis of the whole history: today we compare the databases by it, and next we will calculate from it how many years have passed since a fire.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `esfire30_search` → `Open Attribute Table` | the layer table |
| 2 | menu `Layer` | `Toggle Editing` | the pencil icon is pressed |
| 3 | table toolbar | `Open Field Calculator` (the abacus icon) | the field calculator window |
| 4 | window | `Create a new field` is ticked; `Output field name`: `year`; `Output field type`: `Whole Number (integer)` – the first line of the list | |
| 5 | expression field | type `to_int(right("layer", 4))` | the `Preview` line at the bottom shows the year of the first row |
| 6 | window | `OK` | a new field `year` in the table |
| 7 | menu `Layer` | `Toggle Editing` → `Save` | the changes are saved |
| 8 | table | click the `year` header, then click it again | `1985` at the top; after the second click, `2025` at the top |

`right("layer", 4)` takes the last four characters of the text: `BA_1997` gives `1997`. This is still text, so `to_int(...)` turns it into a number. The field type is a whole number, `Whole Number (integer)`: it holds one year, not a list and not a fraction.

**What we saw.** There are no empty values in `year`; the earliest year is 1985, the latest 2025. Now every fire has its year as a number, and the history can be checked.

![Figure 6. The esfire30_search table: 2669 rows sorted by year, 2025 at the top; fields area_ha, area_ha1, value1, layer, path, year](../../images/ch06-01-year-field.jpg)

*Figure 6. Every fire has its year as a number. Screenshot by the author, QGIS.*

### Step 9. The EFFIS burnt areas of 2016–2025 on the same land

**What we do and why.** We start the first check. From EFFIS we take the burnt areas of the years when both databases exist – 2016 to 2025. We clip them with the same boundary of Allande and Tineo: we must compare the same land, otherwise a fire lying half in a neighbouring concejo will not be compared in full. And we convert them to metres: the EFFIS file is in degrees, and an area in degrees is meaningless. We save the result to a file: the whole check rests on it, and it will be needed if anyone wants to repeat the check.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | select `modis.ba.poly`; menu `Edit` → `Select` → `Select Features by Expression…` | the expression window |
| 2 | left field | type `"COUNTRY" = 'ES' AND to_int(left("FIREDATE", 4)) >= 2016 AND to_int(left("FIREDATE", 4)) <= 2025` | |
| 3 | window | `Select Features`, then `Close` | 7365 burnt areas selected (shown in the title of the layer table) |
| 4 | `Layers` panel | select `ideas_concejos — concejos`; `Edit` → `Select` → `Select Features by Expression…` | the expression window |
| 5 | left field | type `"CONCEJO" IN ('ALLANDE', 'TINEO')`; `Select Features`, `Close` | two concejos selected |
| 6 | `Processing Toolbox`, search field | type `clip`; in the `Vector overlay` group, double-click `Clip` | the `Clip` window |
| 7 | `Input layer` | `modis.ba.poly`; tick `Selected features only` | |
| 8 | `Overlay layer` | `ideas_concejos — concejos`; tick `Selected features only` | |
| 9 | `Clipped` | leave `[Create temporary layer]`; `Run`, `Close` | a temporary layer `Clipped`, `[210]` with `Show Feature Count` |
| 10 | `Processing Toolbox`, search field | type `reproject`; in the `Vector general` group, double-click `Reproject layer` | the `Reproject Layer` window |
| 11 | `Input layer` | `Clipped` | |
| 12 | `Target CRS` | the system selector icon → `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | |
| 13 | `Reprojected`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `effis_search`, type `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | the layer `effis_search`, 210 features |
| 14 | `Layers` panel | right-click `Clipped` → `Remove Layer…` | the temporary layer is removed |
| 15 | menu `Edit` → `Select` | `Deselect Features from All Layers` | the selection is cleared in all layers |

The expression in row 2 reads like this: the country is Spain, and the year – the first four characters of the date `FIREDATE` – is not less than 2016 and not more than 2025. `Clip` cuts the burnt areas along the boundary and keeps only what is inside. We leave `Clipped` temporary: it is an intermediate step in degrees, and what we save is the result in metres.

**What we saw.** Of the 7,365 EFFIS burnt areas in Spain for these years, 210 fell in Allande and Tineo. Now we have two databases on the same land and in the same metres – they can be compared.

![Figure 7. The Clip window: Input layer modis.ba.poly, with Selected features only ticked; Overlay layer ideas_concejos — concejos, with Selected features only ticked; Clipped — [Create temporary layer]](../../images/ch06-01-clip.jpg)

*Figure 7. We clip the EFFIS burnt areas with the same boundary. Screenshot by the author, QGIS. Data: EFFIS © European Union.*

### Step 10. The year and the area of the EFFIS burnt areas

**What we do and why.** To compare each EFFIS burnt area we need two numbers: the year – so that we compare with ESFire30 only within the same year – and the area – so that we can later calculate the share. We calculate the area ourselves, on the plane of `EPSG:32629`, with the same formula we will later use for the ESFire30 pieces. One yardstick for both databases – otherwise the share would compare different rulers.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `effis_search` → `Open Attribute Table`; menu `Layer` → `Toggle Editing` | |
| 2 | table toolbar | `Open Field Calculator`; `Create a new field`; `Output field name`: `eff_year`; `Output field type`: `Whole Number (integer)` – the first line of the list | |
| 3 | expression field | `to_int(left("FIREDATE", 4))` → `OK` | the field `eff_year`: years from 2017 to 2025 |
| 4 | table toolbar | `Open Field Calculator`; `Create a new field`; `Output field name`: `eff_ha`; `Output field type`: `Decimal Number (real)` | |
| 5 | expression field | `area($geometry) / 10000` → `OK` | the field `eff_ha` |
| 6 | menu `Layer` | `Toggle Editing` → `Save` | |

`left("FIREDATE", 4)` is the first four characters of the date, that is, the year; `to_int(...)` makes a number of it. `area($geometry)` is the area on the plane of the projection in square metres; we divide by 10,000 and get hectares. We call the year field `eff_year`, not `year`, so that the two years do not get mixed up when we join with ESFire30: ESFire30 has its own `year` field. We call the area field `eff_ha`, not `area_ha`, for another reason. The EFFIS table already has an `AREA_HA` field – the area that EFFIS itself recorded, as text. GeoPackage does not distinguish capital and small letters in field names, and for it `area_ha` and `AREA_HA` are the same name. It will not accept a second field with the same name, and the area will not be saved.

**What we saw.** There is no 2016 in `eff_year`. In 2016 EFFIS recorded no burnt area in Allande and Tineo. We note this: if ESFire30 drew something in 2016, it cannot be checked against EFFIS – only against images.

### Step 11. Where EFFIS and ESFire30 burnt areas of the same year lie on top of each other

**What we do and why.** This is the heart of the check. We cut each EFFIS burnt area with the ESFire30 burnt areas using the `Intersection` tool. The result is pieces – places where an EFFIS burnt area and an ESFire30 burnt area lie on top of each other. Each piece learns both years: `eff_year` from EFFIS and `year` from ESFire30. Then we keep only the pieces where the years match – these are the places where both databases see the same fire. Pieces with different years are repeated fires in the same place, not a match. We save the file: the main number of the check will come from it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `intersection`; in the `Vector overlay` group, double-click `Intersection` | the `Intersection` window |
| 2 | `Input layer` | `effis_search` | |
| 3 | `Overlay layer` | `esfire30_search` | |
| 4 | `Input fields to keep`, the `…` button | tick `id`, `COUNTRY`, `eff_year` → `OK` | three fields selected |
| 5 | `Overlay fields to keep`, the `…` button | tick `year` → `OK` | one field selected |
| 6 | `Overlay fields prefix` | leave empty | |
| 7 | `Intersection`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `effis_x_esfire`, type `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | the layer `effis_x_esfire`, `[2301]` |
| 8 | `Layers` panel | `effis_x_esfire` → `Open Attribute Table`; `Layer` → `Toggle Editing` | |
| 9 | table toolbar | `Open Field Calculator`; `Create a new field`; `Output field name`: `area_ha`; `Output field type`: `Decimal Number (real)`; expression `area($geometry) / 10000` → `OK` | the field `area_ha` |
| 10 | menu `Layer` | `Toggle Editing` → `Save` | |
| 11 | menu `Edit` → `Select` | `Select Features by Expression…`; expression `"year" = "eff_year"` → `Select Features`, `Close` | the table title shows `Selected: 180` |

The fields we keep were not chosen at random. `id` is the number of the EFFIS burnt area: we will use it later to find the missed burnt areas. `eff_year` and `year` are the two years to compare. `COUNTRY` is the same in all rows, `ES`: we will need it in the next step to add everything up into one row. In the expression `"year" = "eff_year"` the field names are in double quotation marks: this way QGIS understands that it should compare the values of the fields, not two words.

**What we saw and what it means.** There are 2,301 pieces, although there are only 210 EFFIS burnt areas. This happens because one EFFIS burnt area is covered by ESFire30 burnt areas of many different years: the same slope burnt again and again. Only 180 pieces matched in the same year. Had we counted all 2,301 as matches, ESFire30 would look much more complete than it really is. The "same year" rule works here at full strength.

![Figure 8. The Intersection window: Input layer effis_search, Overlay layer esfire30_search, Input fields to keep id, COUNTRY, eff_year; Overlay fields to keep year](../../images/ch06-01-intersection.jpg)

*Figure 8. We cut the EFFIS burnt areas with the ESFire30 burnt areas. Screenshot by the author, QGIS. Data: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

![Figure 9. The effis_x_esfire table: the title shows Features Total: 2301, Selected: 180; fields id, COUNTRY, eff_year, year, area_ha](../../images/ch06-01-same-year-pieces.jpg)

*Figure 9. Of 2301 pieces, 180 have the same year in EFFIS and ESFire30. Screenshot by the author, QGIS. Data: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

### Step 12. What share of the EFFIS burnt areas ESFire30 confirms

**What we do and why.** We add up two areas: the whole area of the EFFIS burnt areas and the part of it covered by ESFire30 burnt areas of the same year. Their ratio is the share that ESFire30 confirms. We will add up with the `Statistics by categories` tool, which we know: if we take as the "category" a field that is the same in all rows (`COUNTRY`), it adds the whole layer up into one row.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `statistics by categories`; in the `Vector analysis` group, double-click `Statistics by categories` | the `Statistics by Categories` window |
| 2 | `Input layer` | `effis_search` | |
| 3 | `Field to calculate statistics on` | `eff_ha` | |
| 4 | `Field(s) with categories`, the `…` button | tick `COUNTRY` → `OK` | |
| 5 | `Statistics by category` | leave `[Create temporary layer]`; `Run`, `Close` | the table `Statistics by category` |
| 6 | `Layers` panel | rename the table to `effis_total`; open it | one row: `count` 210, `sum` about 18362.0 |
| 7 | `Processing Toolbox` | double-click `Statistics by categories` again | the `Statistics by Categories` window |
| 8 | `Input layer` | `effis_x_esfire`; tick `Selected features only` | only the 180 pieces of the same year will be added up |
| 9 | `Field to calculate statistics on` | `area_ha` | |
| 10 | `Field(s) with categories`, the `…` button | tick `COUNTRY` → `OK` | |
| 11 | `Statistics by category` | leave `[Create temporary layer]`; `Run`, `Close` | a second table |
| 12 | `Layers` panel | rename it to `covered_total`; open it | one row: `count` 180, `sum` about 13503.3 |
| 13 | calculator | 13503.3 / 18362.0 | 0.735 |

We leave both tables temporary: each has one row, we will write its numbers in the log, and they can be recalculated in a minute from the saved files.

**What we saw and what it means.** ESFire30 confirms 73.5% of the area of the EFFIS burnt areas of 2016–2025 in Allande and Tineo. 26.5% remains uncovered. This does not mean that ESFire30 missed a quarter of all fires. Part of the difference is unburnt islands inside the EFFIS outlines: an outline goes round a whole fire, while ESFire30 draws only burnt pixels. The rest are real misses. The authors found 24% of the burnt area missed in Galicia; our number is of the same order. So on our slopes ESFire30 works just as the authors' check found – no better and no worse.

### Step 13. Which EFFIS burnt areas ESFire30 did not find at all

**What we do and why.** A share of area does not tell us what exactly was missed: the edges of large fires or whole fires. For our question these are different things. A missed edge hardly changes the count of fires at a place, but a missed whole fire does: a place that burnt twice will turn out "burnt once". So we look for the EFFIS burnt areas that have no ESFire30 piece of the same year.

The logic takes two moves. First we make a list of those found: one row for each EFFIS burnt area that has at least one matching piece. Then we match this list against all the EFFIS burnt areas by the `id` number. Those that do not match it are the missed ones. The second move needs a new tool, `Join attributes by field value`. It joins two layers by an identical field value – just as `Join attributes by location` joined them by location. And it has a second output, where it puts separately what did not join. That second output is what we need.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Statistics by categories` | the `Statistics by Categories` window |
| 2 | `Input layer` | `effis_x_esfire`; tick `Selected features only` (the 180 pieces are still selected) | |
| 3 | `Field to calculate statistics on` | leave empty | there will be only a count |
| 4 | `Field(s) with categories`, the `…` button | tick `id` → `OK` | |
| 5 | `Statistics by category` | `[Create temporary layer]`; `Run`, `Close` | a table |
| 6 | `Layers` panel | rename it to `found_fires`; `Show Feature Count` | `[151]` |
| 7 | `Processing Toolbox`, search field | type `join attributes by field`; in the `Vector general` group, double-click `Join attributes by field value` | the `Join Attributes by Field Value` window |
| 8 | `Input layer` | `effis_search` | |
| 9 | `Table field` | `id` | |
| 10 | `Input layer 2` | `found_fires` | |
| 11 | `Table field 2` | `id` | |
| 12 | `Join type` | `Take attributes of the first matching feature only (one-to-one)` | |
| 13 | `Discard records which could not be joined` | tick it | |
| 14 | `Joined layer` | leave as it is | |
| 15 | `Unjoinable features from first layer`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `effis_missed`, type `GPKG files (*.gpkg)` → `Save` | |
| 16 | window | `Run`, then `Close` | two new layers: `Joined layer` and `effis_missed` |
| 17 | `Layers` panel | `Joined layer` → `Remove Layer…` | |
| 18 | `Layers` panel | `effis_missed` → `Show Feature Count` | `[59]` |
| 19 | `Processing Toolbox` | `Statistics by categories`: `Input layer` – `effis_missed`, field `eff_ha`, category `COUNTRY`; `Run`, `Close` | one row: `count` 59, `sum` about 402.2 |
| 20 | `Layers` panel | `effis_missed` → `Open Attribute Table`; double-click the `eff_ha` header | the largest at the top |

Why 151 and not 180? One EFFIS burnt area may match ESFire30 with several pieces. In the `found_fires` table each burnt area appears once, however many pieces it has. `Joined layer` holds the burnt areas that were found; we already know them, so we remove this layer. We leave the `found_fires` table temporary: its content is already in `effis_missed`, only the other way round.

**What we saw and what it means.** 151 found + 59 missed = 210: all the EFFIS burnt areas are accounted for. At the top of the `effis_missed` table:

| `id` | `FIREDATE` | `eff_ha` |
|---|---|---|
| 16377 | 2019-02-25 | 73.0 |
| 48938 | 2021-04-22 | 33.4 |
| 49102 | 2021-04-15 | 25.5 |
| 196770 | 2022-04-07 | 24.6 |

The area of the first is only the part that lies in Allande and Tineo: we clipped the outlines at the boundary. 59 burnt areas of 210 were missed, but their area is 402.2 ha of 18,362.0 – only 2.2%. So the burnt areas that ESFire30 misses entirely are mostly small ones. It finds large fires and misses their edges. For counting fires at a place this is good news: a missed edge changes the count little.

![Figure 10. The found_fires table: the title shows Features Total: 151; fields id and count](../../images/ch06-01-found-fires.jpg)

*Figure 10. The 151 EFFIS burnt areas that ESFire30 found. Screenshot by the author, QGIS. Data: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

![Figure 11. The Log tab of the Join Attributes by Field Value window: 151 feature(s) from input layer were successfully matched; in red, 59 feature(s) from input layer could not be matched](../../images/ch06-01-join-log.jpg)

*Figure 11. 151 burnt areas found, 59 not. Screenshot by the author, QGIS.*

### Step 14. Fire with no ESFire30 burnt areas around it

**What we do and why.** The second check – against VIIRS fire points. EFFIS starts in 2016, and the VIIRS points in 2012: they check four more years, and do it in a completely different way. A VIIRS point is fire that the satellite saw at the moment of the overpass. If there was fire, but ESFire30 has no burnt area nearby in all forty years, then ESFire30 may have missed that fire. "Nearby" means closer than 375 m, the size of a VIIRS pixel: the point is the centre of the pixel, and the fire may have burnt at its edge.

The order is this. We take the points inside Allande and Tineo and save them to a file. We select those that lie closer than 375 m to any ESFire30 burnt area and invert the selection – the far ones remain. Of the far ones we keep only vegetation fire up to 2025 and save them as a separate file.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | select `ideas_concejos — concejos`; `Edit` → `Select` → `Select Features by Expression…`; `"CONCEJO" IN ('ALLANDE', 'TINEO')` → `Select Features`, `Close` | two concejos selected |
| 2 | `Processing Toolbox` | double-click `Extract by location` (`Vector selection` group) | the `Extract by Location` window |
| 3 | `Extract features from` | `viirs_spain` | |
| 4 | `Where the features (geometric predicate)` | tick only `are within` | |
| 5 | `By comparing to the features from` | `ideas_concejos — concejos`; tick `Selected features only` | |
| 6 | `Extracted (location)`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `viirs_search`, type `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | the layer `viirs_search` |
| 7 | `Layers` panel | `viirs_search` → `Show Feature Count` | `[2922]` |
| 8 | `Processing Toolbox`, search field | type `within distance`; in the `Vector selection` group, double-click `Select within distance` | the `Select Within Distance` window |
| 9 | `Select features from` | `viirs_search` | |
| 10 | `By comparing to the features from` | `esfire30_search` | |
| 11 | `Where the features are within` | `375`, units – `meters` | |
| 12 | `Modify current selection by` | `creating new selection`; `Run`, `Close` | 2893 points selected |
| 13 | `Layers` panel | select `viirs_search`; menu `Edit` → `Select` → `Invert Feature Selection` | 29 points selected – farther than 375 m from any ESFire30 burnt area |
| 14 | menu `Edit` → `Select` | `Select Features by Expression…`; expression `"TYPE" = 0 AND year("ACQ_DATE") <= 2025` | |
| 15 | expression window | the arrow next to `Select Features` → `Filter Current Selection`; `Close` | 25 points selected |
| 16 | `Processing Toolbox`, search field | type `extract selected`; in the `Vector selection` group, double-click `Extract selected features` | the `Extract Selected Features` window |
| 17 | `Input layer` | `viirs_search` | |
| 18 | `Selected features`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `viirs_far`, type `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | the layer `viirs_far`, `[25]` |
| 19 | `Processing Toolbox` | `Statistics by categories`: `Input layer` – `viirs_far`; field for statistics – empty; category – `ACQ_DATE`; `Run`, `Close` | a table of dates |
| 20 | table of dates | open it, double-click the `count` header | at the top 2023-03-30 – 10, 2023-03-31 – 4 |

`are within` means "lies inside": a point is taken only if it is inside Allande or Tineo. `Invert Feature Selection` swaps the selected and the unselected: from the near points we get the far ones. `Filter Current Selection` does not select afresh but keeps, of what is already selected, only what fits the expression. `"TYPE" = 0` is vegetation fire: this is how VIIRS marks fire that is not tied to factories and volcanoes. `year(...) <= 2025` – because ESFire30 ends in 2025, and there is no point looking in it for fire of 2026.

**What we saw and what it means.** Of the 2,922 fire points in Allande and Tineo, only 25 vegetation fire points lie farther than 375 m from any ESFire30 burnt area. More than half of them are from 30 and 31 March 2023, the days of the big wave of fires. These are small fires at the edges of large burnt areas, or small fires that are not in ESFire30 because of its five-hectare rule. So ESFire30 almost never misses whole places where there was fire – neither since 2016 nor earlier, since 2012.

![Figure 12. The Extract by Location window: Extract features from viirs_spain; only are within ticked; By comparing to the features from ideas_concejos — concejos, with Selected features only ticked](../../images/ch06-01-viirs-within.jpg)

*Figure 12. The VIIRS points inside Allande and Tineo. Screenshot by the author, QGIS.*

![Figure 13. The Select Within Distance window: Select features from viirs_search, By comparing to the features from esfire30_search, Where the features are within 375 meters, Modify current selection by creating new selection](../../images/ch06-01-within-375m.jpg)

*Figure 13. The points closer than 375 m to ESFire30 burnt areas. Screenshot by the author, QGIS.*

![Figure 14. The table of dates: 13 dates from 20/03/2012 to 31/03/2023; 30/03/2023 has 10 points, 31/03/2023 has 4, each of the others one](../../images/ch06-01-viirs-dates.jpg)

*Figure 14. The 25 distant fire points by date. Screenshot by the author, QGIS.*

### Step 15. Disputed cases – on images

**What we do and why.** The third check. Neither EFFIS nor VIIRS is the final truth, so where the databases disagree, images before and after the fire are the judge. We take the three most striking disagreements. The first is the largest ESFire30 fire of 2016: EFFIS is empty in Allande and Tineo that year, so there is nothing else to confirm it with. The second and third are the two largest EFFIS burnt areas from the list of missed ones. We look in `SWIR`: in it, fresh burnt ground is reddish brown and a living slope is green.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | `esfire30_search` → `Open Attribute Table`; `Edit` → `Select` → `Select Features by Expression…`; `"year" = 2016` → `Select Features`, `Close` | 27 fires of 2016 selected |
| 2 | table | at the bottom left, `Show Selected Features`; double-click the `area_ha` header | at the top, a fire of 282.06 ha |
| 3 | table | right-click this row → `Zoom to Feature` | the 2016 fire on the map |
| 4 | browser | open <https://browser.dataspace.copernicus.eu> and log in | Copernicus Browser |
| 5 | place search field at the top right | type `43.249, -6.369` (the latitude and longitude of the centre of this fire) | the map at the centre of the fire |
| 6 | `VISUALISE` tab | `DATA COLLECTIONS` → `Sentinel-2` → `Sentinel-2 L2A`; cloud cover – `100%`; layer `SWIR` | |
| 7 | `DATE` | `2015-10-23` | the image before the fire |
| 8 | `DATE` | `2016-04-30` | the image after |
| 9 | place search field | `43.4406, -6.5768` – the centre of EFFIS burnt area 48938 | |
| 10 | `DATE` | `2021-04-14`, then `2021-04-24` | before and after |
| 11 | place search field | `43.3508, -6.3032` – the centre of EFFIS burnt area 16377 | |
| 12 | `DATE` | `2019-02-24`, then `2019-03-11` | before and after |

If the search field does not accept the numbers, find the place by the name of the nearest village: in QGIS turn on the `OSM Standard` layer, zoom the map in to the fire and read the name. Here `area_ha` is the area recorded by the ESFire30 authors themselves: for one year we can use it, since all the fires of 2016 have the same field.

**What we saw.**

**The ESFire30 fire of 2016.** On 23 October 2015 the slope is an even colour. On 30 April 2016 there is a large reddish-brown patch of fresh burnt ground around the point. ESFire30 is right, and EFFIS did not record this fire.

**EFFIS burnt area 48938, April 2021.** On 14 April the slope is its usual colour; on 24 April there is a dark reddish-brown patch in its place. The burnt ground is real, about 33 ha – more than five hectares – and ESFire30 missed it. This is the kind of miss the authors warned about.

**EFFIS burnt area 16377, February 2019.** This one is more interesting. In the centre of the EFFIS outline the colour hardly changed between 24 February and 11 March. But a little over a kilometre to the north-west a fresh brown patch appeared – a small ESFire30 burnt area of 2019 lies there, and around it there are many other fresh burnt areas of that spring. There was fire, but the EFFIS outline was drawn not on burnt ground. It was not ESFire30 that was wrong, but EFFIS.

**What this means.** Three cases, three different answers: ESFire30 right, ESFire30 missed, EFFIS wrong. If we had "repaired" ESFire30 from EFFIS, in the third case we would have added a fire to the history where the land did not burn. So we do not correct one database from the other but record the disagreements and take them into account in the conclusions.

![Figure 15. The esfire30_search table: Filtered: 27, Selected: 27 — the fires of 2016, sorted by area_ha, 282.06 at the top](../../images/ch06-01-fires-2016.jpg)

*Figure 15. The ESFire30 fires of 2016, the largest at the top. Screenshot by the author, QGIS.*

![Figure 16. The QGIS map: ESFire30 burnt areas in dark red, the selected fires of 2016 in yellow](../../images/ch06-01-fires-2016-map.jpg)

*Figure 16. The fires of 2016 among all ESFire30 burnt areas. Screenshot by the author, QGIS. Data: ESFire30 (Ochoa et al. 2026).*

![Figure 17. Copernicus Browser, Sentinel-2 L2A, 23 October 2015, near the centre of the largest ESFire30 fire of 2016 (43.249, -6.369)](../../images/ch06-01-fire-2016-before.jpg)

*Figure 17. The place of the 2016 ESFire30 fire before the fire, 23 October 2015. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2015).*

![Figure 18. The same place on 30 April 2016: clouds cover part of the image; in the gaps near the centre, a fresh reddish-brown burnt area](../../images/ch06-01-fire-2016-after.jpg)

*Figure 18. The same place after the fire, 30 April 2016. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2016).*

![Figure 19. Copernicus Browser, Sentinel-2 L2A, 14 April 2021, near the centre of EFFIS burnt area 48938 (43.4406, -6.5768)](../../images/ch06-01-effis-48938-before.jpg)

*Figure 19. EFFIS burnt area 48938 before the fire, 14 April 2021. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2021).*

![Figure 20. The same place on 24 April 2021](../../images/ch06-01-effis-48938-after.jpg)

*Figure 20. EFFIS burnt area 48938 after the fire, 24 April 2021. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2021).*

![Figure 21. Copernicus Browser, Sentinel-2 L2A, 24 February 2019, near the centre of EFFIS burnt area 16377 (43.3508, -6.3032)](../../images/ch06-01-effis-16377-before.jpg)

*Figure 21. EFFIS burnt area 16377: 24 February 2019. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2019).*

![Figure 22. The same place on 11 March 2019, with clouds in places](../../images/ch06-01-effis-16377-after.jpg)

*Figure 22. EFFIS burnt area 16377: 11 March 2019. Screenshot by the author, Copernicus Browser. Contains modified Copernicus Sentinel data (2019).*

### Step 16. We write it in the log and save

**What we do and why.** The log is the memory of the project. We write in it where we took the data from, what we did with them, what we got and what decision we made. In a month none of these numbers will be remembered, and the paper and the answers of the study will rest precisely on them.

We open `bustantigo/log.txt` and add at the end, putting the date and our own numbers in place of `...`:

```
## Fire history: ESFire30 checked on Allande and Tineo — <date>
- ESFire30 version 3 (Zenodo 10.5281/zenodo.20257001, CC BY 4.0): data/esfire30_<date>/ESFire30_1985_2025.zip, 41 yearly shapefiles BA_1985 ... BA_2025
- files differ: 1985-2023 EPSG:25830, field area_ha; 2024 EPSG:4326, area_ha1; 2025 EPSG:4326, value1; their area fields are not used
- Merge vector layers (41 layers, EPSG:32629): ... polygons; Extract by location (intersect, Allande and Tineo): work/esfire30_search.gpkg, ... polygons; field year = to_int(right("layer", 4)), 1985-2025
- EFFIS 2016-2025, clipped to Allande and Tineo, EPSG:32629: work/effis_search.gpkg, ... outlines, ... ha (no outline in 2016)
- Intersection with esfire30_search: work/effis_x_esfire.gpkg, ... pieces, ... of the same year, ... ha; share covered ...
- EFFIS outlines with no ESFire30 polygon of the same year: work/effis_missed.gpkg, ... of ..., ... ha
- VIIRS points in Allande and Tineo: work/viirs_search.gpkg, ...; farther than 375 m from any ESFire30 polygon: ...; of them TYPE 0 up to 2025: work/viirs_far.gpkg, ... (dates: ...)
- images (Copernicus Browser, Sentinel-2 L2A, SWIR): ESFire30 2016 polygon 282 ha, 2015-10-23 / 2016-04-30: ...; EFFIS 48938, 2021-04-14 / 2021-04-24: ...; EFFIS 16377, 2019-02-24 / 2019-03-11: ...
- decision: the history is taken as published; differences are reported, nothing is redrawn; number of fires per place is a lower bound
```

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | remove the temporary tables `effis_total`, `covered_total`, `found_fires` and both `Statistics by category`: right-click → `Remove Layer…` | only file-based layers in the project |
| 2 | menu `Project` | `Save` | the project is saved |

**What we saw.** The project now holds only layers that live in files: `esfire30_search`, `effis_search`, `effis_x_esfire`, `effis_missed`, `viirs_search`, `viirs_far`. Next time the project is opened, everything will be in place. A temporary layer lives only in the memory of QGIS and disappears when the project is closed – which is why we saved everything that might be needed to files straight away, as we created it.

## What we got and what it means

| Check | What we got |
|---|---|
| ESFire30 fires touching Allande and Tineo, 1985–2025 | 2,669 |
| Area of the EFFIS burnt areas of 2016–2025 confirmed by ESFire30 of the same year | 73.5% |
| EFFIS burnt areas not found by ESFire30 at all | 59 of 210; 402.2 ha of 18,362.0 (2.2%) |
| Vegetation fire points farther than 375 m from any ESFire30 burnt area | 25 of 2,922 VIIRS points |
| Disputed cases on images | ESFire30 right – 1; ESFire30 missed – 1; EFFIS outline wrong – 1 |

**What ESFire30 draws can be trusted.** The 2016 fire that is not in EFFIS is there on the images. Almost all the VIIRS fire points lie near ESFire30 burnt areas.

**It misses some things.** It did not cover a quarter of the area of the EFFIS burnt areas. Part of this difference is unburnt islands inside the EFFIS outlines. The rest are real misses: from the edges of large burnt areas to whole fires, like the April 2021 one. Our share, 26.5% uncovered, is of the same order as the 24% missed that the authors found in Galicia.

**It rarely misses whole fires, and mostly small ones.** The 59 missed EFFIS burnt areas make up only 2.2% by area.

**What follows for the study.**

1. We take the history as it is, one for all forty years. We redraw nothing.
2. The number of fires at a place is "at least". A place where we count two fires may have burnt three times.
3. This error works in one direction: some of the places "burnt once" actually burnt more often. If such places turn out to be similar to those "burnt many times", the difference between the groups in our data will come out smaller than the real one, not larger. So if we find a difference, it has not been invented by the misses.

**Limits.** We checked 2016–2025 against EFFIS and 2012–2025 against the VIIRS points. How ESFire30 sees our slopes in 1985–2011 we can judge only from the authors' check. Fires smaller than 5 ha and fires before 1985 will remain unknown.

## Three questions

1. Why do we compare EFFIS and ESFire30 burnt areas only within the same year?

   :::{dropdown} Answer
   Our slopes burn again and again. Burnt ground of another year in the same place is another fire. Had we counted it as a match, ESFire30 would look more complete than it is: there were 2,301 pieces, but only 180 matched in year.
   :::

2. Why not add to ESFire30 the EFFIS burnt areas it missed?

   :::{dropdown} Answer
   EFFIS exists only from 2016. The history for the last ten years would become fuller than for the first thirty, and we would see "a rise in fires" where only the completeness of the data rose. And with burnt area 16377 we would also have added a fire where the land did not burn.
   :::

3. A burnt area is in EFFIS but not in ESFire30. Does this mean ESFire30 is wrong?

   :::{dropdown} Answer
   Not necessarily. EFFIS may be wrong too: for burnt area 16377 the outline was drawn not on burnt ground. Images before and after settle the dispute.
   :::

## Why we can trust it

- **The original source.** The dataset was downloaded from the authors' page; the version and the licence are recorded.
- **The dataset was read before working.** We found the different coordinate reference systems and fields before merging, not from strange numbers at the end.
- **The count adds up.** 151 found burnt areas + 59 missed = 210 EFFIS burnt areas. 2,893 points nearby + 29 farther away = 2,922.
- **The comparison is honest:** the same land, the same year, the same yardstick of area for both databases.
- **The disputed cases were checked on images**, and the check gave different answers – so it is really checking something, not confirming what was known in advance.
- **Everything is saved to files**, and the check can be repeated.
- **What has not been checked.** The years before 2012 – only through the authors' check.

## Worth knowing

Most of the ESFire30 history – from 1985 to 2011 – was drawn by the Landsat 5 satellite. It was launched on 1 March 1984 and was expected to work for three years [5]. It imaged the Earth for almost 29 years and was switched off on 5 June 2013. In 2013 Guinness World Records listed it as the longest-operating Earth observation satellite [6]. Forty years of fire history on our slope are largely thanks to one very stubborn satellite.

## Programmer's tips

- **An empty project as a desk.** When a tool needs many layers ticked and the project already has dozens, it is simpler to open a new project, do the one operation, save the result to a file and go back.
- **Many layers from `Browser` at once.** Click the first, `Shift`-click the last, right-click → `Add Selected Layers to Project`.
- **A temporary layer lives until the project is closed.** Save everything that might be needed to a file at once: `Save to File…` in the tool window. If a layer has already been created as temporary – right-click → `Make Permanent…`.
- **Field names in GeoPackage do not distinguish capital and small letters.** `area_ha` and `AREA_HA` are one name for it. If the table already has a similar field, give the new one a different name.
- **The field type follows the meaning.** A year is `Whole Number (integer)`, an area `Decimal Number (real)`. A type with the word `List` holds a whole list in one cell and is no good for a single number.
- **A sum over the whole layer.** `Statistics by categories` with a field that is the same in all rows (for us, `COUNTRY`) gives one row – the sum over the whole layer.
- **What did not join.** `Join attributes by field value` has a second output, `Unjoinable features from first layer`. It is a ready answer to the question "what is missing from the second list".
- **A selection within a selection.** In the expression window, `Filter Current Selection` keeps, of what is already selected, only what fits the expression.

## New terms

| Term | What it is |
|---|---|
| ESFire30 | a ready-made map of the burnt areas of peninsular Spain year by year, 1985–2025, from 30 m Landsat images |
| annual composite | an image put together, pixel by pixel, from the images of one year that are best for the task |
| confirmed share | the share of the burnt area of one source covered by burnt areas of another source of the same year |
| lower bound | a number that the real value cannot be below but can be above |
| temporary layer | a layer that lives only in the memory of QGIS and disappears when the project is closed |
| `Join attributes by field value` | QGIS tool: joins two layers by an identical field value |
| `Reproject layer` | QGIS tool: converts a layer to another coordinate reference system |
| `Extract selected features` | QGIS tool: saves the selected features of a layer into a new layer |
| `Add Selected Layers to Project` | a command of the `Browser` panel: add all the selected layers to the project |
| `Filter Current Selection` | a command of the expression window: keep, of what is selected, what fits the expression |

## Possible mistakes

- **`Merged` has more than 128,685 features or fields from elsewhere.** Some other layer got into the working project before merging. Remove the extra layer and repeat step 4.
- **`Extract by location` gave more than 2,669.** `Selected features only` is not ticked for the concejos layer, and the whole of Asturias was used. Repeat step 6.
- **`Clip` gave 0 features.** The selection in `modis.ba.poly` or in concejos has been cleared. Repeat rows 1–5 of step 9.
- **The area is not saved, and QGIS reports a field error.** The new field was called `area_ha`, and the EFFIS table already has `AREA_HA`. Delete the new field with the `Delete Field` button and create it again under the name `eff_ha`.
- **The year field is empty (`NULL`).** The wrong field type was chosen, for example one with the word `List`. Delete the field with the `Delete Field` button on the table toolbar (in editing mode) and create it again with the type `Whole Number (integer)`.
- **The areas in `eff_ha` or `area_ha` are tiny, like 0.0001.** The area was calculated in a layer in degrees: `Reproject layer` was skipped. Repeat step 9 from row 10.
- **`effis_x_esfire` has no `year` field.** `year` was not ticked in `Overlay fields to keep`. Repeat step 11.
- **2,301 pieces are selected instead of 180.** The expression was written with single quotation marks: `'year' = 'eff_year'` compares two words, not two fields. Double quotation marks are needed: `"year" = "eff_year"`.
- **After `Filter Current Selection`, 0 points are selected.** `Select Features` was pressed instead, and the selection was replaced. Repeat step 14 from row 8.

## Exercise

How many of the 59 missed EFFIS burnt areas are smaller than 5 ha in Allande and Tineo – that is, smaller than the smallest patch ESFire30 can have?

:::{dropdown} Answer
In `effis_missed` the expression `"eff_ha" < 5` selects 35 burnt areas of 59. ESFire30 could not have drawn more than half of the missed ones by its own rule. Missed burnt areas of at least 5 ha: 24.
:::

## What we can do now

- Download a ready-made dataset from its original source and read how it is built before working.
- Put many layers together into one and take the year from the layer name.
- Compare two databases honestly: on the same land, in the same year, with one yardstick.
- Find what is missing from the second database by joining on a field value.
- Settle a dispute between two databases with images before and after.
- Save to files everything that will be needed, and keep temporary layers only for intermediate steps.

## What we saved

| File | Where |
|---|---|
| `ESFire30_1985_2025.zip` and the unpacked folder `ESFire30_1985_2025/` | `bustantigo/data/esfire30_<date>/` |
| `esfire30_search.gpkg` – ESFire30 fires of 1985–2025 touching Allande and Tineo, field `year`, EPSG:32629 | `bustantigo/work/` |
| `effis_search.gpkg` – EFFIS burnt areas of 2016–2025 clipped to Allande and Tineo, fields `eff_year`, `eff_ha` | `bustantigo/work/` |
| `effis_x_esfire.gpkg` – overlap pieces of EFFIS and ESFire30 burnt areas, fields `id`, `COUNTRY`, `eff_year`, `year`, `area_ha` | `bustantigo/work/` |
| `effis_missed.gpkg` – EFFIS burnt areas with no ESFire30 burnt area of the same year | `bustantigo/work/` |
| `viirs_search.gpkg` – VIIRS points in Allande and Tineo | `bustantigo/work/` |
| `viirs_far.gpkg` – vegetation fire points up to 2025 farther than 375 m from ESFire30 burnt areas | `bustantigo/work/` |
| the project with all these layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the lesson entry | `bustantigo/log.txt` |

## Sources

1. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035
2. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. ESFire30, version 3 (26 May 2026). Zenodo. CC BY 4.0. https://doi.org/10.5281/zenodo.20257001
3. European Forest Fire Information System (EFFIS). Burnt areas database. © European Union, 1995–2026. <https://forest-fire.emergency.copernicus.eu/>
4. NASA FIRMS. VIIRS 375 m active fire product. <https://firms.modaps.eosdis.nasa.gov/>
5. NASA. Landsat 5. <https://science.nasa.gov/mission/landsat-5/>
6. U.S. Geological Survey. February 11, 2013 — Landsat 5 sets Guinness World Record. <https://www.usgs.gov/landsat-missions/february-11-2013-landsat-5-sets-guinness-world-record>

Sentinel-2 images: Contains modified Copernicus Sentinel data (2015, 2016, 2019, 2021).
