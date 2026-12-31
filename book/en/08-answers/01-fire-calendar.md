---
title: "8.1 The fire calendar of the slope"
site:
  hide_footer_links: true
---

> **Research route.** Stage 8 of 8 – answers. We have the fire history of every place since 1985, the height of the vegetation on the three dates of the laser survey, and the vegetation index NDVI on six dates. We now begin to answer the questions of the study. The first step is the fire calendar: in which years and months the slope burns, and after how many years fire returns to the same place.

## Where we are

When we built the fire history, each place received a list of the years in which it burnt. We then marked out the study land: 5,670.9 ha of non-forest land between 400 and 1,200 m in the 10 × 10 km square around the 2026 burn. Of this, 4,495.1 ha have burnt at least once since 1985.

So far we have used these data only as a basis for the next steps. We have not yet asked them simple questions. In which years did the slope burn, and how many hectares in each year? In which months? After how many years does fire come back to the same place?

A simple example shows that these are different questions with different answers. The slope below Bustantigo burnt in 2017 and again in 2026: fire returned to that place after nine years. But in the years between these two fires, the study land burnt too, only in other places. The slope as a whole may burn almost every year, and each single place once every several years. These are two different numbers, and today we obtain both.

The answers to these questions are needed before all the others. The main question of the study is what repeated fires do to the slope. Before measuring the vegetation, we need to know the fire regime itself: how frequent it is and how regular.

The question of the lesson: **in which years and months does the slope burn, and after how many years does it burn again?**

## Why this matters for the study

The fire calendar has three uses.

The first is to test the starting premise. We assume that the slope is burnt deliberately to obtain pasture. If so, the fires should fall at a particular time of year: when last year's vegetation is dry and the new grass has not yet grown. Fires caused by summer drought and thunderstorms would be distributed over the year differently.

The second is the hypothesis about shrub. Fire can return to the same place only when there is again something there to burn. Consequently, the interval between two fires at one place sets an upper bound on the time in which the fuel vegetation manages to return. This is not yet a measurement of the shrub, but it is an independent estimate with which we shall compare the measurement from the laser survey.

The third is the choice of places for the next calculations. To see how vegetation returns after a fire, we need places with a known and differing number of years since the fire. The calendar will show which years provide enough land for this.

## What we will have at the end

- **A "year – hectares" table** for the study land, 1985–2026: the layer `work/fire_calendar_ha.gpkg`.
- **A table by number of fires:** how many hectares burnt once, twice, three times or more.
- **A table by year of the last fire:** how long ago each place burnt.
- **A table of intervals:** how many years passed between the last fire and the one before it, by area.
- **A table of months** from the EFFIS outlines of 2017–2024.
- Four charts based on these tables.

