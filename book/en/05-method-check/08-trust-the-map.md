---
title: "5.8 Can we trust the map?"
---

> **Research route.** Stage 5 of 8 – method check. We have two burnt / not burnt maps, dNBR and RBR, and 225 points with labels recorded before any index. Today, for the first time, we lay the maps over the labels: we calculate how right each map is, choose one, and find the burnt area together with its "from – to". This is the last step of the method check.

## Where we are

We have everything for the check:

- two maps: `burn_dnbr` (burnt where dNBR is at least 0.06) and `burn_rbr` (where RBR is at least 0.04). The thresholds were written in the log before we opened the labels;
- 225 sample points in three strata – **inside**, **edge**, **outside**, 75 in each (`check_points`);
- the final labels of these points: 109 "burnt", 110 "unburnt", 6 "unclear" (`ref_units`, the field `label_final`);
- the area shares of the strata in the area checked: inside 609.40 ha of 2,165.22 ha, edge 181.61 ha, outside 1,374.21 ha (2,165.22 is the sum of the three strata; the area in one piece is 2,165.23 ha, a rounding difference);
- the rule: we trust a map if its user's accuracy and producer's accuracy for burnt ground are each at least 85%.

## Why this matters for the whole study

Everything that follows in the study rests on where and when it burnt. Now we find out how well we can find burnt ground in images, and we get numbers, not an impression. If the map passes the check, we know that the method works on our slopes and how far wrong it is. If it does not pass, we will find out where exactly and why.

And one more thing. The ready-made burnt area map from which we will build the fire calendar will also have to be checked. Today we learn to do this honestly: with random points and a rule written in advance.

## What we will have at the end

- The layer `work/check_maps.gpkg`: 225 points, each with its stratum, its label and the answer of both maps.
- Two count tables: how many points in each stratum the map got right and wrong.
- The user's accuracy, the producer's accuracy and the overall accuracy for each map.
- The choice of a map by a rule written in advance.
- The area that each map drew.
- The burnt area from the sample with its "from – to" interval in two versions: "unclear" counted as burnt and "unclear" counted as not burnt.
- An entry in the project log.

Skill: checking a map against a stratified random sample, calculating accuracies with stratum weights, and giving an area together with its standard error.

## Before we start

- QGIS with the project `bustantigo/project_qgis/bustantigo.qgz`. The project contains the layers `check_points`, `ref_units`, `burn_dnbr`, `burn_rbr`.
- A calculator.
- Time: about an hour.

## Research

### What "laying the map over the labels" means

At each of the 225 points we now have two answers. The label is what is really there, as far as we could see in the images. The map is what our index with its threshold said. If they agree, the map is right at that point. If they do not, it is wrong, and then it matters how: it called unburnt ground burnt (extra burn) or it missed burnt ground (missed burn).

We already know user's accuracy and producer's accuracy already:

- **user's accuracy** – what share of what the map called burnt really did burn;
- **producer's accuracy** – what share of the real burnt ground the map found.

### Why we cannot simply count the points

The first thought: so many of the 225 points agreed – there is the accuracy. But our points are not laid out by area. Each stratum has 75, and the strata are different: the edge takes up 181.61 ha, outside 1,374.21 ha, seven and a half times more. One point on the edge stands for a small piece of land; one point outside stands for a large one.

Picture a survey in a town where one district has 10,000 inhabitants and another 1,000, and we asked 100 people in each. We cannot add up the answers as they are: the small district would count as much as the large one. The honest way is to work out the share in each district separately and then add these shares, weighted by the number of inhabitants.

It is the same with the map. In each stratum we work out a share, and then we add the shares with weights – **the area shares of the strata**:

- inside: 609.40 / 2,165.22 = **0.2814**;
- edge: 181.61 / 2,165.22 = **0.0839**;
- outside: 1,374.21 / 2,165.22 = **0.6347**.

Check: 0.2814 + 0.0839 + 0.6347 = 1.0000.

This is how Olofsson and co-authors recommend calculating [1], and, for the case where the sample strata do not coincide with the map classes, as with us, Stehman [2]. Our strata were built from the EFFIS outline, not from our maps, so the same points honestly check both maps.

### How to calculate accuracies with weights

