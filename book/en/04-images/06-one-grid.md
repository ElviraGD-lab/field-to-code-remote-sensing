---
title: "4.6 One grid"
site:
  hide_footer_links: true
---

> **Research route.** Stage 4 of 8 – comparable images. We can read reflectance. Today we put all the bands of both dates on one grid. Only then can "after" be subtracted from "before" pixel by pixel.

## Where we are

We have a pair of images, 3 and 10 April, and we can read reflectance in them. But for now each image lives on its own, and each has bands of three sizes: 10, 20 and 60 m. From here on we will calculate with formulas in which bands come together. NBR, for example, takes `B8A` and `B12` from one image, and a difference takes the same pixel on two dates.

A formula works pixel by pixel. So all the bands of both dates must lie on one grid, cell over cell.

The question of the lesson: **how do we make two images comparable pixel by pixel?**

## What we will have at the end

- One SNAP product holding both images: all bands on a 20 m grid, in a 5 × 6 km window around the burn scar.
- The bands in it labelled with the date: `B8A_pre` – before the fire, `B8A_post` – after it.
- A check that the grids match: in one burn scar pixel, both numbers are the same as those we read from the files in the previous lesson.

## Before we start

- SNAP with the products `[1]` (3 April) and `[2]` (10 April) open. If SNAP is closed, we open them again: `File` → `Open Product...` → `MTD_MSIL2A.xml` in the product folder.
- About 50 MB of free space in `bustantigo/work/`.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** We will build the burn scar map from the difference between "before" and "after". If the pixels of the two dates do not lie cell over cell, the difference will compare not the same place but neighbouring ones. At the edge of the burn scar, this gives a false "burn scar" or a false "unburnt" slope. That is why the study plan explicitly requires the bands to be on one 20 m grid.

**What is known.** Sentinel-2 has bands of three pixel sizes [1]:

- 10 m – `B2`, `B3`, `B4`, `B8`;
- 20 m – `B5`, `B6`, `B7`, `B8A`, `B11`, `B12` and the scene classification map (SCL);
- 60 m – `B1`, `B9`.

The bands that matter most to us, `B8A` and `B12`, from which NBR is calculated, and SCL are already at 20 m. So the common grid is 20 m too. The 10 m bands will have to be downsampled, and the 60 m bands upsampled.

The good news: both our images are the same tile, T29TPJ. We saw in the metadata that the tile grid starts at one point, x = 600,000, y = 4,900,020, and both images have the same coordinate reference system. So the pixels of the two dates already lie one above the other. We will not need to shift anything; we only need to bring everything to one size and put it into one product.

**How to downsample and how to upsample** (figure 1).

- **From 10 m to 20 m.** Four 10 m pixels fall into one 20 m pixel. We could take one of them, or their mean. We take the **mean** (`Mean`): that is how an instrument with a 20 m pixel would see this square.
- **From 60 m to 20 m.** One 60 m pixel covers nine 20 m pixels. We take the **nearest** (`Nearest`): each of the nine gets the number of its large pixel. Nothing new is invented: the 60 m bands stay just as coarse; they are simply written on a finer grid.

![Figure 1. Three pixel sizes and one 20 m grid. 10 m bands (B2, B3, B4, B8): four pixels become one – their mean. 20 m bands do not change. 60 m bands: one pixel is copied into nine](../../images/ch04-06-three-grids.svg)

**Why a window.** The tile is 110 × 110 km, and we need the slope. We take the same 5 × 6 km window around the burn scar as for the terrain, only on the image's grid. A product with all the bands of both dates in such a window weighs about 40 MB, not gigabytes: more than two thirds of it is the metadata in the `.dim` file; the bands themselves take about 13 MB. Everything we calculate from here on is calculated in this window.

**What we do** (figure 2). Three operations in SNAP: `Resampling` brings all the bands of an image to 20 m, `Subset` cuts out the window, and `Collocation` puts the two dates into one product. We do the first two for each date.

![Figure 2. The chain of the lesson: each image goes through Resampling (all bands at 20 m) and Subset (a window of 250 × 300 pixels), then Collocation – one product with the bands B8A_pre, B8A_post and the others. Window: x 686000–691000, y 4798900–4804900 (EPSG:32629), columns 4300–4549 and rows 4756–5055 of the 20 m grid](../../images/ch04-06-chain.svg)

**What could mislead us.**