What we will learn: to turn a layer of polygons into a summary table; to calculate area by category; to extract a number from a text field; to read a distribution rather than a single average.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`.
- The project must contain the layers:

| Layer | What it holds | Number of features |
|---|---|---|
| `fires_1985_2026` | outlines of all the fires in Allande and Tineo: ESFire30 for 1985–2025 and our 2026 map; field `year` | 2670 |
| `land_10km_one` | the study land as one feature | 1 |
| `burnt_land_10km` | the burnt study land, cut into pieces with the same history; fields `fire_years`, `n_fires`, `last_year` | 2024 |
| `square_10km` | the study square | 1 |

- The file `bustantigo/work/effis_search.gpkg`: the EFFIS fire outlines of 2016–2025 in Allande and Tineo, 210 features. We saved it when we checked the ESFire30 history.
- Time: about an hour and a half. Each calculation takes a few seconds.

Let us recall what is recorded in the three fields of the `burnt_land_10km` layer. The `fire_years` field holds the fire years separated by commas, in ascending order, for example `1991,2017,2026`. The `n_fires` field holds the number of fires, 3 in this example. The `last_year` field holds the year of the last fire, 2026 in this example.

## Research

### What is already known about fires in north-western Spain

In most of Spain fires occur in summer. In the north of the country the main season is different: the end of winter and the beginning of spring, February and March. According to geographers at the Universidad de Cantabria, this season accounts for up to 60% of the burnt area of the north, and it is linked above all to human activity [2]. The annual fire prevention plan of the Principado de Asturias reports on the causes: most of the investigated area burnt in deliberate fires, and a notable share of them is linked to obtaining pasture [3].

This is information about the region as a whole. It proves nothing about our slope. We shall test it on our own data.

### Three ways to describe a fire regime

A fire regime can be described in different ways, and each way answers its own question.

**Area by year.** For each year we add up the area of all the fires on the study land. We obtain a series of 42 numbers. It shows whether the slope burns evenly or whether fire comes in rare large years.

**Number of fires at one place.** For each place we count how many times it has burnt. We have already done this: the `n_fires` field.

**Interval between fires at one place.** For each place that has burnt at least twice, we calculate how many years passed between two fires. It is this measure that tells us about the return of fuel vegetation.

The first and third measures are easily confused. We explain the difference with an example. Suppose that a tenth of the slope burns every year. Then the area by year is the same every year. But the interval between fires at one place can be anything: if each year fire comes to a new tenth, it is ten years; if fire burns the same tenth ten years in a row, it is one year, and nine tenths of the slope do not burn at all. Area by year describes the slope as a whole; the interval describes a single place.

![Figure 1. Two ten-by-ten grids: on the left a new tenth of the slope burns each year, on the right the same part burns each year.](../../images/ch08-01-scheme-area-and-interval.svg)

*Figure 1. The same annual burnt area with different intervals at one place. On the left each part of the slope burns once in ten years; on the right one part burns every year and nine never burn.*

### Which interval we calculate

A place that has burnt three times has two intervals; a place that has burnt five times has four. We take one: **between the last fire and the one before it**. There are two reasons. First, it can be calculated with a single expression directly in the layer table. Second, the last fires fall in the years when the ESFire30 history is most complete: the map was built from Landsat images, and for the early years there are fewer images.

This choice is a convention. We do not take the earlier intervals into account, and the conclusion refers to the most recent return of fire.

### Why we count by area and not by number of pieces

The `burnt_land_10km` layer consists of 2,024 pieces of very different sizes: from a few square metres to tens of hectares. If we counted pieces, a 5 m² sliver on the boundary between two outlines would weigh as much as a 50 ha slope. So we build all the tables from sums of areas: each hectare is counted once.

### Where to get the months from

In the ESFire30 history a fire has only a year. The day a fire started is recorded in another source – the outlines of EFFIS, the European Forest Fire Information System [5]: the `FIREDATE` field. We have EFFIS outlines for 2016–2025. This is a short series, ten years instead of forty-two, and it includes only the fires that the system mapped. For the question of the season this is enough; for conclusions about individual years it is not.

### What could mislead us

- **The incompleteness of the history.** When we compared ESFire30 with the EFFIS outlines, we found that the history covers 73.5% of the area of the EFFIS outlines of the same year [6]. Some fires are missing from it. Consequently, the real area by year is not smaller than ours, and the real intervals are not longer than ours.
- **The early years.** The earlier the year, the fewer the images and the more likely a fire has been missed. The increase in area in recent years may be partly due to better data.
- **The start of the series.** The history begins in 1985. A place that burnt in 1980 and in 2020 appears in our data as having burnt once. The share of land "without a repeat fire" is overestimated.
- **The area of an EFFIS outline.** The `AREA_HA` field records the area of the whole fire, including its part outside the square. The table of months shows the time of year, not the area on our land.
- **The EFFIS date.** The `FIREDATE` field is the date under which the system recorded the fire. It may differ from the day the fire started by one or two days. For the month this is immaterial.

## The whole path of the lesson as one story

1. **We load** the EFFIS outlines and check all the layers.
2. **We cut out** of the outlines of all the fires the part that lies on the study land.
3. **We dissolve** the cut outlines by year and obtain one feature for each year with a fire.
4. **We calculate** the area of each year: this is the "year – hectares" table.
5. **We calculate**, for each piece of burnt land, its area and the interval between the last fire and the one before it.
6. **We add up** the area by number of fires, by year of the last fire and by interval.
7. **We select** the EFFIS outlines that touch the square, extract the month from the date and add up by month.
8. **We record** the steps and numbers in the log.

Names of the new layers:

| Layer | Contents |
|---|---|
| `effis_fires` | EFFIS outlines of 2016–2025 in Allande and Tineo |
| `fires_on_land` | parts of the fire outlines on the study land |
| `fire_calendar`, `fire_calendar_ha` | one feature per year; the second layer has the field `ha` |
| `burnt_ha`, `burnt_gap` | burnt land with the fields `piece_ha` and `gap_last` |
| `stat_n_fires`, `stat_last_year`, `stat_gap` | tables of area by category |
| `gap9_2026` | land that burnt in 2017 and again in 2026 |
| `effis_square`, `effis_month`, `effis_month_ha` | EFFIS outlines near the square, with the month and the area as a number |
| `stat_month` | table by month |

## How to do it

This lesson has no long calculation and no batch window. We open each tool in its ordinary window, fill in a few fields and press `Run`. After each step we first look at the map, then read the numbers.

We save all the results in the folder `bustantigo/work/`. In the save window we type only the file name, without an extension, and in the list of types below the name we choose `GPKG files (*.gpkg)`.

### Step 1. We load the EFFIS outlines and check the layers

**What we do and why.** For the years and the intervals everything we need is already in the project. For the months we need a layer with the dates of the fires. It is in the file we saved when checking the ESFire30 history. We load it and give the layer a short name by which it is easy to find in the tool lists.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open the project `bustantigo/project_qgis/bustantigo.qgz` | the project is open |
| 2 | menu `Layer` → `Add Layer` → `Add Vector Layer…` | in the `Vector Dataset(s)` line click the `…` button; open the folder `bustantigo/work/`; choose the file `effis_search.gpkg` → `Open` | the path to the file in the line |
| 3 | the same window | click `Add`, then `Close` | a new layer with a long name in the `Layers` panel |
| 4 | `Layers` panel | right-click the new layer → `Rename Layer` → type `effis_fires` → `Enter` | the layer is called `effis_fires` |
| 5 | `Layers` panel | right-click the `effis_fires` layer → tick `Show Feature Count` | the number `[210]` next to the name: the layer holds 210 outlines |
| 6 | `Layers` panel | turn on `Show Feature Count` in the same way for the layers `fires_1985_2026`, `burnt_land_10km` and `land_10km_one` | `[2670]`, `[2024]` and `[1]` |
| 7 | `Layers` panel | right-click the `effis_fires` layer → `Open Attribute Table` | a table of 210 rows |

**Check.** In the table of the `effis_fires` layer we find three columns. `FIREDATE` – the date and time of the fire, for example `2023-03-29 13:16:00`. `AREA_HA` – the area of the fire in hectares. `COMMUNE` – the municipality, `Allande` or `Tineo`. The numbers in the `AREA_HA` column are aligned to the left edge of the cell: this is a sign that QGIS stores them as text. We shall return to this when we add up the area. We close the table.

**What we saw and what it means.** All five layers are in place, and the number of features in each agrees with what we recorded earlier. We can begin calculating.

![Figure 2. QGIS map: the fire outlines of the fires_1985_2026 layer cover two municipalities; in the middle the burnt_land_10km layer and the blue outline of the 2026 burn.](../../images/ch08-01-all-fires.jpg)

*Figure 2. The input layers of the lesson: the outlines of all the fires of 1985–2026 in Allande and Tineo (`fires_1985_2026`, green), the burnt study land (`burnt_land_10km`) and the outline of the 2026 burn. The `Layers` panel shows the number of features of each layer. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

### Step 2. We keep only the parts of the fires that lie on the study land

**What we do and why.** The `fires_1985_2026` layer covers two municipalities in full, while our study land is a small part of them. If we added up the area of the outlines as they are, we would obtain the fires of the whole of Allande and the whole of Tineo. We need only the part of each outline that falls on the study land.

This is done by the `Intersection` tool. It is given two layers. Of each feature of the first layer it keeps the part that overlaps the second layer and discards everything else. An outline that does not touch the study land disappears entirely. An outline that lies half on it is cut along its boundary. The attributes of the cut outline are kept, and for us the main thing is that the year is kept.

**Data**

- **Fire history:** ESFire30, version 3, the burnt areas of Spain by year for 1985–2025 [4], and our map of the 2026 fire. The `fires_1985_2026` layer, 2,670 outlines, field `year`.
- **Study land:** non-forest land between 400 and 1,200 m in the 10 × 10 km square, 5,670.9 ha. The `land_10km_one` layer, one feature.
- **Licence:** ESFire30 – CC BY 4.0.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field at the top of the `Processing Toolbox` panel | type `intersection`; in the `Vector overlay` group open `Intersection` with a double-click | the `Intersection` window |
| 2 | the `Input layer` list | choose `fires_1985_2026` | this is the layer we cut |
| 3 | the `Overlay layer` list | choose `land_10km_one` | this is the layer we cut along |
| 4 | the line `Input fields to keep (leave empty to keep all fields)`, the `…` button on the right | in the list of fields tick only `year` → `OK` | the line says that one field is selected; of the fire's attributes only the year will remain |
| 5 | the line `Overlay fields to keep (leave empty to keep all fields)` | leave it alone | the attributes of the study land will pass into the result; they do no harm |
| 6 | the `Intersection` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `fires_on_land`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `fires_on_land.gpkg` |
| 7 | the `Open output file after running algorithm` box | check that it is ticked | the result will appear in the project by itself |
| 8 | window | click `Run`; when the completion message appears, click `Close` | a new layer `fires_on_land` in the `Layers` panel |

**Check.** We turn on the feature count for the `fires_on_land` layer: right-click → `Show Feature Count`. Next to the name stands `[350]`. Of the 2,670 fires of the two municipalities, 350 touched our land.

**What we saw and what it means.** We untick the `fires_1985_2026` layer and leave `fires_on_land` and `square_10km` turned on. All the outlines now lie inside the square and follow the shape of the study land: where the square holds forest or a village, the outlines are cut away. The outlines lie on top of each other in several layers. These are the repeated fires that we shall now count.

![Figure 3. QGIS map: the fires_on_land layer, 350 features, occupies the middle of the map and follows the shape of the study land.](../../images/ch08-01-fires-on-land.jpg)

*Figure 3. The result of the intersection: the `fires_on_land` layer, 350 features. Of the outlines of the two municipalities only the part lying on the study land remains. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

### Step 3. We gather all the fires of one year into one feature

**What we do and why.** In one year there may have been several fires on the study land, and in the `fires_on_land` layer such a year has several features. We need one row per year. The `Dissolve` tool merges into one feature all the features with the same value of a chosen field. We choose the `year` field.

Dissolving has a property that works in our favour here. If two fires of the same year overlap, the overlap is counted once in the dissolved feature. The area of the year comes out honest: it is the area of land over which fire passed in that year.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `dissolve`; in the `Vector geometry` group open `Dissolve` with a double-click | the `Dissolve` window |
| 2 | the `Input layer` list | choose `fires_on_land` | |
| 3 | the `Dissolve field(s)` line, the `…` button on the right | in the list of fields tick only `year` → `OK` | features with the same year will be merged; if no field is chosen, all the years will merge into one feature |
| 4 | the `Dissolved` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `fire_calendar`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `fire_calendar.gpkg` |
| 5 | window | `Run`, then `Close` | a new layer `fire_calendar` in the `Layers` panel |

**Check.** We turn on `Show Feature Count` for the `fire_calendar` layer: `[41]`. The series covers 42 years, from 1985 to 2026. There are 41 features. So there was a fire on the study land in 41 years out of 42.

![Figure 4. QGIS map: the fire_calendar layer, 41 features, shown in light blue over the other layers.](../../images/ch08-01-fire-calendar-layer.jpg)

*Figure 4. The `fire_calendar` layer after dissolving by year: 41 features, one for each year with a fire. Features of different years lie on top of each other. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

**What we saw and what it means.** This is the first finding of the lesson, and it is easy to misunderstand. It does not mean that every place burns every year. It means that almost every year there is at least one fire somewhere on the study land. How large, the next step will show.

### Step 4. We calculate the hectares of each year

**What we do and why.** Each of the 41 features has a shape but no number. We add an `ha` field to the table with the area in hectares. This is done by the `Field calculator` tool: it evaluates a given expression for each feature and writes the result into a new field.

Our expression is `round(area($geometry) / 10000, 1)`. We take it apart.

- `$geometry` – the shape of the current feature.
- `area(…)` – its area in square metres in the coordinate reference system of the layer. For us this is EPSG:32629, a metric system, so the area is correct.
- `/ 10000` – we convert square metres into hectares: a hectare has 10,000 m².
- `round(…, 1)` – we round to one decimal place.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `field calculator`; in the `Vector table` group open `Field calculator` with a double-click | the `Field calculator` window |
| 2 | the `Input layer` list | choose `fire_calendar` | |
| 3 | the `Field name` field | type `ha` | this will be the name of the new column |
| 4 | the `Result field type` list | choose `Decimal (double)` | a number with a fractional part |
| 5 | the fields `Result field length` and `Result field precision` | leave `0` | QGIS will choose the size of the field itself |
| 6 | the `Formula` field | type `round(area($geometry) / 10000, 1)` | |
| 7 | the `Calculated` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `fire_calendar_ha`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `fire_calendar_ha.gpkg` |
| 8 | window | `Run`, then `Close` | a new layer `fire_calendar_ha` in the `Layers` panel |
| 9 | `Layers` panel | right-click the `fire_calendar_ha` layer → `Open Attribute Table` | a table of 41 rows; among the columns is `year`, and the new `ha` column is the last |
| 10 | attribute table | click the header of the `year` column | the rows are in order of year, from 1985 to 2026 |

This is what the table contains. We compare it with our own.

| Year | ha | Year | ha | Year | ha |
|---|---|---|---|---|---|
| 1985 | 407.3 | 1999 | 16.0 | 2013 | 59.8 |
| 1986 | 9.4 | 2000 | 397.1 | 2014 | 198.6 |
| 1987 | 131.3 | 2001 | 47.5 | 2015 | 138.6 |
| 1988 | 36.1 | 2002 | 101.7 | 2016 | 8.4 |
| 1989 | 563.3 | 2003 | 35.1 | 2017 | 1,597.2 |
| 1990 | 53.7 | 2004 | 33.9 | 2018 | 21.4 |
| 1991 | 201.4 | 2005 | 159.0 | 2019 | 184.2 |
| 1992 | 64.8 | 2006 | 54.3 | 2020 | 466.7 |
| 1993 | 36.4 | 2007 | 44.5 | 2021 | 77.7 |
| 1994 | 69.9 | 2008 | 34.3 | 2022 | 287.8 |
| 1995 | 679.6 | 2009 | 281.6 | 2023 | 759.1 |
| 1996 | 74.7 | 2010 | 90.3 | 2024 | 4.8 |
| 1997 | 411.9 | 2011 | 41.8 | 2025 | no fires |
| 1998 | 87.8 | 2012 | 581.4 | 2026 | 691.3 |

![Figure 5. The attribute table of the fire_calendar_ha layer: the title shows Features Total: 41; the rows are sorted by the year column, starting from 1985.](../../images/ch08-01-calendar-table.jpg)

*Figure 5. The attribute table of the `fire_calendar_ha` layer, sorted by the `year` column. The table has 41 rows; the `ha` column is the last, on the right-hand side of the table. Screenshot by the author, QGIS.*

The same table as a chart:

![Figure 6. Bar chart of burnt area by year from 1985 to 2026; the tallest bar is 2017, 1597 ha; nine years with an area of at least 400 ha are shown dark.](../../images/ch08-01-calendar.svg)

*Figure 6. Burnt area on the study land by year, 1985–2026. The dark bars are the years in which at least 400 ha burnt. Built from the table of the `fire_calendar_ha` layer. Sources: ESFire30 v3, CC BY 4.0; the map of the 2026 fire is our own.*

**Looking with our own eyes.** The figure of 1,597 ha in one year is worth seeing on the map. We keep the `fire_calendar_ha` layer on the map and show one year in it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | turn on the layers `square_10km`, `land_10km_one` and `fire_calendar_ha`; turn the others off | |
| 2 | `Layers` panel | right-click the `fire_calendar_ha` layer → `Filter…` | the `Query Builder` window |
| 3 | the lower field of the window, `Provider Specific Filter Expression` | type `"year" = 2017` → `OK` | one feature remains on the map: the land that burnt in 2017 |
| 4 | the same window, again through `Filter…` | replace the expression with `"year" = 2023` → `OK`; then with `"year" = 2026` → `OK` | the fires of 2023 and 2026 in turn |
| 5 | the same window | click `Clear`, then `OK` | the layer holds all 41 years again |

![Figure 7. The study square, the study land in light green; the land that burnt in 2017 is shown in blue: a large patch in the middle and patches in the south and east.](../../images/ch08-01-fire-2017.jpg)

*Figure 7. The fires of 2017 on the study land, 1,597.2 ha. Filter `"year" = 2017`. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

![Figure 8. The same square; the land that burnt in 2023 is shown in blue: patches in the north-west, in the east and in the south-east corner.](../../images/ch08-01-fire-2023.jpg)

*Figure 8. The fires of 2023 on the study land, 759.1 ha. Filter `"year" = 2023`. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

![Figure 9. The same square; the land that burnt in 2026 is shown in blue: one patch in the middle of the square.](../../images/ch08-01-fire-2026.jpg)

*Figure 9. The 2026 fire on the study land, 691.3 ha. Filter `"year" = 2026`. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

The 2017 fire covers more than a quarter of the study land and lies in several large patches across the whole square. The 2026 fire lies in the middle of the square and partly repeats one of the 2017 patches.

**Check.** We add up the `ha` column.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `basic statistics`; in the `Vector analysis` group open `Basic statistics for fields` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `fire_calendar_ha` | |
| 3 | the `Field to calculate statistics on` list | choose `ha` | |
| 4 | window | click `Run`; go to the `Log` tab and read the result lines | `COUNT` 41; `SUM` 9241.7; `MAX` 1597.2 |
| 5 | window | `Close` | |

The second check concerns the year we know best. The 2026 row shows 691.3 ha. Our map of the 2026 fire covers 703.24 ha. The difference, about 12 ha, is the part of the burn that lies on forest and beyond the boundary of the study land. The number is plausible.

**What we saw and what it means.** To see whether fire changes over time, we divide the series into four periods and add up the area on the calculator.

| Years | Years in period | Burnt, ha | Average per year, ha |
|---|---|---|---|
| 1985–1994 | 10 | 1,573.6 | 157.4 |
| 1995–2004 | 10 | 1,885.3 | 188.5 |
| 2005–2014 | 10 | 1,545.6 | 154.6 |
| 2015–2026 | 12 | 4,237.2 | 353.1 |
| total | 42 | 9,241.7 | 220.0 |

We check the first row: 407.3 + 9.4 + 131.3 + 36.1 + 563.3 + 53.7 + 201.4 + 64.8 + 36.4 + 69.9 = 1,573.6 ha; 1,573.6 / 10 = 157.4 ha per year.

![Figure 10. Four bars of the average annual burnt area by period: 157.4, 188.5 and 154.6 ha per year in the first three decades and 353.1 ha per year in 2015–2026; the dashed line is the 42-year average, 220.0 ha per year.](../../images/ch08-01-periods.svg)

*Figure 10. Average annual burnt area on the study land in four periods. The dashed line is the average over all 42 years. Built from the table of the `fire_calendar_ha` layer.*

Four observations follow from the table and the chart.

1. **Somewhere on the slope it burns almost every year.** There was a fire on the study land in 41 years out of 42. This does not mean that every place burns every year: in an ordinary year fire passes over less than 100 ha out of 5,670.9.
2. **Most of the area comes from a few years.** In nine years at least 400 ha burnt: 1985, 1989, 1995, 1997, 2012, 2017, 2020, 2023 and 2026. They account for 6,157.8 ha, that is, 66.6% of the whole area over 42 years. In the other 32 years with fires, fire passed over 96 ha on average.
3. **One year stands out.** In 2017, 1,597.2 ha burnt: 28% of the study land in a single year.
4. **In the last twelve years twice as much burns.** An average of 353 ha a year, against 155–189 ha in the previous decades. Part of this difference may be due to the history being more complete for recent years. The two causes cannot be separated with our data.

And one more number. Over 42 years 9,241.7 ha burnt, while the whole study land occupies 5,670.9 ha. We divide: 9,241.7 / 5,670.9 = 1.63. Fire passed over an area 1.63 times larger than the land itself. This can happen in only one case: the same places burn repeatedly. We now turn to them.

### Step 5. We give each piece of land its area and the interval between fires

**What we do and why.** So far we have looked at years. Now we look at places. In the `burnt_land_10km` layer the burnt land is cut into 2,024 pieces, and each piece has one history: the same fire years over its whole area. The history is recorded in three fields, but two things are missing from the table: the area of the piece and the number of years between its last fire and the one before it. We add both fields, one per run of the `Field calculator` tool.

First the area. The expression is the same as in the previous step, but without rounding: `area($geometry) / 10000`. There are 2,024 pieces, many of them smaller than a tenth of a hectare. If each were rounded, the sum would be distorted.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `field calculator`; in the `Vector table` group open `Field calculator` with a double-click | the `Field calculator` window |
| 2 | the `Input layer` list | choose `burnt_land_10km` | |
| 3 | the `Field name` field | type `piece_ha` | the area of the piece in hectares |
| 4 | the `Result field type` list | choose `Decimal (double)` | |
| 5 | the fields `Result field length` and `Result field precision` | leave `0` | |
| 6 | the `Formula` field | type `area($geometry) / 10000` | |
| 7 | the `Calculated` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `burnt_ha`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `burnt_ha.gpkg` |
| 8 | window | `Run`, then `Close` | a new layer `burnt_ha` in the `Layers` panel |

Now the interval. It has to be extracted from the `fire_years` field, where the years are written as text separated by commas. The expression is longer:

```
if("n_fires" >= 2, "last_year" - to_int(string_to_array("fire_years", ',')["n_fires" - 2]), NULL)
```

We go through it part by part on a piece with `fire_years` = `1991,2017,2026`, `n_fires` = 3 and `last_year` = 2026.

1. `string_to_array("fire_years", ',')` cuts the text at the commas. The result is a list of three elements: `1991`, `2017`, `2026`.
2. QGIS numbers the elements of a list from zero, not from one. `1991` has the number 0, `2017` the number 1, `2026` the number 2.
3. We need the second-to-last element: the year of the fire before the last one. In a list of three elements its number is 1. In general form it is `n_fires − 2`: 3 − 2 = 1. The notation `["n_fires" - 2]` after the list takes the element with this number, that is, `2017`.
4. `to_int(…)` turns the text `2017` into the number 2017: only numbers can be subtracted.
5. `"last_year" - …` subtracts this number from the year of the last fire: 2026 − 2017 = 9.
6. `if("n_fires" >= 2, …, NULL)` checks whether there were at least two fires. If so, it writes the difference. If there was one fire, it writes `NULL`, an empty value: such a piece has no interval.

We check the expression on a second example. A piece with `fire_years` = `1985,2017`, `n_fires` = 2, `last_year` = 2017: the number of the second-to-last element is 2 − 2 = 0, which is `1985`; 2017 − 1985 = 32 years.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Field calculator` with a double-click | the `Field calculator` window |
| 2 | the `Input layer` list | choose `burnt_ha` | the layer with the area that we have just made |
| 3 | the `Field name` field | type `gap_last` | the interval before the last fire |
| 4 | the `Result field type` list | choose `Integer (32 bit)` | a whole number of years |
| 5 | the fields `Result field length` and `Result field precision` | leave `0` | |
| 6 | the `Formula` field | copy the whole expression from the lesson, from `if(` to the last bracket, and paste it | |
| 7 | the `Calculated` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `burnt_gap`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `burnt_gap.gpkg` |
| 8 | window | `Run`, then `Close` | a new layer `burnt_gap` in the `Layers` panel, 2024 features |

