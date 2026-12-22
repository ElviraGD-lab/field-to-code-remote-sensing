---
title: "Reference labelling"
---

> **Research route.** Stage 5 of 8 – method check. The rule by which we will accept the burn scar map is written down, and the 225 random check points are laid out. Today we put the truth at these points: by eye, from the images, before any map exists.

## Where we are

We have decided by which measure we will accept the burn scar map: user's accuracy and producer's accuracy for the burn class, each at least 85%. To calculate these two numbers, we need to know the truth at every check point: did this place burn in April 2026 or not? For now we have 225 points without answers.

The question of the lesson: **where do we get the truth for the check, and how do we set it down so that it cannot be bent to fit the map?**

## What we will have at the end

- The layer `ref_units`: 225 squares of 20 × 20 m. Each square is the pixel we are checking. Each holds a round 1 label (`burnt`, `unburnt` or `unclear`) and a short line about what is visible.
- An entry in the log: which images we take the truth from, and on which day we started. It is made before the first label.
- The second round comes next, on another day: the same points in a different order, and then the final label of each point.

Skill: labelling images by a rule written down in advance, blind and in random order.

## Before we start

- The project `bustantigo/project_qgis/bustantigo.qgz` is open.
- The layer `work/check_points.gpkg` with 225 points and the columns `x_px`, `y_px`. We made it when we laid out the sample.
- The Sentinel-2 L2A products of 3 and 10 April 2026 in the folder `bustantigo/data/s2_2026-11-19/`. We downloaded them when we looked at what is inside a product.
- Time: about 30 minutes to prepare, and about an hour and a half for the labelling round itself. Every 30–40 minutes we take a break. The eye gets tired, and a tired eye labels worse. That is not a weakness; it is true of everyone.

## Research

### Why the truth must be kept apart from the map

We start with an example from school. A teacher marks a test. For this, the teacher has an answer key – the correct answers. The answer key is only any good if two conditions are met.

First: the answer key is more reliable than the pupil's answers. If the key was written by someone who knows the subject worse than the pupil, the marking tells us nothing.

Second: the answer key is written **before** the teacher reads the test. If the teacher first looks at the pupil's answer and only then decides what is correct, they will start agreeing with the pupil without meaning to.

It is the same with the burn scar map. Our map is the pupil's answers. The labels at the 225 points are the answer key. Olofsson and colleagues say this plainly: the truth at the check points must be noticeably more accurate than the map it checks [1]. And our protocol requires the second condition: the labels are set before the map exists, and without looking at any burn index [2]. So today we calculate nothing. We only look and write down.

### What counts as burnt

The rule is written in the protocol in advance, word for word [2]:

- **burnt (`burnt`)** – the April 2026 fire burnt or scorched the vegetation on more than half of the 20 × 20 m square;
- **not burnt (`unburnt`)** – vegetation this fire did not touch, bare rock, roads, water, buildings, and ground that burnt last time but not this time;
- **unclear (`unclear`)** – it cannot be decided from the images.

Why "more than half"? A map pixel is one number for the whole 20 × 20 m square. If exactly half of the square burnt, the map can say either "yes" or "no", and neither will be a mistake. We need a boundary drawn before we look at the points. Otherwise, at every disputed point we would decide by mood.

How do we see "more than half"? The images we label from have a 10 m pixel. So exactly four small pixels fit into our 20 × 20 m square, two by two. Exactly – because the Sentinel-2 10 m and 20 m grids start at the same corner of the image tile, and our squares are laid off from the same origin in 20 m steps. So the rule becomes a count:

- 3 or 4 of the 4 small pixels dark – burnt;
- 0 or 1 of 4 – not burnt;
- exactly 2 of 4 – we look more closely: where inside these pixels does the edge of the burn scar run? If we still cannot decide – unclear.

The label "unclear" is not a failure. The protocol requires the area to be calculated twice: once counting the unclear points as burnt, once as not burnt, and both numbers published [2]. An honest "I don't know" is better than a guessed answer.

### Where to get the truth

The protocol sets the order of sources, from best to worst [2]:

1. the PNOA orthophoto of 2026 (20 cm according to the PNOA status page [3]; flown over Asturias from 5 July to 19 September 2026);
2. PlanetScope images of April 2026 (about 3 m), if we are given access;
3. Sentinel-2 bands with a 10 m pixel from 3, 8, 10 and 20 April, in true and false colour.

