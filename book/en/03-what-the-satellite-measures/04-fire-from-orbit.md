---
title: "3.4 Fire from orbit: VIIRS points"
---

> **Research route.** Stage 3 of 8 – what a satellite measures. We know what a satellite measures and how. Today we look at fire from orbit: active fire points. They give the time of the fire and an independent check for the future fire calendar.

## Where we are

Everything we have taken from satellites so far has been reflected sunlight. It shows us the burn scar: a burnt slope reflects little in `NIR` and more in `SWIR`, and stays that way for weeks and years. But we also know something else: every body emits light itself, and the hotter it is, the shorter the wavelength at which it emits most strongly. A forest fire, at 600–1000 K, emits most strongly at 2.9–4.8 µm – we worked this out with Wien's law. So while the slope is burning, it shines in `TIR` itself, and a satellite with the right band can notice it.

About the timing of our fire we have only one line so far: the EFFIS record, start on 6 April 2026 at 01:30, end on 7 April at 04:04. The record does not say where these hours come from, and EFFIS itself warns that its dates may not match the real start and end of a fire. The question of the lesson: when was the fire burning on our slope – and how do we know?

## What we will have at the end

- VIIRS active fire points for the whole of Spain since 2012: `data/firms_<date>/` and one working layer, `work/viirs_spain.gpkg`. From here on in the book: "the VIIRS points".
- `work/viirs_near_294223.gpkg` – the VIIRS points near our burn scar for all years. From here on: "the points near the burn scar".
- `work/viirs_294223.gpkg` – the points of the 2026 fire, sorted by satellite overpass. From here on: "the 2026 fire points".
- A table of overpasses: at what hours the satellites saw fire on the slope.
- A table of years: in which years the satellites saw fire near our burn scar – compared with the fires we know from EFFIS.

## Before we start

- The project `bustantigo/project_qgis/bustantigo.qgz`. In the `Layers` panel, leave the `effis_294223` layer ticked. Untick all the other layers: today they would only get in the way of seeing the points.
- An email address: the links to the files will be sent there.
- A calculator.

## Research

**Why the project needs this.** For two reasons.

The first is the hours of the fire. We will build the burn scar map from two images: before the fire and after it. The "before" image must be taken while the slope was not yet burning. The "after" image, once the fire was out and the smoke had cleared. And between them there must be no other fire on the slope, or the two fires will merge into one on the map. To choose the images without guesswork, we need to know at what hours there was fire on the slope.

The second is the history of the slope. The project specification says that we will build the fire history ourselves from Landsat images, and use the ready-made databases – EFFIS and VIIRS fire points – as a check: have we missed a fire? Today, for the first time, we see what this second source knows about our slope.

**What is known: a burn scar and a fire are two different measurements.**

- A burn scar is a changed surface. The satellite sees it by reflected light, in daytime, until it grows over.
- An active fire is the emission of the flame itself. The satellite sees it only in the minutes when it passes over the fire, but by day and by night alike: a fire does not need the sun.

**What is known: the VIIRS sensor.** VIIRS is carried by the American satellites Suomi NPP, NOAA-20 and NOAA-21 [VI]. For detecting fire it has two bands with a 375 m pixel beneath the satellite [1]:

- I4 – `TIR`, 3.55–3.93 µm;
- I5 – `TIR`, 10.5–12.4 µm.

Wien's law tells us why there are two bands; we will check this on the calculator in the first step. A pixel with fire in it is much "hotter" than its neighbours in band I4, and almost the same as them in band I5. NASA's program compares every pixel with its neighbours in both bands, and that is how it finds pixels with fire [1]. Clouds are removed first: no one looks for fire under a cloud [1].

Each satellite crosses the equator at about 13:30 by day and about 01:30 by night, local time [VI]. The swath VIIRS images in one overpass is about 3000 km wide [1], so the same place also falls into neighbouring overpasses. Towards the edge of the swath the pixel grows: from 375 m beneath the satellite to almost 800 m [1].

The result is distributed by the NASA FIRMS service as points. One point is the centre of one pixel in which fire was found [VI]. Not the place of the fire, but the centre of the pixel.

![One VIIRS point is the centre of a pixel; the fire itself may be anywhere in the pixel](../../images/ch03-04-pixel-and-point.svg)

**The options.**

1. **Trust the EFFIS record.** Two numbers, start and end. But we do not know how they were obtained, and EFFIS itself asks us not to rely on them.
2. **Reports from the emergency services and the press.** They speak of days, not hours, and they are an account, not a measurement.
3. **Active fire points.** This is a measurement: every point carries the time of the satellite overpass, to the minute. There are two sensors: MODIS, with a 1 km pixel, since 2000, and VIIRS, with a 375 m pixel, since 2012 [2].

**Our choice and why.** VIIRS points. The VIIRS pixel is almost three times smaller than the MODIS one, and it finds small fires better, especially at night [VI] – and our question is precisely about pasture burning, which can be small. We take two satellites: Suomi NPP, because its record is the longest, from 20 January 2012, and NOAA-20, from 1 April 2018 [2]. The third, NOAA-21, has been operating since 2023 [2]; we do not take it, and this is a limit of today's result – we will name it in the conclusions.

We order the whole of Spain for all years at once. For the hours of the 2026 fire, one week would have been enough. But we will need the same file when we check the fire history for the two concejos, and then we will not have to order it again.

**What could mislead us, and how we will notice.**