![Figure 11. QGIS map: the burnt_gap layer, 2024 features, orange pieces with black borders inside the study square.](../../images/ch08-01-burnt-gap.jpg)

*Figure 11. The `burnt_gap` layer: the burnt study land, 2,024 pieces, each with its own fire history. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

**Check.** We check at a place whose history we know: the slope below the village of Bustantigo.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | click the `burnt_gap` layer to make it active | |
| 2 | the `Coordinate` field at the bottom of the QGIS window | type `688474, 4801954` → `Enter` | the map is centred on the point below Bustantigo |
| 3 | toolbar | choose `Identify Features` and click in the middle of the map | the `Identify Results` panel |
| 4 | `Identify Results` panel | read the fields | `fire_years` – `2017,2026`; `n_fires` – `2`; `last_year` – `2026`; `gap_last` – `9` |

We calculate it ourselves: 2026 − 2017 = 9. The expression works.

![Figure 12. The Identify Results panel for the burnt_gap layer: n_fires 2, last_year 2026, fire_years 2017,2026.](../../images/ch08-01-identify.jpg)

*Figure 12. The `Identify Results` panel for the piece below Bustantigo: `n_fires` – 2, `last_year` – 2026, `fire_years` – `2017,2026`. The `gap_last` field is at the end of the list, below the visible part. Screenshot by the author, QGIS.*