The higher in the list, the finer the detail. On a 20 cm orthophoto a single bush is visible. On PlanetScope we see patches a few metres across. On Sentinel-2 at 10 m there are only four pixels in our square.

And the main rule: we take **the best source available on the day labelling starts**, and we record which source it is and which day [2]. The start day decides. The source does not change later.

What is available today we check ourselves in the first step: the 2026 orthophoto on the PNOA project status page, and access to PlanetScope in our own email.

### What this honestly means

If only the third source is available, the answer key and the pupil's answers come **from the same satellite**. We will also draw the burn scar map from Sentinel-2, from the same two dates. This is a weak point, and the protocol named it in advance: every label is flagged as a label from the same sensor, and the result is called agreement with the same sensor, not independent accuracy [2].

Why is such a check still useful? Because we look differently from the way the map will "look". The map will take one number from two bands with a 20 m pixel and compare it with a threshold. We look at colour in visible light and in the near infrared with a 10 m pixel, at the neighbours, at what was there before the fire and after. It is like checking addition with subtraction: we will find a mistake in the arithmetic, but not a mistake in the numbers themselves. For example, if the image has a shadow that looks like a burn scar both to us and to the map, we will not catch that error. This is a limit of the check, and we do not hide it.

### Why two rounds

The protocol requires each point to be labelled twice, on different days and in a different random order. Where the two answers differ, we look a third time. If we still cannot decide – "unclear" [2].

Why? One person does the labelling. We cannot compare them with another person, but we can compare them with themselves. An example: we weigh a sack twice. If the scales showed 20 and 23 kg, neither number can be trusted. If 20 and 20, the scales are at least consistent. But whether they show the weight correctly, this cannot tell us. It is the same here: two rounds measure how consistent we are, not how right we are [2].

Why on different days? So that in the second round we do not remember the answers of the first, but decide afresh.

Why in random order? For two reasons.

- **Tiredness.** If we went in order – first all the points inside the burn scar, then the edge, then outside – the last, most tired labels would all fall on one stratum. Its errors would be larger than the others', and we would not see it. Random order spreads the tiredness evenly.
- **Habit.** After ten burnt squares in a row, the eye expects an eleventh and "sees" it more easily. When the points are shuffled, there is nothing to expect.

We set the order with a *seed* number, as when we laid out the points: anyone who wants to check us will get the same order.

### Why we do not look at the EFFIS outline

The sample strata – "inside", "edge", "outside" – are built from the EFFIS outline. If we see the outline or the stratum name of a point while labelling, our hand will reach to agree with EFFIS. Then our labels will become a copy of the EFFIS outline, and we will be checking the map not against the truth but against EFFIS. So while labelling, the outline and the sample strata are switched off, and the labelling table keeps only the point number and its centre.

Fully blind is not possible: at the edge of the burn the squares lie closer together than inside and outside (75 points on 182 ha against 609 and 1374 ha), and the burn itself is visible on the image. So only what is seen inside the frame decides, not where the square lies.

### What could mislead us

- **Slope shadow.** In false colour it is dark, like a burn scar. The difference is simple: a shadow is dark on both dates, a burn scar only on 10 April. So we look at every point on both dates.
- **An old burn scar.** Some places burnt earlier, for example near La Cebedal. There the ground is brown already on 3 April. That is not a burn scar of this fire: the label is `unburnt`.
- **Rock and roads.** Inside the burn scar there are rock outcrops. In false colour they are light, white or bluish, on both dates. If rock covers more than half the square – `unburnt`.
- **The edge of the burn scar.** Half the square is black, half alive. Here we count the small pixels and do not hesitate to use the label `unclear`.
- **Our own expectation.** We know the fire was large. That knowledge must not decide for our eyes: only what is visible in the square decides.

### Our choice

If there is no 2026 orthophoto and no access to PlanetScope, we take Sentinel-2 with a 10 m pixel, on two dates: 3 April (before the fire) and 10 April (after it). We look at each date in two ways:

- **true colour** – the product's ready-made picture `TCI` (*true colour image*): how the slope would look to the eye;
- **false colour** – bands B8, B4, B3 on the red, green and blue "lights" of the screen. We have already seen this composite in Copernicus Browser. Living vegetation is red in it, because it reflects near-infrared light strongly; a burn scar is dark; rock and roads are light.

