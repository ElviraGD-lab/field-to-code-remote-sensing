# Decisions

Why the project is designed the way it is. Each entry states what was decided and why. New entries are added at the top with their date. Findings marked *screening* are not results.

## 31 December 2026 — a check added to the burn-map check: the unclear units counted as unburnt

The validation protocol leaves the six unclear units out of the accuracies and counts the burnt area twice. Both maps call all six units burnt, so the accuracies alone do not show what happens if these units did not burn. Added after the comparison; not in the protocol and not a criterion: with the six units counted as unburnt, user's accuracy of the burnt class is 0.9494 (standard error 0.0186, the same stratified ratio estimator) for both maps, and producer's accuracy stays 1.0. The 85% criterion is met either way, and the choice of 25 December 2026 does not change (`results/burn_map_check_2026.csv`).

## 30 December 2026, night — the control is all unburnt land of the same slope class

Counted before any vegetation was read on burnt land: by the rule of 27 December there are 29 unburnt patches (297.2 ha of 1,175.8 ha); east-facing slopes above 15° have none, and 52 of the 209 burnt patches lie there. A control that is missing for a quarter of the burnt patches is not a control. From now on a burnt patch is compared with all unburnt land of its class of aspect and slope (13 classes, 47 to 166 ha each); the 29 patches are shown next to it. The price is stated: the control has no spread of its own, so an interval describes the burnt patches only (analysis plan, *Changes*, 30 December, night).

## 30 December 2026 — the fire calendar of the slope, and a prediction written before the shrub is read on burnt land

**Described, not tested** (`results/fire_calendar_*.csv`; land of the study, 5,670.9 ha; ESFire30 1985–2025 and the 2026 burn map). There was a fire somewhere on the land in 41 of 42 years; 9,241.7 ha burnt in total, 220 ha a year on average and 353 ha a year in 2015–2026; nine years with at least 400 ha hold 66.6% of that area, 2017 alone 1,597.2 ha. Of the 4,495.1 ha of burnt land, 76.0% last burnt in 2017 or later. On the 2,877.8 ha that burnt twice or more, the interval between the last fire and the one before it has a median of 13 years by area; the most frequent interval is 9 years (412.3 ha, of which 366.0 ha are the fires of 2017 and 2026); 21.0% of that land burnt again within 8 years. Of 45 EFFIS outlines of 2017–2024 that touch the square, 34 fall in January–April (89% of the area of the outlines) and none in June–September.

**What these numbers are not.** ESFire30 is incomplete (73.5% of the EFFIS area of the same year in the check), so the areas per year are lower bounds and true intervals are not longer than ours; part of the rise after 2015 may come from better data for recent years. One interval per place is counted. The interval bounds the recovery time of the fuel from above and does not measure it. The months are known for 2017–2024 only and say when the land burns, not who lights it.

**Prediction, written before any shrub share is read on burnt land** (exploratory; it does not replace expectation E2 or the criteria of section 8.6 of the plan). If fuel returns in about 9–13 years, the land that last burnt in 2017 (1,079.8 ha) should hold more shrub at the third laser survey (7 years after the fire) than at the second (3–4 years after), by more than the unburnt land changed between the same surveys; a difference below the limit of detectable change (6.5 percentage points) is reported as not detected.

**Flight days of the third laser coverage** (`results/third_coverage_flight_days.csv`). The points were flown on three days: 22 July 2024, 26 August 2024 and 3 August 2025 (6.3% of the points, added to those of 22 July 2024 in 16 sheets). Years since fire at the third survey are counted to the summer of 2024. ESFire30 holds no fire of 2025 on the land of the study, so the fire history is the same on both dates of the strip; what the strip adds is one more year of growth in part of its points. The strip is reported as a limit, and the cells of the 16 sheets can be set apart in a sensitivity check.

## 28 December 2026, evening — the limit of detectable change and the choice of PlanetScope images

**Limit of detectable change: 6.5 percentage points of shrub share** between the second laser coverage and the third thinned to 1 point/m², measured on all unburnt land of the study area (1,175.8 ha): 18.9% against 25.4%. The first coverage gives 8.1% and is left out of comparisons between dates. The limit holds growth over about three and a half years, clearing by people and what thinning did not remove of the difference between the surveys; these are not separated. Seen on the orthophotos of 2020 and of the 2024 flight: the largest unburnt piece (274.4 ha) is a ridge with wind turbines and short grass on both dates; on the neighbouring unburnt piece, near 685450, 4800650, vegetation was cleared by machine between the two dates. The main answer on shrub will rest on burnt against unburnt patches within one survey; before–after between surveys is read only above the limit.

**PlanetScope images are chosen by a rule written before the search** (analysis plan, *Changes*, 28 December, evening): one day per window, whole square covered, clear over the square by eye, closest to 15 May or 31 August. The same 4-band surface reflectance product for every date, so that images of different satellites of 2021–2026 are handled alike. The image files stay outside this repository (licence of the Education and Research programme); figures, thresholds, tables and statistics are published.

## 28 December 2026 — third laser survey: how the vegetation class is computed from the points

The method was worked out on one sheet (688-4802, the centre of the 2026 burn, flown on 22 July 2024) before any other sheet was read.

