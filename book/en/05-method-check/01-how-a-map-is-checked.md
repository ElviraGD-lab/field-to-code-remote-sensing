---
title: "5.1 How a map is checked"
---

> **Research route.** Stage 5 of 8 – method check. The "before" and "after" images lie on one grid, and we know which bands to use to find the burn scar. Today we write down the rule by which we will decide whether our burn scar map can be trusted. Knowing how to check a burn map will be needed later too: we will assemble the fire calendar from a ready-made burnt-area map, and it has to be checked as well.

## Where we are

We chose a pair of Sentinel-2 images, 3 and 10 April, brought them onto one 20 m grid and looked at what the fire did to reflectance. At the burn scar point `NIR` fell fivefold, `B12` hardly changed, and the unburnt slope nearby stayed as it was. We have to look for the burn scar by the change between dates.

In a few steps we will have a map of the 2026 fire: every 20 m pixel will get the answer "burnt" or "not burnt". But we do not need this map for the area of one fire. It is the check of the method: whether we can find burnt ground from the change between images, and how far we go wrong. The same principle underlies the ready-made burnt-area map from which we will assemble the fire calendar, and the whole answer of the study rests on that. The calendar will also get its own check.

The rule for "what counts as a good map" has to be written down before the map exists. Otherwise any map can easily be called good.

The question of the lesson: **what does "the map is accurate" mean – and why is the overall share of correct places not enough for us?**

## What we will have at the end

- The layer `check_area_1km` – the area within which we will check the map.
- Two error matrices, worked out with our own hands, for two imaginary maps.
- The criterion by which we will accept or reject the method, written in the log before the map.
- The skill of reading an error matrix and calculating three measures of accuracy from it.

## Before we start

- QGIS with the project `bustantigo.qgz`, which holds the layer `effis_294223`.
- `Project` → `Properties…` → `General` → `Measurements`: `Ellipsoid` – `WGS 84`, `Units for area measurement` – `Hectares`.
- A calculator and the file `bustantigo/log.txt`.

## Research

**Why the project needs this.** The method we are checking will map the 2026 burn, and knowing how to check a burn map will be needed later too: we will assemble the fire calendar from a ready-made burnt-area map, and it has to be checked as well. The errors we see here will show where the fire calendar can go wrong too, and from there the answers. It can go wrong in two ways, and they do different harm.

- **Missing a burn.** A place burnt, but it is not on the map. In the calendar it will have fewer fires than it really had. Worse, it may end up among the unburnt places we compare against.
- **Drawing a false burn.** A place did not burn, but the map says it did. The calendar will give it a fire that never happened.

We need a rule that catches both errors.

**What is known.** A map is checked like this [1]. We take places where we know the truth: we look at the images and decide whether each place burnt or not. These are the **reference data**. Then we set what the map says next to what the reference data say. The result is an **error matrix**.

| | really burnt | really not burnt |
|---|---|---|
| **map: burnt** | correct | false burn |
| **map: not burnt** | missed burn | correct |

Three numbers are calculated from it [1]:

- **Overall accuracy** – the share of correct places: both "correct" cells divided by the total.
- **User's accuracy** for the burn class – what share of what the map called burnt really did burn. Someone takes the map, goes to a place marked as burnt, and wants to know how often they will find a burn scar there. The more false burn, the lower it is.
- **Producer's accuracy** for the burn class – what share of the real burn scar the map found. The more missed burn, the lower it is.

**The options for the criterion.**

1. **Overall accuracy of at least 85%.** One number, easy to explain. Its weakness: it mixes both errors and does not say which one is there.
2. **User's accuracy and producer's accuracy for the burn class, each at least 85%.** Two numbers, each responsible for its own error.
3. **Kappa.** It often appears in older papers. Olofsson and colleagues advise against using it: it tells us neither the area nor what errors the map has [1].

**Our choice and why.** The second option. It is written in the validation protocol and in the study plan, before a single map or point existed [2, 3]. We will also calculate and report overall accuracy, but we do not base the decision on it. We will see why today, on the numbers.

