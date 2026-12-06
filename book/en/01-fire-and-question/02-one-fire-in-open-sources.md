---
title: "1.2 One fire in open sources"
---

## Where we are

We have the project folder `bustantigo`, a QGIS project in the coordinate reference system EPSG:32629 and a basemap on which our slope is visible. There is not a single piece of data about the fire in the project yet. Today the first data arrive: the burn scar outline from the European system EFFIS and its description. And with them comes the question of the lesson: what does the official "700 hectares" really mean?

## What we will have at the end

The file `work/effis_294223.gpkg` – the outline of the fire of 6 April 2026 in our coordinate reference system. And a table of four rows: which number, who obtained it, how and when. This is the first line of our future answer to the question "how much burnt".

## Why we start with someone else's number

In the prologue we wrote "700 hectares" and cited EFFIS. It sounds like a fact. But every number about a fire comes with three questions, and without the answers it is worth nothing:

- **who** obtained it;
- **how** – from which data and by which method;
- **when** – for which date.

Today we put these three questions to the number 700. Along the way we learn to download open data, read its description, select one feature from a large layer and measure area. These four actions come back in any project with spatial data.

## Step 1. What EFFIS is

EFFIS (European Forest Fire Information System) is the European information system on forest fires. It is run by the Joint Research Centre of the European Commission within the Copernicus programme. Every day the system looks for new burn scars in satellite images of Europe, the Middle East and North Africa and draws their outlines [1].

EFFIS describes itself how it does this. First the program finds a burn scar automatically, without training: by thresholds in the image bands and by auxiliary data – the CORINE land cover map, MODIS and VIIRS active fire points, news reports of fires. Then a person checks it by eye and corrects the outline using MODIS and Sentinel-2 images [1]. MODIS is an instrument on two American satellites; it images every day, but with a 250 m pixel. Sentinel-2 are European satellites with a 20 m pixel; EFFIS has used them since 2018 to find small fires and refine the outlines drawn from MODIS [1].

We note three caveats straight away, which EFFIS writes about its own data [1]:

1. Unburnt and burnt patches smaller than an image pixel do not get onto the map. Inside an outline there may be green islands that EFFIS does not cut out.
2. The start date and the date of the last update may not match the date when the fire started and the date when it was put out.
3. EFFIS advises caution when comparing its numbers with numbers obtained by another method.

Each of these caveats will be useful to us today.

## Step 2. We download the burnt areas database

**Data**

- EFFIS page "Data and services": <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> [2]
- The file `effis_layer.zip` – the burnt areas database in shapefile format, updated daily [2]. Our copy of 2 December 2026 holds fires from 2016 to 2026.
- Licence: CC BY 4.0, that is, the data may be used with credit to the source and with changes marked [3].

1. We open the "Data and services" page and find the link to the shapefile in the section on burnt areas. The direct address of the file: <https://forest-fire.emergency.copernicus.eu/downloads/data.request.form/effis_layer.zip>
2. The file is large: on 2 December 2026 ours was 263 MB (262,684,120 bytes), and 524 MB unpacked.
3. In the folder `bustantigo/data/` we create the folder `effis_2026-12-02` – with the download date in its name. We put the downloaded archive there and unpack it in the same place: a double click on the archive in Finder. Windows: right-click the archive → `Extract All…`. Linux: right-click → `Extract Here`.

Why the date in the folder name. The database is updated every day: tomorrow a new fire may appear in it, or the outline of an old one may change. If in a month you get a different number, first check which day your copy is from.

**Check.** The folder `effis_2026-12-02/effis_layer/` contains six files: `modis.ba.poly` with the extensions `.shp`, `.shx`, `.dbf`, `.prj`, `.cpg`, and `readme.txt`.

![The unpacked EFFIS database in the folder effis_2026-12-02: the five files of the layer modis.ba.poly and readme.txt](../../images/ch01-02-effis-folder.jpg)

## Step 3. We read the description