- **A window that is off the grid.** If the edge of the window runs through the middle of a pixel, the program will round it, and the window will shift. So we give the window as pixel numbers, not coordinates.
- **Mixed-up dates.** There are two `B8A` bands in one product. So we give them names with the date straight away: `_pre` and `_post`.
- **The 60 m bands look more detailed than they are.** After upsampling they have 20 m pixels, but no extra detail. We do not use them for the burn scar.

## How to do it

### Step 1. The 3 April image – all bands at 20 m

**Why.** To get an image in which all the bands are the same size.

1. In `Product Explorer` we click once on the product `[1]`.
2. Menu `Raster` → `Geometric` → `Resampling`. The `Resampling` window opens, with two tabs.
3. The `I/O Parameters` tab. `[1]` is selected in `Source Product`. In the `Target Product` section we untick `Save as:` – there is no need to save the whole tile; SNAP will calculate it on the fly. `Open in SNAP` stays ticked.
4. The `Resampling Parameters` tab. In the section `Define size of resampled product` we select `By reference band from source product:` and choose `B8A` in the list next to it. Below, `Resulting target width: 5490` and `Resulting target height: 5490` appear: this is the 20 m grid.
5. In the section `Define resampling algorithm`: `Upsampling method` – `Nearest`; `Downsampling method` – `Mean`; `Flag downsampling method` – `First`. We leave the tick box `Resample on pyramid levels (for faster imaging)` as it is.
6. We click `Run`.

![Figure 3. The Resampling Parameters tab: size by band B8A (5490 × 5490 pixels), Upsampling – Nearest, Downsampling – Mean, Flag downsampling – First](../../images/ch04-06-resampling-parameters.jpg)

**Check.** A product `[3]` has appeared in `Product Explorer`; its name ends in `_resampled`. We click it once, menu `Analysis` → `Information`: `Product scene width` and `Product scene height` are `5490`.

### Step 2. The 10 April image – all bands at 20 m

**Why.** The same for the second date.

1. In `Product Explorer` we click once on the product `[2]`.
2. Menu `Raster` → `Geometric` → `Resampling`.
3. The `I/O Parameters` tab. In `Source Product` we choose `[2]`. We untick `Save as:`; `Open in SNAP` stays ticked.
4. The `Resampling Parameters` tab. We select `By reference band from source product:`, and `B8A` in the list. We check: `Resulting target width: 5490`, `Resulting target height: 5490`.
5. `Upsampling method` – `Nearest`; `Downsampling method` – `Mean`; `Flag downsampling method` – `First`.
6. We click `Run`.

**Check.** A product `[4]` has appeared; its name ends in `_resampled`; `Analysis` → `Information` shows `5490` by `5490`.

### Step 3. The 3 April window

**Why.** To cut a window around the burn scar out of the tile.

We give the window as pixel numbers. We work them out by the rule we used to find a pixel in the previous lesson: the number is the distance from the corner of the tile divided by 20 m.

```
column of x = 686000:  (686000 - 600000) / 20 = 4300
column of x = 691000:  (691000 - 600000) / 20 = 4550, so the last column is 4549
row of y = 4804900:    (4900020 - 4804900) / 20 = 4756
row of y = 4798900:    (4900020 - 4798900) / 20 = 5056, so the last row is 5055
```

1. In `Product Explorer` we click once on the product `[3]`.
2. Menu `Raster` → `Subset...`. The `Specify Product Subset` window opens.
3. The `Spatial Subset` tab, and inside it the `Pixel Coordinates` tab. We type: `Scene start X:` – `4300`, `Scene start Y:` – `4756`, `Scene end X:` – `4549`, `Scene end Y:` – `5055`. We leave `Scene step X:` and `Scene step Y:` at `1`.
4. Below, we check: `Subset scene width:` – `250.0`, `Subset scene height:` – `300.0`.

![Figure 4. The Specify Product Subset window, Pixel Coordinates tab: a window from column 4300 to 4549 and from row 4756 to 5055, 250 × 300 pixels. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-subset-pixels.jpg)

5. The `Band Subset` tab. We click `Select none`, then tick `B1`, `B2`, `B3`, `B4`, `B5`, `B6`, `B7`, `B8`, `B8A`, `B9`, `B11`, `B12` and `quality_scene_classification` – that is SCL. We do not need the angles and the auxiliary layers.

![Figure 5. The Band Subset tab: the bands and quality_scene_classification are ticked, the auxiliary layers are not](../../images/ch04-06-band-subset.jpg)

6. We click `OK`. If SNAP asks whether to add the layers referenced by the masks of the chosen bands, we agree.

**Check.** A product `[5]` has appeared; its name starts with `subset_0_of_`. `Analysis` → `Information`: `Product scene width` – `250`, `Product scene height` – `300`.

