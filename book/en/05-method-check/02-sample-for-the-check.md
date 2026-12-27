---
title: "5.2 A sample for the check"
---

> **Research route.** Stage 5 of 8 – method check. The rule by which we will accept the burn scar map is written down. Today we choose the places where we will find out the truth: random points inside the area checked. They have to be chosen before the map exists.

## Where we are

We have the area checked, the EFFIS outline plus a kilometre around it, and a criterion: user's accuracy and producer's accuracy for the burn class, each at least 85%. To calculate these numbers for a real map, we need reference data – places where we ourselves decide, by eye, whether the ground burnt or not.

We cannot look at every pixel of the area: there are more than fifty thousand of them. So we look at a part. And straight away the main question arises: which part, and who chooses it.

The question of the lesson: **how many points do we need, and how do we lay them out so that the check is fair?**

## What we will have at the end

- Three strata of the area checked: `strat_inside`, `strat_edge`, `strat_outside`.
- A calculation, done with our own hands, of how many points we need.
- The file `work/check_points.gpkg` – 225 random points, 75 in each stratum, each with the centre of its pixel.
- The skill of laying out random points stratum by stratum, and of explaining why chance chooses them, not us.

## Before we start

- QGIS with the project `bustantigo.qgz`; it holds the layers `effis_294223` and `check_area_1km`.
- The same measurement settings: ellipsoid `WGS 84`, area in hectares.
- A calculator.

## Research

**Why the project needs this.** From these points we will decide whether to trust the method. And knowing how to check a map honestly will be needed for the fire calendar as well. If the points are chosen unfairly, the answer will be unfair too, however carefully we calculate.

**What is known.** Checking maps has three simple rules [1].

1. **Chance chooses the points.** If we place them ourselves, our hand will reach for the places where everything is clear: the middle of the burn scar, and well away from it. The difficult places at the edge will go unchecked, and the map will look better than it is.
2. **The area is divided into strata.** A stratum is a part of the area where we expect roughly the same thing everywhere. Each stratum gets its own points. That way, rare but important places get enough points.
3. **The number of points is worked out in advance**, from how precise an answer we need.

A stratum here is not a QGIS layer but a part of the area. The plural is *strata*, and sampling by strata is called *stratified sampling*.

**Our three strata** are written in the validation protocol [2]. They are built from the EFFIS outline. This matters: the outline was made neither by us nor from our map, so the strata do not play into the method's hands.

- **inside** – more than 60 m in from the edge of the outline. Here it is almost certainly burnt;
- **edge** – a strip of 60 m on both sides of the outline, three pixels each way. Here we do not know what we will see;
- **outside** – everything else, out to the boundary of the area. Here it is almost certainly not burnt.

Why is the edge separate? Recall the thought experiment with the two maps: both went wrong precisely at the edge. The edge takes up a small share of the area. If we threw points over the whole area without strata, only a few would land on the edge, and we would learn nothing about errors there.

**The options for laying out the points.**

1. **At random over the whole area, without strata.** Simple. Its weakness: almost all the points land in easy places.
2. **On a grid with an even spacing.** Even coverage. Its weakness: the grid may line up with the pattern of the slope, such as the ridges, and again there are few points on the edge.
3. **At random inside each stratum.** Each stratum gets its own number of points, and chance chooses the places inside the stratum.

**Our choice and why.** The third option. It is written in the protocol before the sampling [2], and it is the only one that gives the edge as much attention as the middle.

**How many points. First without formulas.** Imagine we are checking a sack of apples: how many in it are rotten. If the sack has just come from the orchard and all the apples look alike, pulling out a few is enough to see that nearly all are good. But if the sack is mixed, half good and half bad, a few apples can easily mislead us: pull out three good ones in a row and we decide the whole sack is good. A mixed sack needs more samples.

It is the same with our strata:

- **inside** – the sack is almost all one kind: we expect about 95 out of 100 pixels to have burnt. We do not need many points;
- **outside** – also almost all one kind: about 98 out of 100 did not burn;
- **edge** – mixed: roughly half and half. Here we need the most samples.

