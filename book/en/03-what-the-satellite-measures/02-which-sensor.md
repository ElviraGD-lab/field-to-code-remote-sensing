---
title: "3.2 Which sensor for which question"
---

> **Research route.** Stage 3 of 8 – what a satellite measures. We know that a satellite measures reflected light. Today we compare sensors and decide which one each question needs. This gives our two eyes: aerial photographs for what lies on the ground, satellites for light and change.

## Where we are

We know why a leaf, dry grass, bare ground and a burn scar give the satellite different numbers. A leaf reflects a lot in `NIR`; a burn scar reflects more in `SWIR` than in `NIR`. Dry grass and ground are the hardest to tell apart. But a satellite measures not a point but a square on the ground, and not the whole curve but a few pieces of it. And we have a second eye – the PNOA aerial photographs. The official vegetation map we have already opened was drawn from such photographs. The question of the lesson: how do sensors differ from each other, and which one do we need for which of our questions?

## What we will have at the end

- The layer `PNOA 2023` – the 2023 aerial photograph over the burn scar, from the IGN service.
- `work/grid_10m.gpkg` and `work/grid_30m.gpkg` – 10 and 30 m grids over a 300 × 300 m window inside the burn scar: this is how Sentinel-2 and Landsat pixels lie on the slope.
- A table: the four resolutions of PNOA, Sentinel-2 and Landsat.
- The ability to compare sensors by their four resolutions and choose a sensor for a question.

## Before we start

- QGIS 4.4 and the project `bustantigo/project_qgis/bustantigo.qgz`.
- An internet connection: we open the aerial photograph from a service, without downloading it.
- A calculator.

## Research

**Why the project needs this.** Our questions about the slope are whether the shrubs come back, whether the pasture holds, whether bare ground is exposed, and over how many years. To answer them, we need to see *what* lies on the ground, and to see it *many times*: before the fire, straight after it and every year afterwards. No single sensor gives all of this. Today we work out what each one gives.

**What is known: four resolutions.** In our book we describe a sensor with four numbers [CC].

- **Spatial resolution** – the size of the square on the ground that the sensor measures as one whole. In an image this is the cell size of the pixel grid – as in the elevation model, where the cell is 2 m. But the cell size of a file and the resolution of a sensor are not always the same thing. An image can be resampled onto any grid, but that does not make it finer than what the sensor measures [CC].
- **Spectral resolution** – how many bands the sensor has, where they lie on the spectral curve and how wide they are. The narrower and more numerous the bands, the more detail the sensor sees in the curve [CC].
- **Temporal resolution** – how often the sensor images the same place [CC].
- **Radiometric resolution** – how many steps the number the sensor writes into a pixel has. An 8-bit sensor distinguishes 2⁸ = 256 steps, a 12-bit one 2¹² = 4,096 [CC].

**Our three sensors.**

| | PNOA 2023 | Sentinel-2 | Landsat 8 and 9 |
|---|---|---|---|
| Who acquires the images | an aircraft, IGN | two ESA satellites | two NASA and USGS satellites |
| Spatial | 25 cm [1] | 10, 20 and 60 m – by band [2] | 30 m; thermal bands – 100 m [3] |
| Spectral | in the open service, natural colour, `visible` only | 13 bands from 0.44 to 2.2 µm [2] | 8 bands from 0.43 to 2.29 µm (without the panchromatic) and 2 in `TIR` [3] |
| Temporal | over our slope – 2006, 2009, 2011, 2014, 2017, 2020, 2023 [4] | 5 days with two satellites, 10 days with one [2] | 16 days with one, 8 days with two [3] |
| Radiometric | — | 12 bits [2] | 12 bits for Landsat 8, 14 bits for Landsat 9 [3] |

We checked the PNOA years over the slope ourselves in the IGN service: for 2021, 2022 and 2024 the service sends a white field over the burn scar – there is no photograph.

**The options.**

1. **Aerial photographs only.** At 25 cm we can see individual bushes, stones, paths. But there is a photograph only every three years, one summer day, and only in `visible`. And in `visible` the burn scar and dry grass are hard to tell apart: the difference between them is in `NIR` and `SWIR`.
2. **The satellite only.** There are `NIR` and `SWIR`, and an image every few days. But a 10 or 30 m square is a mixture of everything lying in it, and a single bush cannot be picked out by eye.
3. **Both together.** The aerial photograph tells us *what* lies in a square; the satellite, *how often* and *in which parts of the spectrum* it changes.