Why not 8 and 20 April? On those days there are clouds over part of our window, while on 10 April there are none. Two dates are enough to see the change. The protocol allows these four dates, and we take two of them.

## How to do it

### Step 1. Which sources are available today

**Why.** The rule is the best source on the start day. So first we find out what is available today.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | browser | the address <https://pnoa.ign.es/web/portal/pnoa-imagen/estado-del-proyecto> | the PNOA project status page |
| 2 | the flights table on this page | the row `AST`, `Asturias`, `2026` | flight dates 05/07/2026–19/09/2026; in the product columns, an icon that the page legend explains as «Producción en espera» (production on hold) |
| 3 | the orthophoto table on the same page | the Asturias rows | the row `AST`, `Asturias`, `2026`, if present, without √ in the `Mosaico Máxima Actualidad` column: the orthophoto is not published (on 20.12.2026 the last row was 2023; on 22.12.2026 a 2026 row appeared, without √) |
| 4 | your own email | an email from Planet about access through the Education and Research programme | if there is no email granting access, PlanetScope is not available |

**Check.** There is no 2026 orthophoto, and PlanetScope is not available. So today the best source is the third: Sentinel-2 with a 10 m pixel. If you already have access to PlanetScope, your source is the second, and you take the images from it from here on.

### Step 2. We record the decision before the first label

**Why.** The date of the entry proves the order: first we decided where the truth comes from, then we started labelling. If we write it down later, no one can check that we did not choose the source while looking at the labels.

We open `bustantigo/log.txt` and add at the end, putting in today's date:

```
## Reference labelling — <date>
- source (validation protocol, section 4, item 3): Sentinel-2 L2A 10 m, 3 and 10 April 2026; true colour (TCI) and false colour (B8, B4, B3)
- PNOA 2026 orthophoto: not published (PNOA status page, checked <date>); PlanetScope: no access
- every label flagged: same sensor as the map
- labelling started <date>; no burn index or burn map of 2026 exists
- units: the 20 m pixels of the 225 sample points; EFFIS outline and strata hidden; random order, seed 20261220 + unit id
```

In the real study, the same entry goes into the project's decisions file and into its version history within the same hour. The commit date is the proof of the order.

### Step 3. The images of 3 and 10 April in QGIS

**Why.** To label, we need both dates in one project, on one grid.

Every Sentinel-2 product has a metadata file, `MTD_MSIL2A.xml`. We read it when we found out what an image knows about itself. QGIS can open the whole product through this file: it finds the bands itself and offers a choice of groups by pixel size.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | Finder (Windows – File Explorer, Linux – file manager) | the folder `bustantigo/data/s2_2026-11-19/S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE/` | the file `MTD_MSIL2A.xml` inside it |
| 2 | drag `MTD_MSIL2A.xml` onto the QGIS map | — | the `Select Items to Add` window with a list of the parts of the product |
| 3 | the `Select Items to Add` window | tick `True color image, UTM 29N` and `Bands B2, B3, B4, B8, AOT, WVP with 10m resolution, UTM 29N` → `Add Layers` | two new layers |
| 4 | right-click the layer with `True color` | `Rename Layer` → `s2_0403_tci` | |
| 5 | right-click the layer with `10m resolution` | `Rename Layer` → `s2_0403_10m` | |
| 6 | the same for the folder `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE/` | names `s2_0410_tci` and `s2_0410_10m` | four image layers |

**Check.** We switch on `s2_0410_tci` and switch off `s2_0403_tci`: in the middle of the slope there is a large black-brown patch. We switch on `s2_0403_tci`: in the same place the slope is brown and green, with no patch.

### Step 4. False colour with the same contrast on both dates

**Why.** The layer `s2_0403_10m` holds four bands. We tell QGIS ourselves which band goes on which "light" of the screen, and set the same brightness limits for both dates.

Why the same? Normally QGIS stretches each image in its own way: it makes the darkest place of the image black and the brightest white. Then the same slope can look a different colour on the two dates simply because the other image had different darkest and brightest pixels. If we set the same limits, one colour will mean the same reflectance on both dates.

Where the numbers come from. We remember the rule from the image metadata: number in the file = (reflectance + 0.1) × 10,000. So:

- the number 1000 is reflectance (1000 / 10,000) − 0.1 = 0;
- the number 2500 is 0.25 − 0.1 = 0.15;
- the number 5000 is 0.5 − 0.1 = 0.4.

