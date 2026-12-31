---
title: "4.7 The spectrum of one point before and after"
---

> **Research route.** Stage 4 of 8 – comparable images. The images lie on one grid. Today we look at the spectrum of one point before and after the fire. From it will grow the formula we will use to find the burn scar.

## Where we are

There is a lot of work behind us, and all of it was preparation. We chose a pair of images, 3 and 10 April [2], learned to read reflectance in them by the rule in the metadata, and brought both dates into one product, `s2_pair_20m_window`, where each pixel is the same place on the ground on both days.

About the burn scar itself we still know little, and all of it in pieces. In the `SWIR` colour composite it is red-brown. In one of its pixels, `B8A` fell from 0.2367 to 0.0461 – a fifth of the reflectance was left. But the image has twelve bands, and we have not yet seen what the fire did to the others.

Soon we will choose the formula with which we build the burn scar map. The formula will squeeze the twelve numbers of each pixel into one. Before squeezing anything, an engineer looks at the raw data as a whole: what is in it, what changes a lot, what hardly changes. That is what we do today – on three points, chosen with a purpose.

The question of the lesson: **what did the fire do to reflectance on our slope – in all the bands at once?**

## What we will have at the end

- The spectrum of a burn scar point before and after the fire: twelve bands, two curves on one chart.
- Our forecast from the USGS library curves – and the answer of the data: where it came true and where it did not.
- The ratio `B12` / `B8A` at three points before and after – and an understanding of why a single "after" image can mislead us.
- The argument on which the choice of bands for the burn scar map rests.
- A skill: reading the spectrum of a pixel and testing a burn signature with a "before and after, with a control" comparison.

## Before we start

- SNAP. If the product `s2_pair_20m_window` is not open, we open it: `File` → `Open Product...` → `bustantigo/work/work/s2_pair_20m_window.dim` → `Open`.
- Excel or LibreOffice Calc, and our file `bustantigo/work/spectra_usgs.xlsx` with the library curves.
- QGIS with the project `bustantigo.qgz`.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** We will build the burn scar map with a formula of two bands. In the study plan these are `B8A` and `B12` [1]. The plan was written in advance, and its choice was made from the literature. Today we test it on our own data: does the fire really pull exactly these two bands apart most strongly on our slope? If not, we need to know it now, not once the map has been built.

**What we already know.**

*The spectrum of a pixel is a curve seen at twelve points.* When we built the USGS library curves, each had 2,151 values, one every thousandth of a micrometre. A satellite cannot do that: it measures light in twelve narrow stretches – the bands. We wrote their centres in a table when we chose the satellite: from `B1` at 0.443 µm to `B12` at 2.202 µm. The twelve numbers of one pixel, set out by wavelength, are the **spectrum of a point**: the same curve, only with sparse points.

*How the curve of living vegetation is built.* We read it piece by piece on the oak leaf. In `red`, chlorophyll absorbs and reflectance is low. Between 0.68 and 0.75 µm comes the red edge, a sharp rise. In `NIR` there is a plateau: the cells of the leaf reflect a lot. In `SWIR` the water in the leaf absorbs, and reflectance falls again. A bush has the same, only softer: in the field the spectrometer also sees the shadows between the branches and the ground beneath them.

*What we know about the burn scar.* Of the six library surfaces, only the burn scar had greater reflectance in `SWIR` than in `NIR`. We wrote down the numbers at three places in the spectrum [4]:

| Surface | `red`, 0.665 µm | `NIR`, 0.833 µm | `SWIR`, 2.203 µm | `SWIR` / `NIR` |
|---|---|---|---|---|
| chamise bush | 0.07 | 0.25 | 0.10 | 0.40 |
| dry grass | 0.23 | 0.31 | 0.25 | 0.81 |
| dry mud (bare ground) | 0.49 | 0.53 | 0.48 | 0.91 |
| burn scar surface | 0.03 | 0.04 | 0.16 | 4.0 |

We work out the last column ourselves on the calculator: 0.10 / 0.25 = 0.40, and so on.