- **Height of every point above the ground, then counts per cell.** The tool that writes a raster from a point cloud in QGIS 4.4 interpolates (inverse distance) and does not write the highest point, and its grid starts at the data. So the height above ground is computed for every point (triangulation of the ground points), and for each 2.5 m cell three counts are taken: vegetation points (classes 3–5), those at 0.5 m or more, those at 5 m or more. "The highest vegetation point is at least 0.5 m" is the same statement as "at least one vegetation point is at 0.5 m or more", so the classes of the plan follow from the counts without a raster of the maximum. The counts are written through a virtual point cloud with a stated origin, which puts them exactly on the analysis grid.
- **Thinning: every fifth point, before the height above ground.** The sheet has 5.3 points/m²; every fifth point leaves 1.07 points/m², the density of the second survey. Ground and vegetation are both thinned, as a survey of that density would see them.
- **What density alone does (one sheet, same flight, same day):** with all points, shrub (0.5 m to below 5 m) covers 21.8% of the sheet and 8.1% of the cells have no vegetation point; with every fifth point, 12.0% and 25.1%. This measures directly what the entry of 27 December (evening) assumed: a sparser survey finds less low vegetation. It is a check of the method, not an answer.
- **Limits.** NPC01 is an automatic, provisional classification. Points closer than 15 cm to the ground are not vegetation in it, so "no vegetation point" means "nothing above 15 cm". The class limits of IGN (1 m and 3 m) are not used; only "vegetation" (classes 3–5) is taken from the classification.

**Thinning is not repeatable point for point (28 December).** The thinning tool of QGIS works in several threads, and the order in which the points reach it changes from run to run. The share of each class can therefore differ by tenths of a percent between two runs. This is far below the limit of detectable change and does not affect the answers. For the whole area the published sheets are thinned first, read from the folder; the coordinate reference system is written and the height above ground is computed afterwards.

**Where the limit of detectable change is measured.** On all unburnt land of the study area (1,175.8 ha), because it cannot all be inspected on orthophotos; the largest unburnt piece is inspected on the orthophotos of 2020 and 2024 and the changes seen are reported. Decided before the difference is computed.

## 27 December 2026, evening — the first laser survey is not compared directly with the second

The two published height rasters were checked on the whole land of the study before any share per patch was read (`data-register.md`, *Vegetation height*). The first survey (2012, 0.5 points/m²) has a value on 7.7% of the land, the second (2020–21, 1 point/m²) on 60.8%. On the map the values of 2012 lie almost only on forest outside the study land, and the open land, inside and around the 2026 burn, is nearly empty; in 2020–21 the same open land is covered with values.

- **This difference is not read as growth.** Land that burns this often does not go from 8% to 61% in nine years; a survey with half a point per square metre misses low shrub more often than one with one point. How much of the difference is the instrument is not known yet.
- **The answer to Q2 rests on the surveys of 2020–21 and 2024–26** and on places with different years since fire inside one survey, where the instrument is the same everywhere. The third survey is thinned to the density of the second, as planned.
- **The survey of 2012 enters a before–after comparison only if it passes the check on unburnt land that did not change on the orthophotos** (limit of detectable change). If it does not pass, this is reported with the numbers.
- The questions, the expectations, the classes of height and the criteria do not change (`analysis-plan.md`, *Changes* of 27 December 2026, evening).

## 27 December 2026, afternoon — five points fixed before the vegetation is measured

The published lessons and the plan were read once more from the first page before the vegetation stage. Five points were open in the plan and could be decided either way after seeing the numbers, so they are fixed now (`analysis-plan.md`, *Changes* of 27 December 2026, afternoon).

- **Unburnt patches** follow the rule of the burnt ones: connected, one class of aspect and slope, at least 5 ha. Without it the control has no number of patches and no interval.
- **Each laser survey is read against the fire history of its own date.** The height of 2012 cannot know the fires of 2017 and 2026; years since fire are counted to the flight, not to today.
- **NDVI thresholds are set scene by scene** on the same reference areas: one threshold for all scenes would mix the difference between scenes with the difference between grass and bare ground.
- **Low green cover is not called pasture in the first years after a fire**: young shrub is low and green too. Q3 is read at 6 years and more, as planned.
- **The land in pieces below 5 ha (1,789.2 ha) is shown next to every answer** as a description. It is two fifths of the burnt land, and a reader must see whether the answers hold there.

Nothing had been computed for the vegetation when this was written.

## 27 December 2026, morning — the patch inventory and the order of features

The tables promised in the entry below are `results/fire_history_by_n_fires.csv`, `results/fire_history_2026_burn.csv`, `results/study_area_patches.csv` (the inventory of the 209 patches: fire years, number of fires, last year, area, centroid) and `results/study_area_summary.csv`. Computed on the layer `esfire30_search.gpkg` made in the book, they give every number of the two book pages (52,092 pieces after the overlay; 17,077 places; 4,884 connected pieces; 209 patches; 64, 70 and 75 by stratum).

**The order of features changes the slivers.** Built again from the ESFire30 files, the same steps give the same 2,669 polygons with identical areas but in a different order, and the self-overlay cuts the almost coinciding borders differently: 52,480 pieces and 17,144 places instead of 52,092 and 17,077; areas by number of fires within 33 ha; 4,914 connected pieces and 210 patches (64, 71, 75) instead of 4,884 and 209 (64, 70, 75); burnt land of the study 4,495.4 ha instead of 4,495.1 ha; patch areas by stratum unchanged to 0.1 ha. The rule is met with the same margin either way, so the study area does not change. The book keeps the numbers of the reader's own layer and says under "possible mistakes" that these counts can differ slightly; the patch inventory is the one from the book layer. No change to the plan or the protocol.