We open `readme.txt` in any text editor. This is the description of the data: who made them, how, and with what limitations. Reading it before opening the data themselves is a habit that will one day save you a week.

What matters most for us in it:

- source: the EFFIS database, © European Union;
- burn scars are found from MODIS images with a 250 m pixel; fires from about 30 hectares upwards are mapped, although the database also has smaller ones;
- for each burn scar the share falling on different land cover types is calculated from the CORINE Land Cover map;
- the same caveats as on the website: small islands inside a burn scar are not cut out, dates may not match the real ones, comparison with other data needs caution.

## Step 4. We open the database in QGIS

1. We open our project `bustantigo.qgz`.
2. Menu `Layer` → `Add Layer` → `Add Vector Layer…`
3. In the `Source` field we click `…` and choose the file `modis.ba.poly.shp`. We click `Add`, then `Close`.

The layer is called `modis.ba.poly`. These are all the burn scars in the database, from Portugal to Turkey: our copy has 109,555 of them, 9,541 of them in Spain. Wait a few seconds – QGIS draws them all.

Note that QGIS did not ask which coordinate reference system the layer is in. It read it from the `.prj` file: WGS 84, coordinates in degrees. The project stayed in EPSG:32629, and QGIS recalculates the outlines on the fly so that they lie on the basemap.

**Check.** An outline has appeared over the basemap on our slope. If it is not visible, right-click the layer → `Zoom to Layer(s)`, then go back to the slope as in lesson 1.1: type `688473,4801954` in the `Coordinate` field at the bottom and press Enter.

## Step 5. We find our fire

The database holds a hundred thousand features, and we need one. We find it by its number.

1. In the `Layers` panel we select the layer `modis.ba.poly`.
2. Menu `Edit` → `Select` → `Select Features by Expression…`
3. In the left field we write:

```
"id" = '294223'
```

4. We click `Select Features`, then `Close`.

![The Select by Expression window with the expression "id" = '294223'](../../images/ch01-02-select-by-expression.jpg)

We take the expression apart, because this is how everything is written in QGIS:

- `"id"` in **double** quotes – the name of a field, that is, a column of the table;
- `=` – "equals";
- `'294223'` in **single** quotes – a value, text.

Why is the number in quotes, as text? Because in this database all fields are stored as text, even the number and the area. Check for yourself: right-click the layer → `Properties…` → `Fields` tab. In the `Type` column every field says `String`. If a field is of text type, the value we compare it with is also written as text.

**Check.** Our outline on the map has turned yellow: it is selected. At the bottom of the QGIS window it says that 1 feature is selected.

![Burn scar 294223 selected in yellow among other outlines of the EFFIS database; only part of it is visible: the rest is hidden by the outlines of past fires, above all the large outline of the fire of 20 April 2017 in the south-west. Outlines © European Union, EFFIS; basemap © OpenStreetMap contributors.](../../images/ch01-02-selected-294223.jpg)

Look at the map more closely: the yellow is only part of our burn scar. Outlines in the EFFIS database overlap, and QGIS draws them in the order in which they are stored in the file. Our outline is stored before its neighbours, so they are drawn on top and hide it. The large dark green outline in the south-west is the fire of 20 April 2017: it hides about 311 ha, almost half of our burn scar. We will see our whole outline in step 6, when we save it as a separate file. For now, let us remember the main thing: this part of the slope also burnt in 2017. We come back to the history of the slope in lesson 1.5.

## Step 6. We save it as a separate file

Keeping a hundred thousand burn scars in the project for the sake of one is inconvenient: every move of the map will be slow. We save our outline to its own file and at the same time transform it into the project's coordinate reference system.