**The forecast.** If our slope was shrubland before the fire and became a burn scar after it, as in the library, then this is what should happen at a burn scar point:

- `red` will fall, from about 0.07 to 0.03;
- `NIR` will fall very sharply, about sixfold: from 0.25 to 0.04;
- `SWIR` around 2.2 µm will rise, from 0.10 to 0.16;
- the red edge will disappear: without living leaves there will be no rise from `red` to `NIR`;
- the ratio `SWIR` / `NIR` will rise from 0.4 to 4.

We wrote down the forecast before looking at our numbers. This is the main rule of an honest test: if we look first and "predict" afterwards, any guess comes true.

**The options: how to get the spectrum of a point.**

1. **`Spectral Explorer` in Copernicus Browser.** We have used it: it gives the band numbers for an area we draw by hand. But that is a mean over the area, not one pixel, and each date is a separate request.
2. **QGIS, `Identify` on the band files.** That is how we read `B8A` in one pixel. For 24 bands it means 24 files and 24 numbers copied by hand.
3. **SNAP pins in our product.** A pin is a marker in a pixel. SNAP shows the numbers of all the bands in that pixel in a table. Our product already holds both dates on one grid, so one pin gives 24 numbers at once: 12 bands before and 12 after, in exactly the same place.

**Our choice and why.** SNAP pins: one pixel, both dates, all bands, and a table that can be moved to Excel. This is exactly why we brought the images onto one grid.

**Which points, and why exactly three.** Our study is built as a "before and after, with a control" comparison: we look at a burnt place before and after the fire, and next to it at a similar place that did not burn. Today we do the same on a small scale, on three pixels:

- **`burn`** – the middle of the burn scar. The very pixel where we have already read `B8A`. Here we see what the fire did.
- **`unburnt`** – the slope 200 m west of the edge of the burn scar. There was no fire here. It shows the **background**: how reflectance changes between 3 and 10 April without any fire – from a different day, a different satellite, different air.
- **`terrain_cell`** – the terrain cell for which we calculated slope and aspect by hand. It is inside the fire outline. We take it as a test of the rule: is the picture the same everywhere inside the burn scar?

**What could mislead us, and how we will notice.**

- **One point is not a map.** A pixel may turn out to be untypical. So we draw conclusions about what we see at these points, and about the burn scar as a whole only from the map and its validation.
- **An "after" signature without "before".** If `SWIR` is greater than `NIR` now, that does not yet mean the place burnt: it may have reflected that way before. Check: the same point on 3 April.
- **Taking the background for fire.** The 3 April image was taken by Sentinel-2B, the 10 April one by Sentinel-2A, and the air differed on those days. Check: the `unburnt` point – if almost everything stays in place there, then the big changes at `burn` were made by the fire.
- **Our slope is not the samples from the USA.** The library gives the shape of the curves, not the exact numbers of our heather and gorse. So we compare the forecast by the direction and strength of the changes, not to the hundredth.

## How to do it

### Step 1. Three points: coordinates and pixel numbers

**Why.** In SNAP a pin is placed by coordinates in degrees, and the program finds the pixel itself. We work out the pixel number in advance, with our own hands – and use it afterwards to check that the pin landed where it should. It is the same trick as when we cut out the window: the pixel number is the distance from the corner of the window divided by 20 m.

**Data**

- The corner of the product window: x = 686000, y = 4804900; 20 m pixels. Columns are counted from the left edge, rows from the top, starting from zero.
- The product's coordinate reference system is WGS 84 / UTM zone 29 (`EPSG:32629`) [2].

1. For each point we work out the column, (x − 686000) / 20, and the row, (4804900 − y) / 20. We drop the fractional part – that is the pixel number.

| Point | x | y | column | row |
|---|---|---|---|---|
| `burn` | 688550 | 4802050 | (2550 / 20 = 127.5) → 127 | (2850 / 20 = 142.5) → 142 |
| `terrain_cell` | 688474 | 4801954 | (2474 / 20 = 123.7) → 123 | (2946 / 20 = 147.3) → 147 |
| `unburnt` | 687410 | 4802490 | (1410 / 20 = 70.5) → 70 | (2410 / 20 = 120.5) → 120 |