There is a second side too: a large stratum matters more for the overall answer than a small one, simply because it takes up more space.

**Now the same in numbers.** How mixed a stratum is can be measured with one number, its variability. The rule of Olofsson and colleagues takes the expected accuracy in the stratum: what share of the places in the stratum the map will name correctly [1]. There is no map yet, so we assume the accuracy. A good map will call the middle of the burn burnt and the land around it unburnt. It will go wrong where the ground is not like most of the stratum: on an unburnt island inside the burn, or on someone else's old burn outside. So the expected accuracy in a stratum equals the share of its main class. We call it *p*. Inside, this is the expected share of burnt ground, 0.95. At the edge, where half burnt and half did not, we honestly do not know what the map will say, so we take the most cautious number: 0.5. The variability is the square root of *p* × (1 − *p*). We check three cases; this is easy to do on a calculator:

- *p* = 0.5: 0.5 × 0.5 = 0.25, square root **0.5**. The greatest variability there can be;
- *p* = 0.95: 0.95 × 0.05 = 0.0475, square root **0.218**;
- *p* = 0.98: 0.98 × 0.02 = 0.0196, square root **0.140**.

The closer a stratum is to "everything the same", the smaller the number. This is the sack of apples, written as a number.

Next comes the rule from the paper by Olofsson and colleagues [1], in four steps:

1. We multiply the variability of each stratum by that stratum's share of the area. This way a large stratum weighs more than a small one.
2. We add up the three products.
3. We divide the sum by the standard error we are willing to accept.
4. We square the result. That is the number of points.

Why square it at the end? Precision grows more slowly than the number of samples. To halve the error, we need not twice but four times as many samples. The square in the rule reflects this price.

The standard error is written in the protocol: 0.02 [2]. What does it mean? Imagine that we throw the points again many times and each time work out the overall accuracy. The answers would differ a little from each other and from the truth. The standard error is how far such an answer usually is from the truth: for us, about two percentage points. And with 95% probability no more than two standard errors, that is, four points.

The protocol also sets a lower limit: at least 75 points in each stratum. Why, if the rule already works out the number of points? The rule works out the overall accuracy, but we decide by the accuracy of the burn class, and the rule did not work that out. The map will go wrong most of all at the narrow edge. If we shared the points out by the area of the strata, the edge would get very few: it covers less than a tenth of the area. From a few points we cannot see how the map goes wrong where it goes wrong most often. That is why each stratum gets at least 75.

We set the expected shares 0.95, 0.5 and 0.98 now, before the points. They are our assumptions, not measurements. They affect only the number of points, not the answer: we will see the truth at each point ourselves later.

**What could mislead us.**

- **Two points in one pixel.** We check 20 m pixels, not points. So that two throws do not land in the same pixel, we set the minimum distance between points to 30 m: more than the diagonal of a pixel, 28.3 m.
- **The points cannot be thrown again.** If we did not like the layout and threw again, the sample would stop being random. So we write down the number from which the sequence of random numbers starts. It is called the *seed*. With the same number, anyone who wants to check us will get the same layout.

## How to do it

### Step 1. The "inside" stratum

**Why.** To step back 60 m inwards from the edge of the outline.

**Data:** `effis_294223`, `EPSG:32629`; strip width −60 m [2].

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Buffer` | the `Buffer` window |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `-60`, units `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | unticked | |
| 6 | `Buffered` → `…` → `Save to File…` | folder `bustantigo/work/`, name `strat_inside`, type `GPKG files (*.gpkg)` | |
| 7 | `Run`, then `Close` | — | the layer `strat_inside` |

**Check.** `strat_inside` lies inside the outline and stands back from its edge.

### Step 2. The outline with a 60 m margin

**Why.** An auxiliary layer: the outline widened by 60 m. From it we will get both "edge" and "outside".

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Buffer` | the `Buffer` window |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `60`, units `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | unticked | |
| 6 | `Buffered` | leave `[Create temporary layer]` | |
| 7 | `Run`, then `Close` | — | the layer `Buffered` |
| 8 | right-click `Buffered` → `Rename Layer` | `effis_plus60`, then `Return` (`Enter`) | the layer `effis_plus60` |

