---
title: "7.4 PlanetScope: spring and late summer"
---

> **Research route.** Stage 7 of 8 – the vegetation calendar. From the laser survey we determined the height of the vegetation in each cell and divided the cells into classes: trees, shrub and low vegetation. Height does not allow the last class to be divided further: grass and bare ground are equally low. In this lesson we bring in a second source of data, satellite images, and use them to calculate the vegetation index NDVI for spring and for late summer.

## Where we are

By this point each cell of the study land received a height class on the three dates of the laser survey. On unburnt land almost half the cells belong to the "low vegetation" class, and another quarter to the "no vegetation points" class.

What lies in these cells, pasture or bare ground, cannot be determined from the laser survey. Yet it is precisely this that two questions of our study are about: whether pasture remains after fire and whether the share of bare ground increases.

The question of the lesson: **what images are needed to tell a green surface from one that is not green, and what is the vegetation index NDVI?**

## Why this matters for the study

Shepherds burn the slope so that grass for livestock will grow in place of the shrub. A few years after a fire two outcomes are possible. If grass grows in place of the shrub, the slope has become pasture, as the shepherds intended. If stone and bare ground remain, the slope is losing its soil.

These two outcomes cannot be told apart by the height of the vegetation. What distinguishes them is the spectral composition of the reflected light, that is, how the surface reflects light of different wavelengths. This is what we shall measure.

## What we will have at the end

- Seven PlanetScope images with usable data masks in the folder `data/planet_<date>/`. They cover six dates: spring and late summer of 2021, 2024 and 2026.
- Six NDVI rasters on the analysis grid with a 2.5 m cell: `work/ndvi_2021_spring.tif`, `ndvi_2021_summer.tif`, `ndvi_2024_spring.tif`, `ndvi_2024_summer.tif`, `ndvi_2026_spring.tif`, `ndvi_2026_summer.tif`.
- A zone layer `work/ndvi_zones_fixed.gpkg` with two features: all the study land and the unburnt land.
- Six layers `work/zonal_ndvi_<year>_<season>.gpkg` with tables: the number of cells with a value and the median NDVI on all the study land and on the unburnt land for each date.
- A selection table: which day was taken in each window and why the others were rejected.

What we will learn: to choose an image by a rule written before the search; to calculate a vegetation index; to exclude clouds with a mask; to move a raster onto the analysis grid; to perform the same operation on several rasters in batch mode.

In this lesson we only measure. Each cell will receive an NDVI value, but we shall not yet call it grass or bare ground. That requires a threshold value: an NDVI value below which the surface is assigned to bare ground and above which to grass. The threshold cannot be set arbitrarily. It is determined from reference areas, that is, from places where we know what is on the ground: a road, a rock, a meadow. We shall deal with this later, and the threshold will be recorded before we calculate the answers to the questions of the study.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project must contain the layers `square_10km`, `land_10km`, `unburnt_land_10km` and `veg_height_2021`.
- The file `work/square_10km_wgs84.geojson`: the study square in geographic coordinates.
- Access to Planet images. The company provides it free of charge through its Education and Research programme, but only to a university email address and only for non-commercial work [2]. Without such access, the lesson can be followed with Sentinel-2 images: the sequence of actions is the same, with a spatial resolution of 10 m instead of 3 m. We have already gone through the search and download of Sentinel-2 images when we prepared the images of the fire.
- About 1 GB of free disk space.

## Research

### Why another satellite is needed

We built the fire map from Sentinel-2 images. Their spatial resolution is 10 m: one pixel describes a piece of land 10 × 10 m, that is, a hundred square metres. The analysis grid is sixteen times more detailed; its cell is 2.5 × 2.5 m. Patches of bare ground on the slope are often less than ten metres across. On a Sentinel-2 image such a patch falls into one pixel together with the grass and bushes around it, and it cannot be picked out.

So to measure greenness we use PlanetScope imagery. Its spatial resolution is about 3 m, close to the cell of our grid, and the same place is revisited almost daily [3]. PlanetScope is not one satellite but a constellation of a large number of small spacecraft.

Such detailed and frequent imagery has its limitations. The product we shall order contains four spectral bands, whereas Sentinel-2 has thirteen. In addition, images of different dates are taken by different spacecraft and at different solar elevations, so the same surface may appear with slightly different brightness on them. For our task these data are sufficient: we need two bands, red and near infrared, and one index. The difference in brightness between images we shall take into account later, when we determine threshold values separately for each image.

### What NDVI is

When we studied light and reflectance, we examined the spectral signature of a green leaf from the USGS spectral library. In the red range, at a wavelength of 0.665 µm, the leaf reflected 0.099 of the incident light: chlorophyll absorbs red light most strongly. In the near infrared range, at a wavelength of 0.833 µm, the same leaf reflected 0.847: this radiation is scattered by the cells of the leaf. In a living leaf the reflectance in the two ranges differs by a factor of eight and a half.

A surface without green vegetation shows no such difference. Bare ground and stone reflect red and near infrared light almost equally.

The vegetation index NDVI (Normalized Difference Vegetation Index) is based on this difference:

NDVI = (NIR − Red) / (NIR + Red)

In the formula, `Red` is the reflectance in the red band and `NIR` the reflectance in the near infrared band. The numerator is the difference between the two bands: the more green vegetation, the larger it is. The denominator is the sum of the same bands. Division by the sum is called normalisation. It weakens the influence of overall illumination: the same grass on a sunlit slope and on a shaded one reflects different amounts of light, but its ratio of difference to sum stays close. The value of NDVI always lies between −1 and 1.

We calculate NDVI for surfaces whose reflectance we have already taken from the USGS spectral library.

| Surface | Red, 0.665 µm | NIR, 0.833 µm | NIR − Red | NIR + Red | NDVI |
|---|---|---|---|---|---|
| fresh oak leaf | 0.10 | 0.85 | 0.75 | 0.95 | 0.79 |
| chamise shrub | 0.07 | 0.25 | 0.18 | 0.32 | 0.56 |
| dry grass | 0.23 | 0.31 | 0.08 | 0.54 | 0.15 |
| dry silt (bare ground) | 0.49 | 0.53 | 0.04 | 1.02 | 0.04 |

We check the first row: 0.85 − 0.10 = 0.75; 0.85 + 0.10 = 0.95; 0.75 / 0.95 = 0.79.

Three conclusions follow from the table. First, the green leaf and the living shrub have a high NDVI: 0.79 and 0.56. Second, dry grass has a low one, 0.15, although it too is a plant: it contains no chlorophyll, and it reflects red light almost as much as near infrared. Third, bare ground has an NDVI close to zero. Consequently, NDVI characterises not the presence of plants in general but the amount of green, photosynthesising vegetation.

The samples in the library were not taken from our slope, so the values on the images will be different. The relationship between the surfaces will be preserved.

In its structure the NDVI formula is the same as that of the burn index NBR: in both cases the difference between two bands is divided by their sum. What differs is the bands and the task. NBR shows whether the vegetation has burnt. NDVI shows how much green vegetation there is in a pixel.

### Why two images a year are needed

An NDVI value describes the state of the surface on the day of the image. One day is not enough to tell grass from evergreen shrub: in spring both are green, and their NDVI values are close.

The difference appears if the same place is compared in two seasons. Grass on the slope turns yellow towards the end of summer, and its NDVI falls. Gorse and heather stay green all year round, and their NDVI hardly changes. Bare ground has a low NDVI in any season.

| What is in the cell | NDVI in spring | NDVI in late summer |
|---|---|---|
| grass | high | noticeably lower |
| evergreen shrub | high | high |
| bare ground, stone | low | low |

So the study plan specifies two images a year: one in spring, from April to June, and one in late summer, in August or September [4]. The years are also set by the plan: the years of the laser surveys from 2021 onwards, that is, 2021 and 2024, and 2026 after the fire. This gives six dates in all.

### The rule for choosing the image

The PlanetScope constellation images the slope almost daily, so each of the six time windows contains dozens of images. We need one.

Choosing by eye introduces a systematic error known in every field of science: without noticing it, the researcher favours data that agree with his or her expectations. We, for example, expect grass to turn yellow by late summer, and of two August images we would be inclined to choose the one on which the slope looks yellower. To exclude this error, the rule for choosing the image was recorded in the study plan before the catalogue was consulted [4]. The rule consists of three conditions, applied in order.

1. **The image covers the whole 10 × 10 km square.** If one image does not cover the square, two images of the same day and the same spacecraft are taken: their illumination conditions and instrument are the same.
2. **There are no clouds, haze or cloud shadows over the square.** We check this condition ourselves, on the preview image. The cloud cover stated in the catalogue is calculated for the whole image, and the image is much larger than our square: with low overall cloud cover, a cloud may lie precisely over the slope.
3. **Of the days that meet the first two conditions, the one closest to the middle of the window is taken:** to 15 May for spring and to 31 August for late summer. This places images of different years on similar days of the season.

### The usable data mask

Even a good image contains areas unsuitable for measurement: a small cloud, its shadow, haze. NDVI can be calculated over them, but the value obtained will describe the cloud, not the ground surface.

