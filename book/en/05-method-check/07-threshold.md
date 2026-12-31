---
title: "5.7 The threshold: where to draw the \"burnt\" line"
---

> **Research route.** Stage 5 of 8 – method check. The answer key for the check is ready: the 225 squares have final labels, recorded before any index. The two change maps, dNBR and RBR, have been calculated, and we know how much they "move" on land without fire and how much they show in the burn core. Today we draw the line: from what value a pixel counts as burnt. We look for the line only on the calibration areas and write it down before we open the labels.

## Where we are

We have two change maps: `dnbr` and `rbr`. From the calibration areas we got the table `calib_stats`:

| | Unburnt land (`calib_outside`) | Burn core (`calib_inside`) |
|---|---|---|
| Pixels | 34,299 | 15,145 |
| dNBR: mean ± spread | −0.0526 ± 0.0656 | 0.6243 ± 0.2100 |
| dNBR: from and to | −0.3891 … 0.3112 | −0.0736 … 0.9431 |
| RBR: mean ± spread | −0.0429 ± 0.0545 | 0.4486 ± 0.1414 |
| RBR: from and to | −0.3514 … 0.2319 | −0.0930 … 0.6461 |

Burnt ground changes much more than the noise: the means are more than ten "noise sizes" apart. But the extreme values of the two areas overlap: on unburnt land there are pixels with dNBR up to +0.31, and in the burn core down to −0.07. So any line will be wrong for some pixels. The question of the lesson is where to draw it so that there are as few mistakes as possible.

## Why this matters for the whole study

Our study asks what repeated fires do to a slope: whether shrub comes back, whether pasture stays, whether bare ground grows. For this we need to know where and when it burnt. Right now we are learning to find burnt ground in images and checking how well this works. The burnt / not burnt map is exactly what we will later check against the 225 labels to find out the accuracy of the method. And without a threshold there is no map: the index on its own is only a number in each pixel.

There is a second reason. The ready-made fire history we will use later was also built by someone with a threshold. Once we have gone through "index → threshold → check" ourselves, we will understand where such a map is weak and how to check it.

## What we will have at the end

- Two error tables in Excel: for each possible threshold, how much unburnt land the map will wrongly call burnt and how much burnt ground it will miss.
- A threshold for dNBR and a threshold for RBR, chosen by the same rule.
- Two burnt / not burnt maps: `work/burn_dnbr.tif` and `work/burn_rbr.tif`.
- A check: the error shares on the maps agree with the table.
- An entry in the project log: the rule and both thresholds – before the comparison with the labels.

Skill: choosing a threshold from the data by counting mistakes in both directions, and turning a map of numbers into a yes / no map.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project contains the layers `dnbr`, `rbr`, `calib_areas`, `calib_stats`.
- Excel (or LibreOffice Calc).
- A calculator.
- Time: about an hour.

## Research

### What a threshold is

A threshold is one number. Everything greater than or equal to it we call "burnt"; everything below it, "not burnt". A map where each pixel has its own number becomes a map where each pixel holds only "yes" or "no".

Picture a school test that decides whether a pupil passes or fails. Set the pass mark too high and we fail those who knew the subject. Set it too low and we pass those who did not. There is no perfect mark if the scores of the two groups overlap even slightly. But there is a mark at which the total number of mistakes is smallest.

It is the same with burnt ground. A threshold can be wrong in two ways:

- **extra burn** – the map calls an unburnt pixel with a large dNBR burnt;
- **missed burn** – the map calls a burnt pixel with a small dNBR unburnt.

Raise the threshold and there is less extra burn but more missed burn. Lower it and it is the other way round. It is like scissors: the two mistakes always pull in opposite directions.

### How we know which land burnt and which did not

To count mistakes, we need to know the truth. We will not open the labels of the 225 squares now: they are the map's exam, and the threshold must not be chosen from them. Otherwise the map would be fitted to the exam, and the exam would stop checking anything.

So we take the truth from the calibration areas. Of `calib_outside` we know that this land did not burn in the 2026 fire: it lies more than 60 m beyond the burn scar outline. Of `calib_inside` we know that it is the burn core: it lies more than 60 m inside the outline. The sample squares have been cut out of both areas. This was decided in the study plan before any index existed [3].

The areas are not perfect. Inside the core there are islands that did not burn: we saw them on the `dnbr` map as grey patches. Outside there are places that changed strongly for another reason. So the "mistakes" on the calibration areas are not the accuracy of the map but only a way to compare thresholds with one another. The labels will tell the accuracy of the map.

