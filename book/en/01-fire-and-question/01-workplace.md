---
title: "1.1 Workplace"
---

## Where we are

We have a question: the slope near Bustantigo burns again and again – what does fire do to it: do the shrubs come back, does the pasture stay, or is bare ground exposed? We have four steps towards the answer. So far we have nothing to work with: no program, no folders, no project. That is where we start, and the question of the lesson is this: where, and in which coordinates, do we work so that metres are metres?

## What we will have at the end

A project folder with a clear order inside and the file `bustantigo.qgz` – a QGIS project in which the map of our slope is open in the correct coordinate reference system. Into this file we will put everything we do over the book.

## Why spend a whole lesson on this

Twenty lessons from now we will have about fifteen images of a gigabyte each, the outlines of twelve fires, an elevation model and a hundred derived layers. If there is no order from day one, by the twentieth lesson we will spend longer looking for a file than calculating. And if the layers are in different coordinate reference systems and we have not noticed, the area will come out wrong and we will not understand why.

So now we decide three things once and for the whole book: where things are kept, what they are called and which coordinate reference system we work in.

## Step 1. We install QGIS

QGIS is a free program for working with maps and spatial data. In it we will open images, calculate indices, measure areas and draw maps.

The book was written in QGIS 4.4.0 – this version was released on 20 November 2026 [1]. Version 4.4 or newer will do: in a newer version some buttons may be in a different place, but the steps are the same.

We download it from the page <https://qgis.org/download/> [1]:

- **macOS:** a `.dmg` file. We open it and drag QGIS into the `Applications` folder.
- **Windows:** an `.msi` file (it is called `QGIS-OSGeo4W-…msi`). We run it and accept the installation steps.
- **Linux:** the same page has instructions for each distribution; there is no single ready-made installer.

**Check.** We open QGIS and look at the version. macOS: menu `QGIS` → `About QGIS`. Windows / Linux: menu `Help` → `About`. The window should show version 4.4 or higher.

## Step 2. We switch QGIS to English

QGIS may open in the language of your system. We switch it to English, and here is why: the names of buttons and tools in the book are given in English, and that is what they are called in the documentation, on forums and in any team you join. Finding an answer to "how do I do X" online is many times easier in English.

1. We open the settings. macOS: menu `QGIS` → `Preferences…` [2]. Windows / Linux: menu `Settings` → `Options…`.
2. On the left we choose the `General` tab.
3. We tick `Override System Locale`.
4. In the `User interface translation` list we choose `American English`.
5. We click `OK`, close QGIS and open it again.

**Check.** The top menu begins with the words `Project`, `Edit`, `View`, `Layer`.

## Step 3. We create the folders

We create the folder `bustantigo` where you keep your work projects – not on the desktop and not in the downloads folder. The path to it must have no spaces and no letters with diacritics: some of the tools QGIS uses break on such paths.

Inside go four folders and one text file:

```
bustantigo/
├── data/           # what we download, exactly as it came; we never edit it
├── work/           # what we compute ourselves
├── maps/           # finished maps and figures
├── project_qgis/   # the QGIS project file
└── log.txt         # our project diary
```

There is one main rule here: **`data/` holds only what we downloaded, in the form in which we downloaded it.** Everything we calculated ourselves goes to `work/`. Then at any moment we can delete `work/` and get everything again from the source data – and that is the test that the work is reproducible.

`log.txt` is the simplest text file, with no formatting. It is a file, not a folder. On macOS: we open TextEdit, choose `Make Plain Text` in the `Format` menu and save under the name `log.txt` in the `bustantigo` folder. Windows: Notepad saves such a file straight away. Word and similar programs will not do: they add formatting to the file, which gets in the way later.

## Step 4. We agree on file names

A file name should answer the question "what is this" without opening the file. Our rule:

```
what_date_detail.extension
```

- only lowercase Latin letters, digits, hyphen and underscore; no spaces;
- the date in the form `2026-04-03`: year, month, day. This way the files sort themselves in order of time;
- the parts of the name are separated by an underscore.

Examples that will appear in later lessons: `effis_294223.gpkg` – the fire outline from EFFIS; `nbr_2026-04-03.tif` – the NBR index from the image of 3 April 2026.