## 27 December 2026 — study area: the 10 km square

Applies section 6 and the entry below. Centre of the square 688469.0, 4801951.5 (EPSG:32629); square 683469–693469, 4796951–4806951.

**Land.** Square 10,000.0 ha; inside Allande and Tineo 7,680.7 ha; natural non-forest land (MFE25 `Desarbolado`) 5,736.9 ha; from 400 to 1,200 m: 5,670.9 ha, the land of the study. Burnt at least once since 1985: 4,495.1 ha; not burnt: 1,175.8 ha.

**Patches.** 4,884 connected pieces with one set of fire years; 209 patches of at least 5 ha (2,705.9 ha); 4,675 pieces below 5 ha (1,789.2 ha), left out of patch counts and answers. Patches by number of fires: 1 fire 64 (1,119.4 ha); 2 fires 70 (938.3 ha); 3 or more 75 (648.1 ha; 3: 56, 4: 15, 5: 4).

**Decision.** Every burnt stratum has at least 8 patches in the 10 km square, so the study area is the 10 km square (rule 3); strata are not merged (rule 4), and Q4 is answered as a trend over 1, 2 and 3 or more fires. Files of the book: `patches_10km.gpkg`, `small_pieces_10km.gpkg`, `land_10km.gpkg`. The patch inventory in `results/` is added before the page is published.

## 26 December 2026, evening — how the study-area rule is applied

Applies `analysis-plan.md`, section 6, and its *Changes* of 26 December 2026, afternoon. Fixed before the study area is recorded.

**Centre of the square:** the centroid of the 2026 burn patch of at least 5 ha (RBR map), in EPSG:32629. **Square:** sides parallel to the axes of EPSG:32629, first 10 km × 10 km; it is cut to the concejos of Allande and Tineo (search area).

**Elevation 400–1,200 m:** MDT02 (second coverage) averaged to cells of 10 m in EPSG:32629; cells with a mean of 400 to 1,200 m are kept. A 10 m cell is 0.002 of the smallest patch (5 ha), so the averaging moves the edge of the land by at most one cell.

**Patches:** natural non-forest land of the square (MFE25, `UsoMFE` = `Desarbolado`, inside the elevation band) is overlaid with the fire history of every place (`fire_years`, 1985–2026); pieces with the same `fire_years` that share a boundary are one patch; patches of at least 5 ha are counted by number of fires (1, 2, 3 or more). Pieces below 5 ha are counted and their area reported.

## 26 December 2026, afternoon — natural non-forest land and the smallest patch

Decided before the fire history is counted per place. Details in `analysis-plan.md`, *Changes*, 26 December 2026, afternoon.

**Natural non-forest land** is MFE25 with `UsoMFE` = `Desarbolado` (shrub, heath, natural grassland, wetland, rock, scree, bare ground, treeless burnt land); meadows and crops (`UsoMFE` = `Cultivos`) are not included. The values of `UsoMFE` were read from the data dictionary and the attribute table of the whole of Asturias, not from the study area.

**Smallest patch: 5 ha**, the smallest polygon of ESFire30. The overlay of fire polygons drawn on different pixel grids leaves slivers with their own set of fire years; counted as patches they would meet the rule of 8 patches per stratum with noise. Pieces below 5 ha are left out of patch counts and answers; their number and area are reported.

## 26 December 2026 — fire history: ESFire30 checked on Allande and Tineo; the 2026 fire in the history

Applies `analysis-plan.md`, 8.2, step 2, and its *Changes* entry of the same date. Numbers: `results/esfire30_check_allande_tineo.csv`.

**ESFire30 on the search area.** 2669 polygons of 1985–2025 touch Allande and Tineo. The yearly files differ (1985–2023 in EPSG:25830 with `area_ha`; 2024 and 2025 in EPSG:4326 with `area_ha1` and `value1`); their area fields are not used.

**Against EFFIS, 2016–2025.** 210 EFFIS outlines clipped to the two concejos, 18,362.0 ha (EFFIS has no outline there in 2016). ESFire30 polygons of the same year cover 13,503.3 ha, a share of 0.735. 59 outlines have no ESFire30 polygon of the same year; together 402.2 ha (2.2% of the EFFIS area); 24 of them have at least 5 ha inside the concejos. The uncovered 26.5% is of the same order as the omission of 24% that the authors report for Galicia; part of it is unburnt land inside EFFIS outlines.

**Against VIIRS, 2012–2025.** Of 2922 VIIRS points in the two concejos, 29 lie farther than 375 m from any ESFire30 polygon of any year; 25 of them are vegetation fires up to 2025, 14 of these on 30 and 31 March 2023.

**On images** (Sentinel-2 L2A). The largest ESFire30 polygon of 2016 (282 ha, no EFFIS record that year): burnt between 23 October 2015 and 30 April 2016 — ESFire30 right. EFFIS outline 48938 (22 April 2021, 33 ha): burnt between 14 and 24 April 2021, no ESFire30 polygon of 2021 — an omission of ESFire30. EFFIS outline 16377 (25 February 2019): no change inside the outline between 24 February and 11 March 2019, fresh burns beside it, one of them an ESFire30 polygon of 2019 — the EFFIS outline is off the burnt ground.