2. We place the pin at the centre of the pixel, not just anywhere inside it: then it will not end up on the border between two neighbours. The centre of pixel 127 is 127.5, in metres 686000 + 127.5 × 20 = 688550. This gives us the centres of the three pixels.

SNAP asks for the coordinates of a pin in degrees, so we convert metres to degrees in QGIS. In the project `bustantigo.qgz` we open the table of any vector layer, for example `effis_294223`: right-click the layer → `Open Attribute Table` → `Open Field Calculator`. We tick nothing. In the expression box we type `y(transform(make_point(688550, 4802050), 'EPSG:32629', 'EPSG:4326'))` and read the latitude in the `Preview` line: `43.347648`. We change the first letter `y` to `x` and read the longitude: `-6.673619`. Here `make_point` makes a point from two numbers, `transform` takes it from the metres of our system `EPSG:32629` to the degrees of `EPSG:4326`, and `y` and `x` take the latitude and the longitude out of the point. `Preview` shows more digits: we take six decimals. We calculate the other two points in the same way and press `Cancel`: nothing is written to the table.

This is what we get:

| Point | pixel centre, x, y | `Latitude` | `Longitude` |
|---|---|---|---|
| `burn` | 688550, 4802050 | 43.347648 | -6.673619 |
| `terrain_cell` | 688470, 4801950 | 43.346769 | -6.674640 |
| `unburnt` | 687410, 4802490 | 43.351892 | -6.687523 |

Longitude west of Greenwich is written with a minus sign.

**Check.** Pixel `burn` is 127, 142: the very one we checked when we brought the grids together. So we already know its numbers: `B8A` 0.2367 and 0.0461.

### Step 2. We open the image and the pin window

**Why.** A pin is visible on the image, but SNAP shows the pins' numbers in a separate window – `Pin Manager`.

1. In `Product Explorer` we open the product `s2_pair_20m_window` → `Bands` and double-click `B8A_post`. The burn scar is dark on it: after the fire it hardly reflects in `NIR`.
2. Menu `View` → `Tool Windows` → `Pin Manager`. The `Pin Manager` window opens at the bottom, with an empty table and buttons.

**Check.** The window is open, and the table header has the columns `X` and `Y`. There are no rows yet.

### Step 3. Three pins

**Why.** To fix three pixels in place, so that we can read their numbers without the mouse and without the risk of slipping to a neighbouring pixel.

1. In `Pin Manager` we click the button `Create and add new pin` (its name appears when we hover over it). The `New Pin` window opens.
2. `Name`: `burn`. `Label`: `burn`.
3. `Latitude`: `43.347648`. `Longitude`: `-6.673619`. Below are the grey boxes `Pixel X` and `Pixel Y`: we leave them alone and ignore the numbers in them. SNAP will find the pin's pixel itself when we click `OK`, and we will check it in the table.
4. `OK`.
5. `Create and add new pin` again: `Name` and `Label` – `terrain_cell`, `Latitude` – `43.346769`, `Longitude` – `-6.674640`, `OK`.
6. Once more: `Name` and `Label` – `unburnt`, `Latitude` – `43.351892`, `Longitude` – `-6.687523`, `OK`.

![Figure 1. The New Pin window: name and label burn, Latitude 43.347648, Longitude −6.673619 – the coordinates of the pixel centre in degrees](../../images/ch04-07-new-pin.jpg)

**Check.** The table has three rows. The `X` and `Y` columns show about 127.5 and 142.5, 123.5 and 147.5, 70.5 and 120.5; the third decimal may differ, because SNAP converts degrees to pixels itself. The whole part must match our numbers exactly: 127 and 142, 123 and 147, 70 and 120. On the `B8A_post` image there are three markers: `burn` and `terrain_cell` inside the dark patch of the burn scar, `unburnt` further west, on the light slope.

Here two independent routes have met: our arithmetic in metres and SNAP's conversion from degrees. If they gave the same pixel, we made no mistake either in the coordinates or in the numbers.

### Step 4. The numbers of all the bands in the table