### Step 4. The 10 April window

**Why.** To cut the same window out of the second date.

1. In `Product Explorer` we click once on the product `[4]`.
2. Menu `Raster` → `Subset...`.
3. The `Spatial Subset` tab → `Pixel Coordinates`: `Scene start X:` – `4300`, `Scene start Y:` – `4756`, `Scene end X:` – `4549`, `Scene end Y:` – `5055`.
4. We check: `Subset scene width:` – `250.0`, `Subset scene height:` – `300.0`.
5. The `Band Subset` tab: `Select none`, then tick `B1`, `B2`, `B3`, `B4`, `B5`, `B6`, `B7`, `B8`, `B8A`, `B9`, `B11`, `B12` and `quality_scene_classification`.
6. `OK`.

**Check.** A product `[6]` has appeared; its name starts with `subset_1_of_` (SNAP numbers the windows in order), and its size is `250` by `300`.

### Step 5. Two dates in one product

**Why.** To put the windows of the two dates into one product, so that from now on we can calculate with a single formula.

1. Menu `Raster` → `Geometric` → `Collocation`. The `Collocation` window opens.
2. In the `Source Products` section, in the list `Reference (pixel values are conserved):`, we choose `[5]` – the 3 April window. The reference product sets the grid; its numbers do not change.
3. We add `[6]` – the 10 April window – to the `Secondary Products` list: the plus button to the right of the list → `Add product(s)...` → tick `[6]`. We do not tick `Include metadata of secondary in result`.
4. In the section `Renaming of Source Product Components`, both boxes are ticked. In the box `Rename reference components:` we replace whatever is there with `${ORIGINAL_NAME}_pre`. In the box `Rename secondary components:` we type `${ORIGINAL_NAME}_post`. So `B8A` of 3 April becomes `B8A_pre`, and `B8A` of 10 April becomes `B8A_post`.
5. In the `Resampling` section we leave the `Method` box at `Nearest neighbour resampling`. Our grids already match, so there is nothing to recalculate: each pixel is taken as it is.
6. In the `Target Product` section: `Name:` – `s2_pair_20m_window`; `Save as:` is ticked, format `BEAM-DIMAP`. In the `Directory:` box – the folder `bustantigo/work/work`: we keep SNAP products there, separate from the QGIS layers. If there is no such folder yet, we create it inside `bustantigo/work` (in Finder on macOS, in File Explorer on Windows, in the file manager on Linux), then find and choose it with the `...` button to the right of the box. `Open in SNAP 14` is ticked.
7. We click `Run` and wait while the product is written.

![Figure 6. The Collocation window: the reference product is the 3 April window, the secondary one the 10 April window; name s2_pair_20m_window, format BEAM-DIMAP; suffixes _pre and _post; Nearest neighbour resampling](../../images/ch04-06-collocation.jpg)

**Check.** A file `s2_pair_20m_window.dim` and a folder `s2_pair_20m_window.data` have appeared in `bustantigo/work/work/`. In `Product Explorer` there is a new product, `[7]`; its `Bands` branch holds the bands `B1_pre` … `B12_pre` and `B1_post` … `B12_post`, with wavelengths in brackets. The pixel classes are in the folders `*quality*_pre` and `*quality*_post`, next to the folders of auxiliary layers. The 10 April image may also have layers without a band number at the end of the list (for example, `aod550_post`, `z_post`). These are auxiliary layers of the image; we do not need them, and they do no harm.

![Figure 7. The product s2_pair_20m_window in Product Explorer: the bands of both dates with the suffixes _pre and _post](../../images/ch04-06-pair-bands.jpg)

The `BEAM-DIMAP` format is SNAP's own format: a `.dim` file with the metadata and a `.data` folder with the bands. This is our working product; the results for the book and the paper we will later save as GeoTIFF.

### Step 6. We check that the grids match

**Why.** To make sure that the same pixel on the two dates is the same place.

1. In `Product Explorer` we open `[7]` → `Bands` and double-click `B8A_pre`. An image of the window opens. Then we double-click `B8A_post`: a second image opens.
2. We switch between the two image tabs. Roads, field edges and ridges stay in the same places and do not jump. Only the burn scar changes: on `B8A_post` it is dark.

![Figure 8. B8A_post (left) and B8A_pre (right) in one product: ridges and valleys in the same places, the burn scar dark only after the fire. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-pre-post.jpg)

