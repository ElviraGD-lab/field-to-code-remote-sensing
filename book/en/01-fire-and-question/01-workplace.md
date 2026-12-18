---
title: "1.1 Workplace"
---

> **Research route.** Stage 1 of 8 – the place and the question. So far we have only the question and the plan. Today we set up the workplace: the project, the coordinate system and the order of files. All the work stands on it: without coordinates in metres we can measure neither the burn scar nor a plot.

## Where we are

We have a question – what repeated fires do to the slope near Bustantigo – and a project specification: which data we will take and which route we will follow. But so far we have nothing to work with: no program, no folders, no project. That is where we start. The question of the lesson: where, and in which coordinates, do we work so that metres are metres, and so that a month into the work everything can still be found and checked?

## What we will have at the end

- A project folder with a clear order inside, and a project diary.
- The file `bustantigo.qgz` – a QGIS project in which the map of our slope is open in the coordinate reference system chosen for the whole work.
- The ability to explain why this coordinate reference system was chosen and why the files are laid out the way they are.

## Research

**Why the project needs this.** The whole study rests on comparison: a place before the fire and after, burnt and unburnt, an image from one year and from another. We can compare only what lies in the same coordinate reference system and can be found without confusion. Two quiet mistakes at the start cost the most later on. The first is layers in different coordinate reference systems: QGIS silently converts them, the area comes out slightly wrong, and we do not understand why. The second is disorder in the files: a month later we cannot remember which file was downloaded and which we calculated, and so the work cannot be checked.

**What is known.** The Earth is round, a map is flat. A **coordinate reference system** (CRS) is the rule by which a point on the Earth's surface is transferred to a plane and given two numbers, X and Y. There are many such rules, each has a number in the international EPSG registry, and from the number any program knows exactly which rule is meant [1].

**The options.** Three systems suit our slope, and each has an argument in its favour.

- **Latitude and longitude in degrees** (WGS 84, `EPSG:4326`). Many datasets are stored in it, for example the EFFIS fire database. But a degree is not a metre: the length of a degree of longitude depends on the latitude. An area in "square degrees" tells us nothing, and distances have to be converted every time.
- **The official Spanish system for Asturias** (ETRS89 / UTM zone 30N, `EPSG:25830`). The services of Asturias publish data in it, for example municipal boundaries. The coordinates are in metres. But zone 30 starts at 6° west, and our slope lies further west, at 6.67° W [2], that is, already in the neighbouring zone 29. Inside a zone that is not its own, distortion grows.
- **The system of the satellite images over our slope** (WGS 84 / UTM zone 29N, `EPSG:32629`). The coordinates are in metres, and our slope is inside its own zone. Sentinel-2 images are cut into tiles in the UTM system, and each tile lies in its own zone [3]; the zone number is the first two digits of the tile name [4]. Our tile is called `T29TPJ` – zone 29.

**Our choice and why.** We take `EPSG:32629`, the system of the images. What decides it is that an image is a grid of pixels (a pixel is one small square of the grid, one measurement), and almost the whole study rests on images. If the project lives in another system, QGIS recalculates the grid on screen on the fly: pixels shift and mix, and what we see is no longer the values that are in the file. Outlines and boundaries – vector layers – are recalculated without loss, point by point. So we fit everything else to the images, not the other way round. In addition, we will measure areas on the ellipsoid – a model of the whole Earth, with no flat projection. That way the small distortion of UTM will not affect the result, and this will serve as our check.

**Order in the files is a decision too, not a habit.** Downloaded data will be kept separate from what we calculated. Then everything calculated can be deleted and obtained again from the source data – and that is the test that the work is reproducible. The project diary answers the question "where did this number come from" when memory no longer can.

**What could mislead us.** A UTM zone boundary runs through Asturias: the meridian 6° W [1]. Data from the east of the region often come in zone 30, from the west in zone 29. If a layer's coordinate reference system is recorded wrongly or not at all, the layer lands hundreds of kilometres from where it belongs. If it is recorded correctly, QGIS fits zones 29 and 30 together on its own. So from day one we watch the coordinate reference system button in the corner of the QGIS window. The second trap is spaces and letters with diacritics in file paths: some tools break on such paths.

## How to do it

### Step 1. We install QGIS

**Why.** QGIS is a free geographic information system. In it we will open images and outlines, measure areas and draw maps.