**Decision.** The history is ESFire30 as published, one source for all years; nothing is redrawn, no EFFIS outline is added. The number of fires of a place is reported as a lower bound. Missed fires put places with more fires into groups with fewer, which can only shrink a difference between groups, not create one. The 2026 fire enters the history as described in *Changes*, 26 December 2026.

## 25 December 2026, night — result of the check of the 2026 burn maps

Applies the entry below, written before the comparison. Counts, accuracies and areas: `results/burn_map_check_2026.csv`.

**Agreement.** The dNBR and RBR maps give the same answer at all 225 sample units, so their accuracies are equal. Unclear units: 6, left out of the accuracies. User's accuracy of the burnt class 0.985 (standard error 0.007), producer's accuracy 1.000, overall accuracy 0.995 (0.002), stratified ratio estimators. The only errors are 4 edge units mapped burnt and labelled unburnt.

**Map kept.** Both maps pass the 85% criterion. The lower accuracy is the same for both, so by the rule of the entry below RBR is kept.

**Burnt area.** From the labels: 694.9 ha (95% interval 664.5–725.2) with unclear units counted as burnt, 668.9 ha (631.5–706.3) with unclear units counted as unburnt; with the rounded steps of the book page the values are 694.8 ha (664.5–725.1) and 668.8 ha (631.4–706.2). Mapped inside the check area (54,141 pixels): dNBR 705.28 ha, RBR 707.88 ha. EFFIS gives 700 ha.

**What this answers.** Q1: the change of NBR between two Sentinel-2 images a week apart maps this burn with almost no missed and little extra burn. It is agreement with labels read on the same images, not with the ground (`validation-protocol.md`, limits).

## 25 December 2026 — how the two burn maps are compared with the labels

Written before either map is compared with the reference labels. No change to the plan or the protocol: this fixes, before the comparison, three points that `analysis-plan.md` 8.1 and `validation-protocol.md` 6 leave open.

**Which accuracy picks the map.** Section 8.1 keeps "the map with the higher accuracy of the burnt class". The pass criterion asks for both the user's and the producer's accuracy of the burnt class to reach 85%, so the accuracy that decides is the lower of the two for each map. If the two maps differ by less than the larger of their two standard errors, RBR is kept.

**Unclear units.** Units labelled unclear are left out of the error matrix and the accuracies, and their number is reported. The burnt area is computed twice, as the protocol says: unclear counted as burnt and as unburnt.

**Burnt area.** The strata are not the map classes, so with the estimators of Stehman (2014) the burnt area is estimated from the reference labels in each stratum, weighted by the stratum areas; it is the same for both maps. The area mapped by each map in the area checked is reported next to it. The finite population correction is ignored: in every stratum the sample is less than 0.5% of the pixels.

## 24 December 2026 — thresholds of the 2026 burn maps (dNBR 0.06, RBR 0.04)

Written before either map is compared with the reference labels; the labels were not opened. No change to the plan or the protocol: this applies section 8.1 and its *Changes* entry of 23 December 2026 (threshold chosen only from the calibration areas, method and value committed before the comparison).

**Calibration areas.** Unburnt land: the outside stratum without the 225 sample units (34,299 pixels of 20 m). Core of the burn: the inside stratum without the 225 sample units (15,145 pixels). dNBR mean ± standard deviation: −0.0526 ± 0.0656 and 0.6243 ± 0.2100; RBR: −0.0429 ± 0.0545 and 0.4486 ± 0.1414.

**Rule.** For each index, the threshold with the smallest sum of two shares on the calibration areas: the share of core pixels below the threshold (missed burn) plus the share of unburnt pixels at or above it (extra burn). Candidates in steps of 0.01 (index × 100, decimals dropped, zonal histogram per area); equal sums go to the lower threshold. Shares, not pixel counts, so that both areas weigh the same although the unburnt area is 2.3 times larger. Other ways were considered and not taken: the dNBR table of Key and Benson (2006), whose unburnt class ends at +0.099 and which has no RBR values; the unburnt mean plus two standard deviations, which ignores the burn; the midpoint of the two means, which ignores that the burn spreads three times more.

**Result.** dNBR: threshold 0.06; missed burn 0.0287 (435 pixels), extra burn 0.0039 (134 pixels), sum 0.0326; at 0.10 the sum is 0.0399. RBR: threshold 0.04; missed burn 0.0256 (387 pixels), extra burn 0.0034 (117 pixels), sum 0.0290. The dNBR threshold lies inside the unburnt class of Key and Benson; with seven days between the images, the noise over unburnt land is small. Maps: burnt = dNBR ≥ 0.06, burnt = RBR ≥ 0.04. Check on the maps by zonal statistics: share of burnt pixels on unburnt land 0.0039 (dNBR) and 0.0034 (RBR), in the core 0.9713 and 0.9744, equal to the shares above.

**Limits.** The shares on the calibration areas compare thresholds; they are not the accuracy of the map. Unburnt islands inside the core count as missed burn, and change on unburnt land not caused by fire counts as extra burn. The accuracy of both maps, and which one is kept, follow from the reference labels by the rule of section 8.1. The thresholds hold for this pair of images only.