Say that in a stratum of 73 points, 71 both burnt and were called burnt by the map. The share of such points in the stratum is 71 / 73 = 0.9726. We multiply it by the stratum weight: 0.9726 × 0.2814 = 0.2737. This is the share of the whole area checked where the map said "burnt" and was right – as seen in this stratum. We do this in each stratum and add up.

After that everything is as in the thought experiment with the two maps, only with shares of the area instead of hectares:

- user's accuracy = (share "map burnt, label burnt") / (share "map burnt");
- producer's accuracy = (share "map burnt, label burnt") / (share "label burnt");
- overall accuracy = the share of all agreements.

### What to do with "unclear"

There are six points we could not decide: the images do not show whether they burnt or not. We cannot record them as a right or wrong answer of the map – we ourselves do not know the truth. So we leave them out of the accuracies and state how many there are. But the area, as written in the validation protocol [3], we calculate twice: once with "unclear" as burnt, once as not burnt. The real area lies somewhere in between.

### How to choose a map

The rule was written before the comparison [4]. Each map must pass: user's accuracy and producer's accuracy for burnt ground of at least 85%. Of the two maps we keep the one whose lower accuracy is higher. If the maps differ by less than their standard error, RBR stays: it was designed for places with little vegetation before the fire – which is exactly where repeated fires happen [5].

### The burnt area: why the labels give it, not the map

We could count the "burnt" pixels of the map and multiply by 400 m². That is the area the **map drew**. But the map makes mistakes, and how many we are finding out right now.

It is more honest to ask the labels. In each stratum we know what share of the points burnt. We multiply by the stratum weight and add up – we get the share of the area that burnt, and multiplying by 2,165.22 ha, the area. This is a sample-based estimate, and it has a standard error.

Note: the map plays no part in this estimate at all. The strata were built from EFFIS, and the labels are ours. So the sample-based area is the same for both maps. The area the map drew we will put next to it – for comparison.

### Standard error and the "from – to" interval

We talked about the standard error when we calculated the sample size: if we threw the points again many times, the answer would differ a little each time. The standard error is how much it usually differs. With a probability of 95%, the answer differs from the truth by no more than 1.96 standard errors – almost two. Hence the interval: the estimate minus 1.96 standard errors is the "from", plus 1.96 standard errors is the "to".

We already have everything we need to calculate the standard error of a share in a stratum.

1. **Stratum variability** – the square root of *p* × (1 − *p*), where *p* is the share of burnt points in the stratum. We used the same formula for the sample size, only then *p* was an assumption, and now it is a measurement.
2. **The standard error of the share in a stratum** – the variability divided by the square root of the number of points. Statisticians divide by the square root not of 75 but of 74: we worked out the share from the same points, and one "degree of freedom" went on that. With 75 points the difference is small, but this is the correct way.
3. **The stratum contribution** – the standard error of the share multiplied by the stratum weight.
4. **The standard error of the whole share** – the contributions of the strata add up not like ordinary numbers but like the sides of a right-angled triangle: we square each one, add them and take the square root. This is how independent errors add up: in one stratum we may have been wrong upwards, in another downwards.

Outside, all 75 points did not burn: *p* = 0, variability 0, contribution 0. This stratum does not make the area wobble.

### What could mislead us

- **The labels and the maps come from the same satellite.** We set the labels from Sentinel-2 images, and the maps were made from Sentinel-2. So we are checking whether the index agrees with what the eye sees on the same images, not with what was on the ground. This is how it is written in the protocol [3]: the result is agreement with the same sensor.
- **The unclear points.** If all six turned out to be of one kind, the area would shift. So we calculate both versions.
- **The edge.** A 20 m pixel on the edge of a burn scar is often half burnt. Here both the map and the eye make mistakes. The "edge" stratum was set apart precisely to measure this.

## How to do it

### Step 1. Labels to the sample points