### Step 3. The "edge" stratum

**Why.** The edge is the widened outline without its middle. The `Difference` tool cuts out of the first layer everything that the second one covers. We have used it already, when we looked for the last fire.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search box | `Difference`; double-click it under `Vector overlay` | the `Difference` window |
| 2 | `Input layer` | `effis_plus60` | |
| 3 | `Overlay layer` | `strat_inside` | |
| 4 | `Difference` → `…` → `Save to File…` | folder `bustantigo/work/`, name `strat_edge`, type `GPKG files (*.gpkg)` | |
| 5 | `Run`, then `Close` | — | the layer `strat_edge` |

**Check.** `strat_edge` is a ring 120 m wide along the whole outline.

### Step 4. The "outside" stratum

**Why.** Everything in the area checked that lies beyond the edge.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Difference` | the `Difference` window |
| 2 | `Input layer` | `check_area_1km` | |
| 3 | `Overlay layer` | `effis_plus60` | |
| 4 | `Difference` → `…` → `Save to File…` | folder `bustantigo/work/`, name `strat_outside`, type `GPKG files (*.gpkg)` | |
| 5 | `Run`, then `Close` | — | the layer `strat_outside` |

**Check.** `strat_outside` is a wide ring with a hole where the burn scar is.

### Step 5. The areas of the three strata

**Why.** We need the area shares to calculate the number of points. And it is a check: the three strata together must make up the whole area.

For the layer `strat_inside`:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | right-click `strat_inside` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 2 | `Open Field Calculator` | `Create a new field`; name `stratum_ha`; type `Decimal number (real)`; expression `$area` | `Preview` shows the area |
| 3 | `OK`; the `Save Edits` button on the table toolbar; menu `Layer` → `Toggle Editing` | — | `stratum_ha` – `609.404` |

For the layer `strat_edge`:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | right-click `strat_edge` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 2 | `Open Field Calculator` | `Create a new field`; name `stratum_ha`; type `Decimal number (real)`; expression `$area` | |
| 3 | `OK`; `Save Edits`; menu `Layer` → `Toggle Editing` | — | `stratum_ha` – `181.608` |

For the layer `strat_outside`:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | right-click `strat_outside` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 2 | `Open Field Calculator` | `Create a new field`; name `stratum_ha`; type `Decimal number (real)`; expression `$area` | |
| 3 | `OK`; `Save Edits`; menu `Layer` → `Toggle Editing` | — | `stratum_ha` – `1374.214` |

**Check.** 609.40 + 181.61 + 1,374.21 = 2,165.22 ha. The area checked is 2,165.23 ha. The difference of one hundredth is rounding. The strata covered the whole area and did not overlap.

The shares: inside 609.40 / 2,165.23 = 0.281; edge 181.61 / 2,165.23 = 0.084; outside 1,374.21 / 2,165.23 = 0.635. The edge is only 8% of the area.

### Step 6. How many points

**Why.** To calculate the number of points by the rule from "Research". We calculate on the calculator, one row at a time.

| stratum | area share | expected share *p* | variability | share × variability |
|---|---|---|---|---|
| inside | 0.281 | 0.95 | 0.218 | 0.061 |
| edge | 0.084 | 0.50 | 0.500 | 0.042 |
| outside | 0.635 | 0.98 | 0.140 | 0.089 |
| **sum** | 1.000 | | | **0.192** |

We divide the sum by the standard error: 0.192 / 0.02 = 9.6. We square it: 9.6 × 9.6 = 92.2. We round up: 93 points for the whole area.

But the protocol requires at least 75 in each stratum. 93 points across three strata do not give that. So the lower limit decides: 75 × 3 = **225 points**.

**Check.** Look at the last column. The edge takes up 8% of the area, yet it contributes almost as much to the sum as "inside" with its 28%. A mixed sack weighs more than its size.

### Step 7. Random points in each stratum

**Why.** To throw 75 points into each stratum. The `Random points in polygons` tool places a given number of points at random places inside a polygon.

For the "inside" stratum:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search box | `Random points in polygons`; double-click it under `Vector creation` | the tool window |
| 2 | `Input polygon layer` | `strat_inside` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, units `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | untick | |
| 9 | `Random points in polygons` | leave `[Create temporary layer]` | |
| 10 | `Run`, then `Close` | — | the layer `Random points in polygons` |
| 11 | right-click it → `Rename Layer` | `points_inside` | the layer `points_inside` |