- **A point is not the place of the fire.** The fire lies somewhere in the pixel, and the point is at its centre. If something burns right at the edge of the burn scar, the centre of the pixel may fall outside the outline. So we look for points not only inside the outline but also near it, up to 375 m. This is a choice, not a law: in the exercises we will check whether the answer changes if we take 1000 m.
- **No point does not mean there was no fire.** The satellite looks for a few minutes a day. No one looks for fire under a cloud. A weak fire in daytime is hard to tell from ground heated by the sun. And the file records only detections: when the satellite passed over and saw nothing, there is no row. So we say "the satellites saw fire at such and such hours", not "the fire burned only at these hours".
- **The time in the file is UTC** [VI], Coordinated Universal Time, not Spanish time. Check: we convert every overpass to local time.
- **Distance in degrees.** The points arrive in degrees, and 375 is metres. Check: before selecting, we transform the points into the project's coordinate reference system, in metres.
- **The service itself gives a warning.** In the data documentation FIRMS writes that the data are provided "as is" and that users bear all responsibility for their use [3]. For us the points are witnesses of time and place, which we compare with outlines and images, not a map of the fire.

## How to do it

### Step 1. On paper: why there are two bands

**Why.** Before ordering the data, we work out why fire is detected in exactly these two bands. Then the fields of the file will be easier to read.

**Data**

- Wien's law: the wavelength at which a body emits most strongly ≈ 2898 / T µm, where T is the temperature in kelvins. So the reverse also holds: T ≈ 2898 / wavelength.
- Band I4: 3.55–3.93 µm. Band I5: 10.5–12.4 µm [1].

1. A body at what temperature emits most strongly at the edges of band I4? On the calculator: 2898 / 3.93 = 737 K and 2898 / 3.55 = 816 K.
2. We recall the ground of the slope: at 15 °C, that is 288 K, it emits most strongly at about 2898 / 288 = 10.06 µm.

**Check.** 737–816 K is in the middle of the range of a forest fire, 600–1000 K. Band I4 is placed where fire emits most strongly. And band I5 sits next to 10 µm, where ordinary ground emits most strongly. So a fire gives itself away in I4 and hardly changes I5: if a pixel is equally "hot" in both bands, it is just warm ground; if only in I4, something in it is burning.

### Step 2. We order the points from FIRMS

**Why.** To get our own copy of the measurements. FIRMS does not hand out points older than seven days as a ready file: we write a request, the service prepares an archive and sends an email with a link [2].

**Data**

- NASA FIRMS, Archive Download: <https://firms.modaps.eosdis.nasa.gov/download/> [2].
- Sources: `VIIRS S-NPP 375m` (from 20 January 2012) and `VIIRS NOAA-20 375m` (from 1 April 2018) [2].
- Terms: NASA distributes these data openly and freely; when we use them, we name the source – NASA FIRMS [3]. In figure captions we write just "Data: NASA FIRMS"; the full acknowledgement the service asks for is: "We acknowledge the use of data and/or imagery from NASA's Fire Information for Resource Management System (FIRMS) (https://earthdata.nasa.gov/firms), part of NASA's Land, Atmosphere Near real-time Capability for Earth observations (LANCE) (https://earthdata.nasa.gov/lance) and NASA's Earth Science Data and Information System (ESDIS)."

1. We open the page and sign in the way it offers: with an Earthdata account or with a code the service sends by email [2].
2. We create a request: area – the whole of Spain; source – `VIIRS S-NPP 375m`; dates – from the first available to the last; format – shapefile.
3. We create a second, identical request for the source `VIIRS NOAA-20 375m`.
4. We wait for the emails. The link does not come at once, but when the service has processed the request. From each link we download an archive; there are two: `DL_FIRE_SV-C2_<number>.zip` and `DL_FIRE_J1V-C2_<number>.zip`. `SV` in the name is Suomi NPP, `J1V` is NOAA-20, and `<number>` is the number of our request [3].
5. In the folder `bustantigo/data/` we create a folder `firms_<date>` with the download date, for example `firms_2026-11-06`. We move both archives there and unzip them in the same place: on macOS, double-click the archive in Finder. Windows: right-click the archive → `Extract All…`. Linux: right-click → `Extract Here`.

**Check.** The folder `data/firms_<date>/` holds two folders: `DL_FIRE_SV-C2_<number>` and `DL_FIRE_J1V-C2_<number>`. Each contains a file `Readme.txt` and two layers in shapefile format, `fire_archive_…` and `fire_nrt_…`, each with the files `.shp`, `.shx`, `.dbf`, `.prj`, `.cpg`.

Why two layers. `fire_nrt` is fresh data, near real-time: it is produced within hours of the overpass. `fire_archive` holds the same measurements, processed again without the rush; after a few months they replace the fresh ones [2, 3]. April 2026 is long since in the archive, so we work only with the `fire_archive_…` layers.

`Readme.txt` is the data documentation. It holds one line with an address: `https://firms.modaps.eosdis.nasa.gov/download/Readme.txt`. Since December 2026 there has been no page at this address, but its version of 30 May 2024 is kept in the Web Archive: <https://web.archive.org/web/20240530124249/https://firms.modaps.eosdis.nasa.gov/download/Readme.txt>. It is older than our files: it still says there are no archive data for NOAA-20, while now there are – we have downloaded them. We open this copy in the browser and read: what the files are called, how `fire_nrt` differs from `fire_archive`, which coordinate reference system the points are in (WGS 84, degrees), and the service's disclaimer: the data are provided "as is" [3].

### Step 3. We open the points and read the table

**Why.** To see what is recorded about each point before we select anything.

1. We open the project `bustantigo.qgz`.
2. Menu `Layer` → `Add Layer` → `Add Vector Layer…`
3. In the `Source` box we click `…`, open the folder `data/firms_<date>/DL_FIRE_SV-C2_<number>/` and choose the file `fire_archive_SV-C2_<number>.shp`. We click `Add`.
4. We keep the window open. In the `Source` box we click `…` again, open the folder `data/firms_<date>/DL_FIRE_J1V-C2_<number>/` and choose the file `fire_archive_J1V-C2_<number>.shp`. We click `Add`, then `Close`.
5. Right-click the layer `fire_archive_SV-C2_<number>` → `Show Feature Count`. Right-click the layer `fire_archive_J1V-C2_<number>` → `Show Feature Count`.