### Ways to choose a threshold

**Take a ready threshold from the literature.** In the best-known table for dNBR, by Key and Benson, "unburnt" means values from −0.100 to +0.099 [1]. So the "burnt" line is about 0.10. But the table was made from Landsat images and other forests, and the authors themselves call the thresholds flexible: they are adjusted to the place. And for RBR the table has no thresholds at all: the index was devised later [2].

**Take "noise plus a margin".** For example, the mean of unburnt land plus two spreads: for dNBR this is −0.0526 + 2 × 0.0656 = 0.0786. This way looks only at unburnt land. How much burnt ground it will miss, it does not know.

**Take the midpoint between the means.** For dNBR (−0.0526 + 0.6243) / 2 = 0.2858. This way does not notice that the spread of burnt ground is three times larger than that of unburnt land. The line ends up too close to the burnt ground, and many weakly burnt pixels are lost.

**Count both mistakes for each threshold and take the threshold where their sum is smallest.** This way looks at both areas at once and at the whole distribution of values, not just at the means and the extremes. This is the "pass mark with the fewest mistakes".

### Our choice and why

We take the last way. It is the only one of the four that uses everything we know: the noise, the burnt ground, and how the values are distributed. It works the same way for dNBR and for RBR. And it can be checked by hand: every number in it is simply a count of pixels.

Three refinements of the rule, written down in advance:

1. **We count mistakes as shares, not pixels.** We have more than twice as much unburnt land as burn core (34,299 against 15,145). If we added up pixels, the unburnt land would outweigh the core, and the threshold would drift upwards. Shares give both areas the same weight: missing burnt ground and inventing burnt ground are equally bad for the study. Extra fires will spoil the comparison with "unburnt" places just as much as missed ones.
2. **We try thresholds in steps of 0.01.** We do not need anything finer: the difference between neighbouring thresholds is smaller than the noise.
3. **If two steps give the same sum, we take the lower threshold.** That way the rule always gives one answer.

We use the ready Key and Benson threshold as a sanity check: our dNBR threshold should not turn out far from it without a reason.

### How to count both mistakes for each threshold

For each threshold we need to know how many pixels of unburnt land are **not below** the threshold and how many pixels of the burn core are **below** it. Calculating this for a hundred thresholds one after another would take long. So we make a histogram once – a table of "how many pixels in each step of values" – and after that we only add up.

Step by step:

1. **We multiply the map by 100.** A dNBR of 0.0634 becomes 6.34.
2. **We drop the fractional part.** 6.34 becomes 6. Now the values are whole numbers, and each "step" is a band 0.01 wide: step 6 is dNBR from 0.06 to 0.0699… For negative values QGIS also simply drops the fractional part: −0.0634 becomes −6. This does not affect thresholds above zero.
3. **A histogram by areas.** For each area, the `Zonal histogram` tool counts how many pixels fall into each step and writes this into the columns `HISTO_-38`, `HISTO_-37`, … `HISTO_94`.
4. **In Excel we accumulate.** If we add up the burn core pixels in all the steps below 6, we get how much burnt ground the threshold 0.06 will miss. If we add up the unburnt land pixels in the steps from 6 upwards, we get how much extra burn the same threshold will give.

We test the idea on a small example. Say the burn core has 10 pixels: two in step 3, one in step 5, seven in steps above 6. The threshold 0.06 will miss 2 + 1 = 3 pixels, which is 3 / 10 = 0.3. The threshold 0.04 will miss only the two from step 3: 2 / 10 = 0.2. The lower the threshold, the less missed burn – as it should be.

### Why not the one QGIS histogram on screen

QGIS can draw a histogram in the raster properties. But it draws the whole raster, not our areas, and it gives no numbers that can be added up. We need exact pixel counts in each area – and `Zonal histogram` gives them.

### What could mislead us

- **The calibration areas are not quite clean.** Unburnt islands inside the core will count as "missed burn", although the map is right there. So the share missed on the areas will be larger than the real one. This hardly affects the choice of threshold: the islands add the same amount at any threshold.
- **The threshold suits only this pair of images.** We measured the noise over the week between 3 and 10 April. For another pair of dates the threshold is found again.
- **The temptation to look at the labels.** Until the threshold is written in the log, we do not open the `ref_units` layer with the labels.

## How to do it

All the tools are in QGIS, in the `Processing Toolbox` panel (menu `Processing` → `Toolbox` if it is not visible). Then the tables go into Excel.

### Step 1. The dNBR steps

**Why.** To turn dNBR into whole steps of 0.01.