## 24 December 2026 — measure the slope instead of labelling it (plan version 3.0)

Decided before the fire history is counted per place and before any vegetation height, cover value or answer to Q2–Q4 is computed. Details are in `analysis-plan.md`, version 3.0, and its *Changes* entry of the same date.

**What.** The answers to Q2–Q4 rest on measurements of every place instead of cover read by eye on sample plots: vegetation height from the national airborne laser surveys of 2012, 2020–21 and 2024–26 for shrub (0.5 m to below 5 m), PlanetScope NDVI in spring and late summer for green grass and bare ground among low cells, and a fire history from 1985 taken from ESFire30, checked on the study area. Plots, plot labelling and the repeat labelling are dropped.

**Why.** A height measured by a laser and a reflectance measured by a satellite are repeatable numbers; a class read by eye by one interpreter is a judgement, checked only against itself. Measuring every cell also removes the sampling of plots. ESFire30 is one method for all years from 1985, published with its accuracy, so the history is longer than our own from 2000 and does not need its own sample.

**Laser surveys.** The second coverage (November 2020 – July 2021, 1 point/m²) and the third (May 2024 – February 2026, 5 points/m²) are the main pair; the third is thinned to the density of the second before they are compared, and their agreement on unburnt land without change is checked before any change is read. The first coverage (2012, 0.5 points/m²) is an earlier date. A 2025 report of the University of Oviedo and the Principado de Asturias found underestimation and discontinuities in the second coverage over Asturias for forest variables; the check on unburnt land above is how this project tests the comparability of its own dates.

**PlanetScope.** Access through the Education and Research programme was seen on 24 December 2026 (Scene downloads 3,000 km² per month, valid until 17 December 2028). It is used for NDVI (8.4), not to relabel the reference sample of the 2026 burn map: those labels were made on 20–22 December 2026 from Sentinel-2, the source set by `validation-protocol.md` (4) on the day labelling started, and they stay as they are.

## 23 December 2026 — scene classification checked; no pixel masked; NBR of both dates

Written after NBR of both dates was computed and before any burn map exists or meets the labels. No change to the plan or the protocol: this applies section 8.1 ("the scene classification (SCL) is checked against the images before it is used").

**Counts.** In the window of the 2026 pair (250 x 300 pixels of 20 m, 75,000 pixels), SCL classes on 3 April / 10 April 2026: 2 (topographic and cast shadow) 995 / 4,987; 4 (vegetation) 70,522 / 54,804; 5 (not vegetated) 3,483 / 14,267; 7 (unclassified) 0 / 942; classes 0, 1, 3, 6, 8, 9, 10 and 11 (no data, saturated, cloud shadow, water, clouds, cirrus, snow) 0 / 0. There are no clouds, cloud shadows, water or snow on either date.

**SCL calls the burn shadow.** Mean B8A reflectance of the pixels in each class of 10 April, on 3 April / 10 April: shadow 0.2942 / 0.1306; not vegetated 0.2527 / 0.1365; unclassified 0.2251 / 0.0539; vegetation 0.2637 / 0.2902. The pixels called shadow on 10 April were brighter than vegetation on 3 April and lost more than half of their B8A in seven days, with the same acquisition time (11:21 UTC) and almost the same sun. A shadow is dark on both dates; these pixels are the burn. The shadow of 3 April is not darker than vegetation either (mean B8A 0.2741 against 0.2640).

**Decision.** Masked: SCL classes 0, 1, 3, 6, 8, 9, 10, 11, which make NBR meaningless; the mask is empty on both dates. Not masked: classes 2, 5 and 7, which on this pair cover the burn. NBR = (B8A - B12) / (B8A + B12) is computed in all 75,000 pixels of both dates and stored in the working product (`NBR_pre`, `NBR_post`). Check at the burn pixel 688550, 4802050 (EPSG:32629): NBR 0.3301 on 3 April and -0.4350 on 10 April, computed by hand from the four reflectances. Which pixels of the burn are shadowed in reality, and whether SCL missed real shadows, is judged by the noise of the index change over unburnt land.

## 22 December 2026 — record of the reference labelling

Written after the labels were committed (8b731ad, 41330ca) and before any burn index or map of 2026 is computed. No change to the plan or the protocol: these notes record how the labelling was done.

**Different days.** Round 1 ran from the evening of 20 December 2026 (after the entry of 22:22 below) to 00:58 on 21 December; round 2 from the evening of 21 December to about 00:15 on 22 December, after a night's sleep and about 20 hours later; the third look on 22 December before 00:29. "Different days" (`validation-protocol.md`, section 5) is met as two sessions separated by a night's sleep. In `results/reference_labels_2026-12-21.csv`, `round1_date` and `round2_date` give the day each round started.

**Agreement is one person against themselves.** The 99.6% (224 of 225) is intra-rater agreement, which measures consistency, not correctness, and is not comparable with agreement between different interpreters.

**Before the labels.** On 19 December 2026 the ratio B12/B8A — the two bands of NBR — was computed at three hand-picked pixels of the images of 3 and 10 April 2026. None of the three lies in a sample unit (the nearest unit centre is 113 m away). No index was computed over the area or at any sample unit, and the labels were made without looking at it.