**Our choice and why.** The third. This is how the research plan is built: the aerial photograph shows what lies on the ground, and the satellite shows how it changes and what can be seen in light invisible to the eye. Today we check this by eye: we lay a grid of Sentinel-2 and Landsat pixels over the aerial photograph and see what falls into one pixel.

**Where we look.** A 300 × 300 m window: X from 688,600 to 688,900, Y from 4,801,800 to 4,802,100 (EPSG:32629). It lies entirely inside the 2026 burn scar, almost all of it in the piece that last burnt in 2017. On the 2023 aerial photograph it shows shrubs, grass, light patches of rock and bare ground, and paths – everything we need to tell apart.

**What could mislead us, and how we will notice.**

- **The grid is a model, not an image.** We build 10 and 30 m squares from the corner of the window. Where the real Sentinel-2 and Landsat pixels fall is set by their own grid. The size is the same; the corners may be shifted. Check: in the conclusions we speak only about the size of a pixel and how much fits into it, not about which bush falls into which pixel.
- **The screen does not show the original pixels.** A WMS service sends a picture to fit the scale of the screen. At a small scale it is a reduced copy, and 25 cm is not visible. Check: we look at a scale of 1:500 – then individual bushes can be made out.
- **The layer description is incomplete.** The description of the PNOA 2023 layer in QGIS lists Castilla y León, Madrid, Cantabria, País Vasco, La Rioja and the east of Galicia, but not Asturias. Spain's open data catalogue explicitly names the Principado de Asturias with a resolution of 25 cm [1]. Check: if the window shows a picture and not a white field, the photograph exists.
- **The wrong grid.** A wrong digit in the extent, and the grid lands in the wrong place. Check: QGIS shows the number of squares, and we calculate it by hand in advance.

## How to do it

### Step 1. We open the PNOA 2023 aerial photograph

**Why.** This is the most detailed view of our slope: 25 cm per pixel. On it we will see what falls into a satellite pixel.

**Data**

- PNOA 2023, the WMS service "PNOA histórico" of the Instituto Geográfico Nacional: `https://www.ign.es/wms/pnoa-historico`, layer `PNOA2023`.
- Licence: CC BY 4.0. Credit: "PNOA 2023 CC-BY 4.0 scne.es" [5].

1. We open the project `bustantigo.qgz`.
2. `Layer` → `Add Layer` → `Add WMS/WMTS Layer…`. The window `Data Source Manager | WMS/WMTS` opens.
3. Under the drop-down list of connections we click `New`. In the connection window we fill in two fields:
   - `Name`: `IGN PNOA historico`;
   - `URL`: `https://www.ign.es/wms/pnoa-historico`.

   We leave the rest alone and click `OK`.

![A new WMS connection: name IGN PNOA historico and the service address](../../images/ch03-02-wms-connection.jpg)

4. `IGN PNOA historico` is selected in the list of connections. We click `Connect`. The table of layers fills up.
5. In the search field above the table we type `PNOA2023`. What remains is the branch `Ortoimagenes` → `PNOA anual` → the row with `Name` `PNOA2023` and `Title` `PNOA 2023`. We click this row.
6. We check at the bottom of the window:
   - `Image Encoding`: `JPEG`;
   - `Coordinate Reference System`: `EPSG:32629 - WGS 84 / UTM zone 29N`. This is our project's system, and the service supports it.
7. `Add`, then `Close`.

![The PNOA2023 layer selected; coordinate reference system EPSG:32629](../../images/ch03-02-wms-layer.jpg)

8. The new layer has gone to the top of the list of layers and covered the burn scar outline. We drag `effis_294223` with the mouse above `PNOA 2023`.

**Check.** The map shows an aerial photograph of the slope in natural colour: the dark green of the shrubs, light patches of rock and bare ground, paths. On top of it is the burn scar outline.

![The PNOA 2023 aerial photograph and the outline of the 2026 burn scar, 1:40,000. PNOA 2023 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch03-02-pnoa-burn.jpg)

### Step 2. A 10 m grid – Sentinel-2 pixels

**Why.** Four Sentinel-2 bands – `blue`, `green`, `red` and the broad `NIR` – measure a 10 × 10 m square [2]. We build such squares over our window.

**Data**

- The extent of the window, EPSG:32629: X 688,600–688,900, Y 4,801,800–4,802,100.