First we multiply by 100:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `raster calculator`; in the `Raster analysis` group, double-click `Raster calculator` | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button on the right | tick only `dnbr`, `OK` | one layer selected |
| 3 | `Expression` | type `"dnbr@1" * 100` | |
| 4 | `Calculated` | leave `[Save to temporary file]` | |
| 5 | window | `Run`, then `Close` | a new layer `Calculated` in `Layers` |
| 6 | `Layers` panel | right-click `Calculated` → `Rename Layer`, type `dnbr_x100`, `Return` | the layer is called `dnbr_x100` |

Now we drop the fractional part:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `round`; in the `Raster analysis` group, double-click `Round raster` | the `Round raster` window |
| 2 | `Input raster` | `dnbr_x100` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Rounding direction` | `Round down` | |
| 5 | `Number of decimals places` | `0` | |
| 6 | `Output raster` | leave `[Save to temporary file]` | |
| 7 | window | `Run`, then `Close` | a new layer `Output raster` in `Layers` |
| 8 | `Layers` panel | right-click `Output raster` → `Rename Layer`, type `dnbr_steps`, `Return` | the layer is called `dnbr_steps` |

**Check.** The `Identify Features` tool (the icon with the letter "i" on the toolbar), a click on the burnt pixel 688550, 4802050 on the `dnbr_steps` layer: the value `76`. dNBR there is 0.7652: multiplied by 100 it is 76.52; with the fractional part dropped, 76.

![Figure 1. The Raster calculator window: Input layers — 1 input(s) selected; Expression "dnbr@1" * 100](../../images/ch05-07-times-100.jpg)

*Figure 1. We multiply dNBR by 100. Screenshot by the author, QGIS.*

![Figure 2. The Round raster window: Input raster dnbr_x100, Band number Band 1 (Gray), Rounding direction Round down, Number of decimals places 0](../../images/ch05-07-round-down.jpg)

*Figure 2. We drop the decimal part. Screenshot by the author, QGIS.*

### Step 2. The dNBR histogram by areas

**Why.** To count how many pixels of each area lie in each step.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `zonal`; in the `Raster analysis` group, double-click `Zonal histogram` | the `Zonal histogram` window |
| 2 | `Raster layer` | `dnbr_steps` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Vector layer containing zones` | `calib_areas` | |
| 5 | `Output column prefix` | leave `HISTO_` | |
| 6 | `Output zones` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `hist_dnbr`, type `XLSX files (*.xlsx)` → `Save` | |
| 7 | window | `Run`, then `Close` | a new layer `hist_dnbr` in `Layers` |

If the list of types has no `XLSX files (*.xlsx)`, we save as `GPKG files (*.gpkg)` and then, in the `Layers` panel: right-click `hist_dnbr` → `Export` → `Save Features As…` → `Format`: `MS Office Open XML spreadsheet [XLSX]`, name `hist_dnbr`, folder `bustantigo/work/` → `OK`.

The `Log` tab may show an orange warning, `The input raster is a floating-point raster` (Figure 4). The tool warns that the raster type is floating-point. But the values in `dnbr_steps` are already whole numbers: we dropped the decimal part in step 1, and every step is counted separately. At the bottom of the log is the line `Algorithm 'Zonal histogram' finished`: the table is ready. The same warning will appear for the RBR histogram too.

![Figure 3. The Zonal histogram window: Raster layer dnbr_steps, Band number Band 1 (Gray), Vector layer containing zones calib_areas, Output column prefix HISTO_, Output zones — hist_dnbr.xlsx in the folder bustantigo/work](../../images/ch05-07-zonal-histogram.jpg)

*Figure 3. The dNBR histogram by the two areas. Screenshot by the author, QGIS.*

![Figure 4. The Log tab of the Zonal histogram window: an orange warning The input raster is a floating-point raster; below it Results, the path to hist_dnbr.xlsx and the line Algorithm 'Zonal histogram' finished](../../images/ch05-07-histogram-warning.jpg)

*Figure 4. The warning about a floating-point raster; the table is ready all the same. Screenshot by the author, QGIS.*

### Step 3. The dNBR error table in Excel

**Why.** For each threshold, to add up the missed burn and the extra burn.

