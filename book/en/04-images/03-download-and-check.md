---
title: "4.3 Download and look inside"
---

> **Research route.** Stage 4 of 8 – comparable images. We can look at images in the browser. Today we download both products and see what is inside. From here on we work with numbers, not with a picture.

## Where we are

The pair of images for the burn scar map is chosen: 3 and 10 April 2026, tile `T29TPJ`. So far we have looked at them in Copernicus Browser, while the data themselves stayed on the server. From now on we will do the calculations ourselves, on our own computer. So we need the images on our own disk. The question of the lesson: how do we download exactly our product, and what is inside it?

## What we will have at the end

- Two Sentinel-2 L2A products in the project folder `bustantigo/data/`.
- Confidence that we downloaded exactly what we need: the right day, the right tile, our slope inside.
- An understanding of what is in a product folder and where to find the bands we already know.

## Before we start

- A browser and a Copernicus Data Space account.
- About 4 GB of free space: two archives of about 1 GB each and two unzipped folders of the same size.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** Everything we calculate from here on – indices, differences, the burn scar map – will be calculated from these two products. So it matters that we download exactly the products we chose, and that we know what is in them.

**What can go wrong.** We can go wrong in two places. The first is downloading the wrong thing: the neighbouring tile, another day, another processing level. In the list of products, almost identical names sit one under another. The second is an incomplete download. Then the archive will be corrupt.

**How we will check ourselves.**

- *Is it the right product?* We compare the name (the day, the level `MSIL2A`, the tile `T29TPJ`) and check on the map that the product footprint covers our slope. Copernicus Browser shows this footprint by itself.
- *Is it complete?* Here the archive itself helps us. A `.zip` archive records a checksum for each file – a short number calculated from the file's contents [2]. When unzipping, the program recalculates it and compares the two. If the download broke off or the file is damaged, unzipping stops with an error. If it unzips without errors, the files are complete.

## How to do it

### Step 1. We find the products for the day

**Why.** To see all the products acquired over the slope on the day we need, and choose ours.

1. We open Copernicus Browser: <https://browser.dataspace.copernicus.eu>. We sign in with our account – the name shows at the top left.
2. In the `Go to Place` box at the top right we type `Bustantigo` and choose Bustantigo in Allande from the list.
3. On the left is the `VISUALISE` tab. In the `DATA COLLECTIONS` section we choose `Sentinel-2`, and under it `Sentinel-2 L2A`.
4. We click the date and choose 3 April 2026 in the calendar. The image for that day appears on the map.
5. Under the green button `Show latest date` we click the link `Find products for current view`. If the link is not visible, we open the date block with the arrow on the right.

The `SEARCH` tab opens on the left: `Showing 2 results`. These are all the products of the day that touch what is currently on the map. Each card has a small picture, the product name, the satellite (`Mission`), the instrument (`Instrument`), the size (`Size`) and the acquisition time (`Sensing time`) [1].

### Step 2. We check that this is our product

**Why.** So as not to download the neighbouring tile.

1. We move the mouse over the card `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE`. The product footprint lights up on the map – a green fill with a dashed edge.
2. We look: the frame of our area is entirely inside the footprint. The footprint is large: from the coast in the north to far south of the frame.

![The list of products for 3 April 2026, with the mouse on the T29TPJ card: the product footprint is highlighted, and the frame of the area (yellow) is entirely inside it. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-03-products-april-3-tpj.jpg)

3. We move the mouse over the first card, `…_T29TPH_…`. A different footprint lights up – to the south. Its northern edge runs across the southern end of our frame: the neighbouring tile only touches the area at its edge, and we do not need it.

![The same list, with the mouse on the T29TPH card: the footprint of the neighbouring tile lies further south and touches only the southern end of the frame. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-03-products-april-3-tph.jpg)

**Check.** We read the name of our product piece by piece:

| Piece of the name | What it means |
|---|---|
| `S2B` | the satellite Sentinel-2B |
| `MSIL2A` | the MSI instrument, level L2A – surface reflectance, after atmospheric correction |
| `20260403T112109` | start of the strip, 3 April 2026, 11:21:09 UTC (our tile was imaged a little later, at 11:29) |
| `R037` | relative orbit 37 |
| `T29TPJ` | our tile |
| `20260403T153931` | the time the product was put together on the ground |

The card shows `Size`: `887MB`.

### Step 3. Three buttons on the card

At the bottom right of the card there are three icons [1]:

- **"i" in a circle – `Product info`.** Opens the product record: everything known about it. We already looked up the scene cloud cover here when we chose the images.
- **A crosshair – `Zoom to product`.** Moves the map so that the whole product is in view.
- **A down arrow – `Download product`.** Downloads the product.

1. We click the crosshair. The map zooms out, and the whole tile comes into view – a square of roughly 110 by 110 km. Our slope is a tiny piece of it.
2. We click the down arrow. A progress bar appears under the card [1]. While it runs, we can go on using the browser. When the bar reaches the end, the archive will be in the downloads folder (`Downloads`).

**Check.** The downloads folder holds a `.zip` file with `T29TPJ_20260403` in its name.

### Step 4. We put it into the project and unzip it

**Why.** To put the product where it will live for the whole project – "as it arrived", in a folder named with the download date.

1. In `bustantigo/data/` we create a folder `s2_<date>`, where `<date>` is today's date in the form `2026-12-13`. This is how we keep all downloaded data.
2. We move the archive there.
3. We unzip it. **macOS:** double-click the archive. **Windows:** right-click → `Extract All…` → `Extract`. **Linux:** right-click → `Extract Here` (in newer versions of Files, `Extract`).
4. We keep the archive next to it: as long as it is there, the product can always be unzipped again.

**Check.** Unzipping finished without an error message. Next to the archive there is now a folder whose name is the product name with `.SAFE` at the end. If unzipping stopped with an error, the archive is corrupt: we move it to `archive/` and download it again.

### Step 5. The second product: 10 April

1. In the `VISUALISE` tab we choose 10 April 2026 in the calendar and click `Find products for current view`.
2. On this day the list is longer: `Showing 6 results`. Two satellites passed over our region that day: Sentinel-2A on orbit `R037` (strip started at 11:21) and Sentinel-2B on orbit `R137` (at 11:06). Hence products from different tiles and two overpasses. We need one of them: `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE`. We move the mouse over it and check that the frame of the area is inside the highlighted footprint. `Size`: `991MB`.

![The list of products for 10 April 2026: six products from two overpasses; the mouse is on the T29TPJ card of orbit R037, and the frame of the area is inside the footprint. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-03-products-april-10.jpg)

3. We click the down arrow and wait for the download to finish.
4. We move the archive into the same folder, `bustantigo/data/s2_<date>/`, and unzip it: macOS – double-click, Windows – `Extract All…`, Linux – `Extract Here` (or `Extract`).

**Check.** It unzipped without an error, and there is a second `.SAFE` folder next to the first. The satellite here is different – `S2A`: the twin of Sentinel-2B, on the same orbit.

### Step 6. We look inside

**Why.** To know where everything is, so that later we do not have to search at random.

We open the folder of the 3 April product. At the top level there are:

| What | What it is |
|---|---|
| `…-ql.jpg` | a small picture of the whole tile. It opens with a double-click – a handy way to see quickly what we downloaded |
| `MTD_MSIL2A.xml` | the product record: satellite, time, level, cloud cover, the rules for converting the numbers into reflectance |
| `manifest.safe` | the inventory: a list of all the product's files |
| `INSPIRE.xml` | a short description of the product for European data catalogues |
| `GRANULE` | the image of our tile itself – the main thing |
| `DATASTRIP` | information about the whole acquisition strip from which the tile was cut |
| `HTML`, `rep_info` | housekeeping: a description page and the schemas the record files follow |

We go into `GRANULE`. There is one folder there, `L2A_T29TPJ_A047396_20260403T112705` – our tile. Inside it:

| What | What it is |
|---|---|
| `IMG_DATA` | the bands – what we downloaded it for |
| `QI_DATA` | quality: reports on the checks, and masks |
| `AUX_DATA` | weather and atmosphere data used for the atmospheric correction |
| `MTD_TL.xml` | the tile record: projection, sun angles |

We open `IMG_DATA`. It has three folders, one for each pixel size:

| Folder | What is in it | Size for us |
|---|---|---|
| `R10m` | 7 files: bands `B02`, `B03`, `B04`, `B08` and three more layers | 566 MB |
| `R20m` | 14 files: bands `B05`, `B06`, `B07`, `B8A`, `B11`, `B12`, plus `B02`–`B04` coarsened to 20 m, `B01` resampled to the 20 m grid, and the layers | 303 MB |
| `R60m` | 15 files: almost all the bands at 60 m (except `B08`), including `B09`, and the layers | 44 MB |