**Why.** In `check_points` each point has its stratum (the `layer` field), and the label lies in the `ref_units` squares. We join them: each point gets the label of the square it stands in.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `join attributes by location`; in the `Vector general` group, double-click `Join attributes by location` | the `Join Attributes by Location` window |
| 2 | `Join to features in` | `check_points` | |
| 3 | `Features they (geometric predicate)` | tick only `intersect` | |
| 4 | `By comparing to` | `ref_units` | |
| 5 | `Fields to add`, the `…` button | tick only `label_final`; go back with the `<` arrow | one field selected |
| 6 | `Join type` | `Take attributes of the first matching feature only (one-to-one)` | |
| 7 | `Discard records which could not be joined` | do not tick | |
| 8 | `Joined layer` | leave `[Create temporary layer]` | |
| 9 | window | `Run` | the `Log` tab has a line saying that 225 features were joined |
| 10 | window | `Close` | a new temporary layer `Joined layer` in `Layers` |

**Check.** Right-click `Joined layer` → `Open Attribute Table`: 225 rows, the fields `layer` and `label_final` are there, no labels are empty.

![Figure 1. The Join Attributes by Location window: Join to features in check_points; only intersect ticked; By comparing to ref_units; Fields to add label_final; Join type Take attributes of the first matching feature only (one-to-one); Discard records which could not be joined not ticked; Joined layer — temporary](../../images/ch05-08-join-labels.jpg)

*Figure 1. The labels of the squares go to the sample points. Screenshot by the author, QGIS.*

![Figure 2. The Log tab of the Join Attributes by Location window: Execution completed, JOINED_COUNT: 225](../../images/ch05-08-join-log.jpg)

*Figure 2. All 225 points are joined. Screenshot by the author, QGIS.*

### Step 2. The answers of both maps to the points

**Why.** To take the value of the map at each point: 1 – "burnt", 0 – "not burnt".

First the dNBR map:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `sample raster`; in the `Raster analysis` group, double-click `Sample raster values` | the `Sample Raster Values` window |
| 2 | `Input layer` | `Joined layer` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Output column prefix` | delete what is there, type `dnbr_` | |
| 5 | `Sampled` | leave `[Create temporary layer]` | |
| 6 | window | `Run`, then `Close` | a new temporary layer `Sampled` |

Now the RBR map – on this new layer:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Sample raster values` (`Raster analysis` group) | the `Sample Raster Values` window |
| 2 | `Input layer` | `Sampled` – the layer from the previous run | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Output column prefix` | delete, type `rbr_` | |
| 5 | `Sampled` → the `…` button | `Save to File…` → folder `bustantigo/work/`, name `check_maps`, type `GPKG files (*.gpkg)` → `Save` | |
| 6 | window | `Run`, then `Close` | a new layer `check_maps` |
| 7 | `Layers` panel | right-click the temporary `Sampled` and `Joined layer` → `Remove Layer…` | `check_maps` remains |

**Check.** The `check_maps` table: 225 rows, with the fields `label_final`, `dnbr_1`, `rbr_1` at the end. The map fields hold only 0 and 1. QGIS added the band number, `1`, to the field name.

![Figure 3. The Sample Raster Values window: Input layer Joined layer, Raster layer burn_dnbr, Output column prefix dnbr_, Sampled — temporary](../../images/ch05-08-sample-dnbr.jpg)

*Figure 3. The answer of the dNBR map at every point. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 3. Counting by stratum

**Why.** To count how many points of each stratum fall into each combination of "label – map answer".

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox`, search field | type `statistics by categories`; in the `Vector analysis` group, double-click `Statistics by categories` | the `Statistics by Categories` window |
| 2 | `Input layer` | `check_maps` | |
| 3 | `Field to calculate statistics on` | leave empty | there will be only a count |
| 4 | `Field(s) with categories`, the `…` button | tick `layer`, `label_final`, `dnbr_1`; go back with the `<` arrow | three fields selected |
| 5 | `Statistics by category` | leave `[Create temporary layer]` | |
| 6 | window | `Run`, then `Close` | a new table `Statistics by category` |
| 7 | `Layers` panel | right-click it → `Rename Layer`, type `count_dnbr`, `Return` | |
| 8 | `Layers` panel | right-click `count_dnbr` → `Open Attribute Table`; click the `layer` header to sort | eight rows: stratum, label, map answer, `count` |