**PNOA 2026.** On 22 December 2026 the PNOA status page lists an Asturias 2026 orthophoto row (0.20 m; expedited and rapid orthophotos: "cambio a no disponible"; Máxima Actualidad mosaic: not available). On 20 December it was not listed (entry below); no copy of the page of that day was kept. The source of the labels stays as recorded on the day labelling started.

**Column names.** In `results/reference_labels_2026-12-21.csv`, `unit_id` is `fid` of the labelling layer `ref_units`; `label_round1`, `note_round1`, `comment_round1` are `label_1`, `note_1`, `comment_1` (round 2 and final likewise); `pixel_centre_x`, `pixel_centre_y` are `x_px`, `y_px`; `order_1`, `order_2` are left out (recomputed from the seeds); `source`, `round1_date` and `round2_date` were added from `log.txt` (`validation-protocol.md`, section 5).

**Notes.** The labelling key in the book is clarified: a unit with exactly two of four dark pixels is burnt if the burnt part clearly covers more than half of it, unburnt if clearly half or less, unclear if it cannot be decided; an unclear unit carries the note that best describes it. This is the rule of the entry below, written out; no label changes.

## 20 December 2026, evening — source of the reference labels

Recorded before the first label (`validation-protocol.md`, sections 4 and 5).

**Source.** On 20 December 2026 the PNOA orthophoto of 2026 is not published (PNOA status page: the Asturias 2026 flight is marked "producción en espera"; the orthophoto table ends with 2023), and there is no access to PlanetScope. The best available source is item 3 of section 4: Sentinel-2 L2A 10 m bands of 3 and 10 April 2026, in true colour (TCI) and false colour (B8, B4, B3) with the same display limits on both dates. The images of 8 and 20 April are not used (clouds over part of the window). Every label is flagged as coming from the same sensor as the map; accuracy is reported as agreement with the same sensor, not as independent accuracy.

**Procedure.** Unit = the 20 m pixel of each sample point (2 × 2 pixels of 10 m). Burnt if more than half of the unit was burnt by this fire, read as three or four of the four 10 m pixels; exactly two of four that cannot be decided is *unclear*. The EFFIS outline and the strata are hidden during labelling. Round 1 on 20 December 2026 in random order (seed 20261220 + unit id); round 2 on a later day in another random order (seed 9100000 + 13 × unit id), round 1 hidden; disagreements looked at a third time. The labels are committed to `results/` before any burn index is computed.

## 20 December 2026 — corrections to the record of 19 December and to the plan

Made before any label of the reference sample, before any index or map of the 2026 fire and before the fire history. The same corrections are listed under *Changes* of 20 December 2026 in `analysis-plan.md` and `validation-protocol.md`.

**Order of the reference sample.** The sample was drawn on the evening of 19 December 2026 and recorded here after midnight, on 20 December 2026, not before the draw as section 3 of the validation protocol requires. All its parameters were fixed in advance by the protocol and the plan (strata, target standard error, at least 75 units per stratum, unit and grid), and the draw is reproduced exactly with seed 20260406 (225 of 225 units).

**What existed before the sample.** The entry of 19 December said "recorded before any burn index, map or label exists". Before it, the exploratory test of 18 December 2026 had computed NBR from Landsat scenes of 1999–2025 and a draft yearly map (`analysis-plan.md`, *Changes* of 18 December, evening). No index or map of the 2026 fire and no label existed, and none exists today.

**Assumed accuracy.** The sample-size formula takes the expected accuracy in each stratum. It was taken as the expected share of the dominant class of the stratum: the map is assumed to label each stratum with its dominant class, and 0.5 at the edge is the most cautious value. The size is n = (0.192 / 0.02)^2 = 92.2, rounded up to 93; the minimum of 75 units per stratum decides (225).

**Column names.** In `results/reference_sample_2026-12-19.csv` the columns `stratum`, `pixel_centre_x` and `pixel_centre_y` are the fields `layer`, `x_px` and `y_px` of the sample layer in the book.

**Plan corrected** (*Changes* of 20 December 2026): the recovery threshold of Q2 did change on 18 December (one point of nine instead of 10 percentage points); the threshold of the fire history is calibrated on EFFIS outlines of 2017 and 2022–2023, not on the 2026 burn, which is outside the mosaics; Q1 checks the detection principle and the 2026 step, and the history keeps its own accuracy sample, fixed and committed before its labelling; the percentages of the Plan anual are shares of 86 investigated fires. The reason for RBR in the entry of 4 December and vegetation height from PNOA-LiDAR in the entry of 6 December are superseded by *Changes* of 18 December (item 5, and item 4 of the evening entry).

## 19 December 2026 — sample for the check of the 2026 burn map

Recorded before any burn index, map or label exists (`validation-protocol.md`, section 3). *Corrected on 20 December 2026: see above.*

**Strata** from the EFFIS outline 294223 (QGIS 4.4, buffers of -60 m and +60 m, differences; areas on the WGS 84 ellipsoid): inside 609.40 ha (W = 0.281), edge 181.61 ha (W = 0.084), outside 1374.21 ha (W = 0.635); total 2165.22 ha = area checked (outline plus 1 km).

**Assumed shares of the dominant class** (only for the sample size): inside 0.95 burnt, edge 0.50, outside 0.98 unburnt; standard deviations 0.218, 0.500, 0.140. Target standard error of overall accuracy 0.02. Olofsson et al. (2014), eq. 13: n = (0.192 / 0.02)^2 = 93. The minimum of 75 units per stratum decides: **225 units, 75 per stratum**.

