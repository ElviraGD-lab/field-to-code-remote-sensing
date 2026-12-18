---
title: "4.4 SNAP: open the product"
---

> **Research route.** Stage 4 of 8 – comparable images. The products are on the disk. Today we open them in SNAP and read the metadata of each image. The metadata show whether these two images can be compared.

## Where we are

Both images of the pair are on our disk, in `bustantigo/data/s2_<date>/`: 3 April, before the fire, and 10 April, after it. We know what is inside a `.SAFE` folder: bands at three pixel sizes, masks, the product metadata `MTD_MSIL2A.xml` and the tile metadata `MTD_TL.xml`.

So far, everything we know about the images we have read in their names and on the browser's product cards: both are level L2A, both are from orbit `R037`, both are tile `T29TPJ`, and both were processed with the same processing baseline. That is how we chose the pair. But a name is only the label on the cover. We have not yet opened the metadata itself.

Today we open it. For this we need a program that can read whole Sentinel-2 products – SNAP. The question of the lesson: **what does an image know about itself – and can its metadata confirm that our two images are comparable?**

## What we will have at the end

- SNAP installed, with both products open in it.
- We know where SNAP keeps information about a product: the `Information` window and the `Metadata` branch.
- The metadata of both images brought together in one "before" and "after" table.
- We know how the pair is the same, how it differs, and what that means for the burn scar map.

## Before we start

- About 2 GB of free space for SNAP.
- The two `.SAFE` folders in `bustantigo/data/s2_<date>/`.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** We will build the burn scar map by comparing the two images pixel by pixel: what a place was like on 3 April and what it became by the 10th. Such a comparison is fair only if both images were made the same way. Otherwise a difference in the numbers may come not from the fire but from the way the images were taken.

What exactly must match? We go through it one by one, because each condition has its own reason.

- **Processing level.** L1C is top-of-atmosphere reflectance, L2A is surface reflectance. If we compare L1C with L2A, the air gets into the difference.
- **Processing baseline.** From time to time ESA changes the software that turns raw data into a product. The same image processed with different baselines gives slightly different numbers.
- **Orbit and flight direction.** From the same orbit the satellite looks at the slope from the same side and at the same angle, and passes over it at the same time of day. Shadows depend on the sun: in a week it has hardly moved, so the shadows on the slope fell almost the same way.
- **Grid.** To compare pixel with pixel, the pixels of both images must be in the same coordinate reference system and on the same grid.

Some of this we already know from the name. But the name is built from the metadata, and the metadata is the primary source. And the metadata holds things the name does not: the flight direction, the coordinate reference system, the exact time our tile was imaged. So we check against the metadata.

**Why SNAP.** The metadata is a text file, and any editor can open it. But it has hundreds of lines, and searching them by eye is slow and unreliable. QGIS can show the bands, but it does not lay out Sentinel-2 metadata in an orderly way. SNAP (Sentinel Application Platform) is made by the European Space Agency precisely for Sentinel images. It reads the `.SAFE` folder by itself: it shows the bands and lays out the metadata as a tree in which every row is labelled. All the next steps with the images – one grid, the spectrum of a point, indices – we will also do in SNAP. The program is free and runs on Windows, macOS and Linux; the current version on the ESA website is 14.0.0 [1].

**What could mislead us.**

- **The cloud cover in the metadata is for the whole scene.** It is the share of cloud over the whole square of about 110 × 110 km. It tells us nothing about our slope; we checked the clouds over the area by eye.
- **There are two acquisition times, not one.** The satellite does not image a square but a long strip, flying from north to south. The product name and the product metadata record the start of the whole strip. The satellite imaged our tile later, and that time is recorded in the tile metadata. For the slope, the second one is what matters.
- **Times are in UTC.** Local time in Asturias in April is two hours ahead.
- **The two satellites are twins, not copies.** Sentinel-2A and Sentinel-2B fly in the same orbit, but each has its own instrument, and their bands differ slightly in wavelength [2]. If the images of the pair were taken by different satellites, we record it.

## How to do it

### Step 1. We install SNAP

**Why.** To get the program in which we will work with the images for the rest of the book.

1. We open the SNAP download page: <https://step.esa.int/main/download/snap-download/>.
2. In the table we find the row **Sentinel Toolboxes**. It includes the tools for radar and optical images; we need the optical ones for Sentinel-2 [1]. In this row we take the installer for our system:
   - **Windows** – the `.exe` file;
   - **macOS** – the `.dmg` file. There are two: for Apple processors (ARM) and for Intel. To see which processor you have, open the Apple menu → `About This Mac`, and look at the `Chip` or `Processor` line;
   - **Linux** – the `.sh` file.