3. Menu `View` → `Tool Windows` → `Pixel Info`. A window opens with the sections `Position` and `Bands`.
4. We move the mouse over the `B8A_post` image towards our burn scar pixel until the `Position` section shows `Map-X` near `688550` and `Map-Y` near `4802050`. At that moment, the `Image-X` and `Image-Y` rows show `127` and `142`.

**Check.** In the `Bands` section: `B8A_pre` – `0.23670`, `B8A_post` – `0.04610`. Next to them is `dl`: this is how SNAP writes "no units" – reflectance is a share. These are the same numbers we got from the files in the previous lesson: 3367 and 1461 by the rule (DN − 1000) / 10,000. So the 3 April pixel and the 10 April pixel in our product are the same place, and the numbers in them have not changed.

Neighbouring burn scar pixels have their own numbers, but the picture is the same. For example, in pixel `Image-X` 130, `Image-Y` 103 (`Map-X` 688610, `Map-Y` 4802830), `Pixel Info` shows `B8A_pre` – `0.26490`, `B8A_post` – `0.05690` (figure 9): about 21% of the reflectance is left after the fire.

![Figure 9. Pixel Info over burn scar pixel 130, 103: Map-X 688610, Map-Y 4802830; B8A_pre 0.26490, B8A_post 0.05690. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-pixel-info.jpg)

The pixel number matches too: in the tile it was column 4427 and row 4898, and the window starts at column 4300 and row 4756. 4427 − 4300 = 127, 4898 − 4756 = 142.