First we turn the table round so that the steps run from top to bottom:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | Finder (Windows – File Explorer, Linux – your file manager) | double-click `bustantigo/work/hist_dnbr.xlsx` | the file opens in Excel: three rows, many columns |
| 2 | `layer` column | see which row has `calib_inside` and which has `calib_outside` | usually row 2 is `calib_inside` and row 3 is `calib_outside` |
| 3 | row 1 | find the first cell that says `HISTO_-38` and click it | the cell is selected |
| 4 | keyboard | `Shift+Cmd+→` (Windows and Linux: `Shift+Ctrl+→`), then `Shift+↓` twice | three rows from `HISTO_-38` to `HISTO_94` are selected |
| 5 | keyboard | `Cmd+C` (Windows and Linux: `Ctrl+C`) | a moving border runs round the selection |
| 6 | bottom of the window | the `+` button next to the sheet name | a new empty sheet |
| 7 | new sheet | click cell `A1`; menu `Edit` → `Paste Special…`; tick `Transpose`; `OK` (Windows: right-click → `Paste Special…` → `Transpose`) | three columns: `A` – `HISTO_-38` … `HISTO_94`, `B` and `C` – pixel counts; 133 rows |

If in step 2 the first row was `calib_outside`, columns `B` and `C` are swapped: then below, wherever it says `B`, we take `C`, and the other way round.

We remove the letters from column `A` so that only the step numbers remain:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | header of column `A` | click the letter `A` | the whole column is selected |
| 2 | menu `Edit` → `Find` → `Replace…` (Windows: `Ctrl+H`) | `Find what`: `HISTO_`; `Replace with`: leave empty; `Replace All`; close the window | column `A` holds numbers from `-38` to `94` |

Now the formulas. They contain only clicks on cells and the signs `+`, `-`, `/`:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | cell `D1` | type `0`, `Return` | 0 |
| 2 | cell `D2` | type `=D1+B1`, `Return` | the number of burnt pixels in the first step |
| 3 | cell `D2` | click it; drag the small square in the bottom right corner down to row 133 | column `D`: how many burnt pixels lie **below** the step of this row |
| 4 | cell `E1` | type `0`, `Return` | 0 |
| 5 | cell `E2` | type `=E1+C1`, `Return` | |
| 6 | cell `E2` | drag the square down to row 133 | column `E`: how many unburnt land pixels lie below the step |
| 7 | cell `F1` | type `=D1/15145`, `Return` | 0 – the share of missed burn at the threshold of this row |
| 8 | cell `G1` | type `=(34299-E1)/34299`, `Return` | 1 – the share of extra burn: at the threshold −0.38 everything is called burnt |
| 9 | cell `H1` | type `=F1+G1`, `Return` | 1 – the sum of the two mistakes |
| 10 | cells `F1`, `G1`, `H1` | select all three; drag the square in the bottom right corner of the selection down to row 133 | columns `F`, `G`, `H` are filled |

The numbers 15145 and 34299 are the pixels of the areas from the `calib_stats` table (`dnbr_count`).

**Check.** In row 133 (step 94), the value of `D` plus `B` of that row equals 15145, and `E` plus `C` equals 34299: all the pixels have been counted.

We find the threshold with the smallest sum of mistakes:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | header of column `H` | click the letter `H` | the column is selected |
| 2 | menu `Home` → `Conditional Formatting` → `Top/Bottom Rules` → `Bottom 10 Items…` | in the field, type `1` instead of `10`; `OK` | one cell in column `H` is highlighted |
| 3 | highlighted row | read the step number in column `A` and the numbers in `F`, `G`, `H` | step `6`: `F` = 0.0287, `G` = 0.0039, `H` = 0.0326 |
| 4 | the row with step `10` | read `F`, `G`, `H` | 0.0385; 0.0014; 0.0399 |
| 5 | menu `File` → `Save As…` | folder `bustantigo/work/`, name `threshold_dnbr`, format `Excel Workbook (.xlsx)` → `Save` | the file is saved |

Step 6 is the dNBR threshold **0.06**.

![Figure 5. The Excel sheet with the dNBR error table: column A holds the steps from −38, columns B–E the pixel counts, F and G the two error shares, H their sum; in the row of step 6, F 0.0287, G 0.0039, H 0.0326](../../images/ch05-07-error-table.jpg)

*Figure 5. The dNBR error table: at step 6 the sum of errors is the smallest. Screenshot by the author, Excel.*

### Step 4. The RBR steps

