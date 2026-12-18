---
title: "3.1 Light, wavelength, reflectance"
---

> **Research route.** Stage 3 of 8 – what a satellite measures. The place and the terrain are described. Today we see how a leaf, charcoal, soil and water reflect light. Both the burn scar map and the difference between grass and shrub rest on this physics.

## Where we are

So far we have worked with the shape of the land: the burn scar outline, the pieces by last fire, heights, slope and aspect. We understand a raster as a grid of measurements in which each cell holds one number; in an elevation model that number is height. In a satellite image the cells also hold numbers, but they are no longer heights: they are the share of sunlight that the surface reflected towards the satellite. At the very start of the book we saw the burn scar near Bustantigo in a Sentinel-2 image: on screen the burnt ground is dark brown and the live vegetation green. Why is that? To read images rather than guess at them, we need physics. The question of the lesson: why do a leaf, a burn scar, bare ground and water give the satellite different numbers?

## What we will have at the end

- `data/usgs_splib07_<date>/` – the USGS spectral library: measured reflectance curves of hundreds of materials. Later in the book, "the USGS library".
- `work/spectra_usgs.xlsx` – an Excel workbook: six curves from the library on the sheet `Sheet1` and their chart on the sheet `spectra_chart`. Later in the book, "the USGS curves".
- A table: the reflectance of six surfaces at three places in the spectrum where Sentinel-2 measures.
- The ability to build and read a spectral curve, and to tell reflected light from emitted light.

## Before we start

- A spreadsheet program: Microsoft Excel (macOS, Windows) or the free LibreOffice Calc (macOS, Windows, Linux).
- A plain text editor: TextEdit on macOS, Notepad on Windows, Text Editor on Linux.
- A calculator.

## Research

**Why the project needs this.** All four questions of the study – where the burn scar lies, whether the shrubs have come back, whether the pasture holds, whether bare ground has been exposed – come down to one: what covers the slope in this cell? The satellite gives us only numbers: reflectance at a few wavelengths. If shrubs, grass, ground and burn scar have different reflectance, they can be told apart. If it is similar, no method will separate them reliably. Today we look at where the reflectance of surfaces diverges and where it is alike.

**The words we use throughout the book.** For light, the book has four verbs and one quantity, with no synonyms.

- A surface **reflects** light, **absorbs** it or **transmits** it [CC]. Every body also **emits** light itself – the hotter it is, the more strongly and the shorter the wavelength.
- **Reflectance** – the share of incoming light that a surface reflects: from 0 (it absorbs everything) to 1 (it reflects everything).
- **Wavelength** – what makes one kind of light different from another. We measure it in micrometres, µm (a thousandth of a millimetre).
- We name the parts of the spectrum in English, always with their range:

| Name | Range | What it is |
|---|---|---|
| `visible` | 0.4–0.7 µm | the light the eye sees [CC]; it includes `blue` (0.446–0.500 µm), `green` (0.500–0.578 µm), `red` (0.620–0.7 µm) [CC] |
| `NIR` | 0.7–1.3 µm | near infrared; it comes from the Sun, and the surface reflects it |
| `SWIR` | 1.3–3 µm | short-wave infrared; also from the Sun, also reflected |
| `TIR` | 3–100 µm | thermal infrared; the surface itself emits it [CC] |

The boundary between `NIR` and `SWIR` at 1.3 µm is a convention: this is where we draw it in our book. The whole range from 0.7 to 3 µm is also called reflected infrared, and from 3 to 100 µm thermal infrared [CC].

We write a single wavelength like this: the name of the part of the spectrum and the number, for example `red`, 0.665 µm; `NIR`, 0.833 µm; `SWIR`, 2.203 µm. A **spectral curve** is the reflectance of a surface at all wavelengths in turn.

**What is known about our surfaces.**

- **Leaf.** Chlorophyll absorbs `blue` and `red` and reflects `green` [CC]. The cells of a healthy leaf reflect `NIR` [CC]. The water in a leaf absorbs in `SWIR`, around 1.45 and 1.94 µm; when a leaf loses water, its reflectance rises, most of all at these wavelengths [3].
- **Water.** Water absorbs `red` and `NIR` more strongly than `blue` [CC].
- **Burn scar.** After a fire, reflectance in `NIR` is low and in `SWIR` high [4].