## Step 5. We create the project and set the coordinate reference system

The Earth is round, a map is flat. A **coordinate reference system** (CRS for short) is the rule by which points on the Earth's surface are transferred to a plane and given numbers: X and Y. There are many such rules, and each has a number in the international EPSG registry. From the number, any program knows exactly which rule is meant.

We need a system in which coordinates are metres. Then the distance between two points comes from ordinary subtraction, and area comes in square metres, with no conversion. The UTM projection gives such a system: it divides the Earth into 60 vertical strips – zones – 6° of longitude wide, and inside each zone it measures position in metres.

**Data**

- Centre of the 2026 burn scar from EFFIS record 294223: latitude 43.3468° N, longitude 6.6746° W, that is `lon = -6.6746` [3].
- The coordinate reference system of our Sentinel-2 images, from the metadata of the image of 3 April 2026 (`MTD_TL.xml`, field `HORIZONTAL_CS_NAME`): `WGS84 / UTM zone 29N`.

The zone number is calculated from the longitude like this:

```
zone = floor((lon + 180) / 6) + 1
```

Here `lon` is the longitude in degrees, with a minus sign west of Greenwich; `floor` means dropping the fractional part. We substitute: `(-6.6746 + 180) / 6 = 28.89`; we drop the fractional part – `28`; we add one – `29`. Our slope is in zone 29, as the image metadata says.

For the northern hemisphere the number in the EPSG registry is obtained like this:

```
EPSG = 32600 + zone
```

`32600 + 29 = 32629`. The full name of the system is `WGS 84 / UTM zone 29N`, number `EPSG:32629` [4].

We take exactly this one for the project because the images come in it. An image is a grid of pixels, and if the project lives in another system, QGIS recalculates this grid on the fly every time. That is slower, and above all the pixels stop matching what is in the file. Vector layers – outlines, boundaries – are recalculated without loss, so we fit them to the images and not the other way round.

Now we do it:

1. Menu `Project` → `New`.
2. Menu `Project` → `Properties…` [2].
3. On the left we choose the `CRS` tab.
4. In the `Filter` field we type `32629`.
5. In the list below we click the line `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. We click `OK`.

**Check.** In the bottom right corner of the QGIS window there is a button labelled `EPSG:32629`. This button always shows the project's coordinate reference system [2]; get used to glancing at it.

![The Project Properties window, CRS tab: EPSG:32629 selected](../../images/ch01-01-project-crs-32629.jpg)

## Step 6. We add a basemap

The map is empty so far. We add a **basemap** – a ready-made map of the world that loads from the internet in small pieces. It is needed only to see where we are; it takes no part in the calculations.

1. On the left we find the `Browser` panel. If it is not there: menu `View` → `Panels` → `Browser`.
2. In it we expand the line `XYZ Tiles`.
3. We double-click `OpenStreetMap` [5].

A map of the world appears, and in the `Layers` panel a new basemap layer.

If there is no `OpenStreetMap` line: we right-click `XYZ Tiles` → `New Connection…`, write `OpenStreetMap` in the `Name` field and `https://tile.openstreetmap.org/{z}/{x}/{y}.png` in the `URL` field, and click `OK` [5].

## Step 7. We find our slope

**Data**

Centre of the burn scar in EPSG:32629 – the point 43.3468° N, 6.6746° W converted:

```
X = 688473 m
Y = 4801954 m
```

`X` is the distance east, `Y` the distance north, both in metres. The number `Y` is easy to read: from the equator to our slope it is 4,802 kilometres.

1. At the bottom of the QGIS window we find the `Coordinate` field.
2. We delete what is written in it, type `688473,4801954` and press Enter. The map centres on this point.
3. Next to it, in the `Scale` field, we choose `1:50000` from the list.

**Check.** We move the cursor to the middle of the map. The numbers in the `Coordinate` field change with the cursor [2] and in the middle are close to `688473` and `4801954`. On the map are the mountains of western Asturias: the AS-364 road and the peaks Pico Agudo and Pico Mancebón.

![The QGIS window after step 7: basemap, scale 1:50000, EPSG:32629 at the bottom right. Basemap © OpenStreetMap contributors.](../../images/ch01-01-qgis-slope-1-50000.jpg)