1. Right-click the layer `modis.ba.poly` → `Export` → `Save Selected Features As…`
2. `Format`: `GeoPackage`.
3. `File name`: we click `…`, choose the folder `bustantigo/work/`, name `effis_294223`.
4. `Layer name`: `effis_294223`.
5. `CRS`: we click the CRS selector icon and find `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. We check that `Save only selected features` is ticked.
7. `OK`.

![The Save Vector Layer As window: GeoPackage, the work folder, EPSG:32629, Save only selected features ticked](../../images/ch01-02-save-selected.jpg)

The layer `effis_294223` has appeared in the project. The large layer `modis.ba.poly` can now be removed from the project: right-click → `Remove Layer…`. The file itself stays on disk, in `data/`: we did not change it and we do not delete it.

GeoPackage is one file that holds the geometry, the table and the coordinate reference system. The shapefile we downloaded is five files that work only together: lose the `.prj` and the program will not know which coordinates the outline is in. So we keep our results in GeoPackage. It is an open OGC standard [4].

**Check.** Right-click the layer `effis_294223` → `Properties…` → `Information` tab. The `Coordinate Reference System (CRS)` section should say `EPSG:32629 - WGS 84 / UTM zone 29N`, and the `Feature count` line `1`. The `Geometry type` line says `Polygon (MultiPolygon)`: a "multipolygon" is a type that can store several separate parts; our fire has one part.

## Step 7. We read the record

Right-click the layer `effis_294223` → `Open Attribute Table`. One row: nineteen columns from EFFIS and a first column `fid`, added by GeoPackage itself – simply the sequence number of the feature in the file. Here is what the EFFIS columns hold and how to read them:

| Field | Value | What it is |
|---|---|---|
| `id` | 294223 | the burn scar number in the EFFIS database |
| `FIREDATE` | 2026-04-06 01:30:00 | start of the fire according to EFFIS |
| `FINALDATE` | 2026-04-07 04:04:00 | end of the fire according to EFFIS |
| `LASTUPDATE` | 2026-04-09 10:03:40 | when the outline was last changed |
| `PROVINCE` | Asturias | province |
| `COMMUNE` | Allande | municipality |
| `AREA_HA` | 700 | area in hectares, as a whole number |
| `BROADLEA` | 1.13… | share of broadleaved forest, % |
| `OTHERNATLC` | 98.865… | share of "other natural land", % |

The other land cover share fields (coniferous forest, mixed forest, agricultural land and others) are zero.

Three observations.

**Dates.** According to EFFIS the fire lasted a little over a day. But EFFIS itself warns that these dates may not match the real start and end. They are the dates when the system saw the fire and when it stopped seeing it, not when it was lit and when it was put out.

**Municipality.** The field holds only Allande, although the fire burnt on the boundary with Tineo. The field stores one name, and from the record we cannot tell which part of the outline lies in which municipality. We calculate that ourselves in lesson 1.3.

**Area.** 700 is a whole number. So the real area of the outline is somewhere between 699.5 and 700.5 ha, and EFFIS says nothing more precise. This is what we will check.

## Step 8. We measure the area in two ways

First, one setting. Menu `Project` → `Properties…` → `General` tab → `Measurements` section:

- `Ellipsoid`: should be `WGS 84`;
- `Units for distance measurement`: `Kilometers`;
- `Units for area measurement`: `Hectares`.

`OK`.

![Project properties, Measurements section: ellipsoid WGS 84, distances in kilometres, areas in hectares](../../images/ch01-02-measurements.jpg)

Now we switch on the `Identify Features` tool – the button with an arrow and the letter "i" on the top toolbar. We click our outline with it. The `Identify Results` panel opens on the right. In it we expand the `(Derived)` section: these are values that QGIS calculates itself rather than taking them from the table.

The labels in the left column are cut off. Drag the border between the `Feature` and `Value` columns to the right with the mouse, and the full names appear. There are two areas and two perimeters:

- **Area (Ellipsoidal)** – the area on the surface of the WGS 84 ellipsoid, that is, on a model of the real Earth;
- **Area (Cartesian)** – the area on a plane, in the layer's coordinate reference system; for us, in UTM 29N metres.

Here we also see that the outline has one part (`Parts`: 1) and 1,213 vertices (`Vertices`).

![The Identify Results panel for burn scar 294223: the (Derived) section with areas, perimeters and number of vertices. Basemap © OpenStreetMap contributors.](../../images/ch01-02-identify.jpg)

Note that the panel shows "700 ha" and "16 km", with no decimals. It rounds the numbers for display, and both areas look the same. To see how they differ we need the exact values. An expression gives them – more on that below.

**Data**

- outline: `work/effis_294223.gpkg`, one part, 1,213 vertices, no holes;
- ellipsoid: WGS 84; plane: EPSG:32629.

Exact values calculated with expressions (how – below):

| Method | Area | Perimeter |
|---|---|---|
| on the WGS 84 ellipsoid | 700.18 ha | 16.29 km |
| on the UTM 29N plane | 700.23 ha | 16.29 km |

The difference is 0.05 hectares, five hundred square metres. On a slope three by four kilometres, inside one UTM zone, the choice of method hardly matters. But it is not always so: the UTM projection distorts areas more the farther we are from the middle of the zone, and for a large area or an area at the edge of a zone the difference will grow. So the rule is simple: we calculate on the ellipsoid and keep the plane area as a check.

The same numbers can be obtained with an expression – in the same language as in step 5. Menu `Layer` → `Toggle Editing`, then `Open Field Calculator` (the abacus icon on the table toolbar):

```
$area
```

`$area` is the area of the feature on the ellipsoid, in the units we chose in the project settings, that is, in hectares. The `Preview` line at the bottom of the window shows the result straight away: `700.1759…`.

![Field Calculator: the new field area_ell_ha with the expression $area; the Preview line shows 700.1759…](../../images/ch01-02-field-calculator.jpg)

```
area($geometry) / 10000
```

`$geometry` is the geometry of the feature; `area(...)` is its area on the plane, in the units of the layer's coordinate reference system, that is, in square metres; we divide by 10,000 to get hectares.

We create two new fields of type `Decimal number (real)`: `area_ell_ha` with the first expression and `area_utm_ha` with the second. We save: `Toggle Editing` again and `Save`.

## Step 9. What "700" really means

The EFFIS area and ours match. Does that mean that 700 hectares burnt? No: it means only that we measured the **EFFIS outline** correctly. How closely the outline itself matches the real burn scar is another question.

We estimate how sensitive the area is to the edge of the outline. The edge of a burn scar in a Sentinel-2 image is never sharp: a pixel on the boundary is half black, half green. If the outline is moved outward by just one Sentinel-2 pixel, 20 metres, along its whole length, the area grows by roughly

```
band_ha = perimeter_m × shift_m / 10000
```

`perimeter_m` is the perimeter in metres, `shift_m` the shift of the edge in metres. We substitute: `16286 × 20 / 10000 = 32.6` hectares. That is almost 5% of 700.

This is not an EFFIS error but the scale of uncertainty of any outline of this size and shape. And it is a top-down estimate, not the real error: we will measure the real one in part 6 of the book, from a sample of points.

And one more thing that can be seen by eye. Go back to the SWIR figure in the prologue: inside the burn scar there are green islands. But the EFFIS outline has not a single hole – we saw this in step 8. So the 700 hectares include the unburnt islands too. EFFIS says directly that it does not cut out small islands. Our own map in part 5 will take them into account.

## Step 10. We write it down

In `log.txt` we add:

```
## 1.2 One fire in open sources — <today's date>
- EFFIS burnt areas, effis_layer.zip downloaded <date>, data/effis_<date>/
- Fire 294223: work/effis_294223.gpkg, EPSG:32629, 1 polygon, no holes
- 700 ha   | EFFIS | MODIS + Sentinel-2, band thresholds + visual check, whole hectares | record updated 2026-04-09
- 700.18 ha | us   | EFFIS outline, ellipsoid WGS 84 | <today's date>
- 700.23 ha | us   | EFFIS outline, plane UTM 29N    | <today's date>
- Perimeter 16.29 km; one 20 m pixel along the edge = 32.6 ha (about 5 %)
```

In place of `<date>` and `<today's date>` we put our own dates, as in lesson 1.1.