For the "edge" stratum:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Random points in polygons` | the tool window |
| 2 | `Input polygon layer` | `strat_edge` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, units `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | untick | |
| 9 | `Random points in polygons` | leave `[Create temporary layer]` | |
| 10 | `Run`, then `Close`; `Rename Layer` | `points_edge` | the layer `points_edge` |

For the "outside" stratum:

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Random points in polygons` | the tool window |
| 2 | `Input polygon layer` | `strat_outside` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, units `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | untick | |
| 9 | `Random points in polygons` | leave `[Create temporary layer]` | |
| 10 | `Run`, then `Close`; `Rename Layer` | `points_outside` | the layer `points_outside` |

The number `20260406` is the date of the fire written as one number. Any number will do; what matters is to write it down.

**Check.** On the map there are three scatters of points: in the middle of the burn scar, along its edge, and around it. The points lie unevenly, denser in some places and sparser in others. That is how it should be: this is chance, not a grid.

![Figure 1. The three strata of the area checked and 225 random points: dark blue inside the burn scar, light blue along the edge of the outline, yellow around it, in the strip out to the boundary of the area.](../../images/ch05-02-strata-and-points.jpg)

*Figure 1. The strata of the area checked and the sample points. Screenshot by the author, QGIS. Outline © European Union, EFFIS; background: contains modified Copernicus Sentinel data (2026).*

### Step 8. One file of points

**Why.** To gather the three point layers into one without losing which stratum each point came from. The `Merge vector layers` tool combines layers into one and adds a `layer` column with the name of the source layer by itself.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search box | `Merge vector layers`; double-click it under `Vector general` | the tool window |
| 2 | `Input layers` → `…` | tick `points_inside`, `points_edge`, `points_outside` → `OK` | `3 inputs selected` |
| 3 | `Destination CRS` | leave empty | |
| 4 | `Add source layer information (layer name and path)` | ticked | |
| 5 | `Merged` → `…` → `Save to File…` | folder `bustantigo/work/`, name `check_points`, type `GPKG files (*.gpkg)` | |
| 6 | `Run`, then `Close` | — | the layer `check_points` |

**Check.** We open the table of `check_points`. The window title shows `Features Total: 225`. The `layer` column holds the names `points_inside`, `points_edge`, `points_outside`.

We count one stratum. This is the technique we used to pick one fire out of a large layer.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | table toolbar | `Select features using an expression` | the expression window |
| 2 | expression box | `"layer" = 'points_edge'` | |
| 3 | `Select Features`, then `Close` | — | the table title shows `Selected: 75` |
| 4 | table toolbar | `Deselect all features from the layer` | the selection is cleared |

### Step 9. The pixel centre for each point

**Why.** What we will check is the pixel the point fell in. We record the centre of that pixel.

We work out how this is calculated on one point. The grid of our product starts at the corner x = 686000 and runs in 20 m steps. Suppose a point lies at x = 688306.

1. How many metres from the start of the grid: 688306 − 686000 = 2306.
2. How many whole pixels fit into those metres: 2306 / 20 = 115.3. Whole ones – 115. The function `floor` drops the fractional part: `floor(115.3)` = 115.
3. Where that pixel starts: 115 × 20 = 2300 m from the start of the grid, that is, x = 688300.
4. The middle of the pixel is 10 m further on: 688310.