![The folder of the 10 April product in Finder (list view): GRANULE → L2A_T29TPJ_… → IMG_DATA → R20m – the bands at 20 m, the layers AOT, SCL, TCI, WVP and their sizes](../../images/ch04-03-safe-r20m.jpg)

Each band is a separate file. The name tells us everything: `T29TPJ_20260403T112109_B12_20m.jp2` – tile, acquisition time, band, pixel size. The `.jp2` extension is the JPEG 2000 format: a picture compressed without losing any of the numbers [S2].

Besides the bands, these folders hold ready-made L2A layers:

- `TCI` – the image in true colour (true colour image), as we saw it in the browser;
- `SCL` – the scene classification map: for each pixel it says what is there – cloud, shadow, vegetation, bare soil, water, snow;
- `AOT` – how much aerosol (haze, dust) there was in the air;
- `WVP` – how much water vapour there was.

`AOT` and `WVP` are what the atmospheric correction "took off" the image to get surface reflectance.

Now `QI_DATA`. Here are the reports (`…_QUALITY.xml`) and the masks – pictures that mark the places we cannot trust, or must treat with care:

- `MSK_CLDPRB` – the probability of cloud in each pixel;
- `MSK_SNWPRB` – the probability of snow;
- `MSK_DETFOO` – which detector imaged where (one per band);
- `MSK_QUALIT` – bad pixels in each band.

![The QI_DATA folder of the 10 April product: quality reports (XML) and masks – clouds, snow, detectors, bad pixels in each band](../../images/ch04-03-qi-data.jpg)

**Check.** The bands we need are all there: `B04` and `B08` in `R10m`, `B8A`, `B11` and `B12` in `R20m`, and the scene classification map `SCL` is also in `R20m`.