The map is covered in points: these are all the pixels in which the two satellites found fire in Spain over fourteen years. Our Suomi NPP layer has 236,881 points, from 20 January 2012 to 30 June 2026; the NOAA-20 layer has 152,341, from 1 April 2018 to 31 July 2026. You will have more points: the archive keeps growing.

Now the table. Right-click the layer `fire_archive_SV-C2_<number>` → `Open Attribute Table`. One row is one point. Here are the fields we need and how to read them [VI]:

| Field | What it holds |
|---|---|
| `LATITUDE`, `LONGITUDE` | the centre of the pixel with fire, in degrees |
| `ACQ_DATE` | the date of the overpass |
| `ACQ_TIME` | the time of the overpass in UTC, as four digits: `0129` is 01:29 |
| `SATELLITE` | the satellite: `SNPP` is Suomi NPP, `N20` is NOAA-20 |
| `SCAN`, `TRACK` | the true size of the pixel across and along the flight path, in kilometres |
| `BRIGHTNESS` | the brightness temperature of the pixel in band I4, in kelvins |
| `BRIGHT_T31` | the brightness temperature of the same pixel in band I5, in kelvins |
| `FRP` | the power the fire in the pixel emits, in megawatts (MW) |
| `CONFIDENCE` | confidence: `l` low, `n` nominal, `h` high |
| `DAYNIGHT` | `D` a daytime overpass, `N` a night-time one |
| `TYPE` | what kind of heat source it is: `0` – most likely burning vegetation |

**Brightness temperature** is the emission converted into degrees: the temperature a surface would need to have to emit as much as the band measured. It is the temperature not of the flame but of the whole pixel: in a 375 × 375 m square the fire may take up a few metres, and the rest is ordinary ground. The names `BRIGHTNESS` and `BRIGHT_T31` in our file do not say which band they are; we learned that they are I4 and I5 from NASA's description of the fields [VI], and we will see it in the numbers themselves when we reach the points of our fire.

We look at the field types: we close the table, right-click the layer `fire_archive_SV-C2_<number>` → `Properties…` → the `Fields` tab. In the `Type` column, `ACQ_DATE` shows `Date` – a real date, not text as in the EFFIS database. With a real date QGIS can calculate: take the year or the month from it. But `ACQ_TIME` shows `String`: the time is stored as text. We close the window.

**Check.** The feature count is switched on for both layers; ours show `[236881]` and `[152341]`. The table has the fields `ACQ_DATE`, `ACQ_TIME` and `SATELLITE`. The layers' coordinate reference system is `EPSG:4326`: right-click the layer → `Properties…` → the `Information` tab.

### Step 4. One layer in metres

**Why.** We need the distance from the points to the burn scar outline in metres, but the points are in degrees. Until now this difference has not bothered us: QGIS lined the layers up on the map by itself. But the tool we will use to select points by distance measures in the units of the point layer. For a layer in degrees, the number 375 would mean 375 degrees – more than the whole Earth. So first we gather both satellites into one layer and transform it into the project's system at the same time.

**Data**

- The layers `fire_archive_SV-C2_<number>` and `fire_archive_J1V-C2_<number>`, both in `EPSG:4326`.

1. Menu `Processing` → `Toolbox`. Keyboard: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search box at the top of the `Processing Toolbox` panel we type `merge`. In the `Vector general` group we double-click `Merge vector layers`.
3. `Input layers`: we click `…`, tick the layers `fire_archive_SV-C2_<number>` and `fire_archive_J1V-C2_<number>`, and only those. `OK`.
4. `Destination CRS`: we click the CRS selector icon to the right of the box and find `EPSG:32629 - WGS 84 / UTM zone 29N`. When we gathered the last-fire classes, we left this box alone: all the layers were already in metres. Today it does the main job.
5. `Merged`: we click `…` → `Save to File…`, folder `bustantigo/work/`, name `viirs_spain.gpkg` → `Save`.
6. `Run`. There are almost four hundred thousand points, so the calculation takes longer than usual: a minute or two. When the completion message appears at the bottom of the window, `Close`.

A layer `viirs_spain` has appeared in the project. We no longer need the two source layers: right-click `fire_archive_SV-C2_<number>` → `Remove Layer…`; the same for `fire_archive_J1V-C2_<number>`. The files stay in `data/`, untouched.

**Check.** Right-click the layer `viirs_spain` → `Show Feature Count`. Ours shows `[389222]`: 236,881 + 152,341 = 389,222, not a single point lost. Yours shows the sum of your two counts. Right-click the layer → `Properties…` → the `Information` tab: under `Coordinate Reference System (CRS)` it says `EPSG:32629`. At the end of the layer's table there are two new fields: `layer`, the name of the layer the point came from, and `path`, the path to its file. The tool added them itself, as it did last time.

### Step 5. The points near our burn scar

**Why.** Out of four hundred thousand points, to keep those that may belong to our slope: inside the burn scar outline and no more than 375 m from it.

We already know how to select features by location: that is how we found the EFFIS burn scars that intersect our outline. Today the condition is different – not "intersects" but "lies no further than a given distance". There is a neighbouring tool for this, `Select within distance` [4].

**Data**

- The layer `viirs_spain`, `EPSG:32629`; the outline `effis_294223`, `EPSG:32629`.
- Distance: 375 m, the size of a VIIRS pixel beneath the satellite.