3. We run the downloaded file and go through the installer, accepting the defaults. If the installer offers to configure Python, we skip it: there is no programming in this book.
4. We start SNAP. **macOS:** folder `Applications` → `esa-snap` → `snap`. **Windows:** `Start` menu → `SNAP`. **Linux:** the SNAP icon in the applications menu.

**Check.** The SNAP window has opened. On the left is the `Product Explorer` panel – the list of open products, empty for now. If the panel is not there, we open it from the menu `View` → `Tool Windows` → `Product Explorer`.

### Step 2. We open the 3 April product

**Why.** To load the whole product into SNAP: all the bands and the metadata.

A product is a folder, but SNAP opens a file. Which file should we choose? The one from which the program will find everything else. That is the metadata `MTD_MSIL2A.xml` [3]: it records where every band and every mask is.

1. Menu `File` → `Open Product...`.
2. In the `Open Product` window we go to `bustantigo/data/s2_<date>/` and into the folder `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE`.
3. In it we choose the file `MTD_MSIL2A.xml` and click `Open`.

![The Open Product window in SNAP: the folder of the 3 April product is open, and the metadata file MTD_MSIL2A.xml is selected](../../images/ch04-04-open-product.jpg)

Opening takes up to a minute: SNAP reads the metadata and assembles the product from it.

**Check.** A row has appeared in `Product Explorer`: `[1] S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931`. `[1]` is the product's number in SNAP: products are numbered in the order they are opened.

### Step 3. What is inside the product in SNAP

**Why.** To compare what SNAP shows with the `.SAFE` folder we went through, and to understand where everything is now.

1. We click the triangle to the left of `[1]`. The product opens into branches: `Metadata`, `Index Codings`, `Vector Data`, `Tie-Point Grids`, `Bands`, `Masks`. Today we need two of them – `Metadata` and `Bands`.
2. We open `Bands`.

![Product Explorer: product [1] is open; the Bands branch holds folders of auxiliary layers and the bands from B1 (443 nm) to B12 (2190 nm)](../../images/ch04-04-product-explorer.jpg)

**Check.** At the bottom of the `Bands` branch are the bands with their wavelengths: `B1 (443.0 nm)`, `B2 (490.0 nm)` … `B8A (865.0 nm)`, `B9 (945.0 nm)`, `B11 (1610.0 nm)`, `B12 (2190.0 nm)`. There is no `B10` – it is not part of an L2A product. Above the bands are folders of auxiliary layers: sun and viewing angles (`sun`, `view`), quality, cloud and snow masks.

Here is what is important to understand. In the `.SAFE` folder the bands were in three folders – `R10m`, `R20m`, `R60m` – and many bands were in more than one of them. SNAP shows each band once, at its native resolution: `B4` at 10 m, `B12` at 20 m, `B9` at 60 m. The result is a product with bands of different sizes. We will meet this again when we bring them onto one grid.

### Step 4. The `Information` window: the essentials of the product

**Why.** To get the essentials in one table before going into the metadata.

1. In `Product Explorer` we click once on the `[1]` row, so that it is selected.
2. Menu `Analysis` → `Information`.

![The Information window for the 3 April product: name, type S2_MSI_Level-2A, product reader, scene size of 10980 × 10980 pixels, start time of acquisition](../../images/ch04-04-information.jpg)

**Check.** We read the rows:

| Row | Ours | What it is |
|---|---|---|
| `Product type:` | `S2_MSI_Level-2A` | Sentinel-2, MSI instrument, level L2A |
| `Product reader:` | `Sentinel-2 MSI L2A - Native resolutions - WGS84 / UTM zone 29N` | how SNAP read the product |
| `Product scene width:` | `10980 pixels` | the width of the scene in 10 m pixels |
| `Product scene height:` | `10980 pixels` | the height of the scene |
| `Product start time (UTC):` | `03-APR-2026 11:21:09.024000` | the start of the strip |

Two rows are worth reading carefully. `Product reader` tells us how SNAP opened the product: "Native resolutions" – each band at its own native resolution, exactly what we saw in `Bands`; "WGS84 / UTM zone 29N" – in which coordinate reference system. And the size: 10,980 pixels of 10 m is 109.8 km. That is the very square of "about 110 by 110 km" that the `Zoom to product` button showed us in the browser.

### Step 5. The product metadata: level, baseline, satellite, orbit

**Why.** To read in the primary source what so far we have known only from the name.