Why 85%, and not 80 or 90? It is a convention, not a law of nature. The number comes from the American land classification of 1976 for maps made from remote sensor data. It has two conditions: accuracy of at least 85%, and roughly equal accuracy for the different classes [4]. We meet the second condition when we look at the burn class separately.

**How we check today.** We do not yet have a real map or reference data. So we do a thought experiment. We suppose that the EFFIS outline is the truth. This assumption holds only for today: we know the edge of the outline is imprecise. But with it, every cell of the error matrix can be measured in QGIS. And we build two imaginary maps that go wrong in different ways:

- **wide** – the edge pushed outwards by 120 m, which is six 20 m pixels;
- **narrow** – the edge pulled inwards by the same 120 m.

Both go wrong at the edge, and that is no accident. The edge is the weakest place of any burn scar map: a pixel on the border is half burnt and half not.

**What could mislead us.**

- **Taking the thought experiment for a check.** Today's numbers say nothing about whether the EFFIS outline or our method is good. They only show how the three measures of accuracy behave.
- **The area checked decides how much "easy" ground is in the matrix.** The wider the strip around the burn scar, the more unburnt places any map will get right. Overall accuracy goes up, although the map has not got any better. So we take the area from the protocol: the EFFIS outline plus 1 km around it [3]. We do not choose it ourselves.

## How to do it

### Step 1. The area checked: the outline plus 1 km around it

**Why.** The method may draw a burn scar outside the outline too, so we check a wider area. The `Buffer` tool builds a strip of a given width around a feature and returns a new polygon that includes the feature itself.