1. In the `Processing Toolbox` search box we type `within distance`. In the `Vector selection` group we double-click `Select within distance`.
2. `Select features from`: `viirs_spain` – the layer we select from.
3. `By comparing to the features from`: `effis_294223` – what we measure the distance from.
4. `Where the features are within`: `375`. The units are to the right of the number; they should be `meters`.
5. `Modify current selection by`: `creating new selection`.
6. `Run`, then `Close`.

![The Select within distance window: from the layer viirs_spain we select the points no further than 375 metres from the outline effis_294223](../../images/ch03-04-select-within-distance.jpg)

On the map, the points next to the burn scar have turned yellow: they are selected. We save them as a separate layer, just as we once saved a single outline from the whole EFFIS database.

7. Right-click the layer `viirs_spain` → `Export` → `Save Selected Features As…`
8. `Format`: `GeoPackage`.
9. `File name`: we click `…`, choose the folder `bustantigo/work/`, name `viirs_near_294223`.
10. `Layer name`: `viirs_near_294223`.
11. `CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N`.
12. We check that `Save only selected features` is ticked. `OK`.
13. We clear the selection: menu `Edit` → `Select` → `Deselect Features from All Layers`.
14. We untick the layer `viirs_spain` in the `Layers` panel: it stays in the project but is no longer drawn, and the map moves quickly again.
15. Right-click the layer `viirs_near_294223` → `Zoom to Layer(s)`.

![VIIRS points near the 2026 burn scar for all years: inside the outline and up to 375 m from it. Data: NASA FIRMS; outline © European Union, EFFIS](../../images/ch03-04-points-near-burn.jpg)

**Check.** Right-click the layer `viirs_near_294223` → `Show Feature Count`. Ours shows `[151]`. All the points lie on the burn scar or right at its edge.

And here is the first surprise. We open the table of the layer `viirs_near_294223` and click the header of the `ACQ_DATE` column to sort the rows by date. We were looking for one fire, April 2026. But the first rows are from March 2012. The satellites have seen fire in this place more than once. We take this in order: first the years, then our fire.

### Step 6. In which years the satellites saw fire here

**Why.** To sort the 151 points by year and compare them with the fires we already know from the EFFIS outlines.

The table has no year, only a date. We make a year field from the date – with the field calculator, as we did with the area fields.

1. The table of the layer `viirs_near_294223` is open. We switch on editing: menu `Layer` → `Toggle Editing`.
2. On the table's toolbar we click `Open Field Calculator` (the abacus icon).
3. `Create a new field` is ticked. `Output field name`: `year`. `Output field type`: `Integer (32 bit)` – a whole number. In the expression box we type:

```
year("ACQ_DATE")
```

`year(...)` takes only the year from a date. This works because `ACQ_DATE` is a real date. The `Preview` line at the bottom of the window shows the year of the first row of the table. We click `OK`.

4. We save: menu `Layer` → `Toggle Editing` → `Save`. We close the table.
5. Right-click the layer `viirs_near_294223` → `Properties…` → the `Symbology` tab.
6. In the list at the top of the window we choose `Categorized` instead of `Single Symbol`.
7. `Value`: `year`.
8. We click `Classify`, then `OK`.

In the `Layers` panel, a legend has appeared under the layer `viirs_near_294223`: six years, each with its own colour and its own number of points in square brackets (we switched the count on in the previous step).

![The points near the burn scar coloured by year; the Layers panel shows the number of points for each year. Data: NASA FIRMS; outline © European Union, EFFIS](../../images/ch03-04-years-map.jpg)

**Check.** This is what we got. We read the days in the table sorted by `ACQ_DATE`.

| `year` | Days with points | Points | What we know from EFFIS |
|---|---|---|---|
| 2012 | 29 and 30 March | 36 | nothing: our copy of the EFFIS database starts in 2016 |
| 2014 | 20 March | 7 | nothing: the same |
| 2017 | 21–24 April; 23 May | 52 and 1 | burn scar of 20 April 2017, 758 ha |
| 2021 | 24 March | 3 | the database has no burn scar from this year that touches our outline |
| 2023 | 31 March | 3 | burn scar of 29 March 2023, 1,178 ha, touched the edge of our slope |
| 2026 | 6 and 7 April | 49 | our fire |
| total | | 151 | |

We add up: 36 + 7 + 53 + 3 + 3 + 49 = 151. What this table means for the history of the slope we discuss in the conclusions. Now, our fire.

### Step 7. The 2026 fire points

**Why.** To separate the points of our fire and read what is recorded about it.

1. In the `Layers` panel we select the layer `viirs_near_294223`. Menu `Edit` → `Select` → `Select Features by Expression…`
2. In the left-hand box we type:

```
"year" = 2026
```

The year has no quotes: the field `year` is a number.

3. We click `Select Features`, then `Close`.
4. Right-click the layer `viirs_near_294223` → `Export` → `Save Selected Features As…`
5. `Format`: `GeoPackage`. `File name`: `…` → folder `bustantigo/work/`, name `viirs_294223`. `Layer name`: `viirs_294223`. `CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N`. `Save only selected features` is ticked. `OK`.
6. Menu `Edit` → `Select` → `Deselect Features from All Layers`.
7. We untick the layer `viirs_near_294223`, so that only the 2026 points are visible.

**Check.** Right-click the layer `viirs_294223` → `Show Feature Count`: ours shows `[49]`.

Now we read. Right-click the layer `viirs_294223` → `Open Attribute Table`.

**Dates.** We click the `ACQ_DATE` header. The column holds only two days: 6 and 7 April. We set neither a month nor a day – only the year and the place. So in the whole of 2026, as far as our files go, the satellites saw fire near the burn scar only during these two days. There was no other fire nearby, neither in the days before our fire nor after it.