**Looking with our own eyes.** We colour the `burnt_gap` layer by the year of the last fire.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click the `burnt_gap` layer → `Properties…` → the `Symbology` tab | the style window |
| 2 | the top list, which shows `Single Symbol` | choose `Graduated` | |
| 3 | the `Value` list | choose `last_year` | |
| 4 | the `Color ramp` list | choose `Reds` | the later the fire, the darker the red |
| 5 | the `Mode` list | choose `Equal Interval`; set `Classes` to `5` | |
| 6 | window | click `Classify`, then `OK` | the land is coloured by how long ago it burnt |

![Figure 13. QGIS map: the burnt_gap layer coloured by the year of the last fire in five classes from white to red; the legend shows the classes 1985–1993.2, 1993.2–2001.4, 2001.4–2009.6, 2009.6–2017.8, 2017.8–2026.](../../images/ch08-01-last-year-map.jpg)

*Figure 13. Burnt land by year of the last fire, five equal classes. The numbers in brackets in the legend are the number of pieces in each class. The blue outline is the 2026 burn. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

Most of the map is coloured in the two darkest shades: this land last burnt after 2009. There are few light patches, land that has not burnt since the 1980s and 1990s.

### Step 6. We add up the area by number of fires, by last year and by interval

**What we do and why.** We need three summary tables: how much land burnt once, twice, three times; how much land last burnt in each year; how much land falls into each interval. All three are built with one tool, `Statistics by categories`.

It works as follows. We name a category field, for example `n_fires`. The tool gathers the features with the same value of this field into groups: all the pieces with one fire, all the pieces with two, and so on. Then for each group it calculates the statistics of a second field that we have named: the number of features, the sum, the mean. We need the sum of the areas `piece_ha`.

We run the tool three times. Only the category field and the file name change.

The first run: by number of fires.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `statistics by categories`; in the `Vector analysis` group open `Statistics by categories` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `burnt_gap` | |
| 3 | the `Field to calculate statistics on` list | choose `piece_ha` | we add up the area |
| 4 | the `Field(s) with categories` line, the `…` button on the right | tick only `n_fires` → `OK` | groups by number of fires |
| 5 | the `Statistics by category` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `stat_n_fires`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `stat_n_fires.gpkg` |
| 6 | window | `Run`, then `Close` | the table `stat_n_fires` in the `Layers` panel |