**Reflected and emitted.** The wavelength at which a body emits most strongly is ≈ 2898 / T µm, where T is the temperature in kelvins (Wien's law) [5]. The Sun (5772 K [6]) emits most strongly in `visible`, around 0.50 µm. The ground of the slope at 15 °C (288 K) emits most strongly in `TIR`, around 10 µm. A forest fire (600–1000 K [7]) peaks around 2.9–4.8 µm. The bands of Sentinel-2 lie in `visible`, `NIR` and `SWIR`, from 0.44 to 2.2 µm: there the satellite measures reflected sunlight, not the heat of the surface.

![Reflected and emitted: the emission curves of the Sun (5772 K), a forest fire (1000 K) and the ground (288 K), each scaled to its own peak. The Sun emits most strongly around 0.5 µm (visible), a forest fire around 2.9 µm, the ground around 10 µm (TIR). The Sentinel-2 bands lie from 0.44 to 2.2 µm](../../images/ch03-01-sun-and-earth.svg)

**The options.** We need real reflectance curves for our surfaces.

1. **A ready-made figure from a book or paper.** The shape of the curve is visible, but there are no numbers, and nothing to check.
2. **Measure them ourselves with a field spectrometer.** Best for our slope, but we do not have a spectrometer.
3. **An open spectral library** – curves measured with a spectrometer, with descriptions of the samples. There are two large ones: the USGS library, version 7 [1, 2], and NASA's ECOSTRESS library [8].

**Our choice and why.** The USGS library. It has been placed in the public domain (CC0 1.0), it is stored as plain text files, and it has a curve for a burnt surface; ECOSTRESS has no separate group for burn scars. All six curves we need were measured with spectrometers of the same type (ASD) on the same grid: 2,151 values from 0.35 to 2.5 µm, every 0.001 µm [1]. We will build the curves ourselves in a spreadsheet program: every number on the chart will come from a library file.

We take six curves. None is from Asturias: these are samples from the USA.

| What is on our slope | USGS library sample | Where it was measured |
|---|---|---|
| leaf | a fresh oak leaf | in the laboratory |
| shrubs | a chamise bush, an evergreen shrub of California | in the field |
| dry pasture grass | dry golden grass | in the laboratory |
| bare ground | dry mud from a desert lake bed | in the field |
| burn scar | the surface of a burn scar | in the field |
| water | marsh water | in the field |

**What could mislead us, and how we will notice.**

- **Not our plants and not our ground.** We have gorse, heather and our own soils, not a Californian shrub and desert mud. The shape of a curve – where its dips and rises are – is set by chlorophyll, leaf cells and water; that is physics, and it is the same. The exact numbers are not. Check: in the conclusions we compare the shape and the order of the surfaces, not hundredths.
- **Laboratory and field.** In the laboratory the spectrometer measures one leaf; in the field, the whole bush, with shadows between the branches and the ground beneath it. Check: we compare leaf and bush in `NIR`, 0.833 µm.
- **Deleted channels.** In the field curves some values have been replaced by the number −1.23·10³⁴: this is how the library marks channels where the gases of the air absorbed the light on its way to the spectrometer [1]. If we do not remove them, the chart will break. Check: Excel will report how many cells were cleared – it should be 980.
- **Units.** Wavelength is in µm, reflectance a share from 0 to 1 – not nanometres and not per cent. Check: the first wavelength is 0.350, the last 2.500; reflectance is no more than 1.
- **A number pasted as text.** Then it can be neither calculated with nor plotted. Check: Excel shows `Count` at the bottom of the window, and the numbers in the cells are aligned to the right.

## How to do it

### Step 1. We download the library

**Why.** To get the curves as numbers that can be checked.

**Data**

- USGS Spectral Library Version 7, the file `ASCIIdata_splib07a.zip` – measured curves in text form, 20.8 MB.
- Licence: CC0 1.0, public domain [2]. Credit: Kokaly, R. F. et al., 2017, USGS Spectral Library Version 7 Data, https://doi.org/10.5066/F7RR1WDJ.

1. We open the page <https://www.sciencebase.gov/catalog/item/586e8c88e4b0f5ce109fccae> – `Spectra of materials in ASCII format` – in a browser.
2. In the `Attached Files` list we click the name `ASCIIdata_splib07a.zip` (labelled `“measured spectra”`, 20.8 MB). The file is saved to the downloads folder.
3. In the folder `bustantigo/data/` we create the folder `usgs_splib07_<date>` with today's date, for example `usgs_splib07_2026-12-10`.
4. We move `ASCIIdata_splib07a.zip` from the downloads folder into this folder: on macOS, drag it in Finder from `Downloads`. Windows: in File Explorer, select the file in `Downloads`, `Ctrl+X`, open the new folder, `Ctrl+V`. Linux: the same, in the file manager.
5. We unpack it: on macOS, a double click on the archive. Windows: right-click the archive → `Extract All…` → `Extract`. Linux: right-click → `Extract Here`.

**Check.** Next to the archive a folder `ASCIIdata_splib07a` has appeared. Inside are chapter folders (`ChapterV_Vegetation`, `ChapterS_SoilsAndMixtures` and others) and wavelength files, among them `splib07a_Wavelengths_ASD_0.35-2.5_microns_2151_ch.txt`.

### Step 2. The wavelength column

**Why.** In the library the wavelengths are stored in a separate file: one for all the curves of the ASD spectrometer. This is the X axis of our chart.

**Data**

- `ASCIIdata_splib07a/splib07a_Wavelengths_ASD_0.35-2.5_microns_2151_ch.txt` – the first line is a header, followed by 2,151 numbers, one per line. The notation `3.4999999e-001` means 3.4999999 · 10⁻¹, that is, 0.35 µm.

1. We open the file in a text editor: on macOS, right-click the file → `Open With` → `TextEdit`. Windows: right-click → `Open with` → `Notepad`. Linux: right-click → `Open With` → `Text Editor`.
2. `Edit` → `Select All`, then `Edit` → `Copy` (macOS – `Cmd+A`, `Cmd+C`; Windows and Linux – `Ctrl+A`, `Ctrl+C`).
3. In Excel: `File` → `New` (`Cmd+N`; Windows – `Ctrl+N`). If Excel shows a gallery of templates, we choose `Blank Workbook` → `Create`.
4. We click cell `A1` and paste: `Cmd+V` (Windows – `Ctrl+V`). In LibreOffice Calc, pasting opens the `Text Import` window: we click `OK`.
5. We click `A1`, type `wavelength_um` and press `Return` (Windows and Linux – `Enter`). This name replaces the library's long header.

![The USGS library wavelength file in TextEdit: the first line is a header, followed by one number per line](../../images/ch03-01-textedit-wavelengths.jpg)

**Check.** We click `A2`: the formula bar above the table shows `0.34999999`. The numbers in the column are aligned to the right of the cells – so Excel has understood them as numbers.

### Step 3. Six curves

**Why.** To put the six surfaces side by side, on one wavelength axis. Each file has the same 2,151 lines as the wavelength file, in the same order, so the rows of the table line up by themselves.

**Data**

- Six files from the folder `ASCIIdata_splib07a` (paths below). In each, the first line is the name of the sample, followed by 2,151 reflectance values.

For each file the actions are the same: we open the file in a text editor, as in step 2; `Edit` → `Select All`, `Edit` → `Copy`; in Excel we click the first cell of the column, `Cmd+V` (`Ctrl+V`); we click the same cell, type a short name, `Return` (`Enter`).

1. `ChapterV_Vegetation/splib07a_Oak_Oak-Leaf-1_fresh_ASDFRa_AREF.txt` → cell `B1`, name `oak_leaf_fresh`.
2. `ChapterV_Vegetation/splib07a_Chamise_CA01-ADFA-1_bush_1_ASDFRa_AREF.txt` → cell `C1`, name `chamise_bush`.
3. `ChapterV_Vegetation/splib07a_Grass_Golden_Dry_GDS480_ASDFRa_AREF.txt` → cell `D1`, name `dry_grass`.
4. `ChapterS_SoilsAndMixtures/splib07a_Stonewall_Playa_Dry_Mud_2001_ASDFRa_AREF.txt` → cell `E1`, name `dry_mud`.
5. `ChapterS_SoilsAndMixtures/splib07a_BurnArea_TopSurface_WRF00-02_ASDFRb_AREF.txt` → cell `F1`, name `burned_surface`.
6. `ChapterV_Vegetation/splib07a_MarshWater_CRMS121v69-NoGlnt_ASDFRa_AREF.txt` → cell `G1`, name `marsh_water`.

**Check.** We click the column letter `A` above the table, then, holding `Shift`, the letter `G`: seven columns are selected. At the bottom of the window Excel shows `Count: 15064` – seven columns of 2,152 cells (a name and 2,151 numbers).

### Step 4. Numbers in a familiar form

**Why.** Excel shows numbers as `3.50E-01`. Three decimal places are easier to read: 0.350.

1. Columns `A`–`G` are selected (as in the check in step 3).
2. `Format` → `Cells…`. In the `Format Cells` window, on the `Number` tab, in the `Category` list we choose `Number`.
3. `Decimal places`: `3`.
4. `OK`.

![The Format Cells window: category Number, three decimal places](../../images/ch03-01-format-cells.jpg)

**Check.** `A2` shows `0.350`. Columns `C`, `F` and `G` have become very wide: they contain the huge numbers of the deleted channels. We will remove them in the next step.

In LibreOffice: `Format` → `Cells…` → `Numbers` tab → `Category`: `Number`, `Decimal places`: `3` → `OK`.

### Step 5. We remove the deleted channels

**Why.** In three field curves – the bush, the burn scar and the water – some channels are marked with the number −1.23·10³⁴. This is not reflectance but a mark meaning "not measured here". We make these cells empty, and there will be a gap in the chart.

1. In the `Name Box` to the left of the formula bar we type `B2:G2152` and press `Return` (`Enter`): the whole reflectance table is selected.
2. `Edit` → `Find` → `Replace…`. The `Find & Replace` window opens on the `Replace` tab. In Excel for Windows – `Ctrl+H`; in LibreOffice – `Edit` → `Find & Replace…`.
3. `Find what`: `-1.23E+34`. `Replace with`: we leave it empty.
4. We click `Options` and tick `Find entire cells only` (in Excel for Windows – `Match entire cell contents`; in LibreOffice – `Entire cells`). Without it the replacement might touch part of another number.
5. `Replace All`. Excel says: `All finished. We made 980 replacements.` We click `OK`, then `Close`.
6. We select columns `A`–`G`, as in the check in step 3, and choose `Format` → `Column` → `AutoFit Selection`: the columns become as wide as their contents.

![The Find & Replace window: find −1.23E+34, replace with nothing, Find entire cells only ticked](../../images/ch03-01-replace.jpg)

![Excel's message: 980 replacements made](../../images/ch03-01-replace-980.jpg)

**Check.** 980 replacements: bush – 295, burn scar – 276, water – 409; the leaf, the grass and the mud have no deleted channels. With columns `A`–`G` selected, the bottom of the window shows `Count: 14084` (15064 − 980).

### Step 6. We freeze the row of names

**Why.** The table is long – 2,152 rows. Let the column names always stay at the top, wherever we scroll.

1. In the `Name Box` we type `A1` and press `Return`: the table goes back to the beginning. This matters: Excel freezes the row that is currently shown first.
2. The `View` tab on the ribbon → `Freeze Panes` → `Freeze Top Row`.

In LibreOffice: `View` → `Freeze Cells` → `Freeze First Row`.

![The table of six curves: wavelength in µm and the reflectance of six surfaces, three decimal places](../../images/ch03-01-table.jpg)

**Check.** We scroll down the table: row 1 with the column names stays at the top.

### Step 7. The chart

**Why.** To see the curves in full and compare their shapes.

1. In the `Name Box` we type `A1:G2152`, `Return`.
2. `Insert` → `Chart` → `X Y (Scatter)`. Excel inserts a scatter chart.
3. The chart is selected, and a `Chart Design` tab has appeared on the ribbon. `Chart Design` → `Change Chart Type` → `X Y (Scatter)` → in the second row of pictures, the second one: `Scatter with Straight Lines`. The points are joined by thin lines.
4. `Chart Design` → `Move Chart` → `New sheet`, name `spectra_chart` → `OK`. The chart takes up a separate sheet across the whole screen.
5. Right-click the numbers on the horizontal axis → `Format Axis…`. The `Format Axis` panel opens on the right; in the `Axis Options` section → `Bounds`: `Minimum` – `0.3`, `Maximum` – `2.5`; `Units`: `Major` – `0.2`. We confirm each number with `Return`. We close the panel with the cross.
6. `Chart Design` → `Add Chart Element` → `Axis Titles` → `Primary Horizontal`. Once more: `Add Chart Element` → `Axis Titles` → `Primary Vertical`.
7. Labels. We click the horizontal axis label `Axis Title`, then click the formula bar above the sheet, type `wavelength, um` and press `Return`. In the same way, the vertical axis label becomes `reflectance (0-1)`, and the chart title `Chart Title` becomes `USGS Spectral Library v7: six surfaces`.

The chart must be a scatter chart (`X Y (Scatter)`): then the X axis carries the wavelengths from column `A`, not row numbers.

In Excel for Windows: the `Insert` tab → the icon `Insert Scatter (X, Y) or Bubble Chart` → `Scatter with Straight Lines`. In LibreOffice: `Insert` → `Chart…` → `XY (Scatter)` → `Lines Only` → `Finish`; for the axis bounds, double-click the axis → `Scale` tab.

![The Format Axis panel: bounds of the horizontal axis 0.3 and 2.5, step 0.2](../../images/ch03-01-format-axis.jpg)

![Our chart in Excel: six curves from the USGS library from 0.35 to 2.5 µm. The gaps are the deleted channels of the field curves](../../images/ch03-01-chart.jpg)

**Check.** The X axis shows wavelength in µm, the Y axis reflectance, the share of incoming light from 0 to 1 (0.85 means the surface reflects 85% of the light). Six lines, with names in the legend below the chart. The `oak_leaf_fresh` line rises sharply around 0.7 µm. `chamise_bush`, `burned_surface` and `marsh_water` have their widest gaps around 1.4 and 1.9 µm; there are narrow ones too, for example around 0.76 µm in the bush and the water, and a cut after 2.4 µm. The colours of the lines in your Excel may differ: the program chooses them.

### Step 8. We save

1. `File` → `Save As…`. If Excel offers to save to OneDrive, we click `On My Mac`.
2. `Save As`: `spectra_usgs`; folder – `bustantigo/work/`; `File Format`: `Excel Workbook (.xlsx)`.
3. `Save`.

In LibreOffice, in the `File type` field, we choose `Excel 2007-365 (.xlsx)`.

**Check.** The folder `bustantigo/work/` holds `spectra_usgs.xlsx`; it has two sheets: `spectra_chart` and `Sheet1`.

### Step 9. We read the curve of the leaf

**Why.** To learn to read a spectral curve part by part, on the most expressive one – the fresh leaf. We take the numbers from our table.

The library's grid runs every 0.001 µm from 0.350, and the first row of the table holds the names. So the row number for a wavelength is: row = 1000 × (wavelength − 0.35) + 2. For example, 0.665 µm is row 1000 × 0.315 + 2 = 317.

On the sheet `Sheet1` we type the address in the `Name Box` and press `Return`, then look at column `B` (`oak_leaf_fresh`):

1. `A207` – 0.555 µm; `B207` – 0.176. **The green peak:** chlorophyll hardly absorbs `green`, so the leaf reflects it. That is why the leaf looks green to the eye.
2. `A317` – 0.665 µm; `B317` – 0.099. **The dip in `red`:** chlorophyll absorbs most strongly here.
3. `A485` – 0.833 µm; `B485` – 0.847. **The plateau in `NIR`:** the cells of the leaf reflect 85% of the light – 8.5 times more than in `red`, 0.665 µm. The sharp rise in reflectance between 0.68 and 0.75 µm is called the **red edge**.
4. `A1102` – 1.45 µm; `B1102` – 0.241. **A dip in `SWIR`:** the water in the leaf absorbs.
5. `A1592` – 1.94 µm; `B1592` – 0.107. **The second dip in `SWIR`:** the water in the leaf absorbs even more strongly.
6. `A1855` – 2.203 µm; `B1855` – 0.248. In `SWIR` the leaf's reflectance is low: here too the water in the leaf absorbs.

![Row 485 of our table: 0.833 µm (NIR). The leaf reflects 0.847, the bush 0.254, dry grass 0.308, dry mud 0.533, the burn scar 0.039, water 0.025](../../images/ch03-01-row-485.jpg)

![How to read the curve of a leaf: 1 – the green peak (0.18), 2 – the dip in red (0.10), 3 – the red edge, 4 – the plateau in NIR (0.85), 5 and 6 – the dips in SWIR where the water in the leaf absorbs (0.24 and 0.11). Curves: USGS Spectral Library v7 (Kokaly et al. 2017)](../../images/ch03-01-read-a-curve.svg)

**Check.** We find the same places on our own chart: the rise around 0.7 µm, the plateau around 0.85, the dips at 1.45 and 1.94 µm.

### Step 10. Three places in the spectrum for all six

**Why.** To reduce the curves to the numbers a satellite will give. Sentinel-2 measures in separate narrow parts of the spectrum – bands. Three of them lie around `red`, 0.665 µm, `NIR`, 0.833 µm, and `SWIR`, 2.203 µm [9]. How the sensor is built and what bands it has, we will look at separately; for now we take the value of the curve at the centre of the band.

1. In the `Name Box` we type `B317:G317`, `Return` – the reflectance of the six surfaces in `red`, 0.665 µm.
2. `B485:G485` – in `NIR`, 0.833 µm.
3. `B1855:G1855` – in `SWIR`, 2.203 µm.

We round to hundredths:

| Surface | `red`, 0.665 µm | `NIR`, 0.833 µm | `SWIR`, 2.203 µm |
|---|---|---|---|
| fresh oak leaf | 0.10 | 0.85 | 0.25 |
| chamise bush | 0.07 | 0.25 | 0.10 |
| dry grass | 0.23 | 0.31 | 0.25 |
| dry mud (bare ground) | 0.49 | 0.53 | 0.48 |
| burn scar surface | 0.03 | 0.04 | 0.16 |
| marsh water | 0.03 | 0.02 | 0.01 |

![Row 1855 of our table: 2.203 µm (SWIR). The burn scar reflects 0.156 – more than in NIR, 0.833 µm (0.039)](../../images/ch03-01-row-1855.jpg)

**Check.** Each number in the table is in its own cell, and on the chart the curve passes through that value at its wavelength.

### Step 11. Reflected or emitted

**Why.** To confirm by hand where the Sun emits, where the ground does and where a forest fire does.

**Data**

- Wien's law: the wavelength at which a body emits most strongly is ≈ 2898 / T µm [5].
- Temperatures: the Sun – 5772 K [6]; the ground of the slope at 15 °C – 288 K; a forest fire – 600–1000 K [7].

1. The Sun: 2898 / 5772 = 0.50 µm – `visible`.
2. The ground: 2898 / 288 = 10.06 µm – `TIR`.
3. A forest fire: 2898 / 1000 = 2.90 µm and 2898 / 600 = 4.83 µm.

**Check.** Your numbers match the peaks in the emission diagram in "The research": 0.5, 2.9 and 10.1 µm.

### Step 12. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Light, wavelength, reflectance — <today's date>
- USGS Spectral Library v7 ASCIIdata_splib07a.zip (CC0) -> data/usgs_splib07_<date>/
- work/spectra_usgs.xlsx: Sheet1 = wavelength_um + 6 curves (2151 rows, 0.350-2.500 um); spectra_chart = chart
- deleted channels -1.23E+34 cleared: 980 replacements
- red 0.665 / NIR 0.833 / SWIR 2.203: leaf 0.10/0.85/0.25; bush 0.07/0.25/0.10; dry grass 0.23/0.31/0.25;
  dry mud 0.49/0.53/0.48; burned surface 0.03/0.04/0.16; water 0.03/0.02/0.01
- only the burned surface reflects more in SWIR 2.203 than in NIR 0.833
- Wien: Sun 0.50 um, ground 10.06 um, flame 2.90-4.83 um
```

We save `log.txt`.

## What we got and what it means

The six surfaces reflect differently, and the difference is greatest not in `visible` but in `NIR` and `SWIR`.

- **Live green vegetation** reflects little in `red`, 0.665 µm, and a lot in `NIR`, 0.833 µm. The leaf's reflectance in `NIR` is 8.5 times its reflectance in `red`; the bush's, 3.9 times.
- **Dry grass and bare ground** have no red edge: from `red` to `NIR` their reflectance rises only 1.3 and 1.1 times. The shapes of their curves are similar; they differ mainly in the level of reflectance. This is the first warning for the questions about pasture and bare ground: dry grass and ground are hard for the satellite to tell apart, and for them the research plan also relies on 25 cm aerial photographs.
- **The burn scar** reflects little in `visible` and `NIR` (0.03–0.04) and more only in `SWIR` (0.16 at 2.203 µm). It is the only one of the six surfaces whose reflectance in `SWIR` is greater than in `NIR` – four times greater. That is why the burn scar shows up so well in a `SWIR` image. Later in the book we will turn this difference into a formula.
- **Water** reflects least of all, and almost nothing in `NIR` and `SWIR`: it absorbs.
- **The bush reflects less than the leaf.** In `NIR` the bush in the field reflects 0.25, the leaf in the laboratory 0.85. In the field the spectrometer also measures the shadows between the branches, the small stems and the ground under the bush; and these are different plants. A satellite cell on the slope is even more mixed.

And the main thing for the whole book: all of this is reflected sunlight. These curves say nothing about the temperature of the surface; a surface emits its heat in `TIR`.

**The limits of the result.** The samples are from the USA, not from Asturias: our shrubs, grasses and soils will give the same shapes of curve but different numbers. Each surface is one curve of one sample, with no spread. And between the satellite and the ground there is still the air, which we have not yet taken into account.

## Three questions

1. Why does a leaf look green to the eye, when its reflectance is greatest not in `green` but in `NIR`?

   :::{dropdown} Answer
   The eye sees only `visible`, 0.4–0.7 µm. Within it, the leaf reflects `green` most (0.18 at 0.555 µm): chlorophyll absorbs `blue` and `red`. But in `NIR` the cells of the leaf reflect 0.85 – more than any colour in `visible`. The eye does not see `NIR`; the satellite measures it.
   :::

2. Why can Sentinel-2 not see the ground at night, while a satellite with a `TIR` band around 10 µm can?

   :::{dropdown} Answer
   The bands of Sentinel-2 lie in `visible`, `NIR` and `SWIR` – there the satellite measures reflected sunlight, and at night there is nothing to reflect. In `TIR` around 10 µm the ground itself emits (2898 / 288 ≈ 10 µm), by day and by night.
   :::

3. Why does a bush in the field reflect three times less in `NIR` than a leaf in the laboratory?

   :::{dropdown} Answer
   In the laboratory the spectrometer measures one leaf. In the field it measures the whole bush: the shadows between the branches, the small stems, the ground under the bush. Their reflectance is lower, and the curve of the bush is a mixture. Besides, these are different plants.
   :::

## Why we can trust it

- **The source.** The curves were measured and described by the USGS spectroscopy laboratory, and the methods are published [1]; the data are open (CC0), and every file has its record number in the library.
- **The table was assembled without loss.** `Count` with seven columns selected was 15,064 (7 × 2,152) before cleaning and 14,084 after; Excel reported exactly 980 replacements.
- **Row and wavelength agree.** Check for yourself: 1000 × (2.203 − 0.35) + 2 = 1855; `A1855` holds 2.203.
- **Arithmetic by hand.** 0.85 / 0.10 ≈ 8.5; 0.16 / 0.04 = 4; you calculated Wien's law in step 11.
- **Agreement with reference works.** The green peak, the dip in `red` and the high reflectance of the leaf in `NIR` match what is known about leaves [CC]; the low reflectance of the burn scar in `NIR` and the high reflectance in `SWIR` match the USGS description [4]; the dips where the water in the leaf absorbs match experiments on leaves [3].
- **What has not been checked.** The detailed descriptions of the samples are in a 1.35 GB library archive, and we did not open them. About the burn scar sample we know only its name: the top surface of a burn scar, measured in the field. Which fire it was and how long after it the sample was measured, we do not know.

## Worth knowing

The widest gaps in the field curves – around 1.4 and 1.9 µm – are where the water vapour in the air absorbs almost all the sunlight [1]. The satellite cannot see the ground there. The designers of Sentinel-2 put this to use: one of the satellite's bands is placed precisely in such a gap, at about 1.374 µm. Light reflected by the ground does not reach it, so if something reflects strongly in this band, it must be a high cloud above the water vapour – a cirrus cloud [10].

## Programmer's tips

- **How a USGS file is laid out.** The first line is the name of the sample, followed by one number per line. The wavelengths are in a separate file, one for all the curves of one spectrometer.
- **`Count` at the bottom of the window is a quick check.** Select the columns, and Excel shows at once how many filled cells they hold. No formulas, no counting by eye.
- **The `Name Box` instead of scrolling.** To select 2,151 rows or jump to row 1855, type the address in the `Name Box`.
- **The row from the wavelength.** Where the grid is regular, the row number is calculated with a formula, not looked for by eye: row = (wavelength − start) / step + number of header rows + 1.
- **Search for the "not measured" mark as a whole cell.** Otherwise the replacement will touch similar pieces of other numbers.
- **Change a chart label through the formula bar.** Click the label, click the formula bar, type, `Return`.
- **We do not touch the originals.** We only read the library's text files; we work in our own table in `work/`.

## New terms

| Term | What it is |
|---|---|
| Wavelength | what makes one kind of light different from another; in this book, in µm |
| Micrometre, µm | a thousandth of a millimetre |
| Reflects, absorbs, transmits | the three paths of incoming light: back, into the surface, through it |
| Emits | a body itself emits light; the hotter it is, the shorter the peak wavelength |
| Reflectance | the share of incoming light that a surface reflects, from 0 to 1 |
| `visible` | 0.4–0.7 µm; the light the eye sees; it includes `blue`, `green`, `red` |
| `NIR` (near infrared) | 0.7–1.3 µm; from the Sun, reflected; a leaf reflects a lot of it |
| `SWIR` (short-wave infrared) | 1.3–3 µm; from the Sun, reflected; here water absorbs and the burn scar stands out |
| `TIR` (thermal infrared) | 3–100 µm; the surface itself emits it |
| Spectral curve | the reflectance of a surface at all wavelengths in turn |
| Spectral library | a collection of measured spectral curves with descriptions of the samples |
| Red edge | the sharp rise in the reflectance of a living leaf between 0.68 and 0.75 µm |
| Deleted channel | a value marked in the library as not measured (−1.23·10³⁴) |
| Wien's law | the peak emission wavelength ≈ 2898 / T µm; T in kelvins |

## Possible mistakes

**The numbers are aligned to the left, and `Count` is smaller than expected.** The numbers were pasted as text. Select the column (click the column letter) → `Data` → `Text to Columns…` → `Finish`.

**Cell `A2` is empty and `A1` holds the name.** The name was typed together with a line break and overwrote the first number. `Edit` → `Undo`, and type the name again without an extra `Return` inside the text.

**All the lines are squashed at the bottom of the chart, and the axis runs into huge negative numbers.** The deleted channels are still in the table. Repeat step 5.

**The X axis runs from 1 to 2151.** The chart is not a scatter chart. Delete the chart and build it again as `X Y (Scatter)`.

**Straight lines are drawn across the gaps.** Excel is joining the empty cells. Right-click the chart → `Select Data…` → `Hidden and Empty Cells` → `Show empty cells as`: `Gaps`.

**A row other than row 1 is frozen.** The table was not at the beginning before `Freeze Top Row`. `Freeze Panes` → `Unfreeze Panes`, then `A1` in the `Name Box` and `Freeze Top Row` again.

**An axis label has become two lines.** The text was typed inside the old label. Select the label and replace it through the formula bar (step 7, item 7).

## Try it on your own data

The USGS library has hundreds of curves. Find in the folder `ChapterV_Vegetation` something closer to your own site – for example, pine needles (`Lodgepole-Pine_LP-Needles`) or lichen (`Lichen`) – and add it in column `H` in the same way as in step 3. Does the curve have a red edge? Where are its dips, where water absorbs? Is its reflectance greater in `NIR` or in `SWIR`?

## Three exercises

1. Add a dried oak leaf in column `H`: `ChapterV_Vegetation/splib07a_Oak_Oak-Leaf-2_dried_ASDFRa_AREF.txt`, name `oak_leaf_dried`. Remove its deleted channels as in step 5, selecting `H2:H2152`. What has happened to the reflectance in rows 485 (`NIR`, 0.833 µm) and 1855 (`SWIR`, 2.203 µm) compared with the fresh leaf?

   :::{dropdown} Answer
   In `NIR` the reflectance fell from 0.85 to 0.68, and in `SWIR` it rose from 0.25 to 0.36. There is less water in the leaf, so it absorbs less in `SWIR`; the cells of the dried leaf reflect less `NIR`. Step 5 will make 64 replacements: the deleted channels of this leaf run from 0.941 to 1.004 µm.
   :::

2. An image cell is a square on the ground, and several surfaces may lie in it. Suppose half the cell is burn scar and half dry grass. Make a rough estimate of the cell's reflectance in `NIR`, 0.833 µm, if the mixture reflects in proportion to area.

   :::{dropdown} Answer
   Half of 0.04 plus half of 0.31: 0.02 + 0.155 ≈ 0.17. That is half as much as pure grass. A proportional mixture is a simplification, but it gives the right order of magnitude.
   :::

3. When we built the hillshade, a slope turned towards the sun was light and one turned away was dark. Why does this matter for the reflectance a satellite measures?

   :::{dropdown} Answer
   Reflectance is a share of incoming light. Less light falls on a slope turned away from the sun, and it reflects less towards the satellite, even if the same bush grows on it. So the same vegetation on north- and south-facing slopes will give different numbers, and the research plan takes slope illumination into account at every point.
   :::

## What we can do now

- Take curves from an open spectral library and plot them on one chart in a spreadsheet.
- Read a spectral curve: the green peak, the dip in `red`, the red edge, the plateau in `NIR`, the dips in `SWIR` where water absorbs.
- Tell reflected sunlight (`visible`, `NIR`, `SWIR`) from the light a surface itself emits (`TIR`), and calculate the emission peak with Wien's law.
- Explain why shrubs, grass, bare ground, burn scar and water reflect differently – and why dry grass and ground are the hardest to tell apart.

## What we saved

| File | Where |
|---|---|
| `ASCIIdata_splib07a.zip` and the folder `ASCIIdata_splib07a` – the USGS library | `bustantigo/data/usgs_splib07_<date>/` |
| `spectra_usgs.xlsx` – the table of six curves and the chart | `bustantigo/work/` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.3 The Electromagnetic Spectrum and 1.5 Radiation – Target Interactions. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/electromagnetic-spectrum> and <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/radiation-target-interactions> – accessed 10 December 2026.

1. Kokaly, R. F., Clark, R. N., Swayze, G. A., Livo, K. E., Hoefen, T. M., Pearson, N. C., Wise, R. A., Benzel, W. M., Lowers, H. A., Driscoll, R. L., Klein, A. J. (2017). USGS Spectral Library Version 7. U.S. Geological Survey Data Series 1035. https://doi.org/10.3133/ds1035
2. Kokaly, R. F. et al. (2017). USGS Spectral Library Version 7 Data. U.S. Geological Survey data release, CC0 1.0. https://doi.org/10.5066/F7RR1WDJ – the file `ASCIIdata_splib07a.zip`: <https://www.sciencebase.gov/catalog/item/586e8c88e4b0f5ce109fccae> – accessed 10 December 2026.
3. Carter, G. A. (1991). Primary and secondary effects of water content on the spectral reflectance of leaves. *American Journal of Botany* 78(7): 916–924. https://doi.org/10.1002/j.1537-2197.1991.tb14495.x
4. USGS, Burned Area Emergency Response imagery support. FAQs. <https://burnseverity.cr.usgs.gov/baer/faqs> – accessed 10 December 2026.
5. NIST. CODATA Value: Wien wavelength displacement law constant, b = 2.897 771 955… × 10⁻³ m K. <https://physics.nist.gov/cgi-bin/cuu/Value?bwien> – accessed 10 December 2026.
6. Prša, A. et al. (2016). Nominal values for selected solar and planetary quantities: IAU 2015 Resolution B3. *The Astronomical Journal* 152(2): 41. https://doi.org/10.3847/0004-6256/152/2/41
7. EUMeTrain. Forest Fires, print version, section 5 (fig. 5.5: the Sun, the Earth's surface and forest fires, 600–1000 K). <https://resources.eumetrain.org/data/3/30/print_5.htm> – accessed 10 December 2026.
8. Meerdink, S. K., Hook, S. J., Roberts, D. A., Abbott, E. A. (2019). The ECOSTRESS spectral library version 1.0. *Remote Sensing of Environment* 230: 111196. https://doi.org/10.1016/j.rse.2019.05.015 – library: <https://speclib.jpl.nasa.gov> – accessed 10 December 2026.
9. ESA, Copernicus SentiWiki. Sentinel-2 Mission: MSI band specifications (central wavelengths of the bands). <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 10 December 2026. The values 0.665, 0.833 and 2.203 µm are the centres of bands B4, B8 and B12 according to the USGS library's Sentinel-2 wavelength file [2].
10. ESA, Copernicus SentiWiki. Sentinel-2 Mission (the 60 m bands are for clouds and the atmosphere; B10, about 1374 nm, for cirrus clouds). <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 10 December 2026.