First we calculate by hand. The window is 300 m wide and 300 m high; 300 / 10 = 30 squares in a row and 30 rows; 30 × 30 = **900** squares.

1. `Vector` → `Research Tools` → `Create Grid…`. The window `Vector Creation - Create Grid` opens, on the `Parameters` tab.
2. `Grid type`: in the drop-down list we choose `Rectangle (Polygon)`. The default is `Point`, but we need squares.
3. `Grid extent`: we click in the field and type:

   ```
   688600,688900,4801800,4802100 [EPSG:32629]
   ```

   The order is: X left, X right, Y bottom, Y top, and in square brackets the coordinate reference system.
4. `Horizontal spacing`: `10`, with the units on the right – `meters`.
5. `Vertical spacing`: `10`, `meters`.
6. `Horizontal overlay` and `Vertical overlay`: we leave `0.000000`.
7. `Grid CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N` – set from the project.

![Create Grid: squares, the window extent, 10 m spacing, no overlay, EPSG:32629, file work/grid_10m.gpkg](../../images/ch03-02-create-grid.jpg)

8. `Grid` in the `Outputs` section: the `…` button to the right of the field → `Save to File…` → folder `bustantigo/work`, name `grid_10m.gpkg`. `Save`.
9. `Open output file after running algorithm` is ticked. We click `Run`.

**Check.** The window switches to the `Log` tab; at the bottom it says `Execution completed` and `Algorithm 'Create grid' finished`. The layer `grid_10m` has appeared in the list of layers.

### Step 3. A 30 m grid – Landsat pixels

**Why.** Landsat's bands, except the panchromatic and thermal ones, measure a 30 × 30 m square [3].

By hand: 300 / 30 = 10 in a row, 10 rows, 10 × 10 = **100** squares.

1. At the bottom of the same window we click `Change Parameters` – we go back to the `Parameters` tab, with all the fields kept.
2. `Horizontal spacing`: `30`.
3. `Vertical spacing`: `30`.
4. `Grid`: `…` → `Save to File…` → folder `bustantigo/work`, name `grid_30m.gpkg`. `Save`.
5. `Run`. When `Algorithm 'Create grid' finished` appears in `Log`, we click `Close`.

![Create Grid the second time: 30 m spacing, file work/grid_30m.gpkg](../../images/ch03-02-create-grid-30m.jpg)

**Check.** The layer `grid_30m` has appeared in the list of layers. Both grids lie as one square inside the burn scar outline.

![The grids in place – a 300 × 300 m square inside the burn scar, 1:20,000. PNOA 2023 CC-BY 4.0 scne.es; burn outline © European Union, EFFIS](../../images/ch03-02-window-on-burn.jpg)

### Step 4. We draw the grids as outlines only

**Why.** Filled squares cover the photograph. We need only their borders.

1. A double click on `grid_30m` in the list of layers opens `Layer Properties`.
2. On the left we choose `Symbology`.
3. In the lower half of the window, in the list of `Favorites` symbols, we click `outline red` – a red outline with no fill.
4. The line of this symbol is thick, 0.96 mm, and covers the photograph. In the symbol tree at the top of the window we click the row `Simple Line` under `Fill`.
5. In the `Stroke width` field we type `0.3`; the units on the right are `Millimeters`.
6. `OK`.
7. A double click on `grid_10m` → `Symbology` → in `Favorites` we click `outline blue` → the `Simple Line` row → `Stroke width`: `0.3`, `Millimeters` → `OK`.

![The outline red symbol: an outline with no fill](../../images/ch03-02-symbology.jpg)

**Check.** The squares have become transparent; only thin red and blue lines are visible. The photograph shows well between them.

### Step 5. We look at what falls into one pixel

**Why.** To see the difference between 25 cm and 10–30 m with our own eyes, and to put a number on it.

1. We click `grid_30m` in the list of layers, then `View` → `Zoom to Layer(s)`. The window fills the whole map; the scale depends on the size of the screen – for us about 1:2000.

![The whole window, about 1:2000: red squares of 30 m (Landsat), blue of 10 m (Sentinel-2). PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-2000.jpg)

2. Right-click `grid_10m` → `Show Feature Count`. The same for `grid_30m`.
3. At the bottom of the QGIS window, in the `Scale` field, we type `1:500` and press `Return` (Windows and Linux – `Enter`).