The expression below does the same four steps for every point. `$x` and `$y` are the point's coordinates. For `y` everything is the same, only the start of the grid is 4798900.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | the `check_points` table | menu `Layer` → `Toggle Editing` | editing mode |
| 2 | `Open Field Calculator` | `Create a new field`; name `x_px`; type `Decimal number (real)`; expression `floor(($x - 686000) / 20) * 20 + 686010` | `Preview` shows a number ending in 10, 30, 50, 70 or 90 |
| 3 | `OK` | — | the column `x_px` |
| 4 | `Open Field Calculator` | `Create a new field`; name `y_px`; type `Decimal number (real)`; expression `floor(($y - 4798900) / 20) * 20 + 4798910` | |
| 5 | `OK` | — | the column `y_px` |
| 6 | the `Save Edits` button on the table toolbar | — | the edit is written to the file |
| 7 | menu `Layer` → `Toggle Editing` | — | editing mode is off |

**Check.** We close the table and open it again: the columns `x_px` and `y_px` are there. All the values end in 10, 30, 50, 70 or 90. These are the middles of pixels, not their edges.

Are there two points in one pixel? We set the 30 m distance only within a stratum, and points of neighbouring strata could land close together. We open `Open Field Calculator` without ticking anything, type `count_distinct(concat("x_px", ' ', "y_px"))` into the expression field and look at `Preview`: `225`. The function `concat` joins the two centres into one string, and `count_distinct` counts how many different strings the layer has. 225 different strings for 225 points means each point is in its own pixel. We close the window with `Cancel`: we do not need the column.

![Figure 2. The table of the layer check_points: 225 points, the layer column with the name of the sample stratum, and the x_px column with the pixel centre.](../../images/ch05-02-check-points-table.jpg)

*Figure 2. The table of sample points. Screenshot by the author, QGIS.*

### Step 10. We write it down

At the end of `bustantigo/log.txt`:

```
## Sample for the check — <today's date>
- strata from EFFIS 294223 (validation protocol, section 3): inside (more than 60 m inside) ... ha; edge (within 60 m, both sides) ... ha; outside ... ha; sum ... ha
- sample size: target standard error of overall accuracy 0.02; assumed shares 0.95, 0.50, 0.98; formula gives ... units; minimum 75 per stratum decides: 225 units
- Random points in polygons: 75 per stratum, minimum distance 30 m, seed 20260406
- work/check_points.gpkg: 225 points, field layer = stratum, x_px and y_px = centre of the 20 m pixel
- drawn before any burn index or map; not redrawn
```

We no longer need the temporary layers `effis_plus60`, `points_inside`, `points_edge`, `points_outside`.

## What we got and what it means

We have 225 points: 75 in the middle of the burn scar, 75 on its edge and 75 around it. Each point is one 20 m pixel, and we know its centre.

We look at what the strata did. The edge takes up 8% of the area. Without strata, about 19 of the 225 points would have fallen on it. Now there are 75. The place where maps go wrong most often is checked four times more densely.

Such a sample has a price. The points no longer represent the area equally: one point on the edge stands for 2.4 ha, and one point outside for 18.3 ha. So when we calculate accuracy, each point will have to be weighted by the share of its stratum. We will do that when we compare the map with the points.

**For the study.** The sample is ready and recorded before the map. The next step is to look at each point on the images and decide whether the pixel burnt or not.

**The limit of the result.** The expected shares 0.95, 0.5 and 0.98 are assumptions. If the real shares turn out different, the standard error will come out larger or smaller than planned, and we will calculate it honestly from the points themselves.

## Three questions

1. Why can we not place the points ourselves, choosing "typical" places?

   :::{dropdown} Answer
   Without meaning to, we would choose clear places and avoid the difficult ones. The map would look more accurate than it is. Chance does not know where it is difficult.
   :::

2. The formula gave 93 points, but we take 225. Is that not extra work for nothing?

   :::{dropdown} Answer
   93 points would be enough to know the overall accuracy with a standard error of 0.02. But we decide by the accuracy of the burn class, and that formula did not work it out. So the protocol requires at least 75 points in each stratum: then even at the narrow edge, where the map goes wrong most often, there are enough points to see how it goes wrong.
   :::