The book was written in QGIS 4.4.0 – this version was released on 20 November 2026 [5]. Version 4.4 or newer will do: in a newer version some buttons may be in a different place, but the steps are the same.

We download it from the page <https://qgis.org/download/> [5]:

- **macOS:** a `.dmg` file. We open it and drag QGIS into the `Applications` folder.
- **Windows:** an `.msi` file (it is called `QGIS-OSGeo4W-…msi`). We run it and accept the installation steps.
- **Linux:** the same page has instructions for each distribution; there is no single ready-made installer.

**Check.** We open QGIS and look at the version. macOS: menu `QGIS` → `About QGIS`. Windows / Linux: menu `Help` → `About`. The window should show version 4.4 or higher.

### Step 2. We switch QGIS to English

**Why.** The names of buttons and tools in the book are given in English: that is what they are called in the documentation, on forums and in any team you join. An answer to "how do I do X" is many times easier to find in English.

1. We open the settings. macOS: menu `QGIS` → `Preferences…` [6]. Windows / Linux: menu `Settings` → `Options…`.
2. On the left we choose the `General` tab.
3. We tick `Override System Locale`.
4. In the `User interface translation` list we choose `American English`.
5. We click `OK`, close QGIS and open it again.

**Check.** The top menu begins with the words `Project`, `Edit`, `View`, `Layer`.

### Step 3. We create the folders

**Why.** So that what we downloaded is kept separate from what we calculated, and everything that belongs to the project is in one folder.

We create the folder `bustantigo` where the work projects are kept – not on the desktop and not in the downloads folder. The path to it must have no spaces and no letters with diacritics.

Inside go four folders and one text file:

```
bustantigo/
├── data/           # what we download, exactly as it came; we never edit it
├── work/           # what we compute ourselves
├── maps/           # finished maps and figures
├── project_qgis/   # the QGIS project file
└── log.txt         # our project diary
```

There is one main rule: **`data/` holds only what we downloaded, in the form in which we downloaded it.** Everything we calculated ourselves goes to `work/`.

`log.txt` is the simplest text file, with no formatting. It is a file, not a folder. On macOS: we open TextEdit, choose `Make Plain Text` in the `Format` menu and save under the name `log.txt` in the `bustantigo` folder. Windows: Notepad saves such a file straight away. Linux: any text editor, for example gedit. Word and similar programs will not do: they add formatting to the file, which gets in the way later.

**Check.** The `bustantigo` folder contains four folders and the file `log.txt`.

### Step 4. We agree on file names

**Why.** A file name should answer the question "what is this" without opening the file. Our rule:

```
what_date_detail.extension
```

- only lowercase Latin letters, digits, hyphen and underscore; no spaces;
- the date in the form `2026-04-03`: year, month, day. This way the files sort themselves in order of time;
- the parts of the name are separated by an underscore.

Examples we will come across: `effis_294223.gpkg` – the fire outline from EFFIS; `nbr_2026-04-03.tif` – an index from the image of 3 April 2026.

### Step 5. We create the project and set the coordinate reference system

**Why.** To set, once, the coordinate reference system for the whole work – the one we chose in "Research".

First we make sure for ourselves that our slope lies in zone 29. The UTM system divides the Earth into 60 strips – zones – 6° of longitude wide [1].

**Data**

- Centre of the 2026 burn scar from EFFIS record 294223: latitude 43.3468° N, longitude 6.6746° W, that is `lon = -6.6746` [2].

The zone number is calculated from the longitude like this:

```
zone = floor((lon + 180) / 6) + 1
```

Here `lon` is the longitude in degrees, with a minus sign west of Greenwich; `floor` means dropping the fractional part. We substitute: `(-6.6746 + 180) / 6 = 28.89`; we drop the fractional part – `28`; we add one – `29`. Our slope is in zone 29, like the image tile `T29TPJ`.

For the northern hemisphere the number in the EPSG registry is obtained like this:

```
EPSG = 32600 + zone
```

`32600 + 29 = 32629`. The full name of the system is `WGS 84 / UTM zone 29N`, number `EPSG:32629` [1].

Now we do it:

1. Menu `Project` → `New`.
2. Menu `Project` → `Properties…` [6].
3. On the left we choose the `CRS` tab.
4. In the `Filter` field we type `32629`.
5. In the list below we click the line `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. We click `OK`.

**Check.** In the bottom right corner of the QGIS window there is a button labelled `EPSG:32629`. This button always shows the project's coordinate reference system [6]; it is worth glancing at it every time.

![The Project Properties window, CRS tab: EPSG:32629 selected](../../images/ch01-01-project-crs-32629.jpg)

### Step 6. We add a basemap

**Why.** The map is empty so far. A **basemap** is a ready-made map of the world that loads from the internet in small pieces. It is needed only to see where we are; it takes no part in the calculations.

1. On the left we find the `Browser` panel. If it is not there: menu `View` → `Panels` → `Browser`.
2. In it we expand the line `XYZ Tiles`.
3. We double-click `OpenStreetMap` [7].

A map of the world appears, and in the `Layers` panel a new basemap layer.

If there is no `OpenStreetMap` line: we right-click `XYZ Tiles` → `New Connection…`, write `OpenStreetMap` in the `Name` field and `https://tile.openstreetmap.org/{z}/{x}/{y}.png` in the `URL` field, and click `OK` [7]. Then we double-click the new `OpenStreetMap` line.

**Check.** A map of the world is on screen, and the `Layers` panel has the layer `OpenStreetMap`.

### Step 7. We find our slope

**Why.** To make sure that the numbers in metres lead where they should.

**Data**

Centre of the burn scar in EPSG:32629 – the same point, 43.3468° N, 6.6746° W, written in metres:

```
X = 688473 m
Y = 4801954 m
```

`X` is the distance east, `Y` the distance north, both in metres. The number `Y` is easy to read: from the equator to our slope it is 4,802 kilometres.

1. At the bottom of the QGIS window we find the `Coordinate` field.
2. We delete what is written in it, type `688473,4801954` and press Enter. The map centres on this point.
3. Next to it, in the `Scale` field, we choose `1:50000` from the list.

**Check.** We move the cursor to the middle of the map. The numbers in the `Coordinate` field change with the cursor [6] and in the middle are close to `688473` and `4801954`. On the map are the mountains of western Asturias: the AS-364 road and the peaks Pico Agudo and Pico Mancebón.

![The QGIS window after step 7: basemap, scale 1:50000, EPSG:32629 at the bottom right. Basemap © OpenStreetMap contributors.](../../images/ch01-01-qgis-slope-1-50000.jpg)

### Step 8. We save the project

**Why.** So that tomorrow we can open the work in the same place, and so that the project folder can be moved as a whole.

1. Menu `Project` → `Save As…` [6].
2. We choose the folder `bustantigo/project_qgis/`.
3. The file name is `bustantigo`. QGIS adds the extension `.qgz` itself.

The project file does not contain the data themselves. It records which layers are open, where they come from, how they are styled and in which coordinate reference system everything is shown. The data stay in their own folders.

Hence an important setting:

1. Menu `Project` → `Properties…`.
2. The `General` tab.
3. The `Save paths` line should say `Relative`. If it says something else, we choose `Relative` and click `OK`.
4. We save the project again: macOS `Cmd+S`; Windows / Linux `Ctrl+S`.

`Relative` means that the project remembers the way to the data from itself ("one folder up, then into `data`") and not from the root of the disk. Then the `bustantigo` folder can be moved to another disk or computer, and the project will open.

**Check.** We close QGIS and open the file `bustantigo.qgz` with a double click. The map comes up in the same place, with `EPSG:32629` at the bottom.

### Step 9. The first diary entry

**Why.** The diary is the trail of the work: what we did, where the data came from, which numbers we got.

We open `log.txt` and write four lines. We put in our own date and version; ours came out like this:

```
## Workplace — 2026-12-01
- QGIS version: 4.4.0
- Project: project_qgis/bustantigo.qgz, CRS EPSG:32629
- Centre of the 2026 burn: X = 688473, Y = 4801954
```

**Check.** The file is saved as plain text: it opens in any editor, with no formatting.

## What we got and what it means

We have a workplace where the study can be carried on for years: a project in the coordinate reference system of the images, folders in which what we downloaded does not mix with what we calculated, a naming rule and a diary. In itself this preparation tells us nothing about the slope. But it decides whether we will later be able to compare layers without quiet mistakes, and whether someone else will be able to repeat our work.