**Data:** `work/effis_294223.gpkg`, WGS 84 / UTM zone 29 (`EPSG:32629`), units – metres; strip width 1000 m [3].

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | menu `Processing` → `Toolbox` | — | the `Processing Toolbox` panel on the right |
| 2 | the panel's search box | `Buffer`; double-click `Buffer` under `Vector geometry` | the `Buffer` window |
| 3 | `Input layer` | `effis_294223`; `Selected features only` unticked | |
| 4 | `Distance` | `1000`, units `meters` | |
| 5 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` – as they are when the window opens | |
| 6 | `Dissolve result` | unticked | |
| 7 | `Buffered` → the `…` button → `Save to File…` | folder `bustantigo/work/`, name `check_area_1km`, type `GPKG files (*.gpkg)` → `Save` | |
| 8 | `Open output file after running algorithm` | ticked | |
| 9 | `Run`, then `Close` | — | the layer `check_area_1km` in the layers panel |

**Check.** On the map, a large polygon repeats the shape of the burn scar and stands back from its edge on all sides.

### Step 2. The size of the area checked

**Why.** We will build the error matrix from areas. The first is the area of the whole region.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | right-click `check_area_1km` | `Open Attribute Table` | the layer's table |
| 2 | menu `Layer` | `Toggle Editing` | editing mode |
| 3 | table toolbar | `Open Field Calculator` | the calculator window |
| 4 | `Create a new field` | selected | |
| 5 | `Output field name` | `buffer_area_ha` | |
| 6 | `Output field type` | `Decimal number (real)` | |
| 7 | expression box | `$area` | `Preview` shows the area |
| 8 | `OK`; menu `Layer` → `Toggle Editing` → `Save` | — | the new column is saved |

The long field name is deliberate. The table already has a field `AREA_HA` from the EFFIS database, and GeoPackage does not distinguish capital and small letters: it will not accept the name `area_ha`.

**Check.** The `buffer_area_ha` column shows `2165.226`. The `area_ell_ha` column still shows 700.18: that is the area of the outline itself. We close the table and open it again: the `buffer_area_ha` column is still there, so the edit is saved in the file.

![Figure 1. The table of the layer check_area_1km: on the right, the new column buffer_area_ha with the size of the area checked, 2,165.23 ha; next to it, area_ell_ha – the area of the outline itself, 700.18 ha.](../../images/ch05-01-check-area-table.jpg)

*Figure 1. The size of the area checked in the layer's table. Screenshot by the author, QGIS.*

This gives us the first numbers. The burn scar by the EFFIS outline is 700.18 ha. The area checked is 2,165.23 ha. The unburnt part: 2,165.23 − 700.18 = 1,465.05 ha. The burn scar takes up 700.18 / 2,165.23 = 32.3% of the area, the rest 67.7%.

### Step 3. The wide map: the edge pushed out by 120 m

**Why.** To build an imaginary map that draws the burn scar with room to spare, and measure it.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Buffer` | the `Buffer` window |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `120`, units `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | unticked | |
| 6 | `Buffered` | leave `[Create temporary layer]` | |
| 7 | `Run`, then `Close` | — | the layer `Buffered` |
| 8 | right-click `Buffered` → `Rename Layer` | `map_wide`, then `Return` (Windows, Linux: `Enter`) | the layer `map_wide` |
| 9 | right-click `map_wide` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 10 | `Open Field Calculator` | `Create a new field`; name `buffer_area_ha`; type `Decimal number (real)`; expression `$area` | |
| 11 | `OK`; menu `Layer` → `Toggle Editing` → `Save` | — | the column is saved |

**Check.** `buffer_area_ha` – `872.092` (we close and reopen the table: the column is still there). On the map, `map_wide` extends beyond the edge of `effis_294223` in a narrow strip on all sides.

### Step 4. The narrow map: the edge pulled in by 120 m

**Why.** To build a map that draws the burn scar too tightly and loses its edge. If the strip width is negative, `Buffer` moves the edge inwards.

| No. | Where | What to set | What we should get |
|---|---|---|---|
| 1 | `Processing Toolbox` | double-click `Buffer` | the `Buffer` window |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `-120`, units `meters`; the minus is essential | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | unticked | |
| 6 | `Buffered` | leave `[Create temporary layer]` | |
| 7 | `Run`, then `Close` | — | the layer `Buffered` |
| 8 | right-click `Buffered` → `Rename Layer` | `map_narrow`, then `Return` (`Enter`) | the layer `map_narrow` |
| 9 | right-click `map_narrow` | `Open Attribute Table`; menu `Layer` → `Toggle Editing` | editing mode |
| 10 | `Open Field Calculator` | `Create a new field`; name `buffer_area_ha`; type `Decimal number (real)`; expression `$area` | |
| 11 | `OK`; menu `Layer` → `Toggle Editing` → `Save` | — | the column is saved |

**Check.** `buffer_area_ha` – `533.824` (we close and reopen the table: the column is still there). We click `map_narrow` with the `Identify Features` tool and open `(Derived)`: `Parts` – 2. The outline was one piece, but the narrow map has split into two. Somewhere the burn scar is only 240 m wide, and moving the edge in from both sides cut it through.

![Figure 2. The area checked (brown), the wide map, the EFFIS outline (blue line) and the narrow map (red) on the image; on the right, the Identify Results window for the narrow map: area 534 ha, Parts – 2.](../../images/ch05-01-three-outlines.jpg)

*Figure 2. The area checked and the two imaginary maps around the EFFIS outline. Screenshot by the author, QGIS. Outline © European Union, EFFIS; background: contains modified Copernicus Sentinel data (2026).*

### Step 5. Two error matrices

**Why.** To put the areas into matrices and calculate the three measures for each map. We calculate on the calculator: it matters to see where each number comes from.

**Data** (to two decimal places): area checked 2,165.23 ha; burnt 700.18 ha; not burnt 1,465.05 ha; wide map 872.09 ha; narrow map 533.82 ha.

**The wide map** covers the whole outline. The excess is the strip outside: 872.09 − 700.18 = 171.91 ha. Correctly called unburnt: 1,465.05 − 171.91 = 1,293.14 ha.

| wide, ha | really burnt | really not burnt | total |
|---|---|---|---|
| **map: burnt** | 700.18 | 171.91 | 872.09 |
| **map: not burnt** | 0 | 1,293.14 | 1,293.14 |
| **total** | 700.18 | 1,465.05 | 2,165.23 |

- user's accuracy = 700.18 / 872.09 = 80.3%;
- producer's accuracy = 700.18 / 700.18 = 100%;
- overall accuracy = (700.18 + 1,293.14) / 2,165.23 = 92.1%.

**The narrow map** lies entirely inside the outline; it has no excess. Missed: 700.18 − 533.82 = 166.36 ha.

| narrow, ha | really burnt | really not burnt | total |
|---|---|---|---|
| **map: burnt** | 533.82 | 0 | 533.82 |
| **map: not burnt** | 166.36 | 1,465.05 | 1,631.41 |
| **total** | 700.18 | 1,465.05 | 2,165.23 |

- user's accuracy = 533.82 / 533.82 = 100%;
- producer's accuracy = 533.82 / 700.18 = 76.2%;
- overall accuracy = (533.82 + 1,465.05) / 2,165.23 = 92.3%.

**Check.** In each matrix the "total" row and the "total" column add up to the area checked: 872.09 + 1,293.14 = 2,165.23 and 533.82 + 1,631.41 = 2,165.23.

### Step 6. A map that sees nothing

**Why.** To take the reasoning to its limit. What will overall accuracy say about a map with no burn scar on it at all? There is no need to build it.

If the map says "not burnt" everywhere, the whole unburnt part is correct and the whole burn scar is wrong:

- overall accuracy = 1,465.05 / 2,165.23 = 67.7%;
- producer's accuracy = 0 / 700.18 = 0%;
- user's accuracy cannot be calculated: the map did not call a single place burnt.

**Check.** The overall accuracy of the empty map equals the share of unburnt ground from the second step, 67.7%.

### Step 7. We write it down

At the end of `bustantigo/log.txt`:

```
## How a map is checked — <today's date>
- area checked (validation protocol, section 1): EFFIS 294223 + 1 km = work/check_area_1km.gpkg, ... ha (ellipsoid WGS 84)
- burnt by EFFIS outline ... ha (...%), unburnt ... ha (...%)
- thought experiment (EFFIS outline taken as truth, edge moved by 120 m = 6 pixels):
  wide map ... ha: user's ...%, producer's 100%, overall ...%
  narrow map ... ha: user's 100%, producer's ...%, overall ...%
  empty map: overall ...%, producer's 0%