3. Why write down the `seed` number?

   :::{dropdown} Answer
   With it, anyone can get the same layout of points and make sure we did not keep throwing them until we liked the layout.
   :::

## Why we can trust it

- **The strata are built from someone else's outline.** The EFFIS outline was made neither by us nor from our map.
- **Checks along the way.** The three strata added up to the area checked. The merged file has 225 points, 75 in each stratum. The pixel centres end in ten, and there are 225 different centres: no two points fell into one pixel.
- **What has not been checked.** The expected shares 0.95, 0.5 and 0.98 are our assumptions. How much burnt ground the strata really hold, the labelling will show.

## Worth knowing

In 1936 the American magazine *Literary Digest* ran the biggest poll before the presidential election. It sent out ten million ballots, and almost 2.4 million came back [3]. By the magazine's count, Landon was getting 1,293,669 votes and Roosevelt 972,897 [4]. Roosevelt won. The magazine took its addresses from lists of car owners and telephone directories, and only those who wanted to answered [3]. More than two million answers did not save it: the size of a sample does not cure the way it was chosen. Our 225 points, chosen by chance, are fairer.

## New terms

| Term | What it is |
|---|---|
| sample | the part of the places by which we judge the whole area |
| stratum | a part of the area where we expect roughly the same thing everywhere |
| stratified random sampling | random points placed separately in each stratum |
| seed | the number from which the sequence of random numbers starts; with the same number the layout is repeated |
| standard error | how far an estimate from a sample usually is from the truth; with 95% probability no more than two standard errors |

## Possible mistakes

- **`Random points in polygons` does not save the result to a file and reports a duplicate `fid`.** `Include polygon attributes` was left ticked: the polygon's number is copied into every point, and GeoPackage does not accept identical numbers. Untick it.
- **A stratum has fewer than 75 points.** The minimum distance is too large. At 30 m there is enough room in all three strata.
- **`check_points` has no `layer` column.** In `Merge vector layers`, `Add source layer information` was unticked.
- **After closing the table, the columns `x_px` and `y_px` have gone.** The calculator showed the numbers, but the edit was not written to the file: `Save Edits` was not clicked. Repeat the step and save.

## Exercise

Build a sample for another fire from the EFFIS layer, for example the 2017 burn scar on our slope: the area checked, the three strata, their areas, the number of points by the formula. Which stratum contributes most to the sum, and why?

:::{dropdown} Answer
The numbers depend on the shape of the burn scar. An elongated or ragged burn scar has a long edge, and the share of the "edge" stratum is larger than ours. Then "edge" contributes most to the sum, and the formula asks for more points.
:::

## What we can do now

- Divide the area checked into strata using an independent outline.
- Calculate the number of points from the areas of the strata and the accepted standard error.
- Lay out random points with the `Random points in polygons` tool and gather the layers with the `Merge vector layers` tool.
- Find the pixel centre from a point's coordinates.

## What we saved

- `work/strat_inside.gpkg`, `work/strat_edge.gpkg`, `work/strat_outside.gpkg` – the three strata of the area checked.
- `work/check_points.gpkg` – the 225 sample points.
- An entry in `log.txt`.

## Sources

Background reading: QGIS Documentation. User Manual, Processing algorithms: Vector creation → Random points in polygons; Vector general → Merge vector layers; Working with the Attribute Table → Field Calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorcreation.html> – accessed 20 December 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Open manuscript: <https://nottingham-repository.worktribe.com/output/728216>
2. Project repository: burn scar map validation protocol, `research/validation-protocol.md`, section 3.
3. Lohr S. L., Brick J. M. 2017. Roosevelt Predicted to Win: Revisiting the 1936 Literary Digest Poll. *Statistics, Politics and Policy* 8(1): 65–84.
4. The Literary Digest, 31 October 1936: Landon, 1,293,669; Roosevelt, 972,897. Text on the History Matters website, George Mason University (page closed; Internet Archive copy of 13 March 2026). <https://web.archive.org/web/20260313230915/https://historymatters.gmu.edu/d/5168/>