When we looked at the spectrum of one point before and after the fire, the living slope on 3 April reflected 0.22–0.24 in the near infrared (band B8A, next to B8). The upper limit of 0.4 leaves room for the brightest shrubs; red and green reflect noticeably less. So for B8 we take the limits 0–0.4 (numbers 1000–5000), and for B4 and B3 0–0.15 (numbers 1000–2500).

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | double-click `s2_0403_10m` | the `Symbology` tab | |
| 2 | `Render type` | `Multiband color` | three rows: `Red band`, `Green band`, `Blue band` |
| 3 | `Red band` | band `Band 4` (`B8, central wavelength 842 nm`); `Min` `1000`, `Max` `5000` | |
| 4 | `Green band` | band `Band 1` (`B4, central wavelength 665 nm`); `Min` `1000`, `Max` `2500` | |
| 5 | `Blue band` | band `Band 2` (`B3, central wavelength 560 nm`); `Min` `1000`, `Max` `2500` | |
| 6 | `OK` | — | the slope is red-brown |
| 7 | right-click `s2_0403_10m` | `Styles` → `Copy Style` | |
| 8 | right-click `s2_0410_10m` | `Styles` → `Paste Style` | the same bands and limits on the second image |

![Figure 1. The Layer Properties window of the layer s2_0403_10m, Symbology tab: Multiband color; Red band – Band 4 (B8), Min 1000, Max 5000; Green band – Band 1 (B4) and Blue band – Band 2 (B3), Min 1000, Max 2500](../../images/ch05-03-false-colour-settings.jpg)

*Figure 1. False colour with the same brightness limits. Screenshot by the author, QGIS.*

**Check.** We switch on `s2_0410_10m`: the burn scar is a large dark patch, almost black with a green tinge; around it is the red-brown living slope. We switch on `s2_0403_10m`: where the patch was, the slope is the same red-brown. The light bluish strips appear on both dates – they are rock and scree, and the fire has nothing to do with them.

### Step 5. The squares of the pixels we check

**Why.** We check not a point but the 20 × 20 m pixel it lies in. We have already calculated the centres of these pixels: the columns `x_px` and `y_px`. Now we draw the squares themselves, so that the eye can see where the checked pixel ends.

How do we get a square from a centre? We take the expression apart piece by piece, from the middle outwards:

1. `make_point("x_px", "y_px")` – a point at the centre of the pixel. Not the random point from the sample, but exactly the centre of its pixel.
2. `buffer(…, 10)` – a circle of radius 10 m around this point.
3. `bounds(…)` – the smallest rectangle the circle fits into. For a circle of radius 10 m this is a square with 20 m sides: 10 m from the centre to the left, right, up and down. Exactly our pixel.