- criterion: burnt class user's >= 85% and producer's >= 85%; overall accuracy reported, not used for the decision
- written before any burn map, sample or label
```

In place of `...` we write our own numbers. The layers `map_wide` and `map_narrow` are temporary: when we close QGIS, it will warn that they will be lost. We no longer need them. The layer `check_area_1km` is in a file and will stay.

## What we got and what it means

| map | user's accuracy | producer's accuracy | overall accuracy |
|---|---|---|---|
| wide, +120 m | 80.3% | 100% | 92.1% |
| narrow, −120 m | 100% | 76.2% | 92.3% |
| empty | — | 0% | 67.7% |

The two maps go wrong in opposite directions, yet their overall accuracy is almost the same: 92.1% and 92.3%. By the old rule, "overall accuracy of at least 85%", both would pass. By ours, neither does: the wide map has a user's accuracy of 80.3%, the narrow one a producer's accuracy of 76.2%.

And overall accuracy does not tell us what kind of error a map has. For the fire calendar that is the main question: the wide map gives places fires they never had, the narrow one hides burnt ground among unburnt.

The empty map scored 67.7% without drawing anything. Overall accuracy feeds on the unburnt ground around the burn scar.

**For the study.** We have the area checked and a criterion written down before the map. The next step is to throw random points into this area and find out the truth at each of them.

**The limit of the result.** This is a thought experiment. We took the EFFIS outline as the truth only for today. These numbers say nothing about the real accuracy of the method.

## Three questions

1. Why does the wide map have a producer's accuracy of 100%, even though it is a bad map?

   :::{dropdown} Answer
   It covered the whole real burn scar; nothing was missed. Its error is the other kind, false burn, and that is what user's accuracy shows.
   :::

2. What happens to the overall accuracy of the empty map if the area checked is widened from 1 km to 5 km?

   :::{dropdown} Answer
   It goes up. There will be much more unburnt ground, while the burn scar stays the same. The map does not get any better.
   :::

3. Why must the criterion be written down before the map, and not after?

   :::{dropdown} Answer
   Afterwards it is easy to pick a rule under which the map we got looks good. A rule written in advance cannot be picked that way.
   :::

## Why we can trust it

- **The data.** The outline is the EFFIS record 294223, the same one we measured before. Its area on the ellipsoid matched the earlier value: 700.18 ha.
- **Checks along the way.** The totals in both matrices added up to the area checked. The overall accuracy of the empty map matched the share of unburnt ground.
- **What has not been checked.** How close the EFFIS outline itself is to the real burn scar. The check by points will show that.

## Worth knowing

The number 85% is almost forty years older than the Sentinel satellites. In 1976 the US Geological Survey published a land classification system for remote sensor data. The first of its conditions is an interpretation accuracy of at least 85%, the second roughly equal accuracy for the different categories [4]. At the time this meant images from aircraft and the first Landsat satellites. The number stuck and still serves as a threshold in many studies, although the second half of the rule is remembered less often.

## New terms

| Term | What it is |
|---|---|
| reference data | places where the truth is known from a more reliable source than the map |
| error matrix | a table of "what the map says" against "what is really there" |
| overall accuracy | the share of correct places in the whole area |
| user's accuracy | the share of truth in what the map called a class |
| producer's accuracy | the share of a class that the map found |
| buffer | a strip of a given width around a feature; with a minus sign, inwards |

## Possible mistakes

- **`Buffer` produced a huge polygon covering half the map.** `Distance` is not in `meters` but in degrees: a layer in degrees was chosen. You need `effis_294223` in UTM.
- **The narrow map came out larger than the outline.** The minus sign before `120` was forgotten.
- **The field calculator says the field already exists.** The field name `area_ha` clashed with `AREA_HA`. Call it `buffer_area_ha`.

## Exercise

Build the same two maps with an edge error of 60 m instead of 120 m, that is, three pixels. For each, calculate user's accuracy, producer's accuracy and overall accuracy. Do they pass our criterion?

:::{dropdown} Answer
The wide map is 791.01 ha, user's accuracy 700.18 / 791.01 = 88.5%, overall 95.8%. The narrow map is 609.40 ha, producer's accuracy 609.40 / 700.18 = 87.0%, overall 95.8%. Both pass, but only just. The criterion tolerates an edge error of about three pixels, and does not tolerate one of six.
:::

## What we can do now

- Build a strip around a feature and inside it with the `Buffer` tool.
- Put together an error matrix from areas.
- Calculate user's accuracy, producer's accuracy and overall accuracy.
- Explain why overall accuracy is not good enough as the only criterion.

## What we saved

- `work/check_area_1km.gpkg` – the area checked.
- An entry in `log.txt` with the numbers of the thought experiment and the criterion.

## Sources

Background reading: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Buffer; Vector overlay → Difference; Working with the Attribute Table → Field Calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> – accessed 20 December 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Open manuscript: <https://nottingham-repository.worktribe.com/output/728216>
2. Project repository: study plan, `research/analysis-plan.md`.
3. Project repository: burn scar map validation protocol, `research/validation-protocol.md`.
4. Anderson J. R. et al. 1976. A Land Use and Land Cover Classification System for Use with Remote Sensor Data. U.S. Geological Survey Professional Paper 964. <https://pubs.usgs.gov/pp/0964/report.pdf> (accessed 18 December 2026)