**Draw.** QGIS `Random points in polygons`, one run per stratum, 75 points, minimum distance 30 m (more than the 28.3 m diagonal of a 20 m pixel), random seed 20260406. No two units fall in the same 20 m pixel. Unit = the Sentinel-2 20 m pixel containing the point (grid origin x 686000, y 4798900, EPSG:32629). File: `results/reference_sample_2026-12-19.csv` (unit centres and stratum, no labels). The sample is not redrawn.

## 18 December 2026 — refinements before any computation

**Q1 stays the check of the method; its criterion is the burnt class.** The 2026 burn map checks that burnt land can be found on these slopes and how far the mapping errs; it is not a result. User's and producer's accuracy of the burnt class, each at least 85%, decide it, because overall accuracy is inflated by the unburnt land around any burn.

**Labels before maps.** The reference sample is labelled before any burn index is computed, as the validation protocol requires; the book follows this order.

**The fire history gets its own checks.** Every answer rests on how many times and when each place burnt. The Landsat record comes from four instruments brought together by the mosaic product; clear observations per period, the seam between mosaics and 2025–2026 scenes, and an independent accuracy sample per period are checked before the history is used.

**Mosaic grid.** The mosaics are on a geographic grid of about 20 m × 28 m here, not on 30 m squares; the rule that carries their values to plots is written here before any value is extracted.

All details: `analysis-plan.md`, *Changes* of 18 December 2026.

## 13 December 2026 — three additions before any computation

The plan gives a yes-or-no answer to whether fire leaves lasting grassland (Q3), but not how much grassland one fire gives. **Pasture-years per fire** is added as a secondary measure: the excess of grassland over unburnt land, summed over the first 9 years after a fire. It uses the same labels and links the study to the practical choice between burning and clearing; costs are not part of this study.

**The record is extended back to 1956.** The Principado de Asturias has published orthophotos of the whole region from 1956–57 and 1968–70 (0.5 m). Labelling the same plots on these dates shows what the slope was before the fire history starts and how woody cover changed where no fire is known: the strongest check on the alternative explanation that shrub spreads because grazing declined. It adds about 40% more plot-dates to the labelling (three dates to the seven PNOA dates) and stays descriptive. While writing the addition, a gap was found: fires of 2000–2005 had no orthophoto before them; the 2003 orthophoto (and SIGPAC, if its date fits) closes part of it.

**A slope chronicle** — the same windows on every date from 1956 to 2026, as a time-lapse — shows the change to readers who will not read tables. It is a figure, not an analysis.

All three are recorded under *Changes* in `analysis-plan.md` and repeated in the second registration.

## 11 December 2026 — two wording corrections in the plan

Two wording errors in `analysis-plan.md`: "twice" for 6 years against 4 years (it is one and a half times) and the third PNOA-LiDAR coverage given as 2022–2026 (it is 2022–2025). Both are corrected and recorded under *Changes* in the plan. Nothing in the method changes; the OSF registration of 7 December 2026 keeps the old wording.

## 9 December 2026 — a question for the discussion, outside this study

**Why fires in western Asturias grow large.** While reading the terrain under the 2026 burn, a hypothesis came up: fires in the west of Asturias grow large because the winds there are strong, and because the area is far from the centre, thinly populated and hard to reach, so the first crews arrive later. Official figures agree that the western forest districts have the largest fires: the largest mean fire size (Pola de Allande 37.9 ha) and the largest share of large fires (Principado de Asturias, Estrategia integral de prevención y lucha contra los incendios forestales 2026–2030, environmental study, annex 2). Other likely parts of the answer: continuous shrub with few fields or woods to break a fire; many fires on the same day (28 days with more than 100 fires since 1983, same source); the wind on the day of the fire rather than the mean wind (the fire seasons come with dry land winds from the north-east or the south: Plan anual de prevención, vigilancia y extinción 2025–2026). A state reinforcement brigade (BRIF-A and the winter BRIF-i) has its base in Tineo (MITECO).

**Not part of this study.** The registered plan does not change: the study asks what repeated fires do to the slope, not why fires start or grow. The hypothesis can be tested with the national fire statistics alone: each fire report records size, cause, wind speed and direction at the start, and the times of detection and of arrival of the first crews (EGIF fire report form, MITECO). It may serve the discussion or a separate study. When EGIF is checked for Allande and Tineo, the report of the fire of 6 April 2026 is read for wind and arrival times, if it is already published.

## 7 December 2026 — definitions added before registration (research plan, version 2.1)

The plan was read as a reviewer reads a registration: everything that decides how a result is computed must be fixed before the data are seen. Version 2 named classes of aspect and slope, mixed models and the handling of unusable plots without defining them. Version 2.1 defines them (aspect in four 90° classes and "flat" below 5°; slope below 15°, 15°–30°, above 30°; bootstrap of patches for every interval; the three mixed models with their effects; rules for plots not visible, plots that change land use and plots with clearing; no imputation; the list of exploratory analyses). The registration is made in two steps because OSF does not allow files to be added to a submitted registration: the plan now, the plot sample with the patch inventory as a linked second registration before labelling. No computation was made between versions 2 and 2.1.