For such cases Planet supplies a second file with each image – the usable data mask UDM2 (Usable Data Mask). The mask is a raster with the same grid as the image. Its pixels record not measurements but information about quality. In the first band of the mask, the value 1 means that the image pixel is clear: it contains no cloud, haze, cloud shadow or snow. The value 0 means that at least one of these interferences is present [5].

We calculate NDVI only in the pixels where the first band of the mask holds 1. The other pixels are given no value. A pixel without a value states directly that there are no data, whereas a number calculated from a cloud would look like a real measurement.

### What could mislead us

- **The difference in brightness between images.** From image to image the spacecraft, the elevation of the Sun above the horizon and the state of the atmosphere change. So the same surface has a slightly different NDVI on two images, even if it has not itself changed. Hence a rule for later: the threshold value is determined for each image separately.
- **Topographic shadows.** The mask excludes cloud shadows but not the shadows of mountains. With a low Sun, north-facing slopes are less well lit than south-facing ones, and measurements on them are less reliable.
- **The weather of the year.** In a dry summer the whole slope is less green than in a wet one. This change has nothing to do with fires. Unburnt land helps to tell it apart: the weather acts on it in the same way as on burnt land.
- **Mixed pixels.** A 3 m pixel can contain a bush and the stone next to it at the same time, and the NDVI of such a pixel is intermediate. The smaller the patches of bare ground, the harder they are to distinguish.
- **Licence conditions.** The images are provided for non-commercial scientific work. We do not pass the image files on to others or put them in a public repository. Figures, numbers and tables derived from the images may be published [2].

## The whole path of the lesson as one story

1. **We find** one day in each of the six windows in the Planet catalogue, using the rule for choosing the image.
2. **We order** all the images found in a single order, clipped to the study square.
3. **We load** all the images and all the masks into the project and give the layers short names.
4. **We check** one image and its mask: we read the raster properties and see what is marked in the mask.
5. **We calculate NDVI** for all seven images in batch mode.
6. **We merge** the two NDVI rasters for 5 September 2026 into one.
7. **We move** the six NDVI rasters onto the analysis grid, also in batch mode.
8. **We prepare the zones:** a layer of two polygons, all the study land and the unburnt land.
9. **We calculate**, for each date and each zone, the number of cells with a value and the median NDVI, in batch mode, and record the result in the log.

Layer names in the project:

| Layer name | Contents |
|---|---|
| `ps_2021_spring` … `ps_2026_summer_b` | seven images, four spectral bands each |
| `udm_2021_spring` … `udm_2026_summer_b` | seven usable data masks |
| `ndvi3m_ps_2021_spring` … `ndvi3m_ps_2026_summer` | NDVI on the image grid, pixel size 3 m |
| `ndvi_2021_spring` … `ndvi_2026_summer` | six NDVI rasters on the analysis grid, cell 2.5 m |
| `land_10km_one` | the study land as one feature |
| `ndvi_zones` | two features: all the study land and the unburnt land |
| `ndvi_zones_fixed` | the same two features with fixed geometry; the statistics are calculated on this layer |
| `zonal_ndvi_2021_spring` … `zonal_ndvi_2026_summer` | the same two features with the NDVI statistics of one date |

Each layer name must occur only once in the project. Batch mode relies on this rule: QGIS builds the names of the results from the names of the input layers.

## How to do it

### Step 1. We find the images

**What we do and why.** We search in Planet Explorer. This is Planet's web application in which images of a given area for a given period can be found, examined in reduced form and ordered [6]. In this step we apply the rule for choosing the image to each of the six windows and record which day was chosen and which days were rejected.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | browser | open <https://www.planet.com/explorer/> and log in to the account | a map and a search panel on the left |
| 2 | area of interest | upload the file `bustantigo/work/square_10km_wgs84.geojson` (the application accepts GeoJSON, Shapefile and KML files [6]) | the study square is shown on the map |
| 3 | filters | choose the PlanetScope image type and limit cloud cover to 20% | the list of images has shortened |
| 4 | dates | set the first window: from 1 April to 30 June 2021 | a list of days for which there are images |
| 5 | list | look through the days starting from the one closest to 15 May, alternately in both directions; for each day turn on the preview and examine the square | it can be seen whether there are clouds and haze over the square |
| 6 | the first day that meets all three conditions | add the image to the order; write down the date and the image identifier | the image is in the order |
| 7 | dates | repeat actions 4–6 for the other five windows | six dates in the order |

The result of the selection is given in the table. The last column lists the days that lie closer to the middle of the window than the chosen one, and the reason why each of them does not meet the second condition.

| Window | Day chosen | Days from the middle of the window | Conditions over the square | Days rejected |
|---|---|---|---|---|
| spring 2021 | 20 May 2021 | 5 | no clouds | – |
| late summer 2021 | 25 August 2021 | 6 | no clouds | 31 August – a strip of haze inside the square; 28 August – reduced contrast over the whole square; 26 August – haze; 30 August, 3 and 4 September – clouds inside the square; 29 August – a strip of cloud or haze in the east of the square; 27 August and 5 September – the square is not fully covered (35% and 77%); 1 and 2 September – no scenes |
| spring 2024 | 1 June 2024 | 17 | one small cloud with its shadow near the eastern edge | 9 May – cloud cover; 29 April – clouds inside the square |
| late summer 2024 | 26 August 2024 | 5 | no clouds | 27 August – scattered clouds |
| spring 2026 | 20 May 2026 | 5 | no clouds | – |
| late summer 2026 | 5 September 2026 | 5 | no clouds; the square is covered by two images of one pass | 31 August – clouds |

The image identifiers are recorded in the data register of the study [7].

**What we saw and what it means.** In five windows out of six there was a day that met all three conditions. In spring 2024 there was no cloud-free day with full coverage of the square: April and May over Asturias were cloudy. We chose a day with one small cloud, which will be excluded by the mask. This is a departure from the second condition, and it is recorded in the study plan [4].

The spring window of 2026 begins on 10 April, not on the 1st. The fire took place on 6 April, and we need the state of the slope after the fire.

### Step 2. We place the order

**What we do and why.** The images found must be obtained as files. Three parameters are set in the order: the product, the format and the area. They determine whether the six dates will be comparable with one another and how much will be deducted from the account quota.

**Data**

- **PlanetScope images, the "surface reflectance" product, four bands:** blue, green, red and near infrared. Pixel size 3 m. Each image comes with a usable data mask UDM2 [3, 5].
- **Source:** Planet's catalogue, the Planet Explorer application.
- **Downloaded:** 28 December 2026.
- **How much:** seven images clipped to the 10 × 10 km square; four files per image.
- **Where we keep it:** `bustantigo/data/planet_<date>/`, for example `planet_2026-12-28`.
- **Licence:** Education and Research programme, non-commercial scientific work only; the image files are not passed on or published [2]. Credit line under figures: "Image © <year> Planet Labs PBC".

| No. | Where | What to do | Why |
|---|---|---|---|
| 1 | search panel, at the bottom | click `Order Scenes` | the order window opens |
| 2 | delivery method | choose `Direct download`, format `GeoTIFF` | the files will be saved on our computer |
| 3 | product | choose four-band surface reflectance, `Surface Reflectance - 4 band`, together with the UDM2 mask | the red and near infrared bands are part of the four-band product of all PlanetScope spacecraft, so all the dates will be uniform |
| 4 | tools | turn on clipping to the area of interest, `Clip` | without clipping the whole image is delivered, 300 to 600 km²; with clipping only the square of 100 km² |
| 5 | order window | check the amount that will be deducted from the quota and click `Order` | the order takes a few minutes to prepare |
| 6 | orders page | download the files to the folder `bustantigo/data/planet_<date>/` | four files per image |

The files of one image:

| File | Contents |
|---|---|
| `…_3B_AnalyticMS_SR_clip.tif` | the image: surface reflectance, four bands |
| `…_3B_udm2_clip.tif` | the usable data mask, eight bands |
| `…_metadata.json` | metadata: time of acquisition, spacecraft, solar elevation |
| `…_3B_AnalyticMS_metadata_clip.xml` | the same metadata in extended form |

**Check.** The folder contains seven images and 28 files. There are six dates but seven images: on 5 September 2026 one image does not cover the whole square, and by the first condition of the rule two images of one pass were taken.

### Step 3. We load all the images and masks

**What we do and why.** Before calculating anything, we load all fourteen rasters into the project and replace the long file names with short layer names. Short names are needed for two reasons: the year and season can be seen in them at once, and in the following steps QGIS will build the names of the results from them automatically.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | QGIS | open the project; menu `View` → `Hide All Layers`; turn on the `square_10km` layer | the study square on the map |
| 2 | menu `Layer` → `Add Layer` → `Add Raster Layer…` | the `…` button in the `Raster dataset(s)` line; in the folder `bustantigo/data/planet_<date>/` select all fourteen `.tif` files → `Open` → `Add` → `Close` | fourteen new layers in the `Layers` panel |
| 3 | `Layers` panel | rename each layer according to the table below: right-click → `Rename Layer` | fourteen layers with short names |
| 4 | `Layers` panel | untick all the `udm_…` layers | the masks are loaded but hidden |