The same count for RBR:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Statistics by categories` (`Vector analysis` group) | the `Statistics by Categories` window |
| 2 | `Input layer` | `check_maps` | |
| 3 | `Field to calculate statistics on` | leave empty | |
| 4 | `Field(s) with categories`, the `…` button | tick `layer`, `label_final`, `rbr_1`; the `<` arrow | |
| 5 | `Statistics by category` | leave `[Create temporary layer]` | |
| 6 | window | `Run`, then `Close` | a new table |
| 7 | `Layers` panel | right-click → `Rename Layer`, type `count_rbr`, `Return` | |
| 8 | `Layers` panel | `count_rbr` → `Open Attribute Table`, sort by `layer` | eight rows |

The result should look like this – for both dNBR and RBR:

| stratum | label | map | points |
|---|---|---|---|
| `points_edge` | burnt | 1 | 38 |
| `points_edge` | unburnt | 0 | 29 |
| `points_edge` | unburnt | 1 | 4 |
| `points_edge` | unclear | 1 | 4 |
| `points_inside` | burnt | 1 | 71 |
| `points_inside` | unburnt | 0 | 2 |
| `points_inside` | unclear | 1 | 2 |
| `points_outside` | unburnt | 0 | 75 |

**Check.** The column adds up to 225, and each stratum to 75.

The two tables match row for row: at each of the 225 points the dNBR and RBR maps said the same thing. We chose the thresholds separately for each index, but at the sample points the difference between the maps did not show.

![Figure 4. The Statistics by Categories window: Input layer check_maps, Field to calculate statistics on empty, Field(s) with categories layer, label_final, dnbr_1](../../images/ch05-08-count-settings.jpg)

*Figure 4. Counting points by stratum, label and map answer. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

![Figure 5. The count_dnbr table: eight rows — layer, label_final, dnbr_1, count; points_edge burnt 1 — 38, unburnt 0 — 29, unburnt 1 — 4, unclear 1 — 4; points_inside burnt 1 — 71, unburnt 0 — 2, unclear 1 — 2; points_outside unburnt 0 — 75](../../images/ch05-08-count-dnbr.jpg)

*Figure 5. The count for the dNBR map. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

![Figure 6. The count_rbr table: the same eight rows with the same numbers, in the column rbr_1](../../images/ch05-08-count-rbr.jpg)

*Figure 6. The count for the RBR map: the same, row for row. Screenshot by the author, QGIS. Data: contains modified Copernicus Sentinel data (2026).*

### Step 4. We put the count together without "unclear"

**Why.** To get an error matrix by stratum. Only a point with a clear label can say whether the map is right or not, so we set the six unclear points aside.

We remove the six unclear points and lay out the rest by stratum:

| stratum | points without "unclear" | map burnt, label burnt | map burnt, label unburnt | map unburnt, label burnt | map unburnt, label unburnt |
|---|---|---|---|---|---|
| inside | 73 | 71 | 0 | 0 | 2 |
| edge | 71 | 38 | 4 | 0 | 29 |
| outside | 75 | 0 | 0 | 0 | 75 |

There is no missed burn in any stratum: the column "map unburnt, label burnt" is empty. The extra burn is four points on the edge. And the map saw the two unburnt patches inside the burn scar correctly.

### Step 5. Weighted shares

**Why.** To turn point counts into area shares. Each stratum has 75 points, but the strata differ in area, so we multiply the share of each stratum by its weight.

For each stratum we work out the shares and multiply by the weight. On the calculator:

| No. | What we compute | Operation | Result |
|---|---|---|---|
| 1 | inside: share "map burnt" | 71 / 73 = 0.9726; × 0.2814 | 0.2737 |
| 2 | inside: share "map burnt, label burnt" | the same: 71 / 73 = 0.9726; × 0.2814 | 0.2737 |
| 3 | edge: share "map burnt" | (38 + 4) / 71 = 0.5915; × 0.0839 | 0.0496 |
| 4 | edge: share "map burnt, label burnt" | 38 / 71 = 0.5352; × 0.0839 | 0.0449 |
| 5 | outside: shares "map burnt" | 0 / 75 = 0 | 0 |
| 6 | whole area: "map burnt" | 0.2737 + 0.0496 + 0 | 0.3233 |
| 7 | whole area: "map burnt, label burnt" | 0.2737 + 0.0449 + 0 | 0.3186 |
| 8 | whole area: "label burnt" | inside 71 / 73 × 0.2814 = 0.2737; edge 38 / 71 × 0.0839 = 0.0449; outside 0; sum | 0.3186 |

### Step 6. Three accuracies

**Why.** From the weighted shares, to get the three accuracies of the map – the numbers by which the rule decides whether the map is good enough.

| No. | Accuracy | Operation | Result |
|---|---|---|---|
| 1 | user's | 0.3186 / 0.3233 | 0.9855 → **98.5%** |
| 2 | producer's | 0.3186 / 0.3186 | 1.0000 → **100%** |
| 3 | overall | inside 73 / 73 × 0.2814 = 0.2814; edge (38 + 29) / 71 = 0.9437, × 0.0839 = 0.0792; outside 75 / 75 × 0.6347 = 0.6347; sum | 0.9953 → **99.5%** |

For RBR the calculation is the same and so are the numbers: the tables matched.

### Step 7. We choose the map

**Why.** To apply the rule written before the comparison. Choosing a map by eye after seeing the result is not allowed: the check would start bending towards the answer.

| No. | Question | Answer |
|---|---|---|
| 1 | Did dNBR pass? (both accuracies ≥ 85%) | yes: 98.5% and 100% |
| 2 | Did RBR pass? | yes: 98.5% and 100% |
| 3 | the lower of the two accuracies | dNBR – 98.5%, RBR – 98.5% |
| 4 | difference | 0 – smaller than any standard error |
| 5 | which map stays by the rule | **RBR** |

### Step 8. The area the map drew

**Why.** To put next to the sample-based estimate what the map drew: how many of its "burnt" pixels lie in the area checked. A map pixel is 20 × 20 m = 400 m² = 0.04 ha.

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal statistics` (`Raster analysis` group) | the `Zonal statistics` window |
| 2 | `Input layer` | `check_area_1km` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Raster band` | `Band 1 (Gray)` | |
| 5 | `Output column prefix` | delete `_`, type `bd_` | |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count` and `Sum`; the `<` arrow | |
| 7 | `Outputs` → `Zonal Statistics` | leave `[Create temporary layer]` | |
| 8 | window | `Run`, then `Close` | a temporary layer `Zonal Statistics` |