## 6 December 2026 — design revised before any computation (research plan, version 2)

The plan was read as a referee, a remote-sensing engineer, a scientist and a regional environmental administrator would read it. The findings and the changes are listed in `analysis-plan.md` (*Changes*, 6 December). The main ones:

**The fire history must come from one method.** EFFIS holds 7 records for 2000–2015 and 48 for 2016–2026 in the 10 km square around the 2026 burn (*screening*, `results/screening_effis_study_square.csv`). Its detection changed (MODIS, then Sentinel-2 from 2018), so a fire count from EFFIS would mix fire with the year of mapping. The history is now built from Landsat for all years with one threshold and a 5 ha minimum; EFFIS and VIIRS only check it.

**The study area is set by the number of fire patches, not fixed in advance.** In the same square, land burnt three or more times (2026 included) covers about 122 ha (*screening*). With the fire patch as the unit of inference, that is too few patches. The area now grows by a written rule within Allande and Tineo; if a stratum stays below 8 patches, strata are merged and Q4 becomes a comparison.

**Confounding by place is addressed by design.** Every plot is compared with itself before and after each fire, against unburnt plots over the same dates (before–after with control), with terrain and access covariates.

**Labels by one interpreter are checked twice.** By a blind repeat of 15% of plot-years and by vegetation height from PNOA-LiDAR. The recovery threshold is tied to the measured labelling error.

**Q1 is a method check.** The 2026 burn map validates the mapping method used for the history; it is not presented as a finding.

**Superseded.** The shares of "last fire" inside the 2026 burn in the entry of 4 December (46%, 38%, 5%, 12%) and the list of EFFIS candidates below were screening from EFFIS outlines; the fire history now comes from section 8.2 of the plan.

## 4 December 2026 — design of the project

**Start from the problem.** The project starts from a problem of Asturias — fires set to renew pasture, and the fear that repeated fires leave bare, eroding slopes — and asks what actually grows back (`analysis-plan.md`, section 1). Methods are chosen for that question and by current good practice, nothing else.

**One slope, read through time.** The slope near Bustantigo (Allande and Tineo) burned on 6 April 2026 and, according to EFFIS, also in 2012, 2017 and 2022–2023. Within the 2026 burn, the last earlier fire was in 2017 on 46% of the area, in 2012 on 38%, in 2022–2023 on 5%, and 12% has no EFFIS record since 2000 (*screening*: EFFIS outlines only, 3 December 2026). The slope therefore holds places burnt 0 to 3 times, next to each other, under the same climate.

**Not the 2026 burn alone.** Inside the 2026 burn each class of "last fire" is one to five contiguous patches, so class differences would be confounded with place (*screening*, same date: mean aspect about 112° for the unburnt patches against 290–322° for the others). The study area is therefore a 10 km × 10 km square with other burns and unburnt land of the same kind, and the fire patch is the unit of inference.

**Two eyes.** Answers rest on orthophoto interpretation at random points, because shrub, grass and bare ground are seen directly at 25–50 cm. The IGN historical PNOA service returns imagery over the burn for 2006, 2009, 2011, 2014, 2017, 2020 and 2023, for SIGPAC (1997–2003) and the 1956–57 flight (checked 3 December 2026); the 2026 flight is pending. Satellites give the area and the years between flights: Sentinel-2 from 2017, and Landsat bi-monthly mosaics from 1997 to 2024 (30 m surface reflectance with a clear-sky mask, available in the Copernicus Data Space Ecosystem). Only clear-sky Landsat values are used, because about 40% of the mosaic values are filled by computation.

**Burn map of 2026: two indices, not a classifier zoo.** The standard for burn mapping is a burn index with a threshold, checked against reference data. We compare dNBR and RBR and keep the better; RBR is designed for places with little pre-fire vegetation, which is the case of reburns. Unsupervised k-means is used only to explore which cover groups the slope shows.

**Fire history beyond EFFIS.** EFFIS maps fires from MODIS and may miss small pasture burns. Our own outlines replace EFFIS for 2012 (Landsat), 2017 and 2022–2023 (Sentinel-2), and VIIRS active-fire points from 2012 are used to look for fires that EFFIS does not record. EFFIS records whose bounding boxes intersect the 2026 burn: 248890 (9 August 2005), 8736 (30 March 2012), 10242 (20 April 2017), 11461 (15 October 2017), 45519 (18 November 2020), 48042 and 48043 (24 March 2021), 48685 (3 April 2021), 201504 (2 January 2022), 201501 (7 May 2022), 214237 (29 March 2023) — candidates, checked against the outlines in the work.

**No field campaign.** Cover over two decades cannot be measured in the field today; it is read on the orthophotos. A field visit months after the fire would not measure burn severity either.

**Tools by step.** Image processing in SNAP 14 (made for Sentinel-2 products: one grid for bands of three resolutions, two dates in one product, spectra, indices, masks, k-means, random forest); vectors, terrain, fire history, orthophoto interpretation, sample and areas in QGIS 4.4 (its built-in k-means works on vector points only); search and time series in Copernicus Browser. The same work in code is planned for a later book of the series.

**Formats.** BEAM-DIMAP only while processing in SNAP; every result in GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage.

**Publication.** If there is a result, it is submitted to a peer-reviewed journal; the journal is chosen by the result.