The second run: by year of the last fire.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Statistics by categories` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `burnt_gap` | |
| 3 | the `Field to calculate statistics on` list | choose `piece_ha` | |
| 4 | the `Field(s) with categories` line, the `…` button on the right | tick only `last_year` → `OK` | groups by year of the last fire |
| 5 | the `Statistics by category` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `stat_last_year`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `stat_last_year.gpkg` |
| 6 | window | `Run`, then `Close` | the table `stat_last_year` in the `Layers` panel |

The third run: by interval.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Statistics by categories` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `burnt_gap` | |
| 3 | the `Field to calculate statistics on` list | choose `piece_ha` | |
| 4 | the `Field(s) with categories` line, the `…` button on the right | tick only `gap_last` → `OK` | groups by number of years between fires |
| 5 | the `Statistics by category` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `stat_gap`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `stat_gap.gpkg` |
| 6 | window | `Run`, then `Close` | the table `stat_gap` in the `Layers` panel |

The results are tables without geometry: they draw nothing on the map, and in the `Layers` panel they have a table icon. We open each one by right-clicking → `Open Attribute Table`. Each has many columns; we need three: the category field (`n_fires`, `last_year` or `gap_last`), `count` – the number of pieces in the group, and `sum` – the sum of their areas in hectares.

#### How many times the land has burnt

The table `stat_n_fires`. We have added a row for unburnt land and the shares; a share is the area divided by 5,670.9 ha.

| Number of fires | Pieces (`count`) | Area, ha (`sum`) | Share of the study land |
|---|---|---|---|
| 0 (not burnt) | – | 1,175.8 | 20.7% |
| 1 | 332 | 1,617.1 | 28.5% |
| 2 | 645 | 1,562.3 | 27.5% |
| 3 | 598 | 852.2 | 15.0% |
| 4 | 325 | 375.5 | 6.6% |
| 5 | 107 | 86.5 | 1.5% |
| 6 | 16 | 1.5 | 0.03% |
| 7 | 1 | less than 0.05 | – |

The layer table has no "0" row: unburnt land is not part of the `burnt_land_10km` layer. Its area, 1,175.8 ha, we obtained when we drew the boundary of the study area.

![Figure 14. A bar divided into parts by number of fires: not burnt 20.7%, one fire 28.5%, two fires 27.5%, three fires 15.0%, four fires 6.6%.](../../images/ch08-01-number-of-fires.svg)

*Figure 14. The study land by number of fires since 1985. Built from the table `stat_n_fires`.*

We check the table in two ways.

The first. We add up the areas of burnt land: 1,617.1 + 1,562.3 + 852.2 + 375.5 + 86.5 + 1.5 = 4,495.1 ha. This is the area of burnt land that we know from drawing the boundary of the study area. It agrees.

The second. We multiply each area by the number of fires and add them up: 1 × 1,617.1 + 2 × 1,562.3 + 3 × 852.2 + 4 × 375.5 + 5 × 86.5 + 6 × 1.5 = 9,241.8 ha. From the table of years we obtained 9,241.7 ha. We have reached the same number by two different routes: once by adding up the fires by year, once by place. The difference of 0.1 ha is rounding.

What the table shows. Only a fifth of the study land has not burnt in 42 years. More than half, 50.7%, has burnt twice or more. On 462 ha fire has come four and five times.

#### How long ago each place burnt

The table `stat_last_year` has 41 rows, one per year. We add them up into three groups on the calculator.

| Year of the last fire | Area, ha | Share of burnt land |
|---|---|---|
| 2017–2026 | 3,417.4 | 76.0% |
| 2005–2016 | 528.6 | 11.8% |
| 1985–2004 | 548.8 | 12.2% |

The sum of the three rows, 4,494.8 ha, is 0.3 ha less than 4,495.1 ha: the rows are rounded to a tenth of a hectare before they are added.

The five largest rows of the table: 2017 – 1,079.8 ha; 2023 – 757.3 ha; 2026 – 691.3 ha; 2020 – 382.7 ha; 2022 – 259.9 ha.

What the table shows. Three quarters of the burnt land last burnt in 2017 or later. The slope is "young": on most of it less than ten years have passed since the fire. These five years, 2017, 2020, 2022, 2023 and 2026, we shall need when we measure how vegetation returns after fire.

![Figure 15. Bar chart of burnt land by year of the last fire from 1985 to 2026; three groups of years: 1985–2004 – 548.8 ha, 2005–2016 – 528.6 ha, 2017–2026 – 3417.4 ha; the tallest bars are 2017, 2023 and 2026.](../../images/ch08-01-last-fire.svg)

*Figure 15. The burnt study land by year of the last fire. Each hectare is counted once, in the year in which it last burnt. Built from the table `stat_last_year`.*

#### After how many years fire returned to the same place

The table `stat_gap` has 40 rows. In 39 of them there is an interval, from 1 to 41 years. In one row the value is empty: this is the 1,617.1 ha of land that burnt once, which has no interval. We add up the rows with an interval into five groups.

| Interval between the last fire and the one before it | Area, ha | Share |
|---|---|---|
| 1 to 5 years | 285.3 | 9.9% |
| 6 to 8 years | 318.9 | 11.1% |
| 9 to 12 years | 787.7 | 27.4% |
| 13 to 20 years | 597.2 | 20.8% |
| 21 years or more | 888.7 | 30.9% |
| total burnt twice or more | 2,877.8 | 100% |

The total of 2,877.8 ha is the sum of the rounded rows; with unrounded areas it is 2,878.0 ha, that is, 4,495.1 − 1,617.1.

![Figure 16. A bar of shares and five columns of area by interval group: 1 to 5 years – 285.3 ha, 6 to 8 years – 318.9 ha, 9 to 12 years – 787.7 ha, 13 to 20 years – 597.2 ha, 21 years or more – 888.7 ha.](../../images/ch08-01-gap-groups.svg)

*Figure 16. Land that burnt twice or more, in five groups by the interval between the last fire and the one before it. Above, the shares; below, the area. Built from the table `stat_gap`.*

The same table without grouping, one bar for each year of interval:

![Figure 17. Bar chart of area by interval between fires from 1 to 41 years; the tallest bar is 9 years, 412.3 ha; a dashed line marks 13 years.](../../images/ch08-01-gap.svg)

*Figure 17. The number of years between the last fire and the one before it on land that burnt twice or more. The dashed line is the median by area. Built from the table `stat_gap`.*

A single number that describes such a distribution is the median: the interval that divides the land that burnt twice or more into two halves by area. We find it. Half of the area is 2,877.8 / 2 = 1,438.9 ha. We go down the table from the top and add up the area. The intervals from 1 to 12 years give 285.3 + 318.9 + 787.7 = 1,391.9 ha: 47 ha short of half. The next row of the table, 13 years, adds 109.8 ha, and the sum passes the half: 1,501.7 ha. So the median is 13 years: half of the land that burnt twice or more burnt again no later than 13 years after the previous fire.

The same cumulative addition can be drawn. For each interval we plot the share of land that burnt again no later than that number of years. The line rises from zero to one hundred per cent; where it crosses 50% lies the median.

![Figure 18. Cumulative share of land that burnt twice or more, by interval between fires: 9.9% within 5 years, 21.0% within 8 years, 48.4% within 12 years, 69.1% within 20 years; a dashed line marks 50% at 13 years; at 9 years the line rises steeply.](../../images/ch08-01-gap-cumulative.svg)

*Figure 18. The share of land that burnt twice or more which burnt again no later than a given number of years. The dashed line is the median, 13 years. The steep step at 9 years is the fires of 2017 and 2026. Built from the table `stat_gap`.*

The figure gives the same numbers as the table of groups: within 5 years 9.9% of this land burnt again, within 8 years 9.9 + 11.1 = 21.0%, within 12 years 21.0 + 27.4 = 48.4%.