## Worth knowing

Two official texts from the same system disagree on one number. The EFFIS website says that the burn scars the system maps make up about 95% of the whole burnt area of the EU [1]. But the file `readme.txt`, which comes in the same archive, says that burn scars of this size account for 75–80% [5]. Probably one of the texts was written earlier, when small fires were not yet mapped from Sentinel-2; but this is our guess, not what the source says.

The takeaway is simple: even with the most reliable source it is worth reading both descriptions and writing down which one we rely on. This discrepancy does not affect our work: we take one outline from EFFIS, not a share.

## Programmer's tips

- **The description first, then the data.** `readme.txt`, metadata, the description of the fields. Five minutes of reading, and you know what the data cannot do before you have built conclusions on them.
- **The field type decides everything.** In EFFIS even the area is stored as text. Adding the two texts "700" and "86" is not the same as adding two numbers. Before a calculation, look at the field type: `Properties…` → `Fields`. In an expression, text can be turned into a number with the function `to_real("AREA_HA")`.
- **Double quotes for a field, single quotes for a value.** Mix them up and QGIS will look for a field named `294223`, find nothing and not report an error.
- **A large layer is only for selecting.** We selected what we needed, saved it separately and removed the large layer from the project. The map stays fast and the project light.
- **A file's fingerprint.** To prove in a month that you have the same file, write down its checksum. Terminal on macOS: `shasum -a 256 effis_layer.zip`. Windows, PowerShell: `Get-FileHash effis_layer.zip`. Linux: `sha256sum effis_layer.zip`. Your copy will have a different checksum from ours: the database is updated every day.