### Step 7. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Download — <today's date>
- folder: data/s2_<date>/ (zip kept next to the .SAFE)
- S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE: 887MB, slope inside footprint, unzipped without errors
- S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE: 991MB, slope inside footprint, unzipped without errors
- bands we need: R10m B04 B08; R20m B8A B11 B12 SCL
- rule: nothing is saved inside a .SAFE folder; our results go to work/
```

## What we got and what it means

Both products of the pair are on our disk. We know they are the right ones: the name, the day, the tile and the footprint on the map all matched what we chose. And we know they are complete: the archives unzipped without errors. We know where the bands for the burn scar map are, and where the scene classification map is, which we will use to discard clouds and shadows.

**Limits.** The unzipping check tells us that the files arrived undamaged. It says nothing about the quality of the image itself – clouds, shadows, haze. We check that by eye and with the scene classification map.

## Three questions

1. Why did we move the mouse over the card, rather than just downloading the first product in the list?

:::{dropdown} Answer
Two tiles touch the area, and the first in the list is the neighbouring `T29TPH`, which touches only the southern end of the frame. The footprint on the map shows at once which tile covers the whole area.
:::

2. How did we know the archive downloaded undamaged, without calculating anything ourselves?

:::{dropdown} Answer
The archive records a checksum for each file. The unzipping program recalculates it and compares the two by itself. If it unzips without errors, the files are complete.
:::

3. Why are the 20 m bands enough for the slope?

:::{dropdown} Answer
The slope is a few square kilometres, which at 20 m is thousands of pixels. All the bands we need (`B8A`, `B11`, `B12`, `SCL`) come at 20 m, and the files are much lighter: our `B04` at 10 m is 93 MB, and at 20 m, 26 MB.
:::

## Why we can trust it

- **It is the right product.** The name, acquisition time and tile were read on the product card, and the product footprint was shown on the map by Copernicus Browser itself.
- **The files are complete.** The server wrote the checksum of each file into the archive, and the unzipping program checked it [2].
- **The folder contents come from our own disk.** All the names, file counts and folder sizes in the tables are taken from our 3 April product [3].

## Worth knowing

Look at the folder sizes: 566, 303 and 44 MB. The `R60m` folder holds more files than `R10m`, yet it is almost thirteen times smaller. It is all down to pixel size. A 60 m pixel has 36 times the area of a 10 m pixel, so a tile has 36 times fewer pixels. Hence a simple rule: the most detailed band is the heaviest. For a slope of a few square kilometres, 20 m is enough for us – and the files will be light.

## Programmer's tips

- **Move the mouse over the card before downloading.** The footprint on the map shows at once whether this is the right tile. It is quicker than reading the name.
- **The archive is "as it arrived" too.** We keep it next to the folder: as long as it is there, the product can be unzipped again without downloading.
- **Not a single file of our own goes into the product folder.** Programs sometimes offer to save a result "next to the source", that is, inside the `.SAFE`. We always choose `work/`.
- **The `…-ql.jpg` picture** is the quickest way, a month from now, to remember which product is in the folder.

## New terms

| Term | Plain explanation |
|---|---|
| Archive (zip) | a single file into which a whole folder is packed; this is how a product arrives from the server |
| Checksum | a short number calculated from a file's contents; if the file changes, so does the number |
| `.SAFE` | the folder of a Sentinel-2 product: bands, records, masks, inventory |
| `Zoom to product` | the crosshair button: show the whole product on the map |
| `Download product` | the arrow button: download the product |
| `TCI` | a ready-made image in true colour |
| `SCL` | the scene classification map: what is in each pixel (cloud, shadow, vegetation, soil, water, snow) |
| `AOT`, `WVP` | aerosol and water vapour – what the atmospheric correction took off |
| Mask | a picture that marks pixels of a certain kind (cloud, snow, bad data) |

## Possible mistakes

**The downloads folder holds a folder straight away, not an archive.** Safari unzips downloads by itself. No harm done: it unzipped, so the files are complete. Move the `.SAFE` folder to `bustantigo/data/s2_<date>/`.

**Unzipping stopped with an error.** The archive is corrupt or not fully downloaded. Move it to `archive/` and download it again.

**The frame of the area is not inside the footprint.** You have chosen the neighbouring tile (`T29TPH`) or a product from another overpass. Take the card with `R037` and `T29TPJ` in its name.

**On Windows, the `.SAFE` folder ended up inside another folder named after the archive.** That is how Windows unzips. Move the `.SAFE` folder into `s2_<date>`, and the empty folder into `archive/`.

## Try it on your own data

For your own fire, choose a day by your own rules, find the products with the `Find products for current view` link, move the mouse over each card and find the one whose footprint covers your area. If your area lies on the border between two tiles, you will need both.

## Three exercises

1. Open the `…-ql.jpg` of the 10 April product. Find the clouds on it. Where are they in relation to our slope?

:::{dropdown} Answer
The picture shows the whole tile, and the scene cloud cover on 10 April is 43%, so there are clouds on it. We find the slope by the shape of the valleys, checking against the map in the browser: there are no clouds over the slope – which is why this day was chosen.
:::

2. In the `R20m` folder of the 3 April product, find the bands the `SWIR` layer in the browser is built from.

:::{dropdown} Answer
`B12`, `B8A` and `B04`: `T29TPJ_20260403T112109_B12_20m.jp2`, `…_B8A_20m.jp2`, `…_B04_20m.jp2`.
:::

3. How does an L1C product differ from an L2A product in its `IMG_DATA` folder? (Think back to how the processing levels differ.)

:::{dropdown} Answer
In L1C all the bands are in one folder, each at its own native resolution, and among them is `B10`, the band for cirrus clouds. In L2A the bands are split into `R10m`, `R20m` and `R60m`, there is no `B10`, but there are the atmospheric correction layers: `SCL`, `AOT`, `WVP`.
:::

## What we can do now

- Find all the products of a given day over our area, and pick ours by its footprint on the map.
- Use the three buttons on a product card: the record, show on the map, download.
- Keep downloads "as they arrived", and understand that unzipping without errors is an integrity check.
- Find the bands, the scene classification map, the masks and the records in a `.SAFE` folder.

## What we saved

| File | Where |
|---|---|
| two archives and two `.SAFE` folders (3 and 10 April) | `bustantigo/data/s2_<date>/` |
| names, sizes, which bands are where | `bustantigo/log.txt` |

## Sources

Background reading [S2]: ESA, Copernicus SentiWiki. Sentinel-2 Products: the SAFE format, the `manifest.safe` file, the `GRANULE` folder with JPEG 2000 images and quality reports. <https://sentiwiki.copernicus.eu/web/s2-products> – accessed 13 December 2026.

1. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (search result cards; the `Product info` and `Download` buttons; the progress bar). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> – accessed 13 December 2026. The labels `Zoom to product` and `Download product` as shown in Copernicus Browser 1.67.0, 13 December 2026.
2. PKWARE. APPNOTE.TXT — .ZIP File Format Specification, 4.1.5: the integrity of each file in an archive is ensured by a CRC-32 checksum. <https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT> – accessed 13 December 2026.
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 and 10 April 2026 – names, sizes, folder contents. Contains modified Copernicus Sentinel data (2026).