**Why.** So far the table only shows where the pins are. We ask it to show what lies in those pixels.

1. In `Pin Manager` we click the button `Filter pixel data to be displayed in table`. A window opens with a list of all the product's bands and tick boxes.
2. We click `Select none`: all the ticks are cleared. The product has more than fifty layers, and we do not need most of them now.
3. We tick the twelve bands of 3 April: `B1_pre`, `B2_pre`, `B3_pre`, `B4_pre`, `B5_pre`, `B6_pre`, `B7_pre`, `B8_pre`, `B8A_pre`, `B9_pre`, `B11_pre`, `B12_pre`.
4. We tick the same twelve bands of 10 April: from `B1_post` to `B12_post`. We do not tick the auxiliary layers – `quality_scene_classification`, `B_detector_footprint`, `B_nodata` and the others.
5. `OK`.

**Check.** 24 columns with band names have appeared on the right of the table. The `burn` row shows `B8A_pre` – 0.2367 and `B8A_post` – 0.0461. These are the numbers we have already read in this pixel. If they are different, the pin is in the wrong pixel: check `X` and `Y`.

We run our eyes along the `burn` row from left to right, from `B1_pre` to `B12_pre`. The numbers are small in the first bands, rise sharply towards `B6`–`B8A`, and fall again towards `B12`. This is the curve of living vegetation, only written as twelve numbers. Now the row `B1_post` … `B12_post`: the numbers are small almost everywhere, and only at the very end, in `B11` and `B12`, noticeably larger. Already from the table we can see that the rise in the middle has gone. To see it whole, we build a chart.

![Figure 2. The pins burn and unburnt on B8A_post (left) and B8A_pre (right); below, Pin Manager: X, Y, Lon, Lat and the band numbers in the three pixels. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-07-pins-on-b8a.jpg)

### Step 5. The table in Excel

**Why.** In Excel we will build the curves and calculate the band ratios – as we did with the library curves.

1. In the `Pin Manager` table we click the `burn` row, then, holding `Shift`, the `unburnt` row. All three rows are selected.
2. Right-click the selected rows → `Copy selected data to clipboard`.
3. We open Excel, a new blank workbook. We click cell `A1` and paste: `Cmd+V` on macOS, `Ctrl+V` on Windows and Linux.
4. We save: `File` → `Save As…`, folder `bustantigo/work/`, name `pin_spectra`, format `Excel Workbook (.xlsx)`.

In LibreOffice Calc, pasting opens the `Text Import` window: separator – `Tab`, `OK`.

**Check.** The first row holds the column names, among them `B1_pre` … `B12_pre` and `B1_post` … `B12_post`; below are the three pin rows. The numbers are the same as in `Pin Manager`.

### Step 6. The curves of the burn scar point

**Why.** To see the spectrum before and after as two lines, and compare them with the forecast.

**Data**

- The centres of the Sentinel-2 bands in µm, from our table of bands: B1 0.443; B2 0.493; B3 0.560; B4 0.665; B5 0.704; B6 0.741; B7 0.783; B8 0.833; B8A 0.865; B9 0.945; B11 1.614; B12 2.202.

1. At the bottom of the workbook we click `+`, and a new sheet appears. We double-click its name, type `burn_curves`, `Return` (on Windows and Linux, `Enter`).
2. In `A1` we type `wavelength_um`, in `B1` – `pre`, in `C1` – `post`.
3. In `A2` … `A13` we type the twelve band centres in order, from `0.443` to `2.202`.
4. We go back to the first sheet. In the `burn` row we select the twelve cells under the headings from `B1_pre` to `B12_pre` (they are next to each other) and copy: `Cmd+C` (`Ctrl+C`).
5. On the `burn_curves` sheet, right-click `B2` → `Paste Special…` → tick `Transpose` → `OK`. The row of twelve numbers becomes a column.
6. In the same way we move the twelve cells of the `burn` row from `B1_post` to `B12_post` into `C2`: `Paste Special…` → `Transpose`.
7. We select `A1:C13`. `Insert` → `Chart` → `X Y (Scatter)` → `Scatter with Straight Lines and Markers`.
8. We label the axes as for the library curves: `Chart Design` → `Add Chart Element` → `Axis Titles`. Horizontal – `wavelength, um`, vertical – `reflectance (0-1)`.