## Step 8. We save the project

1. Menu `Project` → `Save As…` [2].
2. We choose the folder `bustantigo/project_qgis/`.
3. The file name is `bustantigo`. QGIS adds the extension `.qgz` itself.

The project file does not contain the data themselves. It records which layers are open, where they come from, how they are styled and in which coordinate reference system everything is shown. The data stay in their own folders.

Hence an important setting. Menu `Project` → `Properties…` → `General` tab → line `Save paths`: it should be set to `Relative`. This means the project remembers the way to the data from itself ("one folder up, then into `data`") and not from the root of the disk. Then the whole `bustantigo` folder can be moved to another disk or another computer, and the project will open.

**Check.** We close QGIS and open the file `bustantigo.qgz` with a double click. The map comes up in the same place, with `EPSG:32629` at the bottom.

## Step 9. The first diary entry

We open `log.txt` and write four lines. Put in your own date and version; ours came out like this:

```
## 1.1 Workplace — 2026-12-01
- QGIS version: 4.4.0
- Project: project_qgis/bustantigo.qgz, CRS EPSG:32629
- Centre of the 2026 burn: X = 688473, Y = 4801954
```

It will be like this after every lesson: what we did, which files appeared, which numbers we got. In a month this file will answer the question "where did this number come from" faster than memory.

## Worth knowing

The boundary between UTM zones runs right through Asturias. Zone 29 ends at the meridian 6° west [4], and that meridian crosses the region from north to south. Our slope (6.67° W) is in zone 29. Oviedo (5.85° W) [6] is already in zone 30. Two places in one region live in different coordinate reference systems, and a map assembled from data of both halves without attention to this will drift apart by hundreds of kilometres.

That is why we look at the button in the bottom right corner from the first lesson.

## Programmer's tips

- **Save more often than seems necessary.** `Ctrl+S` (macOS: `Cmd+S`) after every successful step. QGIS is a reliable program, but a large image and a weak internet connection can freeze any program.
- **A `.qgz` file is an archive.** Inside is an ordinary text file describing the project. If one day the project does not open, it can be unpacked like a zip and read by eye.
- **Never work in the downloads folder.** Downloaded – moved to `data/` straight away. A file left in `Downloads` will be deleted in a month with the rest of the clutter, and the project will still point to it.
- **One project, one folder.** Everything that belongs to the slope is inside `bustantigo`. Then a backup is a copy of one folder.

## New terms

| Term | What it is |
|---|---|
| CRS (coordinate reference system) | the rule by which a point on the Earth gets the numbers X and Y |
| EPSG code | the number of a coordinate reference system in the international registry; ours is 32629 |
| UTM | a projection that divides the Earth into 60 zones and measures position inside a zone in metres |
| Project file (`.qgz`) | a record of which layers are open and how they are shown; it does not hold the data |
| Layer | one set of data on the map: a basemap, an outline, an image |
| Basemap | a ready-made background map from the internet; for orientation, not for calculations |
| Scale | how many times smaller the map is than the ground; at 1:50000 a centimetre on screen equals 500 metres |
| Relative path | the way to a file from the project folder, not from the root of the disk |

## Possible mistakes

**After step 6 the map is still empty.** The basemap comes from the internet. Check the connection; then in the `Layers` panel right-click the basemap layer → `Zoom to Layer(s)`.

**After step 7 the map shows sea or nothing.** Most likely the project's coordinate reference system is not set, and the numbers were read as degrees. Look at the button at the bottom right: if it does not say `EPSG:32629`, go back to step 5 and repeat step 7.

**The `Coordinate` field does not accept the numbers.** There must be a comma with no space between X and Y, and no commas or points inside the numbers: `688473,4801954`. If the field still does not respond, press `Ctrl+K` (macOS: `Cmd+K`) – the cursor moves to the search bar at the bottom left [2]; type `-6.6746 43.3468` there and choose the suggested line that goes to the coordinate.

**The menu is still in the previous language.** The language changes only after QGIS is restarted.

**The project opened, but the layers are marked with an exclamation mark.** QGIS did not find the files at the recorded path. So the folder was moved and the paths were not `Relative`. Click the mark and show where the file is now; then correct the setting from step 8.

## Try it on your own data