**Why.** The same for RBR: whole steps of 0.01.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Raster calculator` (`Raster analysis` group) | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button | tick only `rbr`, `OK` | one layer selected |
| 3 | `Expression` | type `"rbr@1" * 100` | |
| 4 | `Calculated` | leave `[Save to temporary file]` | |
| 5 | window | `Run`, then `Close` | a new layer `Calculated` |
| 6 | `Layers` panel | right-click `Calculated` → `Rename Layer`, type `rbr_x100`, `Return` | |

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Round raster` (`Raster analysis` group) | the `Round raster` window |
| 2 | `Input raster` | `rbr_x100` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Rounding direction` | `Round down` | |
| 5 | `Number of decimals places` | `0` | |
| 6 | `Output raster` | leave `[Save to temporary file]` | |
| 7 | window | `Run`, then `Close` | a new layer `Output raster` |
| 8 | `Layers` panel | right-click `Output raster` → `Rename Layer`, type `rbr_steps`, `Return` | |

**Check.** `Identify Features`, the burnt pixel 688550, 4802050 on the `rbr_steps` layer: the value `57` (RBR 0.5748 × 100 = 57.48).

### Step 5. The RBR histogram by areas

**Why.** The same for RBR: to count how many pixels of each area lie in each step. We look for the threshold of each index separately: RBR has its own numbers, and the dNBR threshold does not suit it.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal histogram` (`Raster analysis` group) | the `Zonal histogram` window |
| 2 | `Raster layer` | `rbr_steps` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Vector layer containing zones` | `calib_areas` | |
| 5 | `Output column prefix` | leave `HISTO_` | |
| 6 | `Output zones` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `hist_rbr`, type `XLSX files (*.xlsx)` → `Save` | |
| 7 | window | `Run`, then `Close` | a new layer `hist_rbr` |

### Step 6. The RBR error table in Excel

**Why.** For each RBR threshold, to add up the missed burn and the extra burn and find the threshold with the smallest sum – by the same rule as for dNBR.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | Finder (Windows – File Explorer, Linux – your file manager) | double-click `bustantigo/work/hist_rbr.xlsx` | the file opens in Excel |
| 2 | `layer` column | see which row has `calib_inside` | usually row 2 |
| 3 | row 1 | click the cell `HISTO_-35` | |
| 4 | keyboard | `Shift+Cmd+→` (Windows and Linux: `Shift+Ctrl+→`), then `Shift+↓` twice | three rows from `HISTO_-35` to `HISTO_64` are selected |
| 5 | keyboard | `Cmd+C` (Windows and Linux: `Ctrl+C`) | |
| 6 | bottom of the window | the `+` button | a new sheet |
| 7 | new sheet | cell `A1`; `Edit` → `Paste Special…`; tick `Transpose`; `OK` | three columns, 100 rows |
| 8 | header of column `A` | click the letter `A`; `Edit` → `Find` → `Replace…`; `Find what`: `HISTO_`; `Replace with`: empty; `Replace All`; close | column `A` holds numbers from `-35` to `64` |

If the first row was `calib_outside`, we swap `B` and `C` below.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | cell `D1` | type `0`, `Return` | |
| 2 | cell `D2` | type `=D1+B1`, `Return`; drag the square down to row 100 | burnt pixels below the step |
| 3 | cell `E1` | type `0`, `Return` | |
| 4 | cell `E2` | type `=E1+C1`, `Return`; drag the square down to row 100 | unburnt land pixels below the step |
| 5 | cell `F1` | type `=D1/15145`, `Return` | the share of missed burn |
| 6 | cell `G1` | type `=(34299-E1)/34299`, `Return` | the share of extra burn |
| 7 | cell `H1` | type `=F1+G1`, `Return` | the sum |
| 8 | cells `F1`, `G1`, `H1` | select all three, drag the square down to row 100 | |
| 9 | header of column `H` | click `H`; `Home` → `Conditional Formatting` → `Top/Bottom Rules` → `Bottom 10 Items…`; `1`; `OK` | one cell is highlighted |
| 10 | highlighted row | read `A`, `F`, `G`, `H` | step `4`: `F` = 0.0256, `G` = 0.0034, `H` = 0.0290 |
| 11 | menu `File` → `Save As…` | folder `bustantigo/work/`, name `threshold_rbr`, format `Excel Workbook (.xlsx)` → `Save` | |

**Check.** In row 100 (step 64): `D` + `B` = 15145, `E` + `C` = 34299.

Step 4 is the RBR threshold **0.04**.

### Step 7. Two burnt / not burnt maps

**Why.** To get the maps themselves, which we will later check against the labels.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Raster calculator` (`Raster analysis` group) | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button | tick only `dnbr`, `OK` | |
| 3 | `Expression` | type `"dnbr@1" >= 0.06` | |
| 4 | `Calculated` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `burn_dnbr`, file type GeoTIFF (`.tif`) → `Save` | |
| 5 | window | `Run`, then `Close` | a new layer `burn_dnbr`: a black-and-white map |

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Raster calculator` (`Raster analysis` group) | the `Raster calculator` window |
| 2 | `Input layers`, the `…` button | tick only `rbr`, `OK` | |
| 3 | `Expression` | type `"rbr@1" >= 0.04` | |
| 4 | `Calculated` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `burn_rbr`, file type GeoTIFF (`.tif`) → `Save` | |
| 5 | window | `Run`, then `Close` | a new layer `burn_rbr` |

The comparison `>=` gives 1 in each pixel where the condition is true and 0 where it is not. So 1 is "burnt" and 0 is "not burnt".

**Check.** `Identify Features`, the burnt pixel 688550, 4802050: the value `1` on both `burn_dnbr` and `burn_rbr`. The unburnt pixel 687410, 4802490: `0` on both maps (dNBR there is −0.0363).

![Figure 6. The Raster calculator window: Expression "dnbr@1" >= 0.06; the Calculated field shows the path to the file burn_dnbr in the folder bustantigo/work](../../images/ch05-07-burn-calculator.jpg)

*Figure 6. The dNBR threshold, 0.06. Screenshot by the author, QGIS.*

![Figure 7. The burn_dnbr map in QGIS: white is 1, 'burnt', black is 0, 'not burnt'; a large white burnt patch and a few scattered white dots around it](../../images/ch05-07-burn-dnbr-map.jpg)

*Figure 7. The 'burnt / not burnt' map from dNBR. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

![Figure 8. The burn_rbr map in QGIS: almost the same white burnt area on a black background](../../images/ch05-07-burn-rbr-map.jpg)

*Figure 8. The same map from RBR with the threshold 0.04. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 8. We check the maps by areas

**Why.** To make sure the maps did exactly what the table promised. The mean of a map of zeros and ones is the share of ones: if 4 out of 100 pixels equal one, the mean is 4 / 100 = 0.04.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal statistics` (`Raster analysis` group) | the `Zonal statistics` window |
| 2 | `Input layer` | `calib_areas` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | delete `_`, type `bd_` | |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count`, `Sum`, `Mean`; the `<` arrow at the top of the list | |
| 7 | `Outputs` → `Zonal Statistics` | leave `[Create temporary layer]` | |
| 8 | window | `Run`, then `Close` | a temporary layer `Zonal Statistics` |

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal statistics` | the `Zonal statistics` window |
| 2 | `Input layer` | `Zonal Statistics` – the temporary layer from the previous pass | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | delete, type `br_` | |
| 6 | `Statistics to calculate`, `…` | tick only `Count`, `Sum`, `Mean`; the `<` arrow | |
| 7 | `Outputs` → `Zonal Statistics` → `…` | `Save to File…` → folder `bustantigo/work/`, name `calib_burn`, type `GPKG files (*.gpkg)` → `Save` | |
| 8 | window | `Run`, then `Close` | a new layer `calib_burn` |
| 9 | `Layers` panel | right-click the temporary `Zonal Statistics` → `Remove Layer…` | |
| 10 | `Layers` panel | right-click `calib_burn` → `Open Attribute Table`; scroll right | `calib_outside`: `bd_sum` 134, `bd_mean` 0.0039; `br_sum` 117, `br_mean` 0.0034. `calib_inside`: `bd_sum` 14710, `bd_mean` 0.9713; `br_sum` 14758, `br_mean` 0.9744 |