Now the same for the RBR map – on this temporary layer:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Zonal statistics` (`Raster analysis` group) | the `Zonal statistics` window |
| 2 | `Input layer` | `Zonal Statistics` – the temporary layer from the previous run | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Raster band` | `Band 1 (Gray)` | |
| 5 | `Output column prefix` | delete, type `br_` | |
| 6 | `Statistics to calculate`, the `…` button | tick only `Count` and `Sum`; the `<` arrow | |
| 7 | `Outputs` → `Zonal Statistics` | leave `[Create temporary layer]` | |
| 8 | window | `Run`, then `Close` | a second temporary layer `Zonal Statistics` |
| 9 | `Layers` panel | right-click the second `Zonal Statistics` → `Open Attribute Table`, scroll right | `bd_count` 54141, `bd_sum` 17632, `br_count` 54141, `br_sum` 17697 |
| 10 | calculator | 17632 × 0.04 and 17697 × 0.04 | dNBR – **705.3 ha**, RBR – **707.9 ha** |
| 11 | `Layers` panel | remove both temporary `Zonal Statistics` layers (`Remove Layer…`) | |

**Check.** 54,141 pixels × 0.04 = 2,165.6 ha – almost exactly the area checked, 2,165.22 ha: a pixel is counted whole if its centre lies inside the area, so along the boundary the count differs slightly from the area.

![Figure 7. The Zonal statistics window: Input layer check_area_1km, Raster layer burn_dnbr, Raster band Band 1 (Gray), Output column prefix bd_, Statistics to calculate Count, Sum](../../images/ch05-08-map-area.jpg)

*Figure 7. How many 'burnt' pixels lie in the check area. Screenshot by the author, QGIS.*

### Step 9. The burnt area from the sample and its "from – to"

**Why.** To calculate the burnt area from the labels – it does not depend on the mistakes of the map – and its "from – to": how far this estimate could shift with another random sample of points.

First the version "unclear is burnt". Then the burnt points are: inside 71 + 2 = 73 of 75, on the edge 38 + 4 = 42 of 75, outside 0 of 75.