| Beginning of the file name | Date of acquisition | Image layer (`…AnalyticMS_SR_clip`) | Mask layer (`…udm2_clip`) |
|---|---|---|---|
| `20210520_111905_49_2401` | 20 May 2021 | `ps_2021_spring` | `udm_2021_spring` |
| `20210825_103018_41_2434` | 25 August 2021 | `ps_2021_summer` | `udm_2021_summer` |
| `20240601_103324_08_24c3` | 1 June 2024 | `ps_2024_spring` | `udm_2024_spring` |
| `20240826_113221_40_2523` | 26 August 2024 | `ps_2024_summer` | `udm_2024_summer` |
| `20260520_120242_18_24f7` | 20 May 2026 | `ps_2026_spring` | `udm_2026_spring` |
| `20260905_111901_43_255f` | 5 September 2026 | `ps_2026_summer_a` | `udm_2026_summer_a` |
| `20260905_111903_78_255f` | 5 September 2026 | `ps_2026_summer_b` | `udm_2026_summer_b` |

The first eight characters of the file name are the date of acquisition, as year, month, day.

**Check.** The `Layers` panel holds seven `ps_…` layers and seven `udm_…` layers. Each `ps_…` layer lies inside the `square_10km` square. The layers `ps_2026_summer_a` and `ps_2026_summer_b` cover the square only together.

### Step 4. We check one image and its mask

**What we do and why.** Before the calculation we must make sure that we understand the contents of the files correctly: how many bands the image has, in what order they lie, what the raster grid is and what is marked in the mask. We do the check on the spring 2024 image. We chose it deliberately: it has a cloud, and it shows how the mask works.

We open the raster properties: right-click the `ps_2024_spring` layer → `Properties…` → the `Information` tab.

| Property | Value | Explanation |
|---|---|---|
| `Width`, `Height` | 3334, 3335 | 10 km at a pixel size of 3 m – about 3,333 pixels |
| `Pixel Size` | 3, −3 | pixel size 3 m |
| `CRS` | EPSG:32629 | WGS 84 / UTM, zone 29; the study system is EPSG:25829, and the difference between them is less than a metre |
| `Data type` | UInt16 | unsigned integers |
| bands | `blue`, `green`, `red`, `nir` | the red band is the third, the near infrared the fourth |

The bands record surface reflectance: the share of the incident light reflected by the ground surface, after atmospheric correction, that is, after the influence of the atmosphere has been removed. The values are stored not as fractions of one but as integers: the share is multiplied by a constant factor, the same for all bands. This factor does not affect NDVI. It appears in both the numerator and the denominator of the formula and cancels out in the division.

Then we examine the mask. We tick the `udm_2024_spring` layer; in the layer properties, on the `Symbology` tab, we choose `Render type`: `Singleband gray` and `Gray band`: `Band 1`. Pixels with the value 1 are shown in white, those with the value 0 in black.

**What we saw and what it means.** Near the eastern edge of the square the image shows a white cloud and a dark shadow next to it. In the mask this place has large black patches corresponding to the cloud and the shadow. Besides these, the mask has marked a few small patches elsewhere in the square: the algorithm assigned them to cloud, shadow or haze. The rest of the mask is white. The mask marks the areas we see on the image and adds doubtful places to them, so the selection of pixels can be entrusted to it. We exclude all the marked pixels without examining each case separately.

![Figure 1. The udm_2024_spring layer, first band: the square almost entirely white, with a few black patches near the eastern edge and in the middle.](../../images/ch07-04-01-mask.jpg)

*Figure 1. The usable data mask of the image of 1 June 2024, first band. White pixels are clear; black ones are excluded: the cloud and its shadow near the eastern edge and a few small patches. Screenshot by the author, QGIS. UDM2 mask for a PlanetScope image, © 2024 Planet Labs PBC.*

After the check we untick the `udm_2024_spring` layer.

### How the batch processing window is organised

The next three calculations are carried out in batch mode, which we used when processing the sheets of the laser survey. Before filling in the tables, we recall how the window is organised and note two of its features: because of them it is easy to introduce an error into the table that the program will not report.

The batch processing window is opened with the `Run as Batch Process…` button in the tool window [1]. It contains a table: each row describes one run of the tool, each column one of its parameters. At first the table has one row.

On the left the rows are numbered. Number 1 belongs to the row with the `Autofill…` buttons, so the first row of data has the number 2 in the window. In this lesson we count only the rows of data: the first, the second and so on.

- **The `Autofill…` button** is below the name of each column. It opens a menu. The `Fill Down` item copies the value of the first row into all the rows below. The `Select from Open Layers…` item exists only in columns in which a layer is chosen. It opens the `Multiple selection` window with an alphabetical list of the layers of the project. The ticked layers are written into the column from top to bottom, starting from the first empty cell; if there are not enough rows, QGIS adds them itself.
- **The icons above the table.** When the pointer hovers over an icon, a tooltip with its name appears: `Add row` adds a row, `Remove row(s)` deletes the selected rows, `Toggle advanced mode` shows the columns of the advanced parameters. The last icon exists only for tools that have such parameters.
- **The last column is the result file.** The `…` button in its cell opens a menu; the `Select File/Folder…` item opens the file save window. After the `Save` button the `Autofill settings` window appears. The `Do not autofill` mode writes the name into this cell only. The `Fill with parameter values` mode fills the whole column: in each row the value of the chosen parameter from the same row, for example the name of the input layer, is added to the beginning of the name we typed.
- **The `Load layers on completion` box** below the table: the results of all the rows are added to the project.

The first feature. In a column where a layer is required, the first cell is not empty: QGIS inserts one of the project's layers into it in advance, and most often it is not the layer we need. So in the first row we choose the necessary layer ourselves, from the cell's list, and add the other layers through `Select from Open Layers…`: they will occupy the rows starting from the second.

The second feature. The `Fill with parameter values` mode takes the name of a layer only when it is unique in the project. If two layers have the same name, a long internal layer identifier goes into the file name instead of the name. So before each batch run we check in the `Layers` panel that the layer names are not repeated.

Before pressing `Run`, the filled table must be read row by row and compared with the control table of the step. A wrong layer in a cell does not produce an error message: the calculation is carried out, but it refers to another date.

### Step 5. We calculate NDVI for all the images

**What we do and why.** For each of the seven images the same calculation must be performed: apply the NDVI formula where the mask allows a measurement, and leave the pixel without a value where it does not. These are seven identical runs of one tool, so we carry them out in batch mode.

QGIS has several tools called `Raster calculator`. We need the one in the `GDAL` group. In it rasters are denoted by the letters `A`, `B`, `C`, and a band number is given for each letter. Thanks to this the formula is the same for all rows, and only the input layers differ.

| Letter | Layer | Band | Contents |
|---|---|---|---|
| `A` | the image `ps_…` | 4 | the near infrared band |
| `B` | the same image `ps_…` | 3 | the red band |
| `C` | the mask `udm_…` of the same year and season | 1 | the clear-pixel flag |

The formula:

```
where((C==1)&(B>0),(A.astype(float)-B)/(A.astype(float)+B),-9999)
```

We take it apart. The `where` function takes three parts separated by commas: a condition, the value for pixels where the condition is met, and the value for the other pixels. The condition is checked in each pixel separately. The condition `(C==1)&(B>0)` consists of two requirements joined by the `&` sign, "and": the mask holds 1, and the red band holds a number greater than zero. In the image, zero denotes the absence of data. If the condition is met, the pixel receives the value `(A-B)/(A+B)`, that is, NDVI. The expression `A.astype(float)` converts integers into decimal numbers: without it, the difference of two unsigned integers is calculated wrongly when `A` is less than `B`. If the condition is not met, the pixel receives the number −9999. We shall declare this number the "no data" value, and QGIS will treat such pixels as empty.