Take the place of your own fire and calculate the zone with the formula from step 5. For the northern hemisphere the code is `32600 + zone`, for the southern `32700 + zone`. Check yourself against the metadata of any Sentinel-2 image over your place: the coordinate reference system is written in its tile name – the first two digits after the letter `T` are the zone number. Ours is tile `T29TPJ`, zone 29.

Take the folders and the naming rule as they are: they do not depend on the place.

## Three questions

1. Why did we choose the coordinate reference system of the images for the project, and not the one in which official Spanish maps are published?

   :::{dropdown} Answer
   An image is a grid of pixels. If the project is in another system, QGIS recalculates the grid on the fly, and the pixels on screen stop matching the pixels in the file. Vector layers are recalculated without loss, so we fit them to the images.
   :::

2. What exactly is stored in the file `bustantigo.qgz`, and what happens if we delete the `data/` folder?

   :::{dropdown} Answer
   The project file holds the list of layers, the paths to them, the styling and the coordinate reference system. It does not hold the data. If `data/` is deleted, the project opens, but the layers are empty, with an exclamation mark.
   :::

3. Why split everything into `data/` and `work/`?

   :::{dropdown} Answer
   `data/` holds only what was downloaded, unchanged; `work/` holds everything we calculated. Then `work/` can be deleted and obtained again from the source data. If that works, the work is reproducible.
   :::

## Three exercises

1. Calculate the UTM zone and the EPSG code for Oviedo, longitude 5.85° W. Do not change the project.

   :::{dropdown} Answer
   `lon = -5.85`; `(-5.85 + 180) / 6 = 29.03`; we drop the fractional part – `29`; plus one – zone `30`; `EPSG = 32600 + 30 = 32630`.
   :::

2. The prologue says that the EFFIS database for Asturias holds 2,693 burn scars, 290 of them in Allande and Tineo. What share is that?

   :::{dropdown} Answer
   `290 / 2693 = 0.108`, that is about 11%: roughly every ninth burn scar of the region in this database.
   :::

3. Open the file `research/data-register.md` in the book's repository and find how many Sentinel-2 products are recorded in it and from which orbit they were acquired.

   :::{dropdown} Answer
   Five products – four at level L2A (3, 8, 10 and 20 April 2026) and one at level L1C (3 April 2026); all from relative orbit R037, tile T29TPJ.
   :::

## What we can do now

- Install QGIS and switch it to English, so that the names on screen match the book and the documentation.
- Set up a project folder so that what we downloaded is kept apart from what we made.
- Give files names that show what is inside and from which date.
- Find the UTM zone number from the longitude and explain why areas need a coordinate reference system in metres.
- Find a place on the map by its coordinates and save the project.

## What we saved

| File | Where |
|---|---|
| `bustantigo.qgz` | `bustantigo/project_qgis/` |
| `log.txt` with the first entry | `bustantigo/` |
| the empty folders `data/`, `work/`, `maps/` | `bustantigo/` |

![The project folder after the lesson](../../images/ch01-01-project-folders.jpg)

## Sources

Background reading: QGIS Documentation. A Gentle Introduction to GIS, 8. Coordinate Reference Systems. <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/coordinate_reference_systems.html> – accessed 2 December 2026.

1. QGIS. Download. <https://qgis.org/download/> – accessed 1 December 2026.
2. QGIS Documentation. User Manual: QGIS GUI. <https://docs.qgis.org/latest/en/docs/user_manual/introduction/qgis_gui.html> – accessed 1 December 2026.
3. European Forest Fire Information System (EFFIS). Burnt areas database, record 294223. <https://forest-fire.emergency.copernicus.eu> – downloaded 19 November 2026.
4. EPSG:32629, WGS 84 / UTM zone 29N. <https://epsg.io/32629> – accessed 1 December 2026.
5. QGIS Documentation. User Manual: Opening Data. <https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html> – accessed 1 December 2026.
6. Instituto Geográfico Nacional. Red de Nivelación de Alta Precisión, línea 403, señal NP1997 (Oviedo): 5° 50′ 52″ W, 43° 21′ 42″ N (ETRS89). <https://datos-geodesia.ign.es/REDNAP/Lin00403/Lin00403.pdf> – accessed 1 December 2026.