| No. | What we compute | Operation | Result |
|---|---|---|---|
| 1 | share burnt inside | 73 / 75 | 0.9733 |
| 2 | share burnt on the edge | 42 / 75 | 0.5600 |
| 3 | share burnt in the area | 0.9733 × 0.2814 + 0.5600 × 0.0839 = 0.2739 + 0.0470 | 0.3209 |
| 4 | area | 0.3209 × 2,165.22 | **694.8 ha** |
| 5 | variability inside | square root of 0.9733 × 0.0267 | 0.1612 |
| 6 | variability on the edge | square root of 0.5600 × 0.4400 | 0.4964 |
| 7 | standard error of the share inside | 0.1612 / square root of 74 (8.6023) | 0.0187 |
| 8 | standard error of the share on the edge | 0.4964 / 8.6023 | 0.0577 |
| 9 | stratum contributions | 0.0187 × 0.2814 = 0.00526; 0.0577 × 0.0839 = 0.00484 | |
| 10 | standard error of the share in the area | square root of (0.00526² + 0.00484²) | 0.00715 |
| 11 | half-width of the interval | 1.96 × 0.00715 × 2,165.22 | 30.3 ha |
| 12 | interval | 694.8 − 30.3 … 694.8 + 30.3 | **664.5 … 725.1 ha** |

Now the version "unclear is not burnt": inside 71 of 75, on the edge 38 of 75.

| No. | What we compute | Operation | Result |
|---|---|---|---|
| 1 | share burnt inside | 71 / 75 | 0.9467 |
| 2 | share burnt on the edge | 38 / 75 | 0.5067 |
| 3 | share burnt in the area | 0.9467 × 0.2814 + 0.5067 × 0.0839 = 0.2664 + 0.0425 | 0.3089 |
| 4 | area | 0.3089 × 2,165.22 | **668.8 ha** |
| 5 | variability inside | square root of 0.9467 × 0.0533 | 0.2246 |
| 6 | variability on the edge | square root of 0.5067 × 0.4933 | 0.5000 |
| 7 | standard error of the share inside | 0.2246 / 8.6023 | 0.0261 |
| 8 | standard error of the share on the edge | 0.5000 / 8.6023 | 0.0581 |
| 9 | stratum contributions | 0.0261 × 0.2814 = 0.00734; 0.0581 × 0.0839 = 0.00487 | |
| 10 | standard error of the share in the area | square root of (0.00734² + 0.00487²) | 0.00881 |
| 11 | half-width of the interval | 1.96 × 0.00881 × 2,165.22 | 37.4 ha |
| 12 | interval | 668.8 − 37.4 … 668.8 + 37.4 | **631.4 … 706.2 ha** |

### Step 10. We write it in the log

**Why.** To record the accuracies, the choice of map and both areas. The answer to the question of whether the method can be trusted rests on these numbers.

We open `bustantigo/log.txt` and add at the end, putting the date and our own numbers in place of `...`:

```
## Check of the burn maps against the labels — <date>
- labels joined to check_points (Join attributes by location, label_final); map values by Sample raster values; file work/check_maps.gpkg (225 points)
- counts by layer, label, map (Statistics by categories): dNBR and RBR identical at all 225 points: ...
- unclear units: ... (left out of the accuracies)
- weights: inside 0.2814, edge 0.0839, outside 0.6347
- dNBR: user's accuracy ..., producer's accuracy ..., overall ...
- RBR: user's accuracy ..., producer's accuracy ..., overall ...
- both pass (>= 0.85); kept: ... (rule written 25 December 2026, before the comparison)
- area mapped in the check area (Zonal statistics on check_area_1km, sum x 0.04 ha): dNBR ... ha, RBR ... ha
- burnt area from the sample: unclear as burnt ... ha (95 % interval ... to ...); unclear as unburnt ... ha (... to ...)
```

We save the project:

| No. | Where | What to do | What you should get |
|---|---|---|---|
| 1 | menu `Project` | `Save` | the project is saved with the `check_maps` layer |

## What we got and what it means

| | dNBR | RBR |
|---|---|---|
| User's accuracy for burnt ground | 98.5% | 98.5% |
| Producer's accuracy for burnt ground | 100% | 100% |
| Overall accuracy | 99.5% | 99.5% |
| Passed (both ≥ 85%) | yes | yes |