The largest row of the table is 9 years, 412.3 ha. The next largest interval, 14 years, gives 219.8 ha, almost half as much. We find out what this land is. Nine years before 2026 is 2017, the year of the largest fire. We test the guess: we select the pieces whose interval is 9 years and whose last fire was in 2026.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by expression`; in the `Vector selection` group open `Extract by expression` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `burnt_gap` | |
| 3 | the `Expression` field | type `"gap_last" = 9 AND "last_year" = 2026` | both conditions must hold together |
| 4 | the `Matching features` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `gap9_2026`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `gap9_2026.gpkg` |
| 5 | window | `Run`, then `Close` | the layer `gap9_2026`, 82 features |
| 6 | search field of the `Processing Toolbox` panel | type `basic statistics`; open `Basic statistics for fields` with a double-click | the tool window |
| 7 | the `Input layer` list | choose `gap9_2026` | |
| 8 | the `Field to calculate statistics on` list | choose `piece_ha` | |
| 9 | window | `Run`; on the `Log` tab read the `SUM` line; `Close` | `SUM` 366.0 |

The guess is confirmed. Of the 412.3 ha with an interval of 9 years, 366.0 ha are land that burnt in 2017 and again in 2026.

**Looking with our own eyes.** We turn on the `gap9_2026` layer over the outline of the burn `effis_294223` and turn the other layers off. The layer covers more than half of the burn: 366.0 ha out of 691.3 ha. The 2026 fire passed mainly over the same land as the 2017 fire.

![Figure 19. QGIS map: inside the blue outline of the 2026 burn, the gap9_2026 layer, 82 features, covers more than half of the outline.](../../images/ch08-01-gap9-2026.jpg)

*Figure 19. The `gap9_2026` layer inside the outline of the 2026 burn (`effis_294223`): land that burnt in 2017 and again in 2026, 366.0 ha. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

### Step 7. In which months the slope burns

**What we do and why.** The last question is the time of year. We take the EFFIS outlines with dates, keep those that touch the study square, extract the month number from the date and add up the fires and their area by month.

This step has four runs: a selection by location, two field calculations and a summary table.

First the selection. The `Extract by location` tool keeps the features of one layer that stand in a given relation to the features of another. We need the relation `intersect`: the fire outline falls at least partly within the square.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `extract by location`; in the `Vector selection` group open `Extract by location` with a double-click | the tool window |
| 2 | the `Extract features from` list | choose `effis_fires` | we select fires |
| 3 | the `Where the features (geometric predicate)` boxes | leave one box ticked, `intersect`; the others must be unticked | a fire qualifies if it touches the square |
| 4 | the `By comparing to the features from` list | choose `square_10km` | |
| 5 | the `Extracted (location)` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `effis_square`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `effis_square.gpkg` |
| 6 | window | `Run`, then `Close` | the layer `effis_square`, 45 features |

Now the month. The date is recorded in the `FIREDATE` field as text, always in the same form: `2023-03-29 13:16:00`. We count the characters: four digits of the year and a hyphen make five characters; the month stands in the sixth and seventh places. The function `substr("FIREDATE", 6, 2)` cuts two characters out of the text, starting from the sixth: the result is `03`. The function `to_int` turns the text `03` into the number 3.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Field calculator` with a double-click | the `Field calculator` window |
| 2 | the `Input layer` list | choose `effis_square` | |
| 3 | the `Field name` field | type `month` | the month number |
| 4 | the `Result field type` list | choose `Integer (32 bit)` | |
| 5 | the fields `Result field length` and `Result field precision` | leave `0` | |
| 6 | the `Formula` field | type `to_int(substr("FIREDATE", 6, 2))` | |
| 7 | the `Calculated` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `effis_month`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `effis_month.gpkg` |
| 8 | window | `Run`, then `Close` | the layer `effis_month` |

Now the area. In the first step we noticed that the numbers in the `AREA_HA` field are stored as text. Text cannot be added up. We make a new field in which the same area is recorded as a number: the function `to_real` turns the text `1175.462` into the number 1,175.462.

The name of the new field is `ha_effis`, not `area_ha`. In the GeoPackage format, capital and small letters in field names are not distinguished. The field `area_ha` would coincide with the existing `AREA_HA`, and the tool would be unable to create it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Field calculator` with a double-click | the `Field calculator` window |
| 2 | the `Input layer` list | choose `effis_month` | |
| 3 | the `Field name` field | type `ha_effis` | the area of the fire as a number |
| 4 | the `Result field type` list | choose `Decimal (double)` | |
| 5 | the fields `Result field length` and `Result field precision` | leave `0` | |
| 6 | the `Formula` field | type `to_real("AREA_HA")` | |
| 7 | the `Calculated` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `effis_month_ha`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `effis_month_ha.gpkg` |
| 8 | window | `Run`, then `Close` | the layer `effis_month_ha` |

And the summary table by month.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` panel | open `Statistics by categories` with a double-click | the tool window |
| 2 | the `Input layer` list | choose `effis_month_ha` | |
| 3 | the `Field to calculate statistics on` list | choose `ha_effis` | we add up the area of the fires |
| 4 | the `Field(s) with categories` line, the `…` button on the right | tick only `month` → `OK` | groups by month |
| 5 | the `Statistics by category` line, the `…` button on the right | `Save to File…` → folder `bustantigo/work/`, name `stat_month`, type `GPKG files (*.gpkg)` → `Save` | the line shows the path to the file `stat_month.gpkg` |
| 6 | window | `Run`, then `Close` | the table `stat_month` |
| 7 | `Layers` panel | right-click the table `stat_month` → `Open Attribute Table` | seven rows |

The table has seven rows: the months 1, 2, 3, 4, 5, 10 and 11. The other five months are absent from it altogether, because there was not a single fire in them. We have entered them as zeros so that the whole year can be seen.

![Figure 20. The stat_month table: seven rows, months 1, 2, 3, 4, 5, 10, 11; the columns count and sum.](../../images/ch08-01-stat-month.jpg)

*Figure 20. The table `stat_month`: seven rows. The columns we need are `month`, `count` and `sum`. Screenshot by the author, QGIS.*

| Month | Fires (`count`) | Area of the outlines, ha (`sum`) |
|---|---|---|
| January | 9 | 524.2 |
| February | 6 | 666.2 |
| March | 10 | 4,326.1 |
| April | 9 | 981.9 |
| May | 3 | 10.4 |
| June | 0 | 0 |
| July | 0 | 0 |
| August | 0 | 0 |
| September | 0 | 0 |
| October | 6 | 739.5 |
| November | 2 | 25.8 |
| December | 0 | 0 |
| total | 45 | 7,274.1 |

![Figure 21. Two bar charts by month: the number of fires and the area of the outlines; there are no bars from June to September; the tallest area bar is March, 4326 ha.](../../images/ch08-01-months.svg)

*Figure 21. The months of the fires from the 45 EFFIS outlines of 2017–2024 that touch the study square. Above, the number of fires; below, the area of the whole outlines. Built from the table `stat_month`. Source: EFFIS, © European Union.*

The summary table adds eight years together. To see each fire separately, we open the attribute table of the `effis_month_ha` layer and plot all 45 rows on one figure: horizontally the day of the year from the `FIREDATE` field, vertically the year, and the size of the circle the area from the `ha_effis` field.

![Figure 22. Each fire as a circle: months horizontally, years from 2017 to 2026 vertically; all the circles lie between January and May and in October–November; the largest circle is 29 March 2023; the band from June to September is empty; the fire of 6 April 2026 is shown as a blue ring.](../../images/ch08-01-fires-by-date.svg)

*Figure 22. All 45 fires by date: year and day of the year. The area of a circle is proportional to the area of the outline. The blue ring is the 2026 fire, shown for comparison and not included in the 45. Built from the table of the `effis_month_ha` layer. Source: EFFIS, © European Union.*

The figure shows what the summary table does not. Fires come in groups: 2 and 4 January 2022 – eight outlines in three days; 29 March 2023 – five outlines in one day, among them the two largest of the whole series, 2,361.8 and 1,175.5 ha. On such days it burns in many places at once.