The limit of this step: we have chosen the coordinate reference system for the work, but data will arrive in different systems – in degrees, in zone 30, in zone 29. Every time we open a new layer, we will check which system it is in.

## Three questions

1. Why did we choose the coordinate reference system of the images for the project, and not the official system in which the services of Asturias publish their maps?

   :::{dropdown} Answer
   An image is a grid of pixels. If the project is in another system, QGIS recalculates the grid on the fly, and the pixels on screen stop matching the pixels in the file. Vector layers are recalculated without loss, so we fit them to the images. Besides, the official system of Asturias is zone 30, and our slope lies in zone 29.
   :::

2. Why can area not be measured in the "latitude and longitude in degrees" system?

   :::{dropdown} Answer
   A degree is not a fixed length: a degree of longitude gets shorter towards the poles. An area in "square degrees" cannot be converted to hectares with a single factor. We need a system in metres, or a calculation on the ellipsoid.
   :::

3. Why split everything into `data/` and `work/`?

   :::{dropdown} Answer
   `data/` holds only what was downloaded, unchanged; `work/` holds everything we calculated. Then `work/` can be deleted and obtained again from the source data. If that works, the work is reproducible, and anyone can check it.
   :::

## Why we can trust it

We got the zone number in two independent ways: from the longitude with the formula – 29, and from the name of the Sentinel-2 image tile `T29TPJ`, where the first two digits are the zone number [4] – also 29. The number `EPSG:32629` is taken from the international registry [1]. The point in metres landed on the map where the basemap shows the mountains of western Asturias and familiar names – so the system is set correctly.

## Worth knowing

The boundary between UTM zones runs right through Asturias. Zone 29 ends at the meridian 6° west [1], and that meridian crosses the region from north to south. Our slope (6.67° W) lies in zone 29, while Oviedo (5.85° W) [8] is already in zone 30. Municipal boundaries from the services of Asturias come in zone 30, even for the west of the region. So our layers from different sources will almost always be in different systems, and we will have to keep an eye on the button in the corner of the window throughout the book.

## Programmer's tips

- **Save more often than seems necessary.** macOS `Cmd+S`, Windows / Linux `Ctrl+S` – after every successful step. QGIS is a reliable program, but a large image and a weak internet connection can freeze any program.
- **A `.qgz` file is an archive.** Inside is an ordinary text file describing the project. If one day the project does not open, it can be unpacked like a zip and read by eye.
- **Never work in the downloads folder.** Downloaded – moved to `data/` straight away. A file left in `Downloads` will be deleted in a month with the rest of the clutter, and the project will still point to it.
- **One project, one folder.** Everything that belongs to the slope is inside `bustantigo`. Then a backup is a copy of one folder.

## New terms

| Term | What it is |
|---|---|
| CRS (coordinate reference system) | the rule by which a point on the Earth gets the numbers X and Y |
| EPSG code | the number of a coordinate reference system in the international registry; ours is 32629 |
| UTM | a projection that divides the Earth into 60 zones, 6° wide, and measures position inside a zone in metres |
| Ellipsoid | a mathematical model of the shape of the whole Earth; area on it is calculated without a flat projection |
| Project file (`.qgz`) | a record of which layers are open and how they are shown; it does not hold the data |
| Layer | one set of data on the map: a basemap, an outline, an image |
| Basemap | a ready-made background map from the internet; for orientation, not for calculations |
| Scale | how many times smaller the map is than the ground; at 1:50000 a centimetre on screen equals 500 metres |
| Relative path | the way to a file from the project folder, not from the root of the disk |
| Reproducibility | a property of the work: it can be repeated from the source data with the same numbers as the result |

## Possible mistakes

**After step 6 the map is still empty.** The basemap comes from the internet. Check the connection; then in the `Layers` panel right-click the basemap layer → `Zoom to Layer(s)`.

**After step 7 the map shows sea or nothing.** Most likely the project's coordinate reference system is not set, and the numbers were read as degrees. Look at the button at the bottom right: if it does not say `EPSG:32629`, go back to step 5 and repeat step 7.

**The `Coordinate` field does not accept the numbers.** There must be a comma with no space between X and Y, and no commas or points inside the numbers: `688473,4801954`. If the field still does not respond, press macOS `Cmd+K`, Windows / Linux `Ctrl+K` – the cursor moves to the search bar at the bottom left [6]; type `-6.6746 43.3468` there and choose the suggested line that goes to the coordinate.