We check by hand on the first point. The centre is `689010`, `4803690`. The square: in x from 689010 − 10 = 689000 to 689010 + 10 = 689020, in y from 4803680 to 4803700. The edge 689000 lies on the grid: from the start of the grid, 686000, to it is 3000 m, exactly 150 pixels of 20 m.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Processing Toolbox`, search | `geometry by expression` → in the `Vector geometry` group, double-click `Geometry by expression` | the tool window |
| 2 | `Input layer` | `check_points` | |
| 3 | `Output geometry type` | `Polygon` | |
| 4 | `Geometry expression` | `bounds(buffer(make_point("x_px", "y_px"), 10))` | |
| 5 | `Modified geometry` → `…` → `Save to File…` | folder `bustantigo/work/`, name `ref_units`, type `GPKG files (*.gpkg)` | |
| 6 | `Run` | — | the layer `ref_units`, 225 features |
| 7 | right-click `ref_units` | `Open Attribute Table` → `Open Field Calculator`; without ticking anything, type `$area` in the expression box | `Preview`: `400` |
| 8 | `Cancel`; double-click `ref_units` → `Symbology` | in `Favorites`, click `outline blue`; in the `Simple Line` row: `Stroke color` – yellow, `Stroke width` – `0.6` | yellow squares with no fill; the image inside is visible |

**Check.** `Preview` showed 400: 20 × 20 = 400 m², so each square is exactly one pixel. If we zoom in on a square on the `s2_0410_10m` image, we see exactly four small pixels in it, two by two, and their edges match the edges of the square (figure 2).

![Figure 2. A yellow 20 × 20 m square on the false colour of 10 April, scale about 1:400: inside it, exactly four 10 m pixels, two by two](../../images/ch05-03-four-pixels.jpg)

*Figure 2. The 20 m pixel we check and the four 10 m pixels inside it. Screenshot by the author, QGIS. Contains modified Copernicus Sentinel data (2026).*

### Step 6. A blind labelling table

**Why.** The table must contain nothing that could hint at the answer: no sample stratum name, no EFFIS outline. But it must have columns for the answers, and a random order.

First we switch off in the layers panel everything to do with EFFIS and the sample: `effis_294223`, `check_area_1km`, `strat_inside`, `strat_edge`, `strat_outside`, `check_points`, `map_wide`, `map_narrow`. Only the four images and `ref_units` stay switched on.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | right-click `ref_units` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 2 | the `Delete field` button on the table toolbar | tick `rand_point_id`, `layer`, `path` → `OK` | `fid`, `x_px`, `y_px` remain |
| 3 | `Open Field Calculator` | `Create a new field`; name `order_1`; type `Integer (32 bit)`; expression `rand(1, 1000000, 20261220 + $id)` | `Preview` – a whole number |
| 4 | `OK` | — | the column `order_1` |
| 5 | `Open Field Calculator` | `Create a new field`; name `label_1`; type `Text (string)`; expression `NULL` | |
| 6 | `OK`, then the same | the column `note_1` (`Text (string)`, `NULL`) and the column `comment_1` (`Text (string)`, `NULL`) | three empty columns for the answers |
| 7 | the `Save edits` button on the table toolbar | — | the edit is written to the file |

What does `rand(1, 1000000, 20261220 + $id)` do? `$id` is the number of the point, from 1 to 225. We add 20261220 to it, and each point gets its own *seed*. From it, the function `rand` produces a random whole number from 1 to 1,000,000. With the same *seed*, the number is always the same. If we sort the points by this number, we get a random order that anyone can repeat.

Now we make the answer chosen from a list rather than typed: that way there will be no typos like `brunt`. For this, a field in QGIS has the `Value Map` setting: we write the list of allowed answers in advance, and a drop-down list appears in the table cell.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `Layers` panel | double-click `ref_units` | the window `Layer Properties - ref_units` |
| 2 | left column of the window | click `Attributes Form` | the window title is `Layer Properties - ref_units — Attributes Form` |
| 3 | middle part of the window | find the `Available Widgets` list, and the `Fields` folder in it | the fields `fid`, `x_px`, `y_px`, `order_1`, `label_1`, `note_1`, `comment_1`; the right part of the window is empty |
| 4 | `Fields` | click `label_1` | on the right, the `General` group, and below it `Widget Type` with the list `Text Edit` |
| 5 | the `Text Edit` list | choose `Value Map` | a table of `Value` (what is written to the file) and `Description` (what we see in the list) with one empty row; do not click the buttons `Load Data from Layer`, `Load Data from CSV File`, `Add "NULL" value`, `Remove Selected` |
| 6 | the empty `Value` cell | double-click, type `burnt`, press `Tab` | the cursor is in `Description` of the same row |
| 7 | `Description` | type `burnt`, press `Enter` | a new empty row below |
| 8 | the new row | `Value` – `unburnt`, `Tab`, `Description` – `unburnt`, `Enter` | |
| 9 | the new row | `Value` – `unclear`, `Tab`, `Description` – `unclear`, `Enter` | three filled rows and one empty |
| 10 | the `Value Map` table | check the spelling; fix a typo with a double-click; remove an extra row with a click and `Remove Selected` | exactly `burnt`, `unburnt`, `unclear` |
| 11 | bottom of the window | `Apply` | the window stays open |
| 12 | `Fields` | click `note_1` | |
| 13 | `Widget Type` | choose `Value Map` | an empty table |
| 14 | the table | seven rows from the list below; in each, `Value` and `Description` are the same: double-click, the text, `Tab`, the same text, `Enter` | seven filled rows and one empty |
| 15 | bottom of the window | `Apply` | |
| 16 | `comment_1` | leave it: it stays `Text Edit`, and we type into it by hand when needed | |
| 17 | bottom of the window | `OK` | the `Layer Properties` window has closed |

The seven lines for `note_1`, one per row of the table:

```
charred on most of the unit
charred on half or less
no change between dates
rock or road
dark on both dates (shadow or old burn)
edge, cannot decide
other, see comment
```

**Check.**

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 18 | menu `Layer` | look at `Toggle Editing` | it is ticked (if not, click it) |
| 19 | any `label_1` cell | click | a list arrow; the list holds `burnt`, `unburnt`, `unclear` |
| 20 | | press `Esc` | nothing is chosen |
| 21 | any `note_1` cell | click | the list holds seven lines |
| 22 | | press `Esc` | |
| 23 | the table | close it and open it again: right-click `ref_units` → `Open Attribute Table` | the columns `order_1`, `label_1`, `note_1`, `comment_1` are there |

### Step 7. We set up the workspace

**Why.** The table and the map must be visible together, the map must move to the next point by itself, and the selected square must not be filled in.

When we select a row in the table, QGIS draws the selected feature with a yellow fill. Our square would be filled completely, and the four small pixels beneath it would disappear. So we tell QGIS to draw the selected square with a red outline only.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `Layers` panel | double-click `ref_units` | the window `Layer Properties - ref_units` |
| 2 | left column | click `Rendering` | |
| 3 | the `Selections` group | choose `Override symbol for selected features` (of the three: `Use default selection color`, `Override color for selected features`, `Override symbol for selected features`) | the button with a symbol sample next to it becomes available |
| 4 | the button with the symbol sample | click | the symbol selector window |
| 5 | the `Favorites` list | click `outline red`; in the `Simple Line` row, `Stroke width` `0.8` | |
| 6 | the symbol window, then `Layer Properties` | `OK`, then `OK` | the windows have closed |
| 7 | the `Layers` panel | if the table is closed: right-click `ref_units` → `Open Attribute Table` | the `ref_units` table |
| 8 | the table toolbar | `Dock Attribute Table` (the name pops up when you hover the mouse) | the table docks at the bottom of the main window, under the map |
| 9 | the `order_1` header | click once | a small arrow; the numbers in ascending order – this is our random order |
| 10 | the `Scale` box in the status bar at the bottom | delete the number, type `1:2500`, `Enter` | |
| 11 | the `Layers` panel | only these are switched on: `ref_units` (at the very top; if it is lower, drag it up), `s2_0410_10m`, `s2_0403_10m`, `s2_0410_tci`, `s2_0403_tci`; of the images, `s2_0410_10m` is on top | the squares are drawn over the images |

At a scale of 1:2500 a 20 m square is 8 mm on the screen, and the four small pixels are easy to see. If we need to understand what is around (the edge of the burn scar, a shadow, a road), we type `1:10000` in the `Scale` box, look, and go back to `1:2500`.

### Step 8. We label one point

**Why.** This is the labelling itself. For each point, the same actions, in order, without skipping. We start from the top row of the table.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the table, the grey row number on the left | click | the row is highlighted; the square on the map has a red outline |
| 2 | the table toolbar | `Pan map to the selected rows` | the square in the middle of the map, scale 1:2500 |
| 3 | the map, with `s2_0410_10m` on top | count the dark, almost black small pixels inside the outline | a number from 0 to 4 |
| 4 | the `Layers` panel | untick `s2_0410_10m` | `s2_0403_10m` is visible: was what is dark also dark before the fire? If so, it is a shadow or an old burn scar |
| 5 | if the colour is doubtful: the `Layers` panel | untick `s2_0403_10m` | `s2_0410_tci` is visible; charcoal is black-brown |
| 6 | the `Layers` panel | untick `s2_0410_tci` | `s2_0403_tci` is visible |
| 7 | the `Layers` panel | tick `s2_0410_tci`, `s2_0403_10m`, `s2_0410_10m` again | `s2_0410_10m` is on top again |
| 8 | the `label_1` cell of this row | click, choose the answer from the table below | |
| 9 | the `note_1` cell of this row | click, choose a line | |
| 10 | the `comment_1` cell | only if you chose `other, see comment`: double-click, a few words in English, `Enter` | |
| 11 | the table | the number of the next row – and again from row 2 | |

Figures 3 and 4 show the same point on two dates. On 10 April all four small pixels inside the red outline are dark, almost black with a green tinge; on 3 April the same place was a red-brown living slope. This is `burnt`.

![Figure 3. The square of a point with a red outline on the false colour of 10 April: all four pixels are dark; below, the ref_units table with the selected row](../../images/ch05-03-unit-after.jpg)

*Figure 3. A point after the fire, 10 April. Screenshot by the author, QGIS. Contains modified Copernicus Sentinel data (2026).*

![Figure 4. The same square on the false colour of 3 April: a red-brown living slope](../../images/ch05-03-unit-before.jpg)

*Figure 4. The same point before the fire, 3 April. Screenshot by the author, QGIS. Contains modified Copernicus Sentinel data (2026).*

How to choose the answer:

| What is visible | `label_1` | `note_1` |
|---|---|---|
| 3 or 4 small pixels dark on 10 April, and alive (red) on 3 April | `burnt` | `charred on most of the unit` |
| 1 of 4 dark, the rest alive on both dates; or 2 of 4, and the burnt part is clearly half of the unit or less | `unburnt` | `charred on half or less` |
| 2 of 4, and the burnt part is clearly more than half of the unit | `burnt` | `charred on most of the unit` |
| nothing changed between the dates | `unburnt` | `no change between dates` |
| light rock or a road on both dates | `unburnt` | `rock or road` |
| dark on both dates | `unburnt` | `dark on both dates (shadow or old burn)` |
| cannot be decided (2 of 4 at the edge of the burn; rock or shadow mixed with burnt ground) | `unclear` | the line that best describes the unit; at the edge of the burn, `edge, cannot decide` |

Every 25 points we click the `Save edits` button on the table toolbar (or `Cmd + S`, on Windows and Linux `Ctrl + S`). Every 30–40 minutes we take a break, even if we are not tired.

### Step 9. We check that everything is labelled

**Why.** A missed point is a hole in the sample. We need to find it today.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the table toolbar | `Save edits` | |
| 2 | menu `Layer` | `Toggle Editing` | the tick has gone: editing mode is off |
| 3 | the table toolbar | `Open Field Calculator` | the calculator window |
| 4 | the window | **do not** tick `Create a new field` or `Update existing field`: we are only counting | |
| 5 | the large expression box on the left | `count("label_1")` | `Preview`: `225` |
| 6 | the expression box | `count("fid", filter:="label_1" = 'burnt')` | the number of burnt points – write it down on paper |
| 7 | the expression box | `count("fid", filter:="label_1" = 'unburnt')` | the number – write it down |
| 8 | the expression box | `count("fid", filter:="label_1" = 'unclear')` | the number – write it down; the three numbers add up to 225 |
| 9 | the window | `Cancel` | |

What does `count("label_1")` do? It counts only the filled cells of the column. If it showed less than 225, a label is missing somewhere: we click the `label_1` header, and the empty rows gather together at the top or bottom of the table.

**Check.** We close the table and open it again: the labels are there.

### Step 10. We write it down

We add to `log.txt`, under the entry from step 2, putting in the date and the three numbers from step 9:

```
- round 1 (<date>): 225 of 225 units labelled; burnt …, unburnt …, unclear …
- file: work/ref_units.gpkg (fields order_1, label_1, note_1, comment_1)
```

## What we got and what it means

Each of the 225 check points now has a label, set before any map and any index, blind and in random order. Next we will label the same points a second time, in a different order, get the final label of each point, and find out how consistent our labelling is.

What this means for the study. When the dNBR and RBR maps appear, we will compare them with these labels and calculate user's and producer's accuracy for the burn class. On these two numbers depends whether we accept the method whose principle will go into the fire calendar.

Limits. The labels were set from the same satellite the map will be drawn from. So we will measure the agreement of the map with a careful eye on the same images, not independent accuracy. That is what we will write next to every number.

## Three questions

1. Why can the labels not be set after the burn scar map exists?

   :::{dropdown} Answer
   Once we have seen the map, we will start agreeing with it in disputed places without meaning to, like a teacher who looks at the pupil's answer before the answer key. Then the check will show a higher accuracy than the real one.
   :::

2. A point is dark on both 3 and 10 April. Which label, and why?

   :::{dropdown} Answer
   `unburnt`. Dark before the fire means a slope shadow or an old burn scar. The April 2026 fire changed nothing here, and we call burnt only what this fire burnt.
   :::

3. Why a second round, if the first was done carefully?

   :::{dropdown} Answer
   One person does the labelling, and they can only be checked against themselves. A second round on another day and in a different order shows how consistent our decisions are. Where the rounds differ, the point is disputed, and we look at it once more.
   :::

## Why we can trust it

- **The order was recorded before the labels.** The source, the date and the rule are in the log before the first label.
- **The rule for "burnt" was written in the protocol in advance**, and we turned it into a count of four small pixels.
- **Blind and shuffled.** The EFFIS outline and the sample strata are switched off; the order is random and repeatable.
- **Checks along the way.** The area of each square is 400 m²; there are exactly four 10 m pixels in a square; all 225 points are labelled; after editing, the table was closed and opened again.
- **What has not been checked.** How right the labels are. That is the limit: the truth comes from the same satellite as the map.

## Worth knowing

Olofsson and colleagues divide checking a map into three parts: how to choose the points, how to set the truth at them, and how to calculate afterwards [1]. They call the second part the *response design*. We made the sampling design last time, the response design today, and we will calculate once the map exists.

## Programmer's tips

- **`Copy Style` and `Paste Style`** move all the display settings from one layer to another in one go.
- **`Value Map`** turns typing into choosing from a list: a typo becomes impossible.
- **`Pan map to the selected rows`** moves the map to the selected row without changing the scale. Its neighbour, `Zoom map to the selected rows`, zooms in so that the square fills the whole screen – too close for labelling.

## New terms

| Term | What it is |
|---|---|
| reference labels | the truth at the check points, by which the accuracy of the map is measured |
| labelling key | the rule by which each label is set; for us, the protocol rule and the count of four pixels |
| reference source | the images from which the labels are set |
| agreement with the same sensor | accuracy measured with labels from the same satellite as the map; less than independent accuracy |
| intra-rater agreement | how often one person's labels match on two different days; it speaks of consistency, not correctness, and is usually higher than agreement between different people (inter-rater agreement) |
| `Value Map` | a field setting in QGIS: the value is chosen from a given list |
| *response design* | in Olofsson and colleagues, the plan for how to set the truth at the check points |

## Possible mistakes

- **The `Select Items to Add` window has no `10m resolution` row.** You dragged a file other than `MTD_MSIL2A.xml`. You need the metadata file at the root of the `.SAFE` folder, not a file from the `GRANULE` folder.
- **The false-colour image is all grey or all red.** The bands are mixed up. `Red band` – `Band 4` (B8), `Green band` – `Band 1` (B4), `Blue band` – `Band 2` (B3).
- **The squares do not match the image pixels.** `Geometry by expression` has `$x` and `$y` instead of `"x_px"` and `"y_px"`: the square was built around the random point, not around the pixel centre.
- **You cannot choose from a list in a `label_1` cell.** Editing mode (`Toggle Editing`) is not on, or `Value Map` was set for a different field.
- **After closing the table, the labels have gone.** The `Save edits` button was not clicked. Switch on editing, restore the labels and save.
- **The table shows a `layer` column.** It was not deleted from `ref_units`. Delete it before labelling: the sample stratum name must not be visible while labelling.

## Exercise

For your own fire, lay out a few dozen random points around the burn scar and label them the same way: the "more than half" rule, two dates, true and false colour, the outline of the ready-made database switched off, random order. A day later, label the same points again in a different order.

:::{dropdown} Answer
The sign that it worked is that each point has two labels and a final one, and the share of agreement between the two rounds has been calculated. If the disagreements are not at the edge of the burn but in its middle or far from it, reread your rule.
:::

## What we can do now

- Choose the source of the truth by a recorded order, and record the choice before the first label.
- Open a whole Sentinel-2 product in QGIS through its metadata file, and build false colour with the same contrast on two dates.
- Build the squares of the pixels we check from their centres.
- Label blind, in a random repeatable order, choosing from a list.
- Measure the consistency of our labelling with two rounds.

## What we saved

- `bustantigo/work/ref_units.gpkg` – 225 squares with the round 1 labels;
- `bustantigo/log.txt` – an entry about the source and round 1.

## Sources

Background reading: QGIS Documentation. User Manual, Working with the Attribute Table; The Vector Properties Dialog → Attributes Form → Value Map. <https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/attribute_table.html> – accessed 20 December 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Open manuscript: <https://nottingham-repository.worktribe.com/output/728216>
2. Project repository: burn scar map validation protocol, `research/validation-protocol.md`, sections 2, 4, 5 and 7.
3. Instituto Geográfico Nacional. PNOA: estado del proyecto. <https://pnoa.ign.es/web/portal/pnoa-imagen/estado-del-proyecto> – accessed 20 December 2026.
4. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 (Sentinel-2B) and 10 April 2026 (Sentinel-2A). Contains modified Copernicus Sentinel data (2026).