**Check.** We add up the "Fires" column: 9 + 6 + 10 + 9 + 3 + 6 + 2 = 45. This is the number of features in the `effis_square` layer: no fire has been lost or counted twice.

The `effis_fires` layer holds outlines for 2016–2025, but only outlines of 2017–2024 fell within the square. This is not an error: in 2016 the EFFIS file has no outlines in the two municipalities, and the fires of 2025 did not touch the square. This agrees with the calendar: it has not a single hectare for 2025.

**What we saw and what it means.**

1. **The slope does not burn in summer.** From June to September there is not a single outline in eight years. In most of Spain it is precisely these months that account for the bulk of the fires.
2. **Fire comes from January to April.** These four months account for 9 + 6 + 10 + 9 = 34 fires out of 45 and 524.2 + 666.2 + 4,326.1 + 981.9 = 6,498.4 ha out of 7,274.1 ha, that is, 89% of the area. March and April alone account for 19 fires and 5,308.0 ha, 73%.
3. **There is a second, smaller wave in October and November:** 8 fires and 765.3 ha.
4. **The 2026 fire began on 6 April** and fits the same pattern.

### Step 8. We record the result in the log and save the project

**What we do and why.** The numbers of the lesson will go into the answers to the questions of the study, so we record in the log how they were obtained.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | text editor | open the file `bustantigo/log.txt` and add the block below at the end; replace `<date>` with today's date | the entry for the lesson in the log |
| 2 | QGIS, menu `Project` | `Save` | the project is saved with all the new layers |

```
## Fire calendar of the slope — <date>
- Intersection of fires_1985_2026 with land_10km_one (field year kept): work/fires_on_land.gpkg, 350 features
- Dissolve by year: work/fire_calendar.gpkg, 41 features (no fire in 2025); ha = round(area / 10000, 1): work/fire_calendar_ha.gpkg
- sum of all years 9241.7 ha on 5670.9 ha of study land; largest years: 2017 1597.2, 2023 759.1, 2026 691.3, 1995 679.6, 2012 581.4, 1989 563.3, 2020 466.7, 1997 411.9, 1985 407.3
- by period, ha: 1985-1994 1573.6; 1995-2004 1885.3; 2005-2014 1545.6; 2015-2026 4237.2
- burnt_land_10km with piece_ha = area / 10000 (work/burnt_ha.gpkg) and gap_last = last_year minus the year before it (work/burnt_gap.gpkg)
- Statistics by categories, sum of piece_ha: work/stat_n_fires.gpkg, work/stat_last_year.gpkg, work/stat_gap.gpkg
- by number of fires, ha: 1: 1617.1; 2: 1562.3; 3: 852.2; 4: 375.5; 5: 86.5; 6: 1.5; sum 4495.1; area x number of fires 9241.8
- by last year, ha: 2017-2026 3417.4; 2005-2016 528.6; 1985-2004 548.8
- gap before the last fire, ha: 1-5 years 285.3; 6-8 years 318.9; 9-12 years 787.7; 13-20 years 597.2; 21 years or more 888.7; sum 2877.8; median by area 13 years; largest single value 9 years, 412.3 ha
- gap 9 years and last year 2026: work/gap9_2026.gpkg, 82 pieces, 366.0 ha (burnt in 2017 and again in 2026)
- check at 688474, 4801954: fire_years 2017,2026, gap_last 9
- EFFIS outlines that intersect square_10km: work/effis_square.gpkg, 45 of 210 (years 2017-2024); month = to_int(substr(FIREDATE, 6, 2)); ha_effis = to_real(AREA_HA): work/effis_month_ha.gpkg; work/stat_month.gpkg
- fires / ha of the whole outlines by month: Jan 9 / 524.2; Feb 6 / 666.2; Mar 10 / 4326.1; Apr 9 / 981.9; May 3 / 10.4; Jun-Sep 0; Oct 6 / 739.5; Nov 2 / 25.8; Dec 0; sum 45 / 7274.1
```

## What we got and what it means

The two main numbers of the lesson are easily taken for a contradiction: the slope burns almost every year, yet fire returns after a decade. There is no contradiction. The first number describes the slope as a whole: every year there is a fire somewhere on it. The second describes a single place: fire reaches it again only after years. The slope is large, and each time fire passes over a different part of it.

The main numbers of the lesson on one sheet:

![Figure 23. Eight cards with numbers: a fire in 41 years out of 42; 220 ha a year on average; nine years gave 66.6% of the area; 79.3% of the land burnt at least once; 76.0% of the burnt land last burnt in 2017–2026; median interval 13 years; most frequent interval 9 years; 89% of the area burns from January to April.](../../images/ch08-01-summary.svg)

*Figure 23. The fire calendar of the slope in eight numbers. Sources: ESFire30 v3, CC BY 4.0, and our map of the 2026 fire – years and intervals; EFFIS outlines of 2017–2024 – months.*

The same findings as a table, with the layer from which each number is taken.

| Question | Answer | Source |
|---|---|---|
| How often does the slope as a whole burn? | somewhere on the study land there was a fire in 41 years out of 42 | `fire_calendar_ha` |
| How much burns in a year? | 220 ha on average; 353 ha in 2015–2026 | `fire_calendar_ha` |
| Evenly? | no: nine years gave 66.6% of the whole area; the single year 2017, 1,597.2 ha | `fire_calendar_ha` |
| What part of the land has burnt? | 79.3% at least once; 50.7% twice or more | `stat_n_fires` |
| How long ago did the land burn? | 76.0% of the burnt land last burnt in 2017 or later | `stat_last_year` |
| After how many years does fire return to the same place? | for half of the land that burnt twice or more, within 13 years; for a fifth, within 8 years | `stat_gap` |
| Which interval is the most frequent? | 9 years: 412.3 ha, of which 366.0 ha are the fires of 2017 and 2026 | `stat_gap`, `gap9_2026` |
| In which months? | January to April – 89% of the area; in summer – not a single fire | `stat_month` |

### Four conclusions of the lesson

**Conclusion 1. The slope burns at the end of winter and in spring, not in summer.**

| | |
|---|---|
| What we see | From January to April, 34 fires out of 45 and 89% of the area. From June to September, not a single fire in eight years. |
| What it means | This time of year corresponds to pasture burning: fire comes when last year's vegetation is dry and the new grass has not yet grown. The slope does not burn from summer drought. This agrees with what is known about northern Spain [2, 3] and with the starting premise of the study. |
| What we do not know | The cause of each individual fire. Our data show the time, not the person. |

**Conclusion 2. Fire returns to the same place after roughly a decade.**

| | |
|---|---|
| What we see | The most frequent interval between two fires at one place is 9 years. The median is 13 years. A fifth of the land that burnt twice or more burnt again within 8 years. |
| What it means | Fire can return only where there is again something to burn. Hence a hypothesis: **the fuel vegetation on this slope recovers in roughly 9–13 years, and on a fifth of the land in 8 years or less.** |
| How we will check it | By measurement from the laser survey. If the hypothesis is correct, the land that burnt in 2017 should have noticeably more shrub in 2024 than in 2020–21. |

**Conclusion 3. The 2026 fire is a repeat fire.**

| | |
|---|---|
| What we see | Of the 691.3 ha of this fire on the study land, 366.0 ha burnt in 2017, nine years earlier. Only 55.1 ha, that is, 8%, burnt for the first time since 1985. |
| What it means | The fire with which this book began is not a chance event but one more turn of the same cycle: fire, years without fire, fire again. |

**Conclusion 4. We have land with different numbers of years since fire.**

To measure how vegetation returns, we need places for which we know how many years have passed since the fire. The calendar shows that four fires provide plenty of land for this. The table gives the area that last burnt in each year and the position of each laser survey relative to the fire.