We check the formula by hand on the first row of the spectral library table: an oak leaf, `A` = 0.85, `B` = 0.10, the mask holds 1. The condition is met, and the value is (0.85 − 0.10) / (0.85 + 0.10) = 0.79. If the mask held 0, the pixel would receive −9999, that is, it would remain without a value.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | check that the project has one layer of each of the names `ps_2021_spring`, `ps_2021_summer`, `ps_2024_spring`, `ps_2024_summer`, `ps_2026_spring`, `ps_2026_summer_a`, `ps_2026_summer_b` and one layer each with the same endings and the beginning `udm_` | fourteen layers, no names repeated |
| 2 | search field of the `Processing Toolbox` panel | type `raster calculator`; in the `GDAL` → `Raster miscellaneous` group open `Raster calculator` with a double-click | the `Raster calculator` window with the fields `Input layer A` … `Input layer F` |
| 3 | window, bottom left | click `Run as Batch Process…` | the batch processing window `Raster Miscellaneous - Raster Calculator`, one row in the table |
| 4 | the `Input layer A` column, cell of the first row | choose `ps_2021_spring` from the cell's list | `ps_2021_spring` in the first row |
| 5 | the same column, the `Autofill…` button below the column name | `Select from Open Layers…` → in the `Multiple selection` window tick six layers: `ps_2021_summer`, `ps_2024_spring`, `ps_2024_summer`, `ps_2026_spring`, `ps_2026_summer_a`, `ps_2026_summer_b` → `OK` | seven rows in the table, seven images in order in the `Input layer A` column |
| 6 | the `Number of raster band for A` column, cell of the first row | choose the fourth band, the line `Band 4: nir`; then the `Autofill…` button below the name of this column → `Fill Down` | `Band 4: nir` in all seven rows |
| 7 | the `Input layer B` column, the `Autofill…` button | `Select from Open Layers…` → tick all seven `ps_…` layers → `OK` | the `Input layer B` column holds the same seven images as the `Input layer A` column, row for row |
| 8 | the `Number of raster band for B` column, cell of the first row | choose the third band, the line `Band 3: red (Red)`; `Autofill…` → `Fill Down` | `Band 3: red (Red)` in all seven rows |
| 9 | the `Input layer C` column, the `Autofill…` button | `Select from Open Layers…` → tick seven layers: `udm_2021_spring`, `udm_2021_summer`, `udm_2024_spring`, `udm_2024_summer`, `udm_2026_spring`, `udm_2026_summer_a`, `udm_2026_summer_b` → `OK` | each row holds the mask of the same year and season as the image |
| 10 | the `Number of raster band for C` column, cell of the first row | choose the first band, the line `Band 1: clear (Red)`; `Autofill…` → `Fill Down` | `Band 1: clear (Red)` in all seven rows |
| 11 | the columns `Input layer D`, `Input layer E`, `Input layer F` and their band numbers | do not fill in | the cells are empty |
| 12 | the `Calculation in gdalnumeric syntax using +-/* or any numpy array functions (i.e. logical_and())` column, cell of the first row | delete `A*2`, paste the whole formula, press `Enter`; `Autofill…` → `Fill Down` | the formula in all seven rows |
| 13 | the `Set output NoData value` column, cell of the first row | type `-9999`, press `Enter`; `Autofill…` → `Fill Down` | `-9999` in all seven rows |
| 14 | the columns `Handling of extent differences` and `Output extent` | do not change | `Ignore` and an empty cell |
| 15 | the `Output raster type` column | check the value | `Float32` in all rows: the values will be decimal |
| 16 | the `Calculated` column, cell of the first row, the `…` button | `Select File/Folder…` → open the folder `bustantigo/work/`; in the file name field type `ndvi3m_`, without an extension; file type `GTIFF - tif files (*.tif)` → `Save` | the `Autofill settings` window |
| 17 | `Autofill settings` window | in the `Autofill mode` list choose `Fill with parameter values`; in the `Parameter to use` list choose `Input layer A` → `OK` | the `Calculated` column holds seven paths, file names from `ndvi3m_ps_2021_spring.tif` to `ndvi3m_ps_2026_summer_b.tif` |
| 18 | table | read each row and compare it with the control table below | all seven rows agree |
| 19 | below the table | check that the `Load layers on completion` box is ticked; click `Run`; wait for the calculation to finish; click `Close` | seven new `ndvi3m_ps_…` layers in the `Layers` panel |

Control table. In the band number columns all rows show `Band 4: nir` for `A`, `Band 3: red (Red)` for `B` and `Band 1: clear (Red)` for `C`. The word in brackets is the colour in which QGIS displays the band on the screen; it has nothing to do with the contents of the band.

| Row | `Input layer A` | `Input layer B` | `Input layer C` | File name in the `Calculated` column |
|---|---|---|---|---|
| 1 | `ps_2021_spring` | `ps_2021_spring` | `udm_2021_spring` | `ndvi3m_ps_2021_spring.tif` |
| 2 | `ps_2021_summer` | `ps_2021_summer` | `udm_2021_summer` | `ndvi3m_ps_2021_summer.tif` |
| 3 | `ps_2024_spring` | `ps_2024_spring` | `udm_2024_spring` | `ndvi3m_ps_2024_spring.tif` |
| 4 | `ps_2024_summer` | `ps_2024_summer` | `udm_2024_summer` | `ndvi3m_ps_2024_summer.tif` |
| 5 | `ps_2026_spring` | `ps_2026_spring` | `udm_2026_spring` | `ndvi3m_ps_2026_spring.tif` |
| 6 | `ps_2026_summer_a` | `ps_2026_summer_a` | `udm_2026_summer_a` | `ndvi3m_ps_2026_summer_a.tif` |
| 7 | `ps_2026_summer_b` | `ps_2026_summer_b` | `udm_2026_summer_b` | `ndvi3m_ps_2026_summer_b.tif` |

![Figure 2. The batch processing window Raster Miscellaneous - Raster Calculator: seven rows, the same images in the Input layer A and Input layer B columns, the masks in the Input layer C column.](../../images/ch07-04-02-batch-table.jpg)

*Figure 2. The completed batch table: seven rows, one per image. Below the name of each column is the `Autofill…` button. Screenshot by the author, QGIS.*

If a row has been filled in wrongly, the layer in a cell can be chosen again from its list. An extra row is deleted as follows: click its number on the left and press the `Remove row(s)` icon.

The line `RuntimeWarning: invalid value encountered in divide` appears in the execution log. This is not an error. It refers to pixels without data, where both bands are zero and the division has no meaning; the formula gives such pixels −9999 in any case.

**Check.** We check one result with a tool that calculates raster statistics.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `raster layer statistics`; in the `Raster analysis` group open `Raster layer statistics` with a double-click | the tool window |
| 2 | `Input layer` | choose `ndvi3m_ps_2024_spring` | |
| 3 | `Band number` | leave `Band 1 (Gray)` | |
| 4 | window | click `Run`; read the results on the `Log` tab; click `Close` | `MIN` 0.073; `MAX` 0.980; `MEAN` 0.745; `COUNT` 11004010 |

The smallest and largest values lie between −1 and 1, as they should for NDVI. `COUNT` is the number of pixels with a value. The raster has 3,334 × 3,335 = 11,118,890 pixels in all. The share of pixels with a value: 11,004,010 / 11,118,890 = 0.990. The mask excluded 1.0% of the pixels.

**What we saw and what it means.** We give the `ndvi3m_ps_2024_spring` layer a colour ramp: right-click the layer → `Properties…` → the `Symbology` tab → `Render type`: `Singleband pseudocolor`, `Color ramp`: `Spectral`, `Min` 0.2, `Max` 0.9 → `OK`. In this ramp low values are red, middle ones yellow and green, high ones blue. The forest in the valleys is blue, with an NDVI of about 0.9. The open slopes are green and yellow. Roads, rock outcrops and areas of sparse vegetation appear as orange and red lines and patches. Where the cloud and its shadow were, the pixels have no value: the layer below shows through them.

![Figure 3. The ndvi3m_ps_2024_spring layer in the Spectral ramp: valleys blue, slopes green and yellow, some patches red; near the eastern edge two empty patches where the cloud and its shadow were.](../../images/ch07-04-03-ndvi-2024-spring.jpg)

*Figure 3. NDVI on 1 June 2024 on the image grid. Blue is high NDVI, red is low. Screenshot by the author, QGIS. Calculated from a PlanetScope image, Image © 2024 Planet Labs PBC; base map © OpenStreetMap contributors.*

### Step 6. We merge the two rasters for 5 September 2026

**What we do and why.** For 5 September 2026 we have two NDVI rasters, each covering part of the square. For further work we need one raster per date, so we merge them with the `Merge` tool from the `GDAL` group. There is only one run, so batch mode is not needed here. QGIS has a tool with a similar name, `Merge vector layers`; it works with vector layers, and we shall need it later.

Both "no data" values are in the section of advanced parameters, which is collapsed in the window. They must be set: without them the empty pixels of one raster, that is, the number −9999, would cover the real values of the other where the rasters overlap.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `merge`; in the `GDAL` → `Raster miscellaneous` group open `Merge` with a double-click | the `Merge` window |
| 2 | `Input layers`, the `…` button | in the `Multiple selection` window tick `ndvi3m_ps_2026_summer_a` and `ndvi3m_ps_2026_summer_b` → `OK` | the field shows that two layers are selected |
| 3 | the boxes `Grab pseudocolor table from first layer` and `Place each input file into a separate band` | leave unticked | |
| 4 | the heading `Advanced Parameters` | click it to open the section | the advanced parameter fields are visible |
| 5 | `Input pixel value to treat as NoData` | type `-9999` | |
| 6 | `Assign specified NoData value to output` | type `-9999` | |
| 7 | `Output data type` | check the value | `Float32` |
| 8 | `Merged`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `ndvi3m_ps_2026_summer`, file type `GTIFF - tif files (*.tif)` → `Save` | the field shows the path to the file `ndvi3m_ps_2026_summer.tif` |
| 9 | window | check that the `Open output file after running algorithm` box is ticked; `Run`, then `Close` | the layer `ndvi3m_ps_2026_summer` |