1. In `Product Explorer` we open `Metadata`. Inside are three branches: `Level-2A_User_Product` – the product metadata, `Level-2A_DataStrip_ID` – information about the acquisition strip, and `Granules` – the metadata of our tile.
2. We open `Level-2A_User_Product` → `General_Info`.
3. We double-click `Product_Info`. A tab `[1] Product_Info` opens on the right – a table with the columns `Name`, `Value`, `Type`.

![The Product_Info tab: start time, level Level-2A, type S2MSI2A, processing baseline 05.12; the Datatake, Query_Options and Product_Organisation rows can be expanded](../../images/ch04-04-product-info.jpg)

**Check.** We read:

| Row | Ours | What it is |
|---|---|---|
| `PRODUCT_START_TIME` | `2026-04-03T11:21:09.024Z` | the start of the strip, UTC |
| `PROCESSING_LEVEL` | `Level-2A` | processing level |
| `PRODUCT_TYPE` | `S2MSI2A` | product type |
| `PROCESSING_BASELINE` | `05.12` | processing baseline |

The level and baseline are the same as in the name (`MSIL2A`, `N0512`). Now the satellite and the orbit. They are one row up, in `Datatake`. A datatake is one continuous acquisition session: the satellite switches its instrument on and images a strip as it flies.

4. In the same table we double-click the `Datatake` row. It opens in its own tab, `[1] Datatake`.

**Check.** We read:

| Row | Ours | What it is |
|---|---|---|
| `SPACECRAFT_NAME` | `Sentinel-2B` | the satellite |
| `DATATAKE_SENSING_START` | `2026-04-03T11:21:09.024Z` | the start of the datatake |
| `SENSING_ORBIT_NUMBER` | `37` | relative orbit |
| `SENSING_ORBIT_DIRECTION` | `DESCENDING` | flight direction: descending, from north to south |

Notice that the start of the datatake and the start of the product are the same time, 11:21:09. This is the start of the strip. And the flight direction was not in the name – the metadata has added it: the satellite was flying from north to south.

### Step 6. The tile metadata: when our tile was imaged and on which grid

**Why.** To find out when our own tile was imaged, and the grid its pixels lie on.

The strip starts somewhere far to the north. The satellite reaches our tile later. That time is recorded not in the product metadata but in the tile metadata.

1. In `Metadata` we open `Granules` → `Level-2A_Tile_29TPJ`.
2. We double-click `General_Info`. We read the `SENSING_TIME` row.

**Check.** Ours is `2026-04-03T11:29:12.231297Z`. Our tile was imaged at 11:29:12 UTC – eight minutes after the start of the strip. This is when our slope was imaged.

Now the grid.

3. In `Level-2A_Tile_29TPJ` we open `Geometric_Info` and double-click `Tile_Geocoding`.
4. We read the rows `HORIZONTAL_CS_NAME` and `HORIZONTAL_CS_CODE`.
5. The same table has three `Size` rows and three `Geoposition` rows – one for each pixel size: 10, 20 and 60 m. We double-click the first `Geoposition` and read `ULX` and `ULY`.

![The Tile_Geocoding tab: three Size rows and three Geoposition rows (one per pixel size), coordinate reference system WGS84 / UTM zone 29N, code EPSG:32629](../../images/ch04-04-tile-geocoding.jpg)

**Check.**

| Row | Ours | What it is |
|---|---|---|
| `HORIZONTAL_CS_NAME` | `WGS84 / UTM zone 29N` | coordinate reference system |
| `HORIZONTAL_CS_CODE` | `EPSG:32629` | its code |
| `ULX` | `600000` | x of the tile's upper-left corner, m |
| `ULY` | `4900020` | y of the tile's upper-left corner, m |

`EPSG:32629` is exactly the coordinate reference system of our QGIS project and our vector layers. So the image will fit our layers without reprojection, and the pixels will not need to be recalculated.

We also check that our slope really is in this tile. The tile starts at x = 600,000 and runs 109,800 m east, to 709,800. From y = 4,900,020 it runs 109,800 m south, to 4,790,220. Our slope is at about x = 688,600 and y = 4,801,800. It is inside, about 11.6 km from the southern edge of the tile.

### Step 7. The same for the 10 April image

**Why.** To get the same metadata for the second image of the pair, and compare.

1. Menu `File` → `Open Product...`. We go to `bustantigo/data/s2_<date>/S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE`, choose `MTD_MSIL2A.xml` and click `Open`. `[2]` appears in `Product Explorer`.
2. We click once on `[2]`. Menu `Analysis` → `Information`. We read `Product type:`, `Product scene width:`, `Product scene height:`, `Product start time (UTC):`.
3. In `[2]` we open `Metadata` → `Level-2A_User_Product` → `General_Info` and double-click `Product_Info`. We read `PROCESSING_LEVEL` and `PROCESSING_BASELINE`. In the same table we double-click `Datatake` and read `SPACECRAFT_NAME`, `SENSING_ORBIT_NUMBER`, `SENSING_ORBIT_DIRECTION`.
4. In `[2]` we open `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` and double-click `General_Info`. We read `SENSING_TIME`.
5. In the same place we open `Geometric_Info` and double-click `Tile_Geocoding`. We read `HORIZONTAL_CS_CODE`.