| Year of the last fire | Area, ha | Second survey, November 2020 – July 2021 | Third survey, from May 2024 |
|---|---|---|---|
| 2017 | 1,079.8 | 3–4 years after the fire | 7 years after the fire |
| 2020 | 382.7 | in the year of the fire or a year after it | 4 years after the fire |
| 2022 | 259.9 | before the fire | 2 years after the fire |
| 2023 | 757.3 | before the fire | a year after the fire |

The numbers of years for the third survey are counted from 2024. The flight day has been established exactly for one sheet, 22 July 2024; the flight days of the other sheets are entered in the data register before we calculate the number of years since the fire for the answers.

The most valuable row is the first. The land that burnt in 2017 was surveyed by laser twice after the fire: after 3–4 years and after 7 years. On it the return of vegetation can be seen at one and the same place. The two bottom rows give a different comparison: the same place before the fire and after it. We shall use these four years when we measure the return of shrub.

**Limitations.**

- The ESFire30 history is incomplete: in the comparison it covered 73.5% of the area of the EFFIS outlines of the same year. The real area by year is not smaller than ours; the real intervals are not longer.
- The increase in area in 2015–2026 may be partly due to better data for recent years.
- The series begins in 1985; land that burnt before then is counted as not burnt.
- One interval per place is taken into account: between the last fire and the one before it.
- The months are known only for 2017–2024 and only for fires mapped by EFFIS; the area in the table of months is the area of the whole outlines, including the parts outside the square.
- The interval between fires bounds the recovery time from above but does not measure it: a place may have been ready to burn before it was set alight.

## Three questions

1. Why are the tables built from sums of areas and not from numbers of pieces?

   :::{dropdown} Answer
   The pieces are of very different sizes. In the table `stat_n_fires` there are 332 pieces with one fire and 645 with two, almost twice as many; by area, however, these groups are almost equal, 1,617.1 and 1,562.3 ha. A conclusion based on the number of pieces would be wrong.
   :::

2. Over 42 years 9,241.7 ha burnt, while the study land occupies 5,670.9 ha. Is there not a mistake here?

   :::{dropdown} Answer
   No. A place that burnt three times enters the sum by year three times. Check: the areas by number of fires, multiplied by that number, give 9,241.8 ha.
   :::

3. The median interval is 13 years. Does this mean that shrub grows back in 13 years?

   :::{dropdown} Answer
   It does not. The interval shows when the place burnt again, and it may not have burnt as soon as it was ready. Moreover, a fifth of the land burnt again within 8 years or less. The interval gives a hypothesis and an upper bound; the return of shrub itself has to be measured.
   :::

## Why we can trust it

- **Two independent routes give the same sum:** 9,241.7 ha by year and 9,241.8 ha by place.
- **The sum by number of fires agrees with the known area of burnt land:** 4,495.1 ha.
- **The 2026 row has been compared with our fire map:** 691.3 ha of the 703.24 ha fall on the study land.
- **The interval expression has been checked at the point below Bustantigo:** 2026 − 2017 = 9.
- **The number of fires in the table of months equals the number of features in the layer:** 45.
- **What has not been checked.** The completeness of the history for each individual year. The causes of the fires. Whether the EFFIS dates coincide with the day each fire started.

## Worth knowing

The measure we obtained by division has long been used in fire science. If the area of a territory is divided by the average area that burns in a year, the result is the number of years in which fire passes over an area equal to the whole territory. It is called the fire rotation period. For our study land it is 5,670.9 / 220.0 = 25.8 years. The measure describes the territory as a whole and says nothing about a single place: on our slope a fifth of the land has never burnt, and part of it has burnt five times.

## Programmer's tips

- **Count by area, not by features.** After any intersection of layers small slivers appear; a sum of areas is insensitive to them, a number of features is not.
- **One sum by two routes.** If a quantity can be obtained by two different routes, the second route is the cheapest check of the first.
- **The name of a new field is checked without regard to case.** In GeoPackage `area_ha` and `AREA_HA` are one name.
- **Text in a field is not a number.** Before adding up, the field is converted into a number: `to_int`, `to_real`.
- **Numbering from zero.** In a list of three elements the last has the number 2.

## New terms

| Term | Meaning |
|---|---|
| fire regime | how often, at what time of year and over what area a territory burns |
| fire calendar | a table of burnt area by year and month |
| interval between fires (fire return interval) | the number of years between two fires at one place |
| fire rotation period | the number of years in which an area equal to the whole territory burns |
| median by area | the value below which half of the area lies |
| `Statistics by categories` | a tool that divides features into groups by the value of a field and calculates the statistics of another field in each group |

## Possible mistakes

- **The project already has a layer with EFFIS outlines, but it holds zero features.** This is a temporary layer from earlier work: its contents are not saved when the project is closed. We work with the `effis_fires` layer loaded from the file.
- **The `fire_calendar` layer has one feature instead of 41.** `year` was not ticked in the `Dissolve field(s)` field: all the years merged.
- **The `gap_last` column is zero everywhere.** The expression has `"n_fires" - 1` instead of `"n_fires" - 2`: the last year was taken, and the difference is zero.
- **The tool reports that the field could not be created.** The name of the new field coincided with an existing one, regardless of case.
- **The `stat_month` table has one month or empty values.** Different positions were given in the `substr` expression: the month starts at the sixth character and takes up two.
- **The sum of `ha_effis` is zero.** The statistics were calculated on the text field `AREA_HA` instead of `ha_effis`.

## Exercise

Break the 2026 fire down by its past. With the `Extract by expression` tool select the pieces of the `burnt_gap` layer with the expression `"last_year" = 2026` and calculate `Statistics by categories` for them by the `gap_last` field with the sum of `piece_ha`. Which three intervals occupy the most area, which years of the previous fire do they correspond to, and what part of this land burnt in 2026 for the first time since 1985?

:::{dropdown} Answer
9 years – 366.0 ha (previous fire in 2017); 14 years – 120.1 ha (2012); 12 years – 42.5 ha (2014). The row with an empty value, 55.1 ha, is the land that burnt in 2026 for the first time since 1985: 55.1 / 691.3 = 8%. The remaining 92% is a repeat fire.
:::

## What we can do now

- Build a table of area by year from a layer of outlines.
- Calculate the interval between events from a text field holding a list of years.
- Calculate area by category and find the median by area.
- Extract the month from a date recorded as text.
- Check a sum by a second, independent route.

## What we saved

| File | Folder |
|---|---|
| `fires_on_land.gpkg`, `fire_calendar.gpkg`, `fire_calendar_ha.gpkg` – the calendar by year | `bustantigo/work/` |
| `burnt_ha.gpkg`, `burnt_gap.gpkg` – burnt land with area and interval | `bustantigo/work/` |
| `stat_n_fires.gpkg`, `stat_last_year.gpkg`, `stat_gap.gpkg` – tables of area | `bustantigo/work/` |
| `gap9_2026.gpkg` – land that burnt in 2017 and 2026 | `bustantigo/work/` |
| `effis_square.gpkg`, `effis_month.gpkg`, `effis_month_ha.gpkg`, `stat_month.gpkg` – months | `bustantigo/work/` |
| the lesson entry | `bustantigo/log.txt` |

## Sources

1. Background reading: QGIS documentation, the tools `Intersection`, `Dissolve`, `Field calculator`, `Statistics by categories`, `Extract by location`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (accessed 29 December 2026).
2. Carracedo Martín V., García Codron J. C., Rasilla Álvarez D. 2016. Increasing late winter-early spring fire activity in Northern Spain: climate change or human footprint? *Geophysical Research Abstracts* 18: EGU2016-12619 (conference abstract). <https://meetingorganizer.copernicus.org/EGU2016/EGU2016-12619.pdf> – accessed 29 December 2026.
3. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data for 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
4. Ochoa C. et al. ESFire30, version 3. Zenodo. https://doi.org/10.5281/zenodo.20257001 – licence CC BY 4.0.
5. EFFIS – European Forest Fire Information System. Burnt Areas. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
6. Project repository: study plan, `research/analysis-plan.md`, and the results of the fire history check, `research/results/esfire30_check_allande_tineo.csv`.