**Check.** The `ndvi3m_ps_2026_summer` layer covers the whole `square_10km` square. We give it the same colour ramp as in the previous step: no seam between the two parts is visible, and there is no empty strip inside the square.

**What we saw and what it means.** Each of the six dates now has one NDVI raster on the image grid. The layers `ndvi3m_ps_2026_summer_a` and `ndvi3m_ps_2026_summer_b` have done their job; they take no part in the following steps.

### Step 7. We move the rasters onto the analysis grid

**What we do and why.** The NDVI rasters are still on the image grid: pixel size 3 m, coordinate reference system EPSG:32629. The height class rasters are on the analysis grid: cell 2.5 m, coordinate reference system EPSG:25829. Later we shall compare the height class and NDVI in each cell, and for this the cells of the two rasters must coincide in position and size. We solved the same problem when we brought the Sentinel-2 bands onto one grid.

Moving a raster onto another grid is called resampling. We use the nearest-neighbour method: a cell of the new grid receives the value of the pixel of the original raster whose centre is closest to it. The values are neither averaged nor changed.

A grid is defined by three parameters: the coordinate reference system, the cell size and the extent of the raster. The extent of the analysis grid is the extent of the `veg_height_2021` layer: from 683,467.5 to 693,470.0 m along the X axis and from 4,796,950.0 to 4,806,952.5 m along the Y axis. We check it with arithmetic: (693,470.0 − 683,467.5) / 2.5 = 4,001 and (4,806,952.5 − 4,796,950.0) / 2.5 = 4,001. A raster with this extent and a 2.5 m cell contains 4,001 × 4,001 cells, like the height rasters.

If the extent is not set, the tool chooses it itself, from the outline of the image. The cells will be the same size but shifted relative to the analysis grid, and they cannot be matched with the cells of the height rasters. In the batch processing window the extent column belongs to the advanced parameters and is hidden at first. So our first action is to turn on the display of the advanced columns.

The tool is `Warp (reproject)` from the `GDAL` group, with six rows, one per date.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | check that the project has one layer of each of the names `ndvi3m_ps_2021_spring`, `ndvi3m_ps_2021_summer`, `ndvi3m_ps_2024_spring`, `ndvi3m_ps_2024_summer`, `ndvi3m_ps_2026_spring`, `ndvi3m_ps_2026_summer` | six layers, no names repeated |
| 2 | search field of the `Processing Toolbox` panel | type `warp`; in the `GDAL` → `Raster projections` group open `Warp (reproject)` with a double-click | the `Warp (reproject)` window |
| 3 | window, bottom left | click `Run as Batch Process…` | the batch processing window, one row in the table |
| 4 | icons above the table | click the icon with the tooltip `Toggle advanced mode` | new columns have appeared in the table, among them `Georeferenced extents of output file to be created` |
| 5 | the `Input layer` column, cell of the first row | choose `ndvi3m_ps_2021_spring` from the cell's list | `ndvi3m_ps_2021_spring` in the first row |
| 6 | the same column, the `Autofill…` button below the column name | `Select from Open Layers…` → in the `Multiple selection` window tick five layers: `ndvi3m_ps_2021_summer`, `ndvi3m_ps_2024_spring`, `ndvi3m_ps_2024_summer`, `ndvi3m_ps_2026_spring`, `ndvi3m_ps_2026_summer` → `OK`. Do not tick the layers `ndvi3m_ps_2026_summer_a` and `ndvi3m_ps_2026_summer_b` | six rows in the table |
| 7 | the `Source CRS` column | do not fill in | the coordinate reference system is taken from the raster itself |
| 8 | the `Target CRS` column, cell of the first row | choose `EPSG:25829 - ETRS89 / UTM zone 29N`; `Autofill…` → `Fill Down` | `EPSG:25829` in all six rows |
| 9 | the `Resampling method to use` column | check the value | `Nearest Neighbour` in all rows |
| 10 | the `Nodata value for output bands` column, cell of the first row | type `-9999`, press `Enter`; `Autofill…` → `Fill Down` | `-9999` in all six rows |
| 11 | the `Output file resolution in target georeferenced units` column, cell of the first row | type `2.5`, press `Enter`; `Autofill…` → `Fill Down` | `2.5` in all six rows |
| 12 | the `Output data type` column | do not change | `Use Input Layer Data Type` |
| 13 | the `Georeferenced extents of output file to be created` column, cell of the first row | type in the cell's field `683467.5,693470.0,4796950.0,4806952.5 [EPSG:25829]`, press `Enter`; `Autofill…` → `Fill Down` | the same extent in all six rows |
| 14 | the `CRS of the target raster extent` column and the other new columns | do not fill in | |
| 15 | the `Reprojected` column, cell of the first row, the `…` button | `Select File/Folder…` → folder `bustantigo/work/`, name `ndvi_2021_spring`, file type `GTIFF - tif files (*.tif)` → `Save` → in the `Autofill settings` window leave `Do not autofill` → `OK` | the first row shows the path to the file `ndvi_2021_spring.tif` |
| 16 | the same column, second row, the `…` button | `Select File/Folder…` → name `ndvi_2021_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2021_summer.tif` |
| 17 | the same column, third row, the `…` button | `Select File/Folder…` → name `ndvi_2024_spring` → `Save` → `Do not autofill` → `OK` | `ndvi_2024_spring.tif` |
| 18 | the same column, fourth row, the `…` button | `Select File/Folder…` → name `ndvi_2024_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2024_summer.tif` |
| 19 | the same column, fifth row, the `…` button | `Select File/Folder…` → name `ndvi_2026_spring` → `Save` → `Do not autofill` → `OK` | `ndvi_2026_spring.tif` |
| 20 | the same column, sixth row, the `…` button | `Select File/Folder…` → name `ndvi_2026_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2026_summer.tif` |
| 21 | table | read each row and compare it with the control table below | all six rows agree |
| 22 | below the table | check that the `Load layers on completion` box is ticked; click `Run`; wait for the calculation to finish; click `Close` | six new `ndvi_…` layers in the `Layers` panel |

Here we set the result names in each row separately. Automatic filling would give names of the form `ndvi_ndvi3m_ps_2021_spring`, whereas we need short names in which only the year and season remain. We type the file name without an extension and without spaces.

Control table. In all six rows the following are the same: `Target CRS` – `EPSG:25829`, method – `Nearest Neighbour`, "no data" value – `-9999`, resolution – `2.5`, extent – `683467.5,693470.0,4796950.0,4806952.5`.

| Row | `Input layer` | File name in the `Reprojected` column |
|---|---|---|
| 1 | `ndvi3m_ps_2021_spring` | `ndvi_2021_spring.tif` |
| 2 | `ndvi3m_ps_2021_summer` | `ndvi_2021_summer.tif` |
| 3 | `ndvi3m_ps_2024_spring` | `ndvi_2024_spring.tif` |
| 4 | `ndvi3m_ps_2024_summer` | `ndvi_2024_summer.tif` |
| 5 | `ndvi3m_ps_2026_spring` | `ndvi_2026_spring.tif` |
| 6 | `ndvi3m_ps_2026_summer` | `ndvi_2026_summer.tif` |

**Check.** Right-click the `ndvi_2021_spring` layer → `Properties…` → the `Information` tab. We read four properties and repeat this for the other five `ndvi_…` layers.

| Property | Value |
|---|---|
| `CRS` | EPSG:25829 |
| `Extent` | 683467.5, 4796950.0 : 693470.0, 4806952.5 (QGIS shows these numbers with a long row of zeros after the point) |
| `Width`, `Height` | 4001, 4001 |
| `Pixel Size` | 2.5, −2.5 |

The same values appear in the properties of the `veg_height_2021` layer. If `Height` is 4002 or the numbers in the `Extent` line are different, the extent did not get into the table: the raster does not lie on the analysis grid. We remove such a layer from the project (right-click the layer → `Remove Layer…`) and repeat the step from action 2 with the same file name: the tool will write the file again.

**What we saw and what it means.** The image has not changed; the grid has: each cell of the height class raster now has a corresponding NDVI cell. The level of detail of the data has not increased. The measurement still refers to a 3 m pixel; its value has merely been written into cells 2.5 m in size.

### Step 8. We prepare the zones: all the study land and the unburnt land

**What we do and why.** The six rasters must be assessed as a whole before they are used. For each date we are interested in two indicators: how many cells received a value and what the median NDVI is. Both indicators are needed twice: for all the study land and separately for the unburnt land.

Such a calculation is called zonal statistics: the values of a raster are summarised within a polygon, a zone. The tool produces one row of results for each feature of the zone layer. Consequently, we need a layer of exactly two features.

The `unburnt_land_10km` layer already consists of one feature. The `land_10km` layer consists of 34 features, so first we merge them into one with the `Dissolve` tool, and then gather both zones into one layer with the `Merge vector layers` tool.