**The menu is still in the previous language.** The language changes only after QGIS is restarted.

**The project opened, but the layers are marked with an exclamation mark.** QGIS did not find the files at the recorded path. So the folder was moved and the paths were not `Relative`. Click the mark and show where the file is now; then correct the setting from step 8.

## Try it on your own data

Take the place of your own fire and calculate the zone with the formula from step 5. For the northern hemisphere the code is `32600 + zone`, for the southern `32700 + zone`. Check yourself against the name of the Sentinel-2 image tile over your place: the first two digits after the letter `T` are the zone number. If your site falls on the boundary between two zones, choose the zone in which most of it lies, and write this decision in the diary.

Take the folders and the naming rule as they are: they do not depend on the place.

## Three exercises

1. Calculate the UTM zone and the EPSG code for Oviedo, longitude 5.85° W. Do not change the project.

   :::{dropdown} Answer
   `lon = -5.85`; `(-5.85 + 180) / 6 = 29.03`; we drop the fractional part – `29`; plus one – zone `30`; `EPSG = 32600 + 30 = 32630`.
   :::

2. (From the project specification.) Why will we build the fire history since 2000 from Landsat images and not from Sentinel-2, even though Sentinel-2 shows more detail?

   :::{dropdown} Answer
   Sentinel-2 has only been imaging since 2015, while Landsat has imaged continuously since the 1980s. A history since 2000 needs a series of images covering all those years, and only Landsat has one. The instruments on the Landsat satellites changed over that time, so we use mosaics in which they are brought to one scale, and we check the accuracy of the history year by year.
   :::

3. (From the project specification.) Soon we will download an archive with the EFFIS fire database and cut the outline of our fire out of it. Where do the archive and the cut-out outline go? Why?

   :::{dropdown} Answer
   The archive goes to `data/`, into a folder with the download date, unchanged: this is what we downloaded. The outline goes to `work/`: we made it. Then the outline can always be obtained again from the archive.
   :::

## What we can do now

- Install QGIS and switch it to English, so that the names on screen match the book and the documentation.
- Choose the project's coordinate reference system and explain why: metres, the right UTM zone, the image grid.
- Find the UTM zone number from the longitude and check it against the name of the image tile.
- Set up a project folder so that what we downloaded is kept apart from what we made, and give files clear names.
- Find a place on the map by its coordinates and save the project with relative paths.

## What we saved

| File | Where |
|---|---|
| `bustantigo.qgz` | `bustantigo/project_qgis/` |
| `log.txt` with the first entry | `bustantigo/` |
| the empty folders `data/`, `work/`, `maps/` | `bustantigo/` |

![The project folder after the lesson](../../images/ch01-01-project-folders.jpg)

## Sources

Background reading: QGIS Documentation. A Gentle Introduction to GIS, 8. Coordinate Reference Systems. <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/coordinate_reference_systems.html> – accessed 2 December 2026.

1. EPSG:32629, WGS 84 / UTM zone 29N. <https://epsg.io/32629> – accessed 1 December 2026.
2. European Forest Fire Information System (EFFIS). Burnt areas, record 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
3. Copernicus SentiWiki. Sentinel-2 Products: 110 × 110 km tiles in the UTM/WGS84 system. <https://sentiwiki.copernicus.eu/web/s2-products> – accessed 7 December 2026.
4. NASA HLS. Tiling System: the first two digits of a tile name are the UTM zone. <https://hls.gsfc.nasa.gov/products-description/tiling-system> – accessed 7 December 2026.
5. QGIS. Download. <https://qgis.org/download/> – accessed 1 December 2026.
6. QGIS Documentation. User Manual: QGIS GUI. <https://docs.qgis.org/latest/en/docs/user_manual/introduction/qgis_gui.html> – accessed 1 December 2026.
7. QGIS Documentation. User Manual: Opening Data. <https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html> – accessed 1 December 2026.
8. Instituto Geográfico Nacional. Red de Nivelación de Alta Precisión, línea 403, señal NP1997 (Oviedo): 5° 50′ 52″ W, 43° 21′ 42″ N (ETRS89). <https://datos-geodesia.ign.es/REDNAP/Lin00403/Lin00403.pdf> – accessed 1 December 2026.