### Step 7. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## One grid — <today's date>
- Resampling (both images): reference band B8A, 20 m, 5490 x 5490; upsampling Nearest, downsampling Mean
- Subset (both images): columns 4300-4549, rows 4756-5055 = x 686000-691000, y 4798900-4804900 (EPSG:32629), 250 x 300 pixels; bands B1-B12 (no B10) and quality_scene_classification
- Collocation: reference 3 April (_pre), secondary 10 April (_post), nearest neighbour; saved as work/work/s2_pair_20m_window.dim (BEAM-DIMAP)
- check, burn pixel 688550, 4802050 (window pixel 127, 142): B8A_pre 0.2367, B8A_post 0.0461 = values read from the files
```

## What we got and what it means

We have one product, `s2_pair_20m_window`, holding both images. All the bands of both dates are on one 20 m grid, in a 5 × 6 km window around the burn scar, and each band is labelled with its date. We checked on a burn scar pixel: the numbers are the same as in the source files, and the pixel is the same.

For the work ahead, this means that any formula applied to this product compares the same place on the ground. This is where we will start: the spectrum of a point before and after, and the cloud and shadow masks; then the sample for checking the map, and only after it NBR and the difference.

**The limits of the result.** We downsampled the 10 m bands to 20 m and lost their detail. For the burn scar this does not matter: `B8A` and `B12` are 20 m anyway. The 60 m bands have been upsampled but are still coarse: we do not use them for the burn scar. The window is 5 × 6 km: anything beyond its edge is not in this product.

## Three questions

1. Why bring the bands onto one grid if both images are the same tile?

   :::{dropdown} Answer
   Their grid corners match, but within each image the bands come in three sizes – 10, 20 and 60 m. Formulas calculate pixel by pixel, so all the bands must be the same size, and the two dates must be in one product.
   :::

2. Why do we downsample the 10 m bands with the mean, and upsample the 60 m bands with the nearest?

   :::{dropdown} Answer
   The mean of four 10 m pixels is what an instrument with a 20 m pixel would see. When upsampling, there is nowhere to get new detail from, so each small pixel gets the number of its large one.
   :::

3. Why do we give the window as pixel numbers rather than coordinates on the map?

   :::{dropdown} Answer
   A pixel number is always whole, and the window fits the grid exactly. A coordinate may fall in the middle of a pixel, and the program will round the window its own way.
   :::

## Why we can trust it

- **One grid, according to the metadata [2].** Both images are tile T29TPJ, with the same grid corner, 600,000 and 4,900,020, and the same coordinate reference system. We shifted nothing; we only downsampled, upsampled and cut.
- **The pixel was checked with a number.** In the burn scar pixel, the product gave 0.2367 and 0.0461 – exactly what we read from the files in QGIS in the previous lesson.

## Worth knowing

Next to `B8A` in the product is `B8` – also near infrared, 842 nm instead of 865. If we open `B8_pre` and `B8_post` and hover over the same burn scar pixel, `Pixel Info` shows `0.22300` and `0.04410`. The numbers are slightly different: `B8` is a 10 m band, and in our product its pixel is the mean of four. But the fire shows in it just the same: about 20% of the reflectance is left after the fire, as in `B8A`. For the burn scar we still take `B8A`: it is narrower, it lies at 20 m like `B12`, and it is the band we put into the NBR formula – that is what the study plan says.

## Programmer's tips

- **A window as pixel numbers.** The number is the distance from the corner of the tile divided by the pixel size. Then the window fits the grid exactly.
- **Dates in band names.** `_pre` and `_post` tell us at once which is "before" and which is "after".
- **We do not save what is large.** SNAP keeps the whole tile after `Resampling` on the fly, without writing it to disk. We save only the small result.
- **`Pixel Info` shows both the coordinates and the numbers** of all the open bands under the mouse.

## New terms

| Term | Plain explanation |
|---|---|
| Resampling (`Resampling`) | bringing bands to one pixel size |
| Downsampling | making one large pixel from small ones; for us, their mean (`Mean`) |
| Upsampling | making small pixels from a large one; for us, a copy of the nearest (`Nearest`) |
| Window (`Subset`) | a rectangle cut out of an image |
| Collocation (`Collocation`) | putting two products on one grid in one product |
| Reference product | the product whose grid is kept; its numbers do not change |
| `BEAM-DIMAP` | SNAP's own format: a `.dim` file and a `.data` folder |
| `Pixel Info` | a SNAP window: the coordinates and band numbers under the mouse |

## Possible mistakes

**`B8A` is not in the list in `Resampling`.** `By reference band from source product:` is not selected. Select it, and the list becomes active.

**`Subset scene width` is `251`, not `250`.** `Scene end X` says `4550`. The last column is `4549`: columns are counted from zero, and 4300…4549 is 250 columns.

**`Collocation` says the products are incompatible, or there are no `_post` bands.** The wrong product went into `Secondary Products`. There should be two windows – `subset_0_of_…` and `subset_1_of_…` – not the original products.

**`Pixel Info` shows `0.22300` and `0.04410`, not `0.23670` and `0.04610`.** `B8` is open, not `B8A`. The names in `Product Explorer` look alike: `B8_pre (842.0 nm)` and `B8A_pre (865.0 nm)`.

**`Pixel Info` has no `B8A_pre`.** `Pixel Info` shows only open bands. Open `B8A_pre` with a double-click.

**SNAP takes a long time after `Subset`.** It is calculating `Resampling` on the fly for the chosen window. This takes up to a minute; it is still faster than saving the whole tile.

## Try it on your own data

Make the same kind of product for the pair of images of your own fire. If your "before" and "after" images come from different tiles, the grids will not match by themselves: then the reference product in `Collocation` will bring them together, and you need to check this against a road or a field edge. Compare the number in one pixel of the product with the number from the file.

## Three exercises

1. The window starts at column 4300. What number does column 4419 have in the window – the second point inside the burn scar from the previous lesson?

   :::{dropdown} Answer
   4419 − 4300 = 119.
   :::

2. How many 20 m pixels are in the window, and what area is that?

   :::{dropdown} Answer
   250 × 300 = 75,000 pixels. A 20 × 20 m pixel is 400 m², so in total 30,000,000 m², that is, 30 km² – the same 5 × 6 km.
   :::

3. Open `quality_scene_classification_pre` and `quality_scene_classification_post` and look at our burn scar pixel in `Pixel Info`. What numbers are there?

   :::{dropdown} Answer
   3 April – `4`, 10 April – `7`. What the SCL classes mean, and why the burn scar got class 7, we will look at when we build the cloud and shadow masks.
   :::

## What we can do now

- Bring all the bands of an image to one pixel size and choose the method: the mean for downsampling, the nearest for upsampling.
- Cut a window exactly on the grid, with pixel numbers.
- Put two dates into one product and label the bands with the date.
- Check the collocation with a number in one pixel.

## What we saved

| File | Where |
|---|---|
| the pair 3 and 10 April on a 20 m grid, a 5 × 6 km window | `bustantigo/work/work/s2_pair_20m_window.dim` and `.data` |
| the parameters and the check | `bustantigo/log.txt` |

## Sources

Background reading [SN]: ESA. SNAP Help: Resampling, Subset, Collocation, Pixel Info (built-in help of SNAP 14, menu `Help`).

1. ESA, Copernicus SentiWiki. Sentinel-2 MSI: spectral bands and their spatial resolution (10, 20 and 60 m). <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 14 December 2026.
2. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 and 10 April 2026. Contains modified Copernicus Sentinel data (2026).