After that one more tool is needed, `Fix geometries`, familiar to us from building the fire history. The unburnt land is a complex feature: it consists of several hundred separate polygons. In the original layer its geometry passes the QGIS check. In the merged layer the check finds a self-intersection in the boundary of the same feature. We did not establish the cause; for the work it is enough to know that with such geometry the zonal statistics tool stops and reports: `Feature (2) from “ndvi_zones” has invalid geometry. Please fix the geometry or change the “Invalid features filtering” option…` We choose the first of the two paths offered and fix the geometry. The second path, turning off the check, would hide the error but not remove it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | search field of the `Processing Toolbox` panel | type `dissolve`; in the `Vector geometry` group open `Dissolve` with a double-click | the `Dissolve` window |
| 2 | `Input layer` | choose `land_10km` | |
| 3 | `Dissolve field(s)` | leave empty | all the features of the layer are merged |
| 4 | `Dissolved`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `land_10km_one`, file type `GPKG files (*.gpkg)` → `Save` | the field shows the path to the file `land_10km_one.gpkg` |
| 5 | window | check that the `Open output file after running algorithm` box is ticked; `Run`, then `Close` | the layer `land_10km_one` |
| 6 | search field of the `Processing Toolbox` panel | type `merge vector`; in the `Vector general` group open `Merge vector layers` with a double-click | the `Merge vector layers` window |
| 7 | `Input layers`, the `…` button | in the `Multiple selection` window tick `land_10km_one` and `unburnt_land_10km` → `OK` | the field shows that two layers are selected |
| 8 | `Destination CRS` | choose `EPSG:25829 - ETRS89 / UTM zone 29N` | |
| 9 | the `Add source layer information (layer name and path)` box | leave it ticked | the result table will have a `layer` field with the name of the source layer |
| 10 | `Merged`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `ndvi_zones`, file type `GPKG files (*.gpkg)` → `Save` | the field shows the path to the file `ndvi_zones.gpkg` |
| 11 | window | `Run`, then `Close` | the layer `ndvi_zones` |
| 12 | search field of the `Processing Toolbox` panel | type `fix geometries`; in the `Vector geometry` group open `Fix geometries` with a double-click | the `Fix geometries` window |
| 13 | `Input layer` | choose `ndvi_zones` | |
| 14 | `Repair method` | check the value | `Structure` |
| 15 | `Fixed geometries`, the `…` button | `Save to File…` → folder `bustantigo/work/`, name `ndvi_zones_fixed`, file type `GPKG files (*.gpkg)` → `Save` | the field shows the path to the file `ndvi_zones_fixed.gpkg` |
| 16 | window | `Run`, then `Close` | the layer `ndvi_zones_fixed` |

**Check.** Right-click the `ndvi_zones_fixed` layer → `Open Attribute Table`. The table has two rows. In the `layer` field one row holds `land_10km_one`, the other `unburnt_land_10km`. On the map the first feature covers all the study land, the second its unburnt part.

![Figure 4. The ndvi_zones_fixed layer on the map: the study land in one colour, with gaps where forest and villages are.](../../images/ch07-04-04-zones.jpg)

*Figure 4. The zone layer `ndvi_zones_fixed`. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

**What we saw and what it means.** The zone layer is ready. By the `layer` field we shall know which zone a row of statistics refers to: `land_10km_one` – all the study land, `unburnt_land_10km` – the unburnt land. Whether fixing the geometry has changed the zone itself, the next step will show: we know the number of cells inside the unburnt land in advance.

### Step 9. The number of cells and the median for six dates

**What we do and why.** We calculate two indicators. The first is the number of cells with a value: it shows how many cells the mask excluded. The second is the median NDVI, that is, the value below which half the cells lie and above which lies the other half. The median shows the overall level of greenness on a date.

The `Zonal statistics` tool creates a new layer: a copy of the zone layer, to whose table columns with the statistics of one raster have been added. There are six rasters, so we run the tool in batch mode, with six rows. The result will be six layers, each with a table of two rows: all the study land and the unburnt land.

This window has two columns with layers, and they are easily confused. `Input layer` is the vector zone layer, the same in all rows: `ndvi_zones_fixed`. `Raster layer` is the NDVI raster, different in each row.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | check that the project has one layer of each of the names `ndvi_2021_spring`, `ndvi_2021_summer`, `ndvi_2024_spring`, `ndvi_2024_summer`, `ndvi_2026_spring`, `ndvi_2026_summer` | six layers, no names repeated |
| 2 | search field of the `Processing Toolbox` panel | type `zonal statistics`; in the `Raster analysis` group open `Zonal statistics` with a double-click | the `Zonal statistics` window |
| 3 | window, bottom left | click `Run as Batch Process…` | the batch processing window, one row in the table |
| 4 | the `Raster layer` column, cell of the first row | choose `ndvi_2021_spring` from the cell's list | `ndvi_2021_spring` in the first row |
| 5 | the same column, the `Autofill…` button below the column name | `Select from Open Layers…` → in the `Multiple selection` window tick five layers: `ndvi_2021_summer`, `ndvi_2024_spring`, `ndvi_2024_summer`, `ndvi_2026_spring`, `ndvi_2026_summer` → `OK` | six rows in the table |
| 6 | the `Input layer` column, cell of the first row | choose `ndvi_zones_fixed` from the cell's list; then the `Autofill…` button below the name of this column → `Fill Down` | `ndvi_zones_fixed` in all six rows |
| 7 | the `Raster band` column, cell of the first row | leave `Band 1 (Gray)`; `Autofill…` → `Fill Down` | `Band 1 (Gray)` in all six rows |
| 8 | the `Output column prefix` column, cell of the first row | delete the `_` sign, type `ndvi_`, press `Enter`; `Autofill…` → `Fill Down` | `ndvi_` in all six rows |
| 9 | the `Statistics to calculate` column, cell of the first row, the `…` button | in the `Multiple selection` window leave `Count` ticked, untick `Sum` and `Mean`, tick `Median` → `OK`; then `Autofill…` → `Fill Down` | two indicators in all six rows |
| 10 | the `Zonal Statistics` column, cell of the first row, the `…` button | `Select File/Folder…` → folder `bustantigo/work/`; in the file name field type `zonal_`, without an extension; file type `GPKG files (*.gpkg)` → `Save` | the `Autofill settings` window |
| 11 | `Autofill settings` window | in the `Autofill mode` list choose `Fill with parameter values`; in the `Parameter to use` list choose `Raster layer` → `OK` | the `Zonal Statistics` column holds six paths, file names from `zonal_ndvi_2021_spring.gpkg` to `zonal_ndvi_2026_summer.gpkg` |
| 12 | table | read each row and compare it with the control table below | all six rows agree |
| 13 | below the table | check that the `Load layers on completion` box is ticked; click `Run`; wait for the calculation to finish; click `Close` | six new `zonal_ndvi_…` layers in the `Layers` panel |
| 14 | `Layers` panel | right-click the `zonal_ndvi_2021_spring` layer → `Open Attribute Table`; write down the values of the columns `ndvi_count` and `ndvi_median` from both rows; repeat for the layers `zonal_ndvi_2021_summer`, `zonal_ndvi_2024_spring`, `zonal_ndvi_2024_summer`, `zonal_ndvi_2026_spring`, `zonal_ndvi_2026_summer` | twelve pairs of numbers |

Control table. In all six rows the following are the same: `Input layer` – `ndvi_zones_fixed`, `Raster band` – `Band 1 (Gray)`, `Output column prefix` – `ndvi_`, indicators – `Count` and `Median`.

| Row | `Raster layer` | File name in the `Zonal Statistics` column |
|---|---|---|
| 1 | `ndvi_2021_spring` | `zonal_ndvi_2021_spring.gpkg` |
| 2 | `ndvi_2021_summer` | `zonal_ndvi_2021_summer.gpkg` |
| 3 | `ndvi_2024_spring` | `zonal_ndvi_2024_spring.gpkg` |
| 4 | `ndvi_2024_summer` | `zonal_ndvi_2024_summer.gpkg` |
| 5 | `ndvi_2026_spring` | `zonal_ndvi_2026_spring.gpkg` |
| 6 | `ndvi_2026_summer` | `zonal_ndvi_2026_summer.gpkg` |

![Figure 5. The zonal_ndvi_2021_spring layer on the map, with the blue outline of the 2026 burn scar inside it; six zonal_ndvi layers in the Layers panel.](../../images/ch07-04-05-zonal-layer.jpg)

*Figure 5. The result of the batch: six `zonal_ndvi_…` layers in the `Layers` panel. On the map, the `zonal_ndvi_2021_spring` layer and the outline of the 2026 burn scar. Screenshot by the author, QGIS; base map © OpenStreetMap contributors.*

In each attribute table we are interested in three columns. The `layer` column shows the zone: `land_10km_one` – all the study land, `unburnt_land_10km` – the unburnt land. The `ndvi_count` column contains the number of cells with a value, the `ndvi_median` column the median NDVI.

Values from the attribute tables:

| Date | Layer | Cells with a value, all land | Median, all land | Cells with a value, unburnt land | Median, unburnt land |
|---|---|---|---|---|---|
| 20 May 2021 | `zonal_ndvi_2021_spring` | 9,073,295 | 0.683 | 1,881,450 | 0.687 |
| 25 August 2021 | `zonal_ndvi_2021_summer` | 9,009,307 | 0.731 | 1,872,564 | 0.731 |
| 1 June 2024 | `zonal_ndvi_2024_spring` | 8,993,712 | 0.729 | 1,848,481 | 0.731 |
| 26 August 2024 | `zonal_ndvi_2024_summer` | 8,992,524 | 0.739 | 1,873,584 | 0.736 |
| 20 May 2026 | `zonal_ndvi_2026_spring` | 8,893,906 | 0.698 | 1,861,092 | 0.704 |
| 5 September 2026 | `zonal_ndvi_2026_summer` | 9,051,582 | 0.640 | 1,873,626 | 0.646 |

It remains to convert the number of cells into a share. The area of the study land is 5,670.9 ha, that is, 56,709,000 m². The area of one cell is 2.5 × 2.5 = 6.25 m². Consequently, the study land has 56,709,000 / 6.25 = 9,073,440 cells. We divide the number of cells with a value by this number. The solar elevation at the moment of acquisition is taken from the metadata file `…_metadata.json`, the `sun_elevation` field.

| Date | Solar elevation | Share of study land cells with a value | Median NDVI, all study land | Median NDVI, unburnt land |
|---|---|---|---|---|
| 20 May 2021 | 63° | 100.0% | 0.683 | 0.687 |
| 25 August 2021 | 48° | 99.3% | 0.731 | 0.731 |
| 1 June 2024 | 59° | 99.1% | 0.729 | 0.731 |
| 26 August 2024 | 55° | 99.1% | 0.739 | 0.736 |
| 20 May 2026 | 66° | 98.0% | 0.698 | 0.704 |
| 5 September 2026 | 51° | 99.8% | 0.640 | 0.646 |

**Check.** We recalculate one row. 1 June 2024: 8,993,712 / 9,073,440 = 0.991, that is, 99.1%.

The second check concerns the zones. The unburnt land occupies 1,881,466 cells on the analysis grid: we obtained this number when we counted the height classes on unburnt land. On 20 May 2021, on a cloud-free image, 1,881,450 cells of this zone received a value. The difference is 16 cells out of 1.9 million. Consequently, the zone has remained the same after the geometry was fixed, and the NDVI raster lies on the analysis grid.

**What we saw and what it means.** Four numbers have been obtained for each date, and all of them are taken from the attribute tables.

We record the lesson in the log. We open the file `bustantigo/log.txt` in a text editor and add the block below at the end, replacing `<date>` with the date of the work. Then we save the project: menu `Project` → `Save`.

```
## PlanetScope images for spring and late summer of 2021, 2024, 2026 — <date>
- source: Planet, Education and Research programme (personal research licence; image files stay in data/ and work/, never in the public repository)
- rule written before the search (analysis plan, Changes, 28 Dec evening): one day per window, whole 10 km square covered, clear over the square by eye, closest to 15 May / 31 August
- product: PlanetScope ortho scene, surface reflectance, 4 bands (blue, green, red, nir), UInt16, 3 m, EPSG:32629, clipped to square_10km, with usable data mask (udm2); order f488e06d-0463-4f12-9f95-4d9e54c21c19; data/planet_2026-12-28/
- spring 2021: 20210520_111905_49_2401 (20 May 2021 11:19 UTC, PSB.SD, sun elevation 63.3)
- late summer 2021: 20210825_103018_41_2434 (25 Aug 2021 10:30 UTC, PSB.SD, 48.2); 31 Aug haze inside the square, 28 Aug pale Dove Classic scenes, 26 Aug haze in one of two passes
- spring 2024: 20240601_103324_08_24c3 (1 June 2024 10:33 UTC, PSB.SD, 59.1); no fully clear day with full coverage in the window (9 May cloudy, 29 Apr and 22 Apr clouds inside, 10 Apr haze): the day with one small cloud at the east edge is taken, cloud and shadow masked
- late summer 2024: 20240826_113221_40_2523 (26 Aug 2024 11:32 UTC, PSB.SD, 54.8)
- spring 2026: 20260520_120242_18_24f7 (20 May 2026 12:02 UTC, PSB.SD, 66.2), 44 days after the fire
- late summer 2026: 20260905_111903_78_255f + 20260905_111901_43_255f (5 Sep 2026 11:19 UTC, PSB.SD, 50.7), two scenes of one pass
- layers in the project: ps_<year>_<season> and udm_<year>_<season> (seven scenes; 5 Sep 2026: _a = 20260905_111901_43_255f, _b = 20260905_111903_78_255f)
- NDVI = (nir - red) / (nir + red), only where udm2 band 1 (clear) = 1 and red > 0; GDAL Raster calculator, batch, formula where((C==1)&(B>0),(A.astype(float)-B)/(A.astype(float)+B),-9999), A = band 4, B = band 3, C = udm2 band 1, NoData -9999, Float32: work/ndvi3m_ps_<year>_<season>.tif (seven rasters, 3 m, EPSG:32629)
- Merge of the two rasters of 5 Sep 2026: work/ndvi3m_ps_2026_summer.tif
- Warp (reproject), batch: EPSG:25829, nearest neighbour, 2.5 m, extent of veg_height_2021 (683467.5, 693470.0, 4796950.0, 4806952.5), NoData -9999: work/ndvi_2021_spring.tif, ndvi_2021_summer.tif, ndvi_2024_spring.tif, ndvi_2024_summer.tif, ndvi_2026_spring.tif, ndvi_2026_summer.tif (4001 x 4001)
- zones: land_10km dissolved to one feature (work/land_10km_one.gpkg); Merge vector layers with unburnt_land_10km (EPSG:25829, source fields kept): work/ndvi_zones.gpkg, 2 features; the unburnt feature fails the validity check after the merge (self-intersection); Fix geometries (Structure): work/ndvi_zones_fixed.gpkg
- Zonal statistics, batch of six rows on ndvi_zones_fixed, band 1, prefix ndvi_, Count and Median: work/zonal_ndvi_2021_spring.gpkg, zonal_ndvi_2021_summer.gpkg, zonal_ndvi_2024_spring.gpkg, zonal_ndvi_2024_summer.gpkg, zonal_ndvi_2026_spring.gpkg, zonal_ndvi_2026_summer.gpkg (fields layer, ndvi_count, ndvi_median)
- check of one raster (Raster layer statistics, ndvi3m_ps_2024_spring): MIN 0.073, MAX 0.980, MEAN 0.745, COUNT 11004010 of 11118890 pixels (99.0 %)
- check of the grid: Width 4001, Height 4001, extent 683467.5, 4796950.0 : 693470.0, 4806952.5 for all six rasters; unburnt land 1881450 cells with a value on 20 May 2021 against 1881466 cells of the zone
- cells with a value on the land of the study (9073440 cells = 5670.9 ha / 6.25 m2): 9073295, 9009307, 8993712, 8992524, 8893906, 9051582 (100.0, 99.3, 99.1, 99.1, 98.0, 99.8 %); on unburnt land: 1881450, 1872564, 1848481, 1873584, 1861092, 1873626
- median NDVI on the land of the study: 0.683, 0.731, 0.729, 0.739, 0.698, 0.640; on unburnt land: 0.687, 0.731, 0.731, 0.736, 0.704, 0.646
- quality_category in the scene metadata: test for 20240826_113221_40_2523, standard for the other six
- no threshold and no class of grass or bare ground is set yet
```

## What we got and what it means

**All six dates have been obtained, and the mask excluded a small share of the cells.** Between 98.0 and 100.0% of the cells of the study land have a value.

**On the whole the slope is covered with green vegetation.** The median NDVI lies between 0.68 and 0.74 on five dates and is 0.64 on the sixth. Recall that bare ground from the spectral library had an NDVI of 0.04, and dry grass 0.15. So bare ground, if there is any, occupies less than half the area: otherwise the median would be low.

**By late summer the slope as a whole does not lose its greenness.** In 2021 and 2024 the median NDVI at the end of August is not lower than in spring, but slightly higher. We expected the opposite. A possible explanation is that most of the area is occupied by plants that stay green in August, while yellowing grass occupies a smaller part and does not affect the median over all the land. This can be checked only on the individual cells of the "low vegetation" class, which is what we shall do later. It is already clear that the difference between spring and late summer may prove to be weak.

**On 5 September 2026 NDVI is lower than on the other dates, including on unburnt land.** The median on unburnt land is 0.646, whereas in late summer 2021 and 2024 it was 0.731 and 0.736. Since the decrease is observed where there was no fire as well, its cause is not the fire but the weather of that year or the characteristics of the image itself. This observation supports the rule: threshold values must be determined for each image separately.

**What this gives the study.** Each cell of the analysis grid now has six NDVI values, two for each of the three years. Together with the height class, these data are sufficient to divide the "low vegetation" class into grass and bare ground later.

**Limitations.**

- In spring 2024 there was no cloud-free day. A day with one cloud was taken, and the cloud was excluded by the mask.
- The spring images were acquired on 20 May, 1 June and 20 May: the seasonal discrepancy reaches twelve days.
- The image of 26 August 2024 has the quality category `test` in its metadata; the other six have `standard`.
- Topographic shadows are not excluded by the mask.
- The brightness of the images differs, so NDVI values of different dates cannot be compared directly, cell by cell.
- Not everyone has access to PlanetScope images.