## New terms

| Term | What it is |
|---|---|
| EFFIS | the European forest fire information system; keeps a database of burn scar outlines |
| MODIS | an instrument on the Terra and Aqua satellites: images every day, 250 m pixel |
| Shapefile | an old vector data format: several files (`.shp`, `.shx`, `.dbf`, `.prj`) that work only together |
| GeoPackage (`.gpkg`) | a modern open format: geometry, table and coordinate reference system in one file |
| Feature | one record of a layer: a geometry and its row in the table |
| Attribute table | the table of the properties of features; one row, one feature |
| Field | a column of the table; every field has a type |
| String | a field type that stores text, even when it looks like a number |
| Expression | a small formula in the QGIS language, for example `"id" = '294223'` |
| Ellipsoidal area | area calculated on a model of the Earth; the most accurate |
| Cartesian area | area calculated in a projection; depends on the projection's distortions |
| Vertex | one of the points that make up the boundary of an outline |

## Possible mistakes

**0 features selected.** Check the quotes: `"id"` double, `'294223'` single. Check that the expression is applied to the layer `modis.ba.poly`, not to the basemap.

**The whole of Europe was saved.** `Save only selected features` was not ticked. Delete the file in `work/` and repeat step 6.

**The area came out tiny, something like 0.0008.** You measured the layer in degrees: the original `modis.ba.poly` is in WGS 84, and its "plane" area is in square degrees – numbers without meaning. Measure the layer `effis_294223`, saved in EPSG:32629.

**The area is in square metres, not hectares.** `Hectares` is not chosen in the project settings (step 8). Or the division by 10,000 is missing from the expression with `area($geometry)`.

**The `(Derived)` section is not visible.** It is collapsed: click the triangle to its left.

**In `Identify Results` both areas are "700 ha".** The panel rounds the numbers for display. This is not an error: the exact values come from `Field Calculator` (step 8).

**Your EFFIS area or update date is different.** You downloaded the database on another day, and EFFIS may have refined the outline. Write down your date and your numbers: that is how it should be.

## Try it on your own data

Find your own fire in the same database. If you know the municipality and the month, the expression will be:

```
"COMMUNE" = 'Tineo' AND "FIREDATE" LIKE '2023-03%'
```