**Check.** We bring both sets of metadata together in one table:

| | Pre-fire image | Post-fire image |
|---|---|---|
| Satellite | Sentinel-2B | Sentinel-2A |
| Start of the strip, UTC | 3 April 2026, 11:21:09 | 10 April 2026, 11:21:31 |
| When our tile was imaged, UTC | 11:29:12 | 11:29:33 |
| Processing level | Level-2A | Level-2A |
| Processing baseline | 05.12 | 05.12 |
| Relative orbit | 37 | 37 |
| Flight direction | DESCENDING | DESCENDING |
| Coordinate reference system | EPSG:32629 | EPSG:32629 |
| Scene size, 10 m pixels | 10980 × 10980 | 10980 × 10980 |

### Step 8. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## SNAP: open product — <today's date>
- SNAP <version>; both products opened from MTD_MSIL2A.xml
- pre-fire  S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931: Sentinel-2B, strip start 11:21:09 UTC, tile sensed 11:29:12 UTC, Level-2A, baseline 05.12, orbit 37 DESCENDING, EPSG:32629, 10980 x 10980
- post-fire S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511: Sentinel-2A, strip start 11:21:31 UTC, tile sensed 11:29:33 UTC, Level-2A, baseline 05.12, orbit 37 DESCENDING, EPSG:32629, 10980 x 10980
- pair: same level, processing, orbit, direction and grid; different satellites (twins) -> a limit to note
- tile 29TPJ upper-left corner 600000 / 4900020 m; the slope is inside, about 11.6 km from the southern edge
```

In place of `<version>` we write the SNAP version from the menu `Help` → `About`.

## What we got and what it means

The metadata of the two images matched in everything that makes them comparable. The level is the same – surface reflectance, without the air. The processing software is the same, so the numbers were calculated the same way. The orbit and flight direction are the same: the satellite looked at the slope from the same side and at the same angle. And the sun hardly moved in a week, so the shadows fell almost the same way. The coordinate reference system and the grid are the same, and it is our project's grid. Even the time our tile was imaged is almost the same: 11:29 on both days.

For the burn scar map, this means the main thing: the difference between the two images on our slope will come from what happened on the ground, not from how the images were taken.

There is one difference: the images were taken by different satellites, Sentinel-2B and Sentinel-2A. They are twins in the same orbit, but each has its own instrument, and the bands differ slightly. Fire changes the reflectance of the slope several times over, while the difference between the instruments is much smaller. So for the burn scar map this is a small correction. But we do not hide it; we record it as a feature of the pair: if the result turns out to be borderline, we will know where to look.

**Limits.** The metadata tells us how the image was made. Whether the sky was clear over the slope it does not say – that we checked by eye. And how a number stored in a band file becomes reflectance, we will look at separately.

## Three questions

1. Why read the metadata if almost everything important is in the product name?

:::{dropdown} Answer
The name is built from the metadata, and the metadata is the primary source. And it holds things the name does not: the flight direction, the time our tile was imaged, the coordinate reference system, the size and position of the tile.
:::

2. Why do we call 11:29 the acquisition time, and not 11:21, which is in the name?

:::{dropdown} Answer
11:21 is the start of the datatake from which the satellite images the whole strip. It imaged our tile eight minutes later, at 11:29; that time is recorded in the tile metadata.
:::

3. The scene cloud cover on 10 April is 43%. Why is this image still usable?

:::{dropdown} Answer
This share is calculated over the whole scene of about 110 × 110 km. There were no clouds over our slope – we checked this by eye in true colour and in `SWIR`.
:::

## Why we can trust it

- **The information comes from the primary source.** We read the metadata of the products and tiles themselves, not the labels attached to them.
- **Two routes agreed.** Everything that was in the name and on the browser's product card – satellite, start of acquisition, level, orbit, processing baseline – the metadata confirmed.
- **The numbers agree with each other.** 10,980 pixels of 10 m gave 109.8 km – the same square as in the browser. The tile's corner and size gave the boundaries, and our slope lies inside them.

## Worth knowing

Look at the times our tile was imaged: 11:29:12 on 3 April and 11:29:33 on 10 April. Two different satellites, a week apart, yet almost the same time. This is no coincidence. The Sentinel-2 orbit is sun-synchronous: heading south, the satellite always crosses the equator at 10:30 local solar time [2]. So it passes over the same place at the same time of day every time. That is why, on nearby days of the same season, the sun stands almost the same way at the moment of acquisition, and such images can be compared with each other. From season to season, though, the height of the sun changes a lot.

## Programmer's tips

- **We open a product through its metadata.** `MTD_MSIL2A.xml` is SNAP's way into the product; there is no need to open the bands one by one.
- **`Analysis` → `Information`** shows the essentials of whatever is selected: a product or a band.
- **The number `[1]`, `[2]`** is the product's number in this SNAP session. When several products are open, it shows which one we are working with.
- **Metadata is a tree.** We search by meaning: about the product – `Level-2A_User_Product`; about the datatake – `Datatake`; about the tile, its time and coordinates – `Granules`.

## New terms

| Term | Plain explanation |
|---|---|
| SNAP (Sentinel Application Platform) | ESA's free program for working with Sentinel images |
| `Product Explorer` | the SNAP panel with the list of open products and their contents |
| Metadata | information about data: who imaged and processed it, when and how; in SNAP, the `Metadata` branch |
| Datatake | continuous imaging of one strip, from switching the instrument on to switching it off |
| Flight direction (`DESCENDING`) | the satellite flies from north to south; `ASCENDING` – from south to north |
| Sun-synchronous orbit | an orbit on which the satellite passes over every place at the same local time |

## Possible mistakes

**`Product Explorer` is empty after `Open`.** The wrong file was chosen. Open it again and choose `MTD_MSIL2A.xml` at the top level of the `.SAFE` folder, not a file from `GRANULE`.

**The `Information` window is empty or shows a band.** The wrong row is selected. Click once on the product row `[1]` and open `Analysis` → `Information` again.

**Double-clicking `Product_Info` did not open anything.** Click on the word itself, not on the triangle next to it.

**macOS will not let you open SNAP the first time.** Open `Applications` → `esa-snap`, right-click `snap` and choose `Open`.

## Try it on your own data

Open the products of your own fire in SNAP and bring their metadata together in the same kind of table. If the orbits differ, record it: images from different orbits look at the slope at different angles. If the processing baselines differ, record that too: the numbers in the bands were calculated differently.

## Three exercises

1. In the `Bands` branch of product `[1]`, select the band `B12` and open `Analysis` → `Information`. What is its raster size? Why is it not 10980?

:::{dropdown} Answer
`Raster width:` and `Raster height:` are 5490. Band `B12` is imaged with a 20 m pixel, and 5490 × 20 m is the same 109.8 km.
:::

2. Find the scene cloud cover in the metadata of the 10 April product: `Level-2A_User_Product` → `Quality_Indicators_Info`, row `Cloud_Coverage_Assessment`. Does it match the cloud cover on the browser's product card?

:::{dropdown} Answer
`43.175372` – the same number as in the browser's `PRODUCT INFO` window.
:::

3. Our slope is at about x = 688,600, y = 4,801,800. How many kilometres is it from the eastern edge of the tile? (Think back to how coordinates relate to metres in the UTM system.)

:::{dropdown} Answer
The eastern edge of the tile is at x = 709,800. 709,800 − 688,600 = 21,200 m, about 21 km.
:::

## What we can do now

- Install SNAP and open a Sentinel-2 product in it through its metadata.
- Find the essentials of a product in the `Information` window.
- Read the level, processing baseline, satellite, orbit and flight direction in the product metadata, and the time the tile was imaged and the coordinate reference system in the tile metadata.
- Check with the metadata that a pair of images can be compared, and record how the pair differs.

## What we saved

| File | Where |
|---|---|
| the metadata of the pair: satellite, time, processing, orbit, coordinates | `bustantigo/log.txt` |

## Sources

Background reading [SN]: ESA. SNAP Help: Product Explorer; Product/Band Information (built-in help of SNAP 14, menu `Help`).

1. ESA STEP. SNAP Download: version 14.0.0; Sentinel Toolboxes installers for Windows, macOS (ARM and Intel) and Linux. <https://step.esa.int/main/download/snap-download/> – accessed 14 December 2026.
2. ESA, Copernicus SentiWiki. Sentinel-2 Mission: sun-synchronous orbit, 10:30 mean local solar time at the descending node; two satellites in the same orbit; spectral characteristics of the S2A, S2B and S2C instruments. <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 14 December 2026.
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 and 10 April 2026, files `MTD_MSIL2A.xml` and `MTD_TL.xml`. Contains modified Copernicus Sentinel data (2026).