**Both maps passed, with room to spare.** Of everything the map called burnt, 98.5% really did burn. There is no missed burn among the points at all. The only mistakes are four points on the edge, where the map said "burnt" and from the image we decided "not burnt". On the edge a pixel is often half burnt, and this is the expected place for disputes.

**And if the unclear points did not burn?** The map called all six unclear points burnt. They are left out of the accuracies, as the protocol requires. We check the worst case for the map: we count all six as not burnt. Then the extra burn is ten points instead of four, and user's accuracy is 94.9% (standard error 1.9 percentage points); producer's accuracy stays at 100%. The 85% criterion is met this way too. We added this check after the comparison and it was not in the protocol; the number is recorded in the table of results in the project repository.

**The RBR map.** The maps agreed at all 225 points, so by the rule written before the comparison, RBR stays.

**The burnt area.** From the sample it is 694.8 ha if the unclear points burnt (with a probability of 95%, between 664.5 and 725.1 ha), and 668.8 ha if they did not (between 631.4 and 706.2 ha). The calculation without rounding the intermediate steps gives 694.9 and 668.9 ha; these numbers are recorded in the project repository. EFFIS recorded this fire as 700 ha: that number is inside both intervals.

The RBR map drew 707.9 ha – slightly more than the sample-based estimate. This is how it should be, given its mistakes: there is little extra burn (user's accuracy 98.5%) and no missed burn. If we take the extra out of what was drawn, 707.9 × 0.985 = 697 ha – close to the upper version of the estimate and inside both intervals.

The accuracies have standard errors too: 0.7 percentage points for user's accuracy and 0.2 for overall accuracy (the calculation is in the table of results in the project repository, `research/results/burn_map_check_2026.csv`). Why then is the interval of the area so wide when the accuracies are high? Almost all the uncertainty comes from the edge: half the points there burnt, the variability is the largest, and 75 points on 181 hectares is not many.

**What this means for the method.** The principle "burnt ground is a strong drop in NBR between two images" works on our slopes: the map almost never misses burnt ground and almost never invents extra. Now we can make a burn scar map, check it and give its area with a "from – to" – and we can check someone else's ready-made burnt area map in the same way.

**Limits.** We checked the agreement of the index with what the eye sees on the same Sentinel-2 images. This is not the same as the truth on the ground: if the eye and the index were wrong in the same way, we would not notice. A check against the 2026 aerial photograph, taken a few months after the fire, would be independent; when it comes out, the check can be repeated at the same points.

## Three questions

1. Why can the points of different strata not simply be added up?

   :::{dropdown} Answer
   Each stratum has 75 points, but the strata differ in area. A point outside stands for a piece of land seven and a half times larger than a point on the edge. So we work out the shares in each stratum and add them with weights – the area shares.
   :::

2. Why is the sample-based area the same for both maps?

   :::{dropdown} Answer
   It is calculated from the labels in strata built from the EFFIS outline. The map plays no part in this estimate. The map is needed to find out how right it is.
   :::

3. Why is the contribution of the "outside" stratum to the standard error of the area zero?

   :::{dropdown} Answer
   All 75 points there did not burn, the share is 0, and the variability is the square root of 0 × 1 = 0. A stratum where everything is the same adds no uncertainty. But this does not mean there is not a single burnt pixel there: 75 points may simply not have hit one.
   :::

## Why we can trust it

- **The rules were written before the comparison.** The thresholds – before we opened the labels. How to choose the map, what to do with "unclear" and how to calculate the area – also before the comparison [4].
- **The labels were set before the indices**, in two rounds, in random order.
- **The count adds up:** 225 points, 75 per stratum; the stratum weights add up to 1.
- **Every number was calculated by hand** from the eight rows of the count table.
- **What has not been checked.** Agreement with the ground, rather than with the same satellite: only an independent image can tell us that.

## Worth knowing

Weighting answers by the size of a stratum was invented long before satellites – for surveys. We met this story when we drew the sample; now we can see what matters most in it. In 1936 the magazine *Literary Digest* sent out about ten million questionnaires before the US presidential election and received more than two million replies. The prediction failed: the people surveyed were not like the electorate as a whole. In the same year George Gallup, with a much smaller sample, chosen so that the groups were in it in the right proportions, named the winner correctly [6]. The moral is the same as ours: what matters is not how many points there are but whether they honestly represent each part of the whole.

## Programmer's tips

- **Joining by location.** `Join attributes by location` carries fields from one layer to another where features intersect. A point inside a square gets its label.
- **The raster value at a point.** `Sample raster values` writes into the point table the value of the raster under each point. QGIS adds the band number to the prefix: `dnbr_1`.
- **Counting without tables.** `Statistics by categories` with no field for statistics simply counts how many records there are in each combination of categories. This is a ready error matrix by stratum.

## New terms

| Term | What it is |
|---|---|
| stratum weight | the area share of a stratum in the area checked |
| sample-based estimate | a number for the whole area calculated from random points |
| interval (95%) | from "estimate minus 1.96 standard errors" to "estimate plus 1.96 standard errors"; with a probability of 95% the truth is inside |
| agreement with the same sensor | a check against labels from the same satellite as the map |
| `Join attributes by location` | QGIS tool: carries fields between layers by location |
| `Sample raster values` | QGIS tool: the raster value at each point |
| `Statistics by categories` | QGIS tool: count and statistics by combinations of categories |
| mapped area | the area of the "burnt" pixels on the map, without correction for its mistakes |

## Possible mistakes

- **`Joined layer` has more than 225 rows.** `one-to-many` was chosen in `Join type`. Repeat step 1 with `one-to-one`.
- **Some points have an empty `label_final`.** `Features they` is not set to `intersect`. Repeat step 1.
- **The fields in `check_maps` are called `SAMPLE_1`.** The prefix was not replaced. Repeat step 2 with `dnbr_` and `rbr_`.
- **The count table has no `layer` field.** In step 3 the `layer` field was not ticked. Repeat with three fields.
- **The weights do not add up to 1.** The division was not by 2,165.22. Recalculate.

## Exercise

Calculate the user's accuracy, the producer's accuracy and the burnt area as if we had added up the points without weights, simply all 225 points together. Compare with the answer of the lesson.

:::{dropdown} Answer
Without "unclear" there are 219 points; the map called 71 + 42 = 113 of them burnt, 109 of them correctly. User's accuracy 109 / 113 = 96.5%, producer's 109 / 109 = 100%. The share of burnt points is 109 / 219 = 0.498, and the area is 0.498 × 2,165.22 = 1,078 ha – one and a half times more than with the strata. The reason: there are as many points on the edge and inside as outside, although outside is almost two thirds of the area. Without weights, the sample "thinks" there is much more burnt ground around than there really is.
:::

## What we can do now

- Join layers by location and take raster values at points.
- Build an error matrix by sample stratum.
- Calculate the accuracies of a map with stratum weights.
- Estimate an area from a sample and give it with a "from – to" interval.
- Choose a map by a rule written in advance.

## What we saved

- `bustantigo/work/check_maps.gpkg` – 225 points with the label and the answers of both maps;
- the project `bustantigo.qgz` with the `check_maps` layer (the tables `count_dnbr` and `count_rbr` are temporary: their numbers are written in the log);
- `bustantigo/log.txt` – the accuracies, the choice of map, the area with its interval.

## Sources

1. Olofsson P., Foody G. M., Herold M., Stehman S. V., Woodcock C. E., Wulder M. A. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. https://doi.org/10.1016/j.rse.2014.02.015. Open manuscript: <https://nottingham-repository.worktribe.com/output/728216>
2. Stehman S. V. 2014. Estimating area and map accuracy for stratified random sampling when the strata are different from the map classes. *International Journal of Remote Sensing* 35: 4923–4939. https://doi.org/10.1080/01431161.2014.930207
3. Project repository: burn scar map validation protocol, `research/validation-protocol.md`.
4. Project repository: decisions, `research/decisions.md`, 24 and 25 December 2026.
5. Parks S. A., Dillon G. K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827
6. Squire P. 1988. Why the 1936 Literary Digest poll failed. *Public Opinion Quarterly* 52(1): 125–133. https://doi.org/10.1086/269085