`AND` means both conditions at once; `LIKE '2023-03%'` means the text begins with `2023-03`, and the `%` sign means "anything after that". Put in your own municipality and month. Select your burn scar, save it in your coordinate reference system and compare its EFFIS area with the two QGIS areas.

## Three questions

1. The EFFIS area and ours match to the hectare. Why does this not yet mean that 700 hectares burnt?

   :::{dropdown} Answer
   We measured the outline EFFIS drew and checked only that we made no mistake in the measurement. The outline itself may take in too much or miss part of the burn scar: it has no holes, although green islands are visible inside, and its edge is uncertain by about a pixel. To know how much burnt, we need our own map and a check of it.
   :::

2. Why is the fire number written in single quotes in the expression?

   :::{dropdown} Answer
   In the EFFIS database the `id` field is text (`String`). A value compared with a text field is written as text, in single quotes. Double quotes in QGIS mean the name of a field.
   :::

3. Why does the name of the folder with the database contain the download date?

   :::{dropdown} Answer
   The EFFIS database is updated every day, and outlines may be refined. The date says which version of the database our numbers come from, and explains why another person's numbers a month later may differ.
   :::

## Three exercises

1. The same database has a second burn scar in Allande with the same start time, 6 April 2026 at 01:30 – number 294226. Find it and measure its area on the ellipsoid and its perimeter. Calculate how many hectares a 20 m shift of its edge gives and what share of its area that is. Compare with our fire.

   :::{dropdown} Answer
   We got 85.74 ha on the ellipsoid (EFFIS: 86 ha) and a perimeter of 9.76 km. A 20 m shift of the edge: `9764 × 20 / 10000 = 19.5` ha, that is, about 23% of the area. For our fire it is about 5%. The smaller the burn scar and the more winding its edge, the larger the share of the area taken up by the uncertainty of the edge.
   :::

2. EFFIS supplies the layer `modis.ba.poly` in WGS 84. What is the EPSG code of this system, and why did we not save our outline in it?

   :::{dropdown} Answer
   WGS 84 in degrees is `EPSG:4326`. In it the coordinates are degrees, and the plane area comes out in square degrees, without meaning. We work in `EPSG:32629`, in metres – the same system as the Sentinel-2 images over our slope.
   :::

3. By the rule of lesson 1.1, where does the downloaded `effis_layer.zip` go, and where `effis_294223.gpkg`? Why so?

   :::{dropdown} Answer
   The archive and its unpacked files go to `data/`, unchanged: this is what we downloaded. `effis_294223.gpkg` goes to `work/`: we made it by selecting one feature and reprojecting it. If `work/` is deleted, the file can be obtained again from `data/` by the same steps.
   :::

## What we can do now

- Put three questions to any number – who obtained it, how and when – and write the answers next to the number.
- Read the description of the data before the data themselves and find their limitations in it.
- Select one feature from a large layer with an expression: the field in double quotes, the value in single quotes.
- Save a feature to GeoPackage directly in the project's coordinate reference system.
- Measure area on the ellipsoid and on the plane, and estimate how much it depends on the edge of the outline.

## What we saved

| File | Where |
|---|---|
| `effis_layer.zip` and the unpacked folder `effis_layer/` | `bustantigo/data/effis_<date>/` |
| `effis_294223.gpkg` with the fields `area_ell_ha` and `area_utm_ha` | `bustantigo/work/` |
| the project with the new layer | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. User Manual, 9.1 Expressions. <https://docs.qgis.org/latest/en/docs/user_manual/expressions/expression.html> – accessed 2 December 2026.

1. EFFIS. Rapid Damage Assessment. <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> – accessed 2 December 2026.
2. EFFIS. Data and services. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> – accessed 2 December 2026.
3. EFFIS. Data license. <https://forest-fire.emergency.copernicus.eu/about-effis/data-license> – accessed 2 December 2026.
4. OGC GeoPackage Encoding Standard. <https://www.geopackage.org> – accessed 2 December 2026.
5. EFFIS. `readme.txt` in the archive `effis_layer.zip`, downloaded 2 December 2026.