**Check.** Next to the layer names: `grid_10m [900]` and `grid_30m [100]` – as we calculated by hand. Inside each red square there are exactly 3 × 3 blue ones.

![1:500: in a blue 10 m square – a bush, grass, a path; next to the layer names – the number of squares. PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-500.jpg)

4. In the `Scale` field we type `1:250` and press `Return`. Now the small squares of the aerial photograph itself are visible – its 25 cm pixels.

![1:250: the small squares of the photograph – 25 cm pixels; one blue square holds 40 × 40 of them. PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-250.jpg)

Now we calculate on the calculator how many PNOA pixels fit into one satellite pixel.

- Sentinel-2, 10 m: 10 / 0.25 = 40 PNOA pixels along a side; 40 × 40 = **1,600**.
- Landsat, 30 m: 30 / 0.25 = 120; 120 × 120 = **14,400**.

We look at a blue square on the screen. It holds a bush, grass, a patch of rock, a piece of path. For this whole square the satellite will record one number in each band – the reflectance of the mixture.

### Step 6. Bands: which pieces of the curve the satellites measure

**Why.** We know where on the curve our surfaces differ. Now we see whether the satellites' bands fall there.

**Data**

- Sentinel-2A: the centres and widths of the bands [2]; Landsat 8 and 9: the limits of the bands [3].
- The curves of the fresh oak leaf and the burn scar surface – from the USGS library [6].

| Sentinel-2 | Centre, µm | Part of spectrum | Pixel | Landsat 8 and 9 | Limits, µm |
|---|---|---|---|---|---|
| B1 | 0.443 | `visible` | 60 m | B1 | 0.43–0.45 |
| B2 | 0.493 | `blue` | 10 m | B2 | 0.45–0.51 |
| B3 | 0.560 | `green` | 10 m | B3 | 0.53–0.59 |
| B4 | 0.665 | `red` | 10 m | B4 | 0.64–0.67 |
| B5, B6, B7 | 0.704; 0.741; 0.783 | from the red edge to `NIR` | 20 m | — | — |
| B8 | 0.833 | `NIR`, broad | 10 m | B5 | 0.85–0.88 |
| B8A | 0.865 | `NIR`, narrow | 20 m | — | — |
| B9 | 0.945 | `NIR` | 60 m | — | — |
| B10 | 1.374 | `SWIR` | 60 m | B9 | 1.36–1.38 |
| B11 | 1.614 | `SWIR` | 20 m | B6 | 1.57–1.65 |
| B12 | 2.202 | `SWIR` | 20 m | B7 | 2.11–2.29 |

For Landsat all these bands are 30 m. Landsat also has a panchromatic band, B8 (0.50–0.68 µm, 15 m), and two bands in `TIR`: B10 (10.6–11.19 µm) and B11 (11.50–12.51 µm), acquired at 100 m [3]. Sentinel-2 has no bands in `TIR`. On the earlier Landsat 5 and 7 the same parts of the spectrum carry other numbers: `NIR` is band B4, and `SWIR` around 2.2 µm is band B7 [7]. We will need this when we take the ready-made fire history built on Landsat images since 1985.

![Where Sentinel-2 (top) and Landsat 8–9 (bottom) measure, on the curves of the fresh oak leaf and the burn scar surface. The colour of a strip shows the pixel size of the band. Curves: USGS Spectral Library v7 (Kokaly et al. 2017)](../../images/ch03-02-bands.svg)

1. We find in the table the three places in the spectrum where we compared surfaces: `red`, 0.665 µm; `NIR`, 0.833 µm; `SWIR`, 2.203 µm.
2. On the diagram we see in which of these three bands the leaf curve and the burn scar curve are farthest apart.

**Check.** Our three wavelengths are the centres of Sentinel-2 bands B4, B8 and B12; for Landsat they correspond to B4, B5 and B7. The leaf and the burn scar are farthest apart in `NIR`: the leaf reflects 0.85, the burn scar 0.04. In `red` both reflect little (0.10 and 0.03), in `SWIR` at 2.2 µm 0.25 and 0.16. Only in `SWIR` does the burn scar reflect more than in `NIR`.

### Step 7. How often and how many steps

**Why.** To work out what temporal and radiometric resolution mean for our slope.

**Temporal.** Sentinel-2, with two satellites, images the slope once every 5 days [2]: 365 / 5 = 73 times a year. Landsat 8 and 9 together, once every 8 days [3]: 365 / 8 ≈ 46 times. PNOA over the slope, once every 2–3 years [4]. How many of the satellite images will be cloud-free over the slope is a separate question; we will settle it when we choose the images.