**Two bands.** We click the `FRP` header twice, so that the most powerful point comes to the top. It has `FRP` 81.4 MW, `BRIGHTNESS` 367.0 K and `BRIGHT_T31` 307.95 K. Remember the first step: in band I4 the pixel is 59 kelvins "hotter" than in band I5. Ordinary ground would give similar numbers in both bands. Now we find the earliest point – `ACQ_DATE` 6 April, `ACQ_TIME` `0129`: `BRIGHTNESS` 297.76 K, `BRIGHT_T31` 283.61 K, `FRP` 0.59 MW. A difference of only 14 kelvins, and more than a hundred times less power. This is the very beginning: the fire is already there, but still small.

**Inside or outside.** How many points lie on the burn scar itself, and how many next to it? We check with a selection by location.

1. In the `Processing Toolbox` search box we type `location`. In the `Vector selection` group we double-click `Select by location`.
2. `Select features from`: `viirs_294223`.
3. `Where the features (geometric predicate)`: `intersect` is ticked. We leave it.
4. `By comparing to the features from`: `effis_294223`.
5. `Modify current selection by`: `creating new selection`.
6. `Run`, then `Close`.
7. In the table of the layer `viirs_294223`, at the bottom left, we choose `Show Selected Features` instead of `Show All Features`.

**Check.** 44 points out of 49 are selected: the number selected is shown in the title of the table window. Five points lie outside the outline, but close to it. This is just what we expect if a point is the centre of a pixel and the fire is near its edge. Among these five is the very first point, 01:29: it lies at the edge of the future burn scar. We switch the table back to `Show All Features` and clear the selection: `Edit` → `Select` → `Deselect Features from All Layers`.

### Step 8. We sort the points by overpass

**Why.** 49 points are not 49 observations. The satellite passes over, looks at the slope once and records all the pixels with fire it saw in that minute. One overpass is one look. We need to know how many looks there were and at what hours.

An overpass is the day, the time and the satellite together. We join them into one field.

1. In the table of the layer `viirs_294223` we switch on editing: menu `Layer` → `Toggle Editing`.
2. `Open Field Calculator`. `Create a new field` is ticked. `Output field name`: `pass_utc`. `Output field type`: `Text (string)` – text, not a number. We leave the other boxes alone. In the expression box we type exactly:

```
format_date("ACQ_DATE", 'MM-dd') || ' ' || "ACQ_TIME" || ' ' || "SATELLITE"
```

We read the expression piece by piece. `format_date("ACQ_DATE", 'MM-dd')` writes the date as text: month, hyphen, day. The sign `||` joins pieces of text into one. `' '` is a space in single quotes, so that the pieces do not run together. The `Preview` line shows the result, for example `04-06 0129 N20`: 6 April, 01:29 UTC, the NOAA-20 satellite. We click `OK`.

3. We save: menu `Layer` → `Toggle Editing` → `Save`. We close the table.
4. Right-click the layer `viirs_294223` → `Properties…` → the `Symbology` tab → choose `Categorized` instead of `Single Symbol` → `Value`: `pass_utc` → `Classify` → `OK`.

![The 2026 fire points coloured by overpass; the Layers panel shows the number of points in each overpass. Data: NASA FIRMS; outline © European Union, EFFIS](../../images/ch03-04-passes-map.jpg)

**Check.** The legend of the layer `viirs_294223` has nine overpasses; they are in time order, because the text starts with the date. We convert the times to local time. In Spain, summer time in 2026 began on 29 March [5], and from that day clocks on the mainland run two hours ahead of UTC [6]: local time = UTC + 2 hours.

| `pass_utc` | Local time | Points |
|---|---|---|
| `04-06 0129 N20` | 6 April, 03:29 | 1 |
| `04-06 0250 SNPP` | 6 April, 04:50 | 2 |
| `04-06 0310 N20` | 6 April, 05:10 | 2 |
| `04-06 1234 SNPP` | 6 April, 14:34 | 1 |
| `04-06 1254 N20` | 6 April, 14:54 | 4 |
| `04-06 1414 SNPP` | 6 April, 16:14 | 3 |
| `04-06 1435 N20` | 6 April, 16:35 | 2 |
| `04-07 0231 SNPP` | 7 April, 04:31 | 28 |
| `04-07 0251 N20` | 7 April, 04:51 | 6 |

We add up: 1 + 2 + 2 + 1 + 4 + 3 + 2 + 28 + 6 = 49.

![The overpasses in which VIIRS saw fire on the slope on 6–7 April 2026: the height of each bar is the number of points. Data: NASA FIRMS](../../images/ch03-04-passes.svg)

We look at the hours more closely – the satellites' flight pattern shows in them.

- The same satellite comes back after about 100 minutes: NOAA-20 at 01:29 and 03:10, Suomi NPP at 12:34 and 14:14. That is one orbit around the Earth: a satellite makes 14 of them a day [7], and 24 hours / 14 is about 103 minutes. The 3000 km swath also catches our slope from the neighbouring orbit.
- NOAA-20 passes 20 minutes after Suomi NPP: 02:50 and 03:10, 12:34 and 12:54, 14:14 and 14:35, 02:31 and 02:51. The satellites fly in the same orbit, one after the other [VI].

Hence an important caveat. Nine overpasses are not nine evenly spaced looks over a day, but three "windows": the night of 5–6 April, the day of 6 April and the night of 6–7 April. Between the windows there are nine to twelve hours when neither of the two satellites was looking at the slope.