The chart has to be a scatter chart, `X Y (Scatter)`: then the points are placed by the wavelengths in column `A`, and the distances between the bands are true. Between `B9` and `B11` there is a gap of 0.67 µm: the satellite has no bands there.

In Excel for Windows: `Insert` → the icon `Insert Scatter (X, Y) or Bubble Chart` → `Scatter with Straight Lines and Markers`. In LibreOffice: `Edit` → `Paste Special` → `Paste Special…` → tick `Transpose`; the chart – `Insert` → `Chart…` → `XY (Scatter)` → `Points and Lines` → `Finish`.

**Check.** Two lines of twelve points each. We open the `spectra_chart` sheet from `spectra_usgs.xlsx` alongside and compare.

- The `pre` line repeats the shape of the bush from the library: low in the visible part, a sharp rise from `B4` to `B7` – the red edge – a plateau in `NIR` at about 0.22–0.24, and a fall towards `B12`.
- The `post` line is low almost everywhere, with no red edge, and rises gently only in `SWIR`, to 0.12 in `B12`. It looks like the burn scar curve from the library.
- At the last point, `B12`, the lines almost meet.

![Figure 3. The spectrum of the point burn: 3 April (pre) – a vegetation curve with a red edge and a plateau in NIR; 10 April (post) – low everywhere, rising only in SWIR; in B12 the lines almost meet](../../images/ch04-07-burn-curves.jpg)

The last line is a surprise. We will come back to it.

### Step 7. The ratio `B12` / `B8A`

**Why.** To reduce the main difference to one number: which is greater in the pixel, `SWIR` or `NIR`. In the library this ratio was 4 for the burn scar, 0.4 for the bush, and below 1 for grass and bare ground.

1. The first sheet. To the right of the last filled column, in the header row, we type `ratio_pre`, and in the next cell `ratio_post`.
2. Under `ratio_pre`, in the `burn` row: we type `=`, click the `B12_pre` cell of this row, type `/`, click the `B8A_pre` cell of this row, `Return`.
3. Under `ratio_post`, the same: `=` → the `B12_post` cell → `/` → the `B8A_post` cell → `Return`.
4. We select the two new cells and drag the small square at the bottom right corner of the selection down over the `terrain_cell` and `unburnt` rows.
5. `Home` → the `Decrease Decimal` button, until two decimal places are left. We save: `Cmd+S` (`Ctrl+S`).

**Check.**

| Point | `ratio_pre` | `ratio_post` |
|---|---|---|
| `burn` | 0.50 | 2.54 |
| `terrain_cell` | 1.12 | 1.53 |
| `unburnt` | 0.44 | 0.40 |

We check one number on the calculator: at `burn`, 0.1171 / 0.0461 = 2.54.

![Figure 4. The pins sheet in pin_spectra.xlsx: three pins, 24 bands and two new columns, ratio_pre and ratio_post](../../images/ch04-07-pin-spectra-table.jpg)

We look at the `ratio_pre` column. `burn` and `unburnt` have 0.50 and 0.44: almost like the bush in the library, 0.40. But `terrain_cell` has 1.12. Even before the fire, `SWIR` was greater than `NIR` in this cell. In the library only the burn scar reflected that way; for dry grass and bare ground the ratio was below 1.

### Step 8. The points and the fire outline

**Why.** We called two points "inside the burn scar" and one "unburnt". We check this not by eye but against the fire outline from the EFFIS database [3], which we have in our project.

1. QGIS, project `bustantigo.qgz`. In the layers panel we switch on `effis_294223`.
2. At the bottom of the QGIS window, in the `Coordinate` box, we delete what is there, type `688474,4801954` and press Enter. Next to it, in the `Scale` box, we type `1:2000` and press Enter again.
3. We switch on the `Identify Features` tool and click in the centre of the map.
4. We repeat items 2 and 3 for `688550,4802050` and for `687410,4802490`.