**Check.** For `calib_outside`, `bd_mean` equals `G` from the dNBR table at step 6 (0.0039). For `calib_inside`, `bd_mean` plus `F` of the same row equals 1: 0.9713 + 0.0287 = 1. The same for RBR: 0.9744 + 0.0256 = 1.

We remove the working layers and save the project:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Layers` panel | right-click `dnbr_x100` → `Remove Layer…`; the same for `dnbr_steps`, `rbr_x100`, `rbr_steps`, `hist_dnbr`, `hist_rbr` | what remains is `dnbr`, `rbr`, `calib_areas`, `calib_stats`, `burn_dnbr`, `burn_rbr`, `calib_burn` and the earlier layers |
| 2 | menu `Project` | `Save` | the project is saved |

![Figure 9. The Zonal statistics window: Input layer calib_areas, Raster layer burn_dnbr, Output column prefix bd_, Statistics to calculate Count, Sum, Mean](../../images/ch05-07-burn-zonal.jpg)

*Figure 9. The share of ones on the map in each area. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 9. We write the rule and the thresholds in the log

**Why.** To fix the rule and both thresholds in the log while the labels are still unopened.

The thresholds are written down **before** the maps are checked against the labels. We open `bustantigo/log.txt` and add at the end, putting the date and our own numbers in place of `...`:

```
## Threshold for the burn maps — <date>
- rule (written before the maps are compared with the labels; labels not opened): for each index, the threshold with the smallest sum of two shares on the calibration areas: share of calib_inside pixels below the threshold + share of calib_outside pixels at or above it; candidates in steps of 0.01; equal sums -> the lower threshold
- steps: index x 100, Round raster (Round down, 0 decimals), Zonal histogram on calib_areas; sums in Excel
- files: work/hist_dnbr.xlsx, work/hist_rbr.xlsx, work/threshold_dnbr.xlsx, work/threshold_rbr.xlsx
- dNBR: threshold ...; missed burn core ..., extra burn on unburnt land ..., sum ...; at 0.10: ..., ..., ...
- RBR: threshold ...; missed burn core ..., extra burn on unburnt land ..., sum ...
- maps: work/burn_dnbr.tif ("dnbr@1" >= ...), work/burn_rbr.tif ("rbr@1" >= ...); 1 = burnt, 0 = not burnt
- check (Zonal statistics, work/calib_burn.gpkg): calib_outside bd_mean ..., br_mean ...; calib_inside bd_mean ..., br_mean ...
```

## What we got and what it means

This is what we got:

| | dNBR | RBR |
|---|---|---|
| Threshold with the smallest sum of mistakes | 0.06 | 0.04 |
| Missed burn in the core | 0.0287 (435 pixels) | 0.0256 (387 pixels) |
| Extra burn on unburnt land | 0.0039 (134 pixels) | 0.0034 (117 pixels) |
| Sum | 0.0326 | 0.0290 |

**There are few mistakes at any reasonable threshold.** At the dNBR threshold 0.10 the sum is 0.0399; at 0.06 it is 0.0326. The difference is less than one percentage point. This is good news: burnt ground and unburnt land are separated so clearly that the map hardly depends on where exactly in this band the line is drawn.

**Why the threshold is so low.** Our dNBR threshold of 0.06 lies inside the band that Key and Benson call "unburnt" (up to +0.099) [1]. The reason is our images: there is only a week between them, and in a week the unburnt slope hardly changed. Our noise is small – a spread of 0.066 around −0.05 – and the line can stand closer to zero without taking in anything extra. The Key and Benson table was put together from other places and from Landsat images, where the noise may be different. That is why the authors themselves call its thresholds flexible: they are adjusted to the place and the images.

**What stayed beyond the threshold.** Both maps call about 3% of the burn core unburnt. This is not necessarily a mistake: these are islands the fire went round – the grey patches inside the burn scar that we saw on the `dnbr` map. How many of them are real islands and how many are misses of the map, the labels will tell. Of the unburnt land, less than half a per cent of the pixels were called "burnt".

**dNBR or RBR?** RBR has a slightly smaller sum of mistakes: 0.0290 against 0.0326. But these are mistakes on the calibration areas, which are not perfect themselves. Which map to keep, the 225 labels will decide, by the rule written in the plan in advance: the map with the higher accuracy for the "burnt" class wins, and if the difference is smaller than one standard error, RBR wins [3].

**Limits.** The thresholds hold only for this pair of images. The rule for choosing them is general: for any other pair it can be repeated on that pair's calibration areas.

## Three questions

1. Why do we add up mistakes as shares and not as numbers of pixels?

   :::{dropdown} Answer
   There is more than twice as much unburnt land in the areas as burn core. A sum of pixels would give it more weight, and the threshold would drift upwards, missing burnt ground. Shares give both mistakes the same weight.
   :::

2. Why can the threshold not be chosen from the 225 labels?

   :::{dropdown} Answer
   The labels are the check of the map. A threshold chosen from them would fit the map to the check, and the accuracy would come out better than it really is.
   :::

3. Why does the mean of a burnt / not burnt map inside an area equal the share of burnt pixels?

   :::{dropdown} Answer
   The map holds only zeros and ones. The sum is the number of ones, and the mean is the sum divided by the number of pixels, that is, the share of ones.
   :::

## Why we can trust it

- **The rule was written before the comparison.** The way of choosing the threshold and both thresholds are in the project log; the labels were not opened. The order "first the threshold from the areas, then the labels" was written in the study plan before the indices were calculated [3].
- **Every number is a count of pixels.** The Excel table is the adding up of counts from the histogram, with no ready-made functions.
- **The count adds up:** the last row of the table accounts for all 15,145 and 34,299 pixels.
- **The map repeats the table:** the shares of ones on the maps by area agree with the shares from Excel to four decimal places.
- **A sanity check:** the burnt pixel is "burnt" on both maps, the unburnt pixel "not burnt"; the dNBR threshold is close to the limit of the Key and Benson table, and we understand why it is slightly lower.
- **What has not been checked.** How accurate the map really is. The labels will tell.

## Worth knowing

The rule "take the threshold with the smallest sum of mistakes" is older than satellites. Medicine chooses the cut-off for a blood test in a similar way: above it, "ill"; below it, "healthy". Missing a sick person and frightening a healthy one are two mistakes, and doctors also plot how they change as the cut-off moves. If both mistakes are equally bad, the cut-off is set where their sum is smallest. If one is worse – missing a sick person, for example, is much more dangerous – it is given more weight, and the cut-off moves.

## Programmer's tips

- **Steps instead of a hundred runs.** Instead of counting the mistakes for each threshold separately, we make a histogram once and after that only add up.
- **A comparison in the raster calculator gives 1 or 0.** The expression `"dnbr@1" >= 0.06` is a ready yes / no mask straight away.
- **The mean of a mask is a share.** Any yes / no map can be checked by area with one `Zonal statistics` run with `Mean`.
- **A running total by hand.** `=D1+B1` dragged down is a running total without any functions. It works the same way in Excel and LibreOffice in any language.

## New terms

| Term | What it is |
|---|---|
| threshold | the number from which a pixel counts as burnt |
| extra burn | unburnt land that the map called burnt |
| missed burn | burnt ground that the map called unburnt |
| histogram | a table of how many values fell into each step |
| running total | the sum of all the values from the top of the column down to this row |
| `Zonal histogram` | QGIS tool: a histogram of a raster inside each outline |
| `Round raster` | QGIS tool: rounds the values of a raster |

## Possible mistakes

- **`dnbr_steps` shows `77` in the burnt pixel, not `76`.** `Round to nearest` was chosen in `Rounding direction`. Remove the layer and do it again with `Round down`.
- **The Excel table has more or fewer than 133 steps.** In step 3 the selection did not reach the end of the rows or took in columns before `HISTO_`. Start again on a new sheet.
- **In the last row `D` + `B` does not equal 15145.** The formula was not dragged all the way down, or `D1` is not 0. Check `D1` and drag `D2` down to row 133.
- **The highlighted step is far from 6 (for dNBR).** Most likely columns `B` and `C` are mixed up: in step 2 the first row was `calib_outside`. Swap `B` and `C` in the formulas.
- **The `burn_dnbr` map is all black or all white.** The expression has no `>=`, or has a comma instead of a point: it must be exactly `"dnbr@1" >= 0.06`.
- **`bd_mean` in `calib_outside` is not 0.0039.** The map was built with the wrong threshold or from another layer. Check the expression in step 7.

## Exercise

For your own pair of images and your own calibration areas, find the dNBR threshold with the smallest sum of the two mistakes. Then calculate the sum of mistakes for the threshold 0.10 and compare.

:::{dropdown} Answer
The sign that it worked is that the last row of the table accounts for all the pixels of both areas, and the shares on the burnt / not burnt map by area agree with the table. If your threshold is noticeably higher than 0.10, look at how many days there are between the images and what could have changed on the unburnt land in that time.
:::

## What we can do now

- Count the two mistakes of a map – extra burn and missed burn – for any threshold.
- Choose a threshold from the data by a rule written in advance.
- Make a histogram of a raster by area and running totals in Excel.
- Turn a map of numbers into a yes / no map and check it by area.

## What we saved

- `bustantigo/work/hist_dnbr.xlsx`, `bustantigo/work/hist_rbr.xlsx` – histograms by area;
- `bustantigo/work/threshold_dnbr.xlsx`, `bustantigo/work/threshold_rbr.xlsx` – error tables;
- `bustantigo/work/burn_dnbr.tif`, `bustantigo/work/burn_rbr.tif` – two burnt / not burnt maps;
- `bustantigo/work/calib_burn.gpkg` – the check of the maps by area;
- the project `bustantigo.qgz`;
- `bustantigo/log.txt` – the rule and the thresholds.

## Sources

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> – Table LA-2 on p. LA-39.
2. Parks S.A., Dillon G.K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827
3. Project repository: study plan, `research/analysis-plan.md`, section 8.1.