### Step 9. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Fire from orbit: VIIRS points — <today's date>
- NASA FIRMS archive, VIIRS 375 m, Spain -> data/firms_<date>/ (Suomi NPP from 2012-01-20: 236881 points; NOAA-20 from 2018-04-01: 152341 points)
- merged, EPSG:32629: work/viirs_spain.gpkg (389222)
- within 375 m of effis_294223, all years: work/viirs_near_294223.gpkg (151), field year
- years: 2012 (36), 2014 (7), 2017 (53), 2021 (3), 2023 (3), 2026 (49)
- 2026: work/viirs_294223.gpkg, 49 points (44 inside the outline, 5 within 375 m), field pass_utc
- fire seen in 9 passes: first 2026-04-06 01:29 UTC (03:29 local), last 2026-04-07 02:51 UTC (04:51 local)
- no other fire points near the burn in 2026 (files end 2026-06-30 and 2026-07-31)
- EFFIS record: FIREDATE 2026-04-06 01:30:00; first VIIRS pass with fire 01:29 UTC (observation, not confirmed)
- not used: NOAA-21; fire points are detections only, passes without fire are not in the files
```

In place of `<date>` and `<today's date>` we put our own dates, and our own numbers in place of these if they differ. We save `log.txt`. We save the project: `Project` → `Save` (macOS – `Cmd+S`; Windows and Linux – `Ctrl+S`).

## What we got and what it means

**The hours of the fire.** Two satellites saw fire on our slope in nine overpasses: the first on 6 April at 01:29 UTC, that is 03:29 local time, the last on 7 April at 02:51 UTC, 04:51 local time. This is not the start or the end of the fire. It is the first and the last time the fire came into a satellite's view. At 03:29 it was already burning, but still small: one point, 0.6 MW. When it started, the points do not tell us: the file has no rows for overpasses in which the satellite found nothing. After 04:51 on 7 April the slope may have smouldered for a long time – the satellite does not see weak smouldering.

**The course of the fire.** On 6 April, 15 points in seven overpasses; in the night of 6–7 April, 34 points in two. The strongest fire by power was in the daytime on 6 April, at 16:14 local time: 81.4 MW in a single pixel. The widest was in the night of 6–7 April: 28 pixels with fire in one overpass. But comparing day and night by the number of points needs care. At night the ground is cold and fire stands out against it more, so at night VIIRS finds even weak fire that it would miss by day [1]. Part of the difference is the fire spreading across the slope, part is the sensor seeing better at night. These data cannot separate the two.

**There was no other fire nearby.** In the whole of 2026 our files have no point near the burn scar apart from these two days. This will matter when we choose the "before" and "after" images: there must be no other fire on the slope between them.

**The history of the slope: two sources side by side.** We put the table of years next to the list of EFFIS fires that reached our burn scar. The comparison works both ways.

- **Both sources saw it:** April 2017, March 2023 and our fire. For the 2017 fire EFFIS gives 20 April, and the first points near our burn scar are from 21 April: the large fire reached our slope on its second day.
- **EFFIS saw it, but there are no points:** the burn scar of 15 October 2017 (46 ha) and the burn scar of 2 January 2022 (29 ha). Both reach into our burn scar, and there is not a single VIIRS point near the outline on those days. Here it is, the first trap, on our own slope: no point does not mean there was no fire. Why the satellites did not see it – a cloud, smoke, a short pasture burning between overpasses – these data cannot tell us.
- **There are points, but nothing in EFFIS:** 29–30 March 2012 (36 points), 20 March 2014 (7), 24 March 2021 (3) and one point on 23 May 2017. About 2012 and 2014 our copy of EFFIS has to be silent: it starts in 2016. But 2021 is in it, and that year has no burn scar touching our outline.

What follows from this. We were right to name the class "no EFFIS fire since 2016" so carefully: by the VIIRS points, this slope burned in March 2012 and in March 2014. But this is still not a fire history. A point says "here, within the pixel, at this minute there was fire" – and nothing about how much burned. The three points of 2021 may be a small pasture burning at the edge of the burn scar. And until 2018 only one of the two satellites was flying, so there were half as many looks a day. So the plan stays as it was: we build the fire history ourselves, with one method, from Landsat images. Today we have made sure that we need both ready-made sources to check it: each saw what the other did not.

**An observation about the EFFIS record.** In the EFFIS record our fire starts on 6 April at 01:30. Our first overpass with fire is at 01:29 UTC. The match to the minute suggests that this is the time the fire was first detected from a satellite, in UTC; EFFIS says that since 2016 it has used VIIRS active fire points [8]. But the EFFIS service, when asked for the record directly, gives the time with a time zone: `2026-04-06T01:30:00+02:00`, that is, 01:30 Spanish summer time [9]. It labels every date this way: fires of February of the same year carry `+01:00`. By the service's label the fire started two hours before the first overpass with fire; by the matching minutes it is that overpass. How EFFIS obtains the start hour we did not find in its documentation. So we never take the hour of the EFFIS record as a fact: the time of the fire comes from the VIIRS points, and from EFFIS only the date.

**The limits of the result.**

- 49 points are 49 pixels with fire, not 49 fire fronts and not an area. Only the burn scar map gives the area.
- We took two satellites out of three. NOAA-21 flies in the same orbit; its overpasses might have caught the fire at other minutes, but within the same three "windows".
- The files hold only detections. About the hours when the satellites passed over and saw nothing, we know nothing.
- 375 m is our choice. For the 2026 fire the answer does not depend on it; you will check this in the first exercise. For past years it does: the wider the strip around the burn scar, the more other fires fall into it.

## Three questions

1. Why is a burn scar visible on an image a week after the fire, while a week later there are no fire points any more?

   :::{dropdown} Answer
   A burn scar is a changed surface: it reflects sunlight differently until it grows over. A fire point is the emission of the flame itself: it exists only while something is burning, and only in the minute of the satellite overpass.
   :::