**Check.** For `688474,4801954` and `688550,4802050`, a feature of the layer `effis_294223` appears in the `Identify Results` panel, with 6 April 2026 in its `FIREDATE` field. For `687410,4802490` there is no feature of the layer `effis_294223` in the panel: the point is outside the outline. If rasters are switched on in the project, their rows will appear in the panel – they do not count.

### Step 9. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Spectrum of one point — <today's date>
- product: work/work/s2_pair_20m_window.dim; pins (lat, lon): burn 43.347648, -6.673619; terrain_cell 43.346769, -6.674640; unburnt 43.351892, -6.687523
- Pin Manager X, Y: burn ..., ...; terrain_cell ..., ...; unburnt ..., ...
- burn, pre / post: B4 ... / ..., B8A ... / ..., B11 ... / ..., B12 ... / ...
- B12/B8A pre / post: burn ... / ...; terrain_cell ... / ...; unburnt ... / ...
- EFFIS 294223: burn and terrain_cell inside, unburnt outside
- table and chart: work/pin_spectra.xlsx (sheet burn_curves)
```

In place of `...` we write our own numbers from the table.

## What we got and what it means

**The forecast and the data.** We put side by side what we predicted from the library and what the `burn` point gave.

| | forecast from the library | point `burn`, 3 → 10 April |
|---|---|---|
| `red` (`B4`) | will fall, 0.07 → 0.03 | fell: 0.0699 → 0.0294 |
| `NIR` (`B8A`) | will fall about sixfold, 0.25 → 0.04 | fell fivefold: 0.2367 → 0.0461 |
| `SWIR` 2.2 µm (`B12`) | will rise, 0.10 → 0.16 | hardly changed: 0.1192 → 0.1171 |
| red edge | will disappear | disappeared: `B4` → `B7` was 0.07 → 0.21, became 0.03 → 0.04 |
| `SWIR` / `NIR` | 0.4 → 4 | 0.50 → 2.54 |

Almost everything came true – both in direction and in strength. The charred slope darkened in the visible part, lost its red edge and almost stopped reflecting `NIR`. The fire killed the leaves, and with them went everything that makes the curve of vegetation what it is.

**The surprise: `B12`.** We expected `SWIR` to rise, but it stayed where it was. Why, one point cannot tell us. We can only name what might have happened: our shrubland reflected more in `SWIR` even before the fire than the library bush did (0.12 against 0.10); after the fire, a 20 × 20 m pixel holds a mixture of charcoal, ash, soil and unburnt stems; the burn scar sample in the library is not our slope. What matters is something else: the ratio still rose fivefold – because `NIR` collapsed. So on our slope the main work in the pair of bands is done by `B8A`, while `B12` serves as a support that hardly moves. How `B12` behaves across the whole burn scar, we will see on the map.

**The answer to the question of the lesson.** The fire changed `NIR` most of all – bands `B8`, `B8A`, `B7`: reflectance fell fivefold. The visible bands `B2`–`B4` fell by one and a half to two and a half times. `B11` fell by more than half, from 0.2188 to 0.0975. And `B12` hardly changed. A formula that compares `B8A` and `B12` takes the band the fire changes most and the band it barely touches. The choice in the study plan held up on our slope.

**The control: the unburnt slope.** Here `B8A` even rose slightly, from 0.2227 to 0.2412, and the ratio hardly changed: 0.44 and 0.40. This is the background – the difference between two days and two satellites. Next to the changes at `burn`, it is small: so those changes were made by the fire, not by the image.

**A test of the rule: the terrain cell.** It is inside the fire outline, but it changed little: `B8A` fell from 0.1773 to 0.1344, by a quarter, not fivefold. And even before the fire the ratio here was 1.12 – greater than 1. The rule "`SWIR` greater than `NIR` means a burn scar", applied to the single image of 10 April, would call it a burn scar. But it looked like this on 3 April too. What was here before the fire we do not know: none of our six surfaces had such a ratio, neither grass nor bare ground. Perhaps it is the remains of an old burn scar, perhaps rock or a mixture. This is a question for the aerial photograph: with it we will later choose the reference places of bare ground, grass and shrub.

The conclusion for the map is simple and important: **we look for the burn scar by the change between dates, not by a single "after" image**. And also: the EFFIS outline is not our map. Inside it there are places the fire changed little, and our validation of the map will have to take that into account.

**The limits of the result.** Three pixels are not the whole burn scar. One pixel can be untypical, and 20 m is a mixture of everything that lies on the slope. The conclusions of this lesson are about the direction of the changes and about the method, not about the area or the severity of the fire.

## Three questions

1. Why can we not look for the burn scar on a single "after" image, with the rule "`B12` greater than `B8A`"?

   :::{dropdown} Answer
   Places that did not burn, or looked that way before, also reflect like this: in the terrain cell the ratio was 1.12 already on 3 April. The rule on a single image would call such a place a burn scar. Only the change between dates is reliable.
   :::

2. The forecast promised that `B12` would rise, but it did not change. Does that mean the pair `B8A` and `B12` is no good for our slope?

   :::{dropdown} Answer
   It is good. The ratio `B12` / `B8A` still rose fivefold, because `B8A` fell fivefold. A pair works when one band changes a lot and the other does not. On our slope, `B8A` changes a lot, and `B12` serves as the support.
   :::

3. Why do we need a point on the unburnt slope, if we can already see that the burn scar changed?

   :::{dropdown} Answer
   To separate the fire from the background. Between 3 and 10 April the day, the satellite and the air changed; this changes reflectance even without fire. The unburnt point shows by how much: `B8A` there hardly changed, while `B1` rose more than on the burn scar. So the fall in `B8A` on the burn scar is from the fire, and the rise in `B1` is from the air.
   :::

## Why we can trust it

- **Two independent routes led to the same pixel.** We worked out the pixel numbers by hand from metres, SNAP from degrees, and they matched.
- **The numbers agree with earlier work.** At `burn` the table gave `B8A_pre` 0.2367 and `B8A_post` 0.0461 – the same numbers we read in the image files and in `Pixel Info`.
- **The forecast was written down before the data.** We compared against what we predicted in advance, rather than fitting an explanation to what we saw.
- **There is a control.** The unburnt point showed how much changes without fire.
- **The points were checked against the EFFIS outline** in QGIS: two inside, one outside.
- **The ratio was checked on the calculator:** 0.1171 / 0.0461 = 2.54.

## Worth knowing

Look at `B1` in the table – the bluest band, 0.443 µm. It rose both at the burn scar point (from 0.0216 to 0.0312) and on the unburnt slope (from 0.0062 to 0.0205) [2]. The fire has nothing to do with it: on the unburnt slope `B1` rose even more. This is the most "airy" band: it holds the most light scattered by the air – we saw this when we compared top-of-atmosphere and surface reflectance. A difference between two days in `B1` speaks more about the air than about the ground. A good example of why a control point is needed: without it, the rise in `B1` would be easy to blame on the fire.

## Programmer's tips

- **A pin goes at the centre of a pixel.** The coordinates of the centre, not the corner: then the pin will not end up on the border between two pixels. A pixel number with a half, 127.5, in the table is the check that it worked.
- **`Select none` first.** The product has more than fifty layers; we tick only the bands we need.
- **The pin table copies into Excel whole:** right-click → `Copy selected data to clipboard`.
- **A row becomes a column** with `Paste Special…` → `Transpose`.

## New terms

| Term | What it is |
|---|---|
| pin (`pin`) | a marker in a pixel of a SNAP product; it stores coordinates and shows the band numbers in that pixel |
| `Pin Manager` | the SNAP window with the table of a product's pins |
| spectrum of a point | the reflectance of one pixel in all bands, set out by wavelength: a reflectance curve seen at twelve points |
| background | the change in reflectance between dates without fire: a different day, a different satellite, different air |
| control point | a place similar to the one we study, where nothing happened; it shows the background |

## Possible mistakes

**The pin landed far from the burn scar, and `X` and `Y` are wrong.** `Latitude` and `Longitude` are swapped, or the minus sign of the longitude has been lost. Our latitude is 43.…, our longitude −6.….

**The `burn` row does not show 0.2367 and 0.0461.** The pin is in a neighbouring pixel: check `X` and `Y`. The number can be corrected directly in the table by double-clicking the cell.

**In Excel there is no row of column names, only numbers.** Only the pin rows were copied. Paste them from the second row, and type the column names into the first row as they appear in the `Pin Manager` header.

**There are no band columns on the right of the table.** The filter has not been applied: `Filter pixel data to be displayed in table` again, tick the 24 bands, `OK`.

**The X axis of the chart shows point numbers 1, 2, 3…** The wrong chart type was chosen. It has to be `X Y (Scatter)`: then the X axis shows the wavelengths from column `A`.

**`Identify Results` is empty for a point inside the burn scar.** The layer `effis_294223` is switched off, or the `Mode` list at the bottom of the panel is not set to `Top Down`.

## Try it on your own data

For your own fire, make the same "before and after, with a control" comparison: a pin in the middle of the burn scar, a pin on a similar unburnt slope nearby. First write down a forecast from the library curves, then build the curves. Which band changed most in your fire? Did the forecast come true for `B12`? Find a place inside the outline where `SWIR` was greater than `NIR` even before the fire.

## Three exercises

1. By how many times did `B4` fall at the burn scar point, and what happened to it on the unburnt slope?

   :::{dropdown} Answer
   On the burn scar, from 0.0699 to 0.0294, 2.4 times (0.0699 / 0.0294 = 2.38). On the unburnt slope `B4` rose: from 0.0451 to 0.0520.
   :::

2. What number is stored in the file of band `B8A` of 10 April at the burn scar point, if the reflectance is 0.0461? Recall the rule from the image metadata.

   :::{dropdown} Answer
   Number = (reflectance + 0.1) × 10,000 = (0.0461 + 0.1) × 10,000 = 1461.
   :::

3. Find in the library table how many times greater the bush's reflectance is in `NIR` than in `red`. And at the `burn` point on 3 April, how many times greater is `B8A` than `B4`?

   :::{dropdown} Answer
   For the bush, 0.25 / 0.07 ≈ 3.6 (from the rounded numbers of the table; unrounded, 3.9). At the `burn` point, 0.2367 / 0.0699 ≈ 3.4. By this signature, our slope before the fire is very like the library bush.
   :::

## What we can do now

- Place a pin at the centre of the pixel we want and check it two ways: by metres and by degrees.
- Read the spectrum of a pixel on two dates and see which bands the fire changed.
- Write down a forecast before the data and compare the result with it honestly.
- Separate the fire from the background with a control point – a "before and after, with a control" comparison on a small scale.
- Not trust a burn signature on a single image until we have looked at what the place was like before the fire.

## What we saved

| File | Where |
|---|---|
| the pins `burn`, `terrain_cell`, `unburnt` | in the product `bustantigo/work/work/s2_pair_20m_window.dim`. SNAP stores them in the product; when closing, it asks whether to save the changes – `Yes` |
| the table, the curves, the ratios | `bustantigo/work/pin_spectra.xlsx` |
| the numbers | `bustantigo/log.txt` |

## Sources

Background reading [SN]: ESA. SNAP Help: Pin Management (built-in help of SNAP 14, menu `Help`).

1. Project repository: study plan, section 8.1 – NBR = (B8A − B12) / (B8A + B12). <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/blob/main/research/analysis-plan.md> – accessed 17 December 2026.
2. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 (Sentinel-2B) and 10 April 2026 (Sentinel-2A); coordinate reference system `EPSG:32629`. Contains modified Copernicus Sentinel data (2026).
3. EFFIS. Burnt areas, `effis_layer.zip`: outline of fire 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> – downloaded 2 December 2026.
4. Kokaly, R. F. et al., 2017. USGS Spectral Library Version 7 Data. https://doi.org/10.5066/F7RR1WDJ – the curves of the bush, dry grass, dry mud and the burn scar surface.