**Radiometric.** On the calculator: on macOS, `View` → `Scientific`, the `xʸ` button. Windows – `Scientific` mode, the `xʸ` button. Linux – `Advanced` mode, the `xʸ` button. We calculate:

- 2¹² = **4,096** steps – Sentinel-2 [2] and Landsat 8 [3];
- 2¹⁴ = **16,384** steps – Landsat 9 [3].

**Check.** 2¹⁴ / 2¹² = 4: Landsat 9 distinguishes shades four times finer than Landsat 8.

### Step 8. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Which sensor for which question — <today's date>
- PNOA 2023 (WMS https://www.ign.es/wms/pnoa-historico, layer PNOA2023), 25 cm, EPSG:32629
- PNOA years over the burn: 2006, 2009, 2011, 2014, 2017, 2020, 2023
- window 688600-688900, 4801800-4802100 (EPSG:32629), 300 x 300 m, inside the 2026 burn
- work/grid_10m.gpkg: 900 squares (Sentinel-2, 10 m); work/grid_30m.gpkg: 100 squares (Landsat, 30 m)
- PNOA pixels in one satellite pixel: 10 m -> 1600; 30 m -> 14400
- red 0.665 / NIR 0.833 / SWIR 2.203 = Sentinel-2 B4 / B8 / B12 = Landsat B4 / B5 / B7
- revisit: Sentinel-2 5 days, Landsat 8+9 8 days, PNOA 2-3 years; bits: 12 (S2, L8), 14 (L9)
```

We save `log.txt`. We save the QGIS project: `Project` → `Save`.

## What we got and what it means

Each sensor is strong in its own way.

- **PNOA sees what lies on the ground.** One Sentinel-2 pixel holds 1,600 aerial photograph pixels, one Landsat pixel 14,400. On a 25 cm photograph a bush, a stone and a path are separate patches. But the photograph is only in `visible`, and only once every 2–3 years.
- **The satellites see how the spectrum changes.** They have `NIR` and `SWIR` – where leaf, dry grass, ground and burn scar reflect differently. And they image every 5–8 days. But a pixel is a mixture of everything that lies in it.
- **Sentinel-2 is more detailed than Landsat** both in space (10 m against 30 m) and in spectrum: it has three narrow bands on the red edge, while Landsat has none there. Landsat, on the other hand, has thermal bands.

For the whole burn scar it looks like this: 700.23 ha on the UTM plane is 7,002,300 m². In Sentinel-2 pixels of 100 m² that is about 70,000 pixels, in Landsat pixels of 900 m² about 7,800, in PNOA pixels of 0.0625 m² about 112 million.

Hence the rule of the research plan: each instrument for its own job. The aerial photograph, to see what lies on the ground and to choose reference places. The satellite, for light and change: Sentinel-2 for the burn map, and PlanetScope images with 3 m pixels to tell grass from bare ground. The height of the shrubs will come from a laser flown on an aircraft. PlanetScope and the laser come later, each in its own lesson.

**The limits of the result.** Our grid is a model of pixels, not the real pixels of an image: the size is the same, the position of the corners may differ. For now we speak about how a pixel mixes surfaces only in words; we will calculate the numbers of the mixture when we open an image.

## Three questions

1. Why are 25 cm aerial photographs not enough to answer our questions about the slope?

   :::{dropdown} Answer
   They are in `visible`, while the burn scar, dry grass and bare ground differ in `NIR` and `SWIR`. And there is a photograph only every 2–3 years: from it we cannot see in which month and year the vegetation came back.
   :::

2. If a Landsat pixel is 30 m, can a path 1 m wide be seen in a Landsat image?

   :::{dropdown} Answer
   As a separate object, no: the path takes up a small share of a 30 × 30 m square, and the pixel reflects the mixture. There is an exception: if a small object reflects much more strongly than everything around it, it can noticeably raise the number of the pixel [CC].
   :::

3. What matters more for the question "in how many years do the shrubs come back" – spatial or temporal resolution?

   :::{dropdown} Answer
   Both are needed, but in different ways. Temporal – to see the course year by year. Spatial – so that the pixel is smaller than the patches of shrubs and grass on the slope. That is why the plan takes a satellite with a small pixel, and images from different years.
   :::

## Why we can trust it

- **The sensor numbers come from the original sources:** ESA for Sentinel-2 [2], USGS for Landsat [3], Spain's open data catalogue for PNOA 2023 [1].
- **The PNOA years over the slope were checked in the service:** in years without a photograph the service sends a white field over the window [4].
- **The grids were checked twice.** By hand: 30 × 30 = 900 and 10 × 10 = 100. In QGIS: `Show Feature Count` shows 900 and 100. Inside each 30 m square there are exactly 3 × 3 squares of 10 m.
- **The bands agree with our earlier work.** The centres of B4, B8 and B12 – 0.665, 0.833 and 2.202 µm – are the places where we compared the curves. The small difference for B12 (2.202 against 2.203) comes from rounding; for Sentinel-2B and Sentinel-2C the centre of B12 is slightly different, 2.186 and 2.191 µm [2].
- **Arithmetic on the calculator:** 10 / 0.25 = 40, 40² = 1,600; 2¹² = 4,096.
- **What has not been checked.** Exactly where the pixels of a real Sentinel-2 or Landsat image will fall on our window, and on which summer day PNOA 2023 was flown.

## Worth knowing

Besides the yearly PNOA photographs, the same IGN service has orthophotos from the American flight (vuelo americano) of 1956–1957: the US Army Map Service photographed part of Spain at that time [4]. This photograph exists over our window. For Asturias its resolution is 1 m – four times coarser than PNOA – but it shows the slope almost 70 years ago, long before the first Landsat satellites.

## Programmer's tips

- **The extent as text.** In the `Grid extent` field you can type `xmin,xmax,ymin,ymax [EPSG:…]`. This is more precise than dragging a frame with the mouse, and it can be repeated word for word.
- **First calculate by hand, then look in QGIS.** `Show Feature Count` shows the number of features in a layer at once – a quick check without tables.
- **`Change Parameters` after a run.** All the fields are kept; we change only what differs and run again.
- **A service instead of a download.** For looking, WMS is enough; we need to download a photograph only when we measure from it.
- **A white field is also an answer.** If the service sends white over our window, there is no photograph for that year there.

## New terms

| Term | What it is |
|---|---|
| Sensor | an instrument that measures light: an aircraft camera, a satellite scanner |
| Spatial resolution | the size of the square on the ground that the sensor measures as one whole |
| Spectral resolution | how many bands there are, where they lie on the curve and how wide they are |
| Temporal resolution | how often the sensor images the same place |
| Radiometric resolution | how many steps the number in a pixel has; 12 bits is 4,096 |
| Band | a piece of the spectrum that the sensor measures as one number |
| Aerial photograph, orthophoto | a photograph from an aircraft, corrected to fit a map |
| WMS (Web Map Service) | a service that sends a picture of a map to fit our screen |

## Possible mistakes

**There is a white field instead of a photograph over the window.** The layer chosen is for a year when the slope was not flown (for example, `PNOA2022`), or the extent is in the wrong place. Check the layer name – `PNOA2023`.

**`Vertical overlay` or another field suddenly shows −1 or some other number.** The mouse wheel over a number field changes it. Scroll the window by the scroll bar on the right or over an empty area, not over a field. Before `Run`, check that the overlays are `0.000000`.

**Points instead of squares.** `Grid type` was left at `Point`. `Change Parameters` → `Rectangle (Polygon)` → `Run`.

**There are not 900 squares, and the grid does not lie on the burn scar.** A wrong digit in the extent, or X and Y in the wrong order. Compare the `Grid extent` field with the text of step 2, character by character.

**At 1:500 the photograph is blurred.** The service is still loading the picture – wait a few seconds. If it takes long, check the internet connection.

## Try it on your own data

Build a 10 m grid over 300 × 300 m in a place of your own – one where you know the ground: a field, the edge of a wood, a yard. Take an extent in your project's coordinate reference system, a multiple of 10 m. How many different surfaces fall into one square? Would a Sentinel-2 pixel there be "pure"?

## Three exercises

1. Build a 20 m grid over the same window and save it as `work/grid_20m.gpkg`. Calculate in advance how many squares there will be and how many PNOA pixels are in one square.

   :::{dropdown} Answer
   300 / 20 = 15; 15 × 15 = 225 squares. 20 / 0.25 = 80; 80 × 80 = 6,400 PNOA pixels. This is the pixel size of the Sentinel-2 bands on the red edge, the narrow `NIR` and `SWIR`.
   :::

2. The elevation model from which we calculated slope is a 2 m grid. How many of its cells are in one Sentinel-2 pixel and in one Landsat pixel?

   :::{dropdown} Answer
   10 / 2 = 5, 5 × 5 = 25 cells; 30 / 2 = 15, 15 × 15 = 225 cells. Slope and aspect under a satellite pixel can be averaged over these cells.
   :::

3. From the band diagram and the table of reflectance of six surfaces: which of the Sentinel-2 bands B4, B8 and B12 best tells a live leaf from a burn scar, and which worst? Which Landsat bands correspond to them?

   :::{dropdown} Answer
   Best is B8 (`NIR`, 0.833 µm): the leaf reflects 0.85, the burn scar 0.04, a difference of 0.81. Worst is B4 (`red`, 0.665 µm): 0.10 and 0.03, a difference of 0.07; in B12 (`SWIR`, 2.202 µm) 0.25 and 0.16, a difference of 0.09. For Landsat they correspond to B5, B4 and B7.
   :::

## What we can do now

- Describe a sensor by four resolutions: spatial, spectral, temporal and radiometric.
- Open PNOA aerial photographs by year in QGIS from the IGN WMS service.
- Build a grid of squares of a given size from an extent written as text, and check it by the number of features.
- Find which Sentinel-2 and Landsat bands measure the places on a spectral curve that we need.
- Explain why the study needs two eyes: the aerial photograph and the satellite.

## What we saved

| File | Where |
|---|---|
| `grid_10m.gpkg` – 10 m squares, 900 of them | `bustantigo/work/` |
| `grid_30m.gpkg` – 30 m squares, 100 of them | `bustantigo/work/` |
| `grid_20m.gpkg` – 20 m squares, 225 of them (exercise 1) | `bustantigo/work/` |
| the layer `PNOA 2023` (WMS service) and the grid styles | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 2.3 Spatial Resolution, Pixel Size, and Scale; 2.4 Spectral Resolution; 2.5 Radiometric Resolution; 2.6 Temporal Resolution. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/spatial-resolution-pixel-size-scale> – accessed 10 December 2026.

1. datos.gob.es. Ortofotos PNOA Anual de 2023 (IGN/CNIG): Castilla y León, Principado de Asturias, Comunidad Foral de Navarra and Comunidad de Madrid – 25 cm. <https://datos.gob.es/es/catalogo/e0dat0002-ortofotos-pnoa-anual-de-2023> – accessed 10 December 2026.
2. ESA, Copernicus SentiWiki. Sentinel-2 Mission: MSI band specifications (centres and widths of the bands of Sentinel-2A, 2B, 2C; 10/20/60 m pixels; 12 bits; revisit 5 days with two satellites, 10 days with one). <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 10 December 2026.
3. USGS. What are the band designations for the Landsat satellites? <https://www.usgs.gov/faqs/what-are-band-designations-landsat-satellites>; USGS. Landsat 9 (14 bits for OLI-2; 16 days for each satellite, 8 days together with Landsat 8). <https://www.usgs.gov/landsat-missions/landsat-9> – accessed 10 December 2026.
4. Instituto Geográfico Nacional. WMS "Ortofotos históricas de España y PNOA anual", <https://www.ign.es/wms/pnoa-historico> – the list of layers (`GetCapabilities`) and image requests over the window 688600–688900, 4801800–4802100 (EPSG:32629) for each year; the description of the layer `AMS_1956-1957` – accessed 10 December 2026.
5. Instituto Geográfico Nacional. Condiciones de uso de los productos y servicios del IGN (CC BY 4.0, Orden FOM/2807/2015; credit formula "<product> <date> CC-BY 4.0 <producer>"). <https://www.ign.es/resources/licencia/Condiciones_licenciaUso_IGN.pdf> – accessed 10 December 2026.
6. Kokaly, R. F. et al. (2017). USGS Spectral Library Version 7 Data. U.S. Geological Survey data release, CC0 1.0. https://doi.org/10.5066/F7RR1WDJ
7. U.S. Geological Survey. What are the band designations for the Landsat satellites? Landsat 4–5 TM and Landsat 7 ETM+: `NIR` is band 4, `SWIR` 2 is band 7. <https://www.usgs.gov/faqs/what-are-band-designations-landsat-satellites> – accessed 16 December 2026.