2. Why did we look for points outside the burn scar outline too, up to 375 m from it?

   :::{dropdown} Answer
   A point is the centre of a pixel, and the fire may be anywhere in the pixel. If something burns at the edge of the burn scar, the centre of the pixel may fall outside the outline. For us, five points out of 49 fell this way, including the very first one.
   :::

3. The burn scar of 15 October 2017, which EFFIS knows, has not a single VIIRS point. Does that mean EFFIS was wrong?

   :::{dropdown} Answer
   No. The satellite sees fire only in the minute of the overpass, only without clouds, and only if it is strong enough. The fire may have passed between overpasses or under cloud and smoke. A burn scar stays for weeks, and EFFIS drew it from images. The absence of a point proves nothing; only its presence does.
   :::

## Why we can trust it

- **The time comes from the measurement itself.** `ACQ_TIME` is the time of the satellite overpass [VI], not someone's report.
- **The two satellites agree.** Suomi NPP and NOAA-20 are two separate sensors. Both saw fire on the same two days, and neither saw it near the burn scar on any other day of 2026.
- **The place matches an independent source.** The EFFIS outline was drawn from reflected light; the points were found from the emission of the fire. 44 points out of 49 lie inside the outline, and the other five next to it.
- **The physics fits.** In pixels with fire, the brightness temperature in band I4 is higher than in I5, as Wien's law says it should be; for the most powerful point, by 59 K.
- **The count adds up.** 236,881 + 152,341 = 389,222; 36 + 7 + 53 + 3 + 3 + 49 = 151; the nine overpasses give 49.
- **What has not been checked.** Whether there were clouds over the slope in the overpasses with no points. What exactly burned in 2012, 2014 and 2021, and how much. What the time in the EFFIS record means. We will come back to the first two questions with images.

## Worth knowing

Seven points of our fire have `h`, high confidence, in the `CONFIDENCE` field. Look at their `BRIGHTNESS`: all seven have the same number, 367.0 K. This is not a coincidence but a ceiling: band I4 cannot measure more than 367 K [1]. A pixel with so much fire in it that the band hits its ceiling is exactly what NASA calls high confidence [VI]. The true brightness temperature of these seven pixels was higher, but by how much the sensor cannot say. The band most sensitive to fire turns out to be blind precisely on the strongest fire.

## Programmer's tips

- **Place first, then time.** We selected the points by distance once, and then divided them by year and by overpass. One selection by place serves every question at once.
- **Distance only in metres.** Before any tool that uses a distance, look at the layer's coordinate reference system. In degrees, the number 375 means nothing.
- **Satellite time is always UTC.** We convert to local time only when telling people; in files and in the log we keep UTC.
- **One field out of three.** `pass_utc` joins the date, the time and the satellite – and the overpass becomes one category: for colour, for counting, for a table.
- **Text that starts with a date sorts itself in time.** `04-06 0129` always comes before `04-07 0231`.
- **The count in the legend.** `Show Feature Count` on a layer styled by category shows the number of features in each category. No need to open the table.

## New terms

| Term | What it is |
|---|---|
| Active fire | a pixel in which, at the moment of the overpass, the satellite found the emission of fire |
| VIIRS | a sensor on the satellites Suomi NPP, NOAA-20 and NOAA-21; it detects fire in bands I4 and I5 with a 375 m pixel |
| FIRMS | the NASA service that distributes active fire points |
| Fire point | the centre of a pixel in which fire was found; not the place of the fire itself |
| Overpass | one pass of a satellite over a place; one look, with a day and a time |
| UTC | Coordinated Universal Time; in Spain, local time = UTC + 2 hours in summer and UTC + 1 hour in winter |
| Brightness temperature | emission converted into a temperature: the temperature a surface would need to have to emit as much as the band measured |
| FRP (fire radiative power) | the power the fire in a pixel emits, in MW |
| Near real-time, NRT | fresh data, produced within hours of the overpass; later replaced by archive data |
| `Select within distance` | a QGIS tool that selects the features of a layer lying no further than a given distance from the features of another layer |
| `year()`, `format_date()` | QGIS expression functions: take the year from a date; write a date as text in the form we want |
| `\|\|` | a sign in QGIS expressions: join two pieces of text |

## Possible mistakes

**The email with the link has not arrived.** Check your spam folder. The service sends the link once it has processed the request; for all of Spain and all years, that takes more than minutes.

**`Select within distance` selected every point in the layer.** `Select features from` has a layer in degrees (`fire_archive_…`), not `viirs_spain`. Do step 4 and choose the layer in metres.

**There are not 151 points near the burn scar.** Check the distance (`375`, `meters`) and the layer in `By comparing to the features from`: it should be `effis_294223`. If you downloaded your files later than we did and there has been new fire near the burn scar since, you will have more points: look at the dates.

**`Preview` shows an error, or the `year` field is empty (`NULL`).** The field name is written in single quotes: `'ACQ_DATE'` is text, not a field. It should be `year("ACQ_DATE")`.

**The new layer is called `viirs_294223 — viirs_near_294223`.** When you saved the 2026 points, the old name was left in `Layer name`: QGIS fills in the name of the layer we save from. The file is fine. To give the layer in the project the name used in the book, right-click it → `Rename Layer` and type `viirs_294223`.

**`pass_utc` is empty.** Field names must be in double quotes, and `'MM-dd'` and `' '` in single quotes.

**The legend shows one symbol, not six years.** `Symbology` was left on `Single Symbol`, or `Classify` was not clicked after choosing `Value`.

**The map moves very slowly.** The layer `viirs_spain`, with four hundred thousand points, is visible. Untick it.

## Try it on your own data

Take a fire whose place and approximate day you know. If it is in Spain, your `viirs_spain` layer already has everything; if not, order your own country from FIRMS. Select the points near your outline, and sort them by year and by overpass. Compare the first overpass with fire with what was reported about the start of the fire, and the table of years with the EFFIS burn scars in that place. Which of the two sources saw more?