## Three questions

1. Why is a rule for choosing the image needed, if we could take the image that looks better than the others?

   :::{dropdown} Answer
   The image that seems best to us is the one that matches our expectations. A rule written before the search does not depend on expectations.
   :::

2. Why are pixels under a cloud given the "no data" value and not zero?

   :::{dropdown} Answer
   Zero is a valid NDVI value; water and bare stone have values close to it. If zero were written under a cloud, such pixels could not be distinguished from stone. The "no data" value states exactly that there is no measurement in this pixel.
   :::

3. The median NDVI over all the land in August is not lower than in May. Does it follow that there is no grass on the slope?

   :::{dropdown} Answer
   It does not. The median is one number for millions of cells, and it is determined by the majority of cells. Grass may occupy, for example, a fifth of the area and not change the median.
   :::

## Why we can trust it

- **The rule for choosing the image was recorded before the search** and published [4]; there is one departure from it, and it is stated.
- **Every rejected day has been recorded** together with the reason.
- **All seven images were acquired by instruments of the same type,** `PSB.SD` (the `instrument` field in the metadata files), and belong to the same product: surface reflectance, four bands.
- **Clouds were excluded by the mask,** not by selection by eye; the share of excluded cells has been calculated.
- **Each batch table was compared with the control table** before the run: in each row the image corresponds to the mask of the same day.
- **The grid was checked twice:** from the raster properties, 4,001 × 4,001 cells within the same extent as the height rasters, and from the number of cells of unburnt land, which differed from the known value by 16 out of 1,881,466.
- **The geometry of the zones was fixed, not hidden:** we did not turn off the geometry check.
- **The final numbers were taken from the attribute tables** of the `zonal_ndvi_…` layers, and one row was recalculated by hand.
- **What has not been checked.** How accurate the mask is on thin haze. What the quality category `test` of the image of 26 August 2024 means for the NDVI values. How much the brightness of the images differs: the reference areas will show this later.

## Worth knowing

PlanetScope spacecraft are much smaller than the Sentinel-2 satellite, and the image of an individual spacecraft is inferior to a Sentinel-2 image in the number of spectral bands. The advantage of the constellation lies elsewhere: together the spacecraft image each place almost daily [3]. The more frequent the imagery, the greater the probability that a cloud-free day will be found in a given window.

## Programmer's tips

- **The rule is written before the data.** A selection criterion fixed in advance is as much a part of the method as the formula.
- **No value is better than a wrong value.** A cell for which there is no measurement is not given a number.
- **A common factor need not be removed if it cancels out.** NDVI is the same whether it is calculated from fractions or from integers with a common factor.
- **First the calculation, then the move to another grid.** NDVI was calculated on the original grid of the image, and only the result was moved to the analysis grid.
- **The same formula for all the rows of a batch.** Letter names for the rasters allow only the input layers to be changed, without rewriting the expression.
- **Layer names are part of the method.** Short, unique names allow the program to build the names of the results by itself, and allow us to check the batch table at a glance.
- **A geometry error message is fixed, not switched off.** A check that has been turned off also stops protecting all the following calculations.

## New terms

| Term | Meaning |
|---|---|
| PlanetScope | a constellation of small satellites operated by Planet: spatial resolution about 3 m, imaging almost daily |
| vegetation index NDVI | a measure of the amount of green vegetation: (NIR − Red) / (NIR + Red), values from −1 to 1 |
| surface reflectance | the share of incident light reflected by the ground surface, after atmospheric correction |
| atmospheric correction | removal of the influence of the atmosphere on the measured reflectance |
| usable data mask (UDM2) | a raster supplied with the image, marking the clear pixels and the pixels with cloud, haze or shadow |
| resampling | moving the values of a raster onto another grid |
| nearest-neighbour method | a resampling method in which a cell receives the value of the nearest original pixel, without averaging |
| zonal statistics | summarising the values of a raster within a polygon |
| median | the value below which half the cells lie and above which lies the other half |
| threshold value | the value of an indicator by which cells are divided into two classes |

## Possible mistakes

- **The order deducts several thousand square kilometres.** Clipping, `Clip`, was not turned on. Such an order should not be confirmed.
- **NDVI is greater than 1 or less than −1.** In the band number columns `4` and `3` were swapped, or brackets were lost in the formula.
- **The NDVI raster is entirely empty.** A band other than the first was given in the `Number of raster band for C` column, or an image was chosen instead of a mask in the `Input layer C` column.
- **There are values where the cloud was.** A mask of another date was chosen in the `Input layer C` column.
- **The `Input layer A` column has eight rows, and the first holds an unrelated layer.** All seven images were added through `Select from Open Layers…`, and the first row kept the layer that QGIS had inserted itself. Click the number of the first row on the left and press the `Remove row(s)` icon.
- **The result column shows names with a long string of letters and digits instead of short names.** The project has two layers with the same name, and QGIS inserted the internal layer identifier. Close the window, rename or remove the extra layer, and fill in the table again.
- **The batch processing window of `Warp (reproject)` has no `Georeferenced extents of output file to be created` column.** The `Toggle advanced mode` icon was not clicked.
- **After `Warp (reproject)` the raster size is not 4001 × 4001.** The extent was not set, or not set in all rows, or the resolution differs from `2.5`.
- **`Zonal statistics` stops with the message `has invalid geometry`.** The layer `ndvi_zones` was chosen in the `Input layer` column instead of `ndvi_zones_fixed`.
- **The table of a `zonal_ndvi_…` layer has more than two rows.** The layer `land_10km` was chosen in the `Input layer` column.
- **The table of a `zonal_ndvi_…` layer has the columns `ndvi_sum` and `ndvi_mean` but no `ndvi_median` column.** The indicators ticked by default were left in the `Statistics to calculate` column.
- **The file name has a double extension, for example `.tiff.tif`.** The extension was typed by hand. In the name field we type only the name; QGIS adds the extension itself according to the chosen file type.

## Exercise

Examine the 2026 burn scar. Give the layers `ndvi_2024_spring` and `ndvi_2026_spring` the same `Spectral` colour ramp with the same `Min` and `Max`, turn on the outline `effis_294223` and alternately untick and tick the upper of the two layers. How do the two images differ inside the outline? We do not yet write down numerical values for the burn scar: the thresholds have not yet been determined.

:::{dropdown} Answer
In spring 2024 the area of the future burn scar does not differ from the neighbouring slopes. In spring 2026, a month and a half after the fire, it stands out as an area of low NDVI inside the outline: the green vegetation on the burn scar has not yet recovered.
:::

## What we can do now

- Choose images by a rule written in advance.
- Order PlanetScope images clipped to the area of interest.
- Calculate NDVI and exclude clouds with a mask.
- Carry out a calculation for several rasters in batch mode with one formula, and check the batch table before the run.
- Move a raster onto the analysis grid by the nearest-neighbour method.
- Prepare a zone layer, fix its geometry, calculate zonal statistics and understand what the median does not show.

## What we saved

| File | Folder |
|---|---|
| seven PlanetScope images with masks and metadata | `bustantigo/data/planet_<date>/` |
| `ndvi3m_ps_…tif` – eight NDVI rasters on the image grid | `bustantigo/work/` |
| `ndvi_2021_spring.tif` … `ndvi_2026_summer.tif` – six NDVI rasters on the analysis grid | `bustantigo/work/` |
| `land_10km_one.gpkg`, `ndvi_zones.gpkg`, `ndvi_zones_fixed.gpkg` – zones | `bustantigo/work/` |
| `zonal_ndvi_2021_spring.gpkg` … `zonal_ndvi_2026_summer.gpkg` – six layers with statistics | `bustantigo/work/` |
| the lesson entry | `bustantigo/log.txt` |

## Sources

1. Background reading: QGIS documentation, section "The batch processing interface": <https://docs.qgis.org/latest/en/docs/user_manual/processing/batch.html> (accessed 29 December 2026); the names of columns, buttons and menu items were checked in QGIS 4.4.0.
2. Planet. Terms of Service for the Education and Research Program (version of 10 May 2023), <https://assets.planet.com/docs/E&R_Basic_ToS_Revised_May_2023.pdf> ; publication rules – support.planet.com, "Dataset Sharing Guidelines for the Education and Research Basic Program" – accessed 27 December 2026.
3. Planet. PlanetScope: product documentation, <https://docs.planet.com/data/imagery/planetscope/> – accessed 28 December 2026.
4. Project repository: study plan, `research/analysis-plan.md`, section 8.4 and *Changes* of 28 December 2026.
5. Planet. Usable Data Mask, <https://docs.planet.com/data/imagery/udm/> – accessed 28 December 2026.
6. Planet. Search and Preview Imagery; Order Imagery, <https://docs.planet.com/platform/get-started/access-data/search-and-preview/> , <https://docs.planet.com/platform/get-started/access-data/order-imagery/> – accessed 28 December 2026.
7. Project repository: data register, `research/data-register.md`, section on the PlanetScope images.