## Three exercises

1. Check whether the answer depends on the distance. Tick the layer `viirs_spain` and repeat `Select within distance` with a distance of `1000` instead of `375`. Open the table of the layer `viirs_spain`, choose `Show Selected Features` at the bottom and sort by `ACQ_DATE`. How many points are selected in total, and how many of them are from 2026? Then clear the selection and untick the layer.

   :::{dropdown} Answer
   We get 215 points in total instead of 151, and the same 49 from 2026, on the same two days, 6 and 7 April. The hours of our fire do not depend on the choice of distance: even a kilometre from the burn scar there was no other fire in 2026. But there are more points from past years, and new years appear – 2013, 2015, 2020, 2022: this is fire in the neighbourhood, not on our burn scar.
   :::

2. (On selection by location.) How many points of the layer `viirs_near_294223` lie inside the burn scar outline rather than next to it? Points from which years disappear completely? Run `Select by location`: `Select features from` – `viirs_near_294223`, predicate `intersect`, `By comparing to the features from` – `effis_294223`; in the table choose `Show Selected Features` and sort by `year`.

   :::{dropdown} Answer
   111 points out of 151 are inside the outline. The years 2012, 2014, 2017 and 2026 remain; all the points from 2021 and 2023 disappear: they lie only at the edge of the burn scar. So for 2012 and 2014 we can say with more confidence that the fire was on our slope itself, and for 2021 only that there was fire at its edge.
   :::

3. (On Wien's law.) The middle of band I4 is 3.74 µm, the middle of band I5 is 11.45 µm. A body at what temperature emits most strongly at each of these wavelengths?

   :::{dropdown} Answer
   2898 / 3.74 = 775 K, about 500 °C: this is fire. 2898 / 11.45 = 253 K, about −20 °C: cold ground. The ground of the slope at 15 °C (288 K) emits most strongly at about 10 µm – close to band I5 and far from band I4. That is why fire stands out in I4 and hardly at all in I5.
   :::

## What we can do now

- Tell a burn scar (reflected light) from an active fire (the emission of a flame), and explain why fire is detected in two `TIR` bands.
- Order active fire points from NASA FIRMS and read their data documentation and fields.
- Merge layers into one directly in the project's coordinate reference system, and select features by distance from an outline.
- Make a year field and an overpass field from a date, and sort points by them.
- Convert UTC to local time.
- Say what the satellites saw, and not put into their mouths what they could not have seen.

## What we saved

| File | Where |
|---|---|
| the folders `DL_FIRE_SV-C2_<number>` and `DL_FIRE_J1V-C2_<number>` – VIIRS points for Spain, as they arrived | `bustantigo/data/firms_<date>/` |
| `viirs_spain.gpkg` – the VIIRS points: both satellites in one layer, EPSG:32629 | `bustantigo/work/` |
| `viirs_near_294223.gpkg` – the points near the burn scar for all years, field `year` | `bustantigo/work/` |
| `viirs_294223.gpkg` – the 2026 fire points, field `pass_utc` | `bustantigo/work/` |
| the project with the point layers | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading [VI]: NASA Earthdata. VIIRS I-Band 375 m Active Fire Data: satellites, overpass times, description of the fields (pixel centre, `Scan` and `Track`, time in UTC, confidence classes, FRP). <https://www.earthdata.nasa.gov/data/instruments/viirs/viirs-i-band-375-m-active-fire-data> – accessed 12 December 2026.

1. Schroeder, W., Oliva, P., Giglio, L., Csiszar, I. A. (2014). The New VIIRS 375 m active fire detection data product: Algorithm description and initial assessment. *Remote Sensing of Environment* 143: 85–96. DOI 10.1016/j.rse.2013.12.008; open copy: <https://zenodo.org/records/14790602> (bands I4 and I5; pixel size beneath the satellite and at the edge of the swath; comparing a pixel with its neighbours; clouds; night and day; the ceiling of band I4, 367 K).
2. NASA FIRMS. Archive Download: sources and start dates of the records, sign-in, formats, the email with a link, replacement of fresh data by archive data. <https://firms.modaps.eosdis.nasa.gov/download/> – accessed 12 December 2026.
3. NASA FIRMS. Readme for the archives: file names, `fire_nrt` and `fire_archive`, coordinate reference system, terms of use and the service's warning. The page no longer exists at its former address; Web Archive copy of 30 May 2024: <https://web.archive.org/web/20240530124249/https://firms.modaps.eosdis.nasa.gov/download/Readme.txt> – accessed 14 December 2026.
4. QGIS Documentation. Processing algorithms, QGIS: Vector selection → Select within distance. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorselection.html> – accessed 12 December 2026.
5. Boletín Oficial del Estado. Calendario del período de la hora de verano correspondiente a los años 2022 a 2026 (BOE-A-2022-4026). <https://boe.es/boe/dias/2022/03/15/pdfs/BOE-A-2022-4026.pdf> – accessed 12 December 2026.
6. AEMET. Hablando del tiempo: Tiempo Universal Coordinado (UTC). <https://aemetblog.es/2018/10/27/hablando-del-tiempo-tiempo-universal-coordinado-utc/> – accessed 12 December 2026.
7. NOAA NESDIS. Two Satellites, One Orbit, Many Benefits. <https://www.nesdis.noaa.gov/news/two-satellites-one-orbit-many-benefits> – accessed 12 December 2026.
8. EFFIS. Rapid Damage Assessment. <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> – accessed 12 December 2026.
9. EFFIS. Data service (REST API), record of burnt area 294223: field `firedate`. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/?id=294223> – accessed 13 December 2026.
