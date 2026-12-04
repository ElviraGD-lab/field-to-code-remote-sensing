# Analysis plan (written before any burn-area or time-series computation)

Version 1, 19 November 2026; last change 3 December 2026 (see *Changes*: research question redefined). Image selection criteria were recorded on 10 November 2026 (`image-selection-criteria.md`). Any later change is listed under *Changes* with its date and reason, and results are reported under both the original and the changed plan.

> From 3 December 2026 the questions, methods and checks of the project are those of the entry of 3 December 2026 under *Changes*. Q1 and its validation protocol are kept from the entry of 1 December 2026. The sections from *Questions* to *Limits stated in advance* are kept below as they stood on 30 November 2026, for the record.

## Questions

**Q1.** What area of vegetation burned in the fire of 6 April 2026 at Bustantigo (Allande, Asturias), measured on the first clear Sentinel-2 image after the fire, with a 95% confidence interval, and how much does this area depend on slope illumination?

**Q2.** How does the spectral trace of fires of February–April 2026 in the mountain heathlands of Asturias change from the first clear post-fire image until November 2026, and what part of that change is explained by the seasonal change of slope illumination rather than by vegetation regrowth?

**Q3 (added 23 November 2026, before any computation).** How much does the Sen2Cor terrain correction change surface reflectance and burn indices on these mountain slopes, how does the change depend on slope illumination (cos i), and is there over-correction on poorly lit slopes?

## Fires

All EFFIS burnt areas in Asturias with a start date between 1 February and 30 April 2026 and an area of at least 200 ha (EFFIS burnt areas API, retrieved 19 November 2026): 7 fires — Allande (Bustantigo, 700 ha, main fire), Salas (437 ha), Cangas del Narcea (341 ha), Onís (250 ha), Peñamellera Alta (229 ha), Belmonte de Miranda (219 ha), Cabrales (201 ha). A fire without at least four clear post-fire observations is reported but not analysed, with the reason.

## Data

- Sentinel-2 L2A products (full SAFE, Copernicus Data Space Ecosystem); product names recorded for every image.
- Q1 pair: 3 April 2026 (S2B) and 10 April 2026 (S2A), relative orbit R037, tile 29TPJ (the only tile that contains the whole burn), processing baseline 05.12. 8 April 2026 kept as an alternative (two small clouds in the area of interest).
- Sentinel-2 L1C products of the same acquisitions (3 and 10 April 2026), for the processing-level check (Q1) and for Q3.
- Q2 series: all clear observations February–November 2026 over each fire, and anniversary observations (same day of year ± 5 days) in 2024 and 2025 from the same relative orbit.
- Terrain: PNOA MDT05 (CNIG), resampled to 20 m.
- Reference: field points (planned for the first clear day between 5 and 12 December 2026), Sentinel-2 10 m visual interpretation, PNOA orthophoto 2026 if available.
- Cloud screening: visual (Q1); CloudScore+ in Google Earth Engine (Q2). The L2A scene classification (SCL) is not used as the cloud mask, because on our scene it classes much of the burn scar as shadow.

## Methods

**Q1.** NBR, dNBR and RBR from the image pair. Burnt / unburnt by a fixed threshold and by a classifier; area estimated from a stratified random sample following Olofsson et al. (2014), with user's and producer's accuracy and a 95% confidence interval. Area is computed three times: raw; excluding self-shadowed pixels (cos i ≤ 0.2); with an unburnt-control offset per illumination class. Compared with EFFIS (700 ha) and edu.forestry.es (681 ha).

**Q2.** For each fire and each clear date:
1. raw change: NBR(date) − NBR(pre-fire image);
2. anniversary change: NBR(date, 2026) − NBR(same day of year, median of 2024 and 2025), which removes the seasonal change of illumination by design (same orbit, same overpass time);
3. the difference between (1) and (2) is the illumination-plus-phenology part; unburnt controls of the same illumination class separate the 2026 weather anomaly; invariant surfaces (rock, roads, quarries) and near-flat terrain separate illumination from phenology.

Pixels burnt in another fire in 2023–2025 are excluded from anniversary baselines; the 2017 burn overlaps 44% of the 2026 Bustantigo burn and is recorded as fire history.

**Q3.** On the pre-fire image (3 April 2026, L1C and L2A of the same acquisition) and on the post-fire image: per illumination class of cos i (computed from a DEM and the sun angles in `MTD_TL.xml`), the ratio L2A/L1C for B8A and B12 and the difference NBR(L2A) − NBR(L1C), in unburnt heath, burnt area and invariant surfaces (rock, roads). Expected without over-correction: the same cover gives the same L2A reflectance in every illumination class. Over-correction is reported if, for the same cover, L2A reflectance in the lowest illumination class exceeds that on near-flat terrain by more than the spread between near-flat pixels. This also quantifies how much of the Q1 and Q2 results depend on the terrain correction.

## Checks (criteria fixed now)

| Check | Pass if |
|---|---|
| L2A value range | reflectance roughly 0–1 after the offset |
| Clear image | no clouds, shadows, haze or snow over the area of interest (visual, true colour and SWIR) |
| Map accuracy (Q1) | overall accuracy ≥ 85%; otherwise causes are analysed, not tuned |
| Agreement with field points | ≥ 85% |
| Negative control (Q2) | unburnt control: corrected change around 0 at all dates (\|median\| < 0.05) |
| Autumn check (Q2) | at dates whose illumination equals the pre-fire image (mid-September to mid-October), corrected and raw curves agree within their spread |
| Placebo fire (Q2) | same computation on unburnt areas with the same slopes: corrected change around 0 at all dates |
| Processing-level check (Q1, added 21 Nov 2026) | burnt area from an L1C-only computation (both bands from L1C) lies inside the 95% confidence interval of the L2A estimate; otherwise the difference is reported and explained, not tuned |

## What counts as a result

Any of these is a result and will be reported with numbers: the fading is mostly illumination; mostly regrowth; or the two cannot be separated with these data.

## Limits stated in advance

No field severity data straight after the fire (we study the spectral trace, not severity); April cloudiness leaves gaps; 20 m pixels blur edges and small unburnt islands; seven fires of one spring are not a regional sample; field points near paths are a biased sample.

## Changes

**4 December 2026 — methods of Q1 narrowed to the research need (before any burn-area computation).** (1) The burn map of 6 April 2026 is built in two ways only: dNBR with a threshold and RBR with a threshold; the better of the two is chosen on the data and on the literature (Parks et al., 2014, *Remote Sensing* 6: 1827–1844). Unsupervised k-means is no longer a burn map: it is used only to explore which cover groups the slope shows before the cover classification. (2) No clipping by rectangle or by municipality; the burn map is cleaned with our own outline (neighbouring burns, shadows, clouds) and turned into an outline and an area. (3) Formats: SNAP products are kept in BEAM-DIMAP only while processing; every result used in the analysis or published is GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage. (4) VIIRS active-fire points 2012–2026 are also used to check whether the EFFIS fire history of the slope misses small fires. Questions, sample and criteria of 3 December 2026 are unchanged.

**3 December 2026 — research question redefined from the problem it serves (before any burn-area, cover or time-series computation).** Reasons and details are in `decisions.md`.

*Why.* In Asturias most of the burnt area comes from fires set on purpose, and renewing pasture is one of the two main motives (official prevention plan 2025-2026, 2024 data: 79% of the investigated burnt area intentional; of that, 29% pasture renewal and 33.7% abandoned agricultural burns; wording corrected on 3 December 2026 against this source, criteria unchanged); fires burn mostly in winter and spring and mostly shrubland. Since 2017 the regional law no longer bans grazing on burnt land. Recurrent spring fires on steep slopes are named as a main cause of soil loss in western Asturias. What actually grows back after these fires — shrub, grass or bare ground, and how fast — is rarely measured at landscape scale. The slope around Bustantigo holds patches burnt 0, 1, 2 and 3 times since 2000, and national orthophotos (PNOA, 25–50 cm) cover it in 2006, 2009, 2011, 2014, 2017, 2020 and 2023 (checked on the IGN historical PNOA service, 3 December 2026), with the 2026 flight pending. Q4 of 1 December (RBR by time since the last fire) is withdrawn as a main question: each class of time since the last fire is one or two contiguous patches (2012: one patch of 262.6 ha; 2017: 283.1 and 37.1 ha; 2022–2023: 27.9 and 3.8 ha; no record since 2000: five patches facing east-south-east against west to north-west for the others), so class differences are confounded with place, and without field data a lower RBR cannot be told from less fuel.

*Questions from this date.*

- **Q1 (kept).** What area burned in the fire of 6 April 2026, mapped from the pair of 3 and 10 April 2026 (dNBR threshold, RBR threshold, k-means), how accurate is each map, and what is the burnt area with a 95% confidence interval? Protocol: `validation-protocol.md`, unchanged.
- **Q2.** How many years after a fire does shrub cover return to its pre-fire level?
- **Q3.** Does fire leave lasting grassland where shrubs were?
- **Q4.** Does the share of bare ground and rock increase with the number of fires?

*Study area.* A square of 10 km × 10 km centred on the centroid of EFFIS burnt area 294223 (43.3468° N, 6.6746° W), limited to non-forest natural land (shrub, heath, grassland, rock) and to elevations from 400 to 1,200 m (the 2026 burn spans about 460–1,090 m). The exact mask is fixed and committed before the sample is drawn.

*Fire history.* For each place: the number of fires since 2000 and the year of the last one, from EFFIS outlines, replaced by our own Sentinel-2 outlines for 2017 and 2022 and, if needed, Landsat for 2012, made with the method of Q1. Fires before 2000 are not known from EFFIS; earlier burns visible on the orthophotos are recorded as such.

*Reference data.* PNOA orthophotos 2006, 2009, 2011, 2014, 2017, 2020, 2023 and 2026 (when published); SIGPAC (1997–2003) and the 1956–57 flight for context only. The flight date of each year over the area is recorded, because grass looks different in spring and in late summer.

*Sample.* Points drawn at random, stratified by number of fires since 2000 (0, 1, 2, 3 or more) and, for burnt strata, by years since the last fire; at least 100 m apart; at least 50 points per stratum where the stratum is large enough, otherwise all of it. The sample file (coordinates, stratum, no labels) is committed before any point is labelled.

*Labelling.* At each point and orthophoto year, a circle of 10 m radius is interpreted: cover of shrub, herbaceous, bare soil or rock, trees and other, in steps of 10%; the dominant class is the largest. The interpreter does not see the fire-history layer while labelling. A random 10% of points is labelled a second time at least a week later; agreement is reported.

*Measures and criteria.*

- **Q2.** Shrub cover at each orthophoto date against years since the last fire. Recovery time of a patch: years until the median shrub cover of its points reaches the pre-fire median minus 10 percentage points. Unburnt points over the same years give the background trend (grazing decline and abandonment also change shrub cover).
- **Q3.** Share of points that were shrub-dominant before a fire and are herbaceous-dominant 6 years or more after it, against the share of unburnt points that turned from shrub to herbaceous over the same years. Lasting grassland is reported if the burnt share exceeds the unburnt share and the 95% interval of the difference excludes zero.
- **Q4.** Bare soil and rock cover against the number of fires, at the same time since the last fire (± 2 years). An increase is reported if the trend is positive and its 95% interval excludes zero.
- **Unit of inference.** The fire patch: points inside one patch are not independent. Intervals come from a bootstrap over patches; numbers of points are reported but not used as sample size.

*Satellite maps.* Sentinel-2 (and Landsat where needed) are classified into shrub, herbaceous and bare ground for each year, trained and checked on separate orthophoto points; the accuracy of each map is reported. The answers to Q2–Q4 rest on the orthophoto points; the maps give the area and the years between flights. Whether Sentinel-2 separates grass from shrub on this slope (season, red-edge, short-wave infrared) is checked first; if it does not, the maps are reduced to vegetation and bare ground.

*Expectations stated before the computation.* In Galician heathland, shrub cover reached its pre-fire value four years after a fire (Fernández et al., 2016, *Forest Systems*); in the Pyrenees, shrub cover returned about 15 years after a single prescribed burn and fire did not turn shrubland into grassland (Mora et al., 2022, *Journal of Environmental Management*); in NW Spain shrublands of resprouters, two fires within ten years did not change sediment yield or vegetation recovery (Fernández, 2022, *Journal of Environmental Management*), while in a Galician natural park rocky, sparsely vegetated areas grew between 2010 and 2020 where fires recurred (García-Redondo et al., 2024, *Spanish Journal of Soil Science*). Any outcome is a result.

*Tools from this date.* Image processing (resampling, subset, two dates in one product, pin spectra, indices, masks, thresholds, k-means, random forest): SNAP. Vectors, terrain, fire history, orthophoto interpretation, sample, areas, maps: QGIS. Image search, first look and animation: Copernicus Browser. SNAP products are kept in BEAM-DIMAP; final maps are exported to GeoTIFF.

*Limits stated now.* Grazing intensity is not measured; it is the main limit for Q3. Clearing without fire is recorded when seen on the orthophotos. One landscape is a case, not a rule. Climate effects cannot be separated with one landscape and are reported as context only.

**2 December 2026 — fourth map for Q1; outline-based fuel-age classes (before any burn-area, illumination or time-series computation).**

1. *Q1, fourth map.* A supervised classification (random forest) is added to the three maps of Q1. Its training points are collected separately from the accuracy sample of `validation-protocol.md` and never overlap it; the fourth map is assessed with the same sample and the same criteria as the other three.
2. *Q2, outlines intersected.* The 2026 burn (EFFIS 294223) was split by the most recent earlier EFFIS outline (outlines from the EFFIS burnt areas API, 2 December 2026): last fire 2022–2023, 31.8 ha (4.5%); 2017, 320.1 ha (45.7%); 2012, 262.6 ha (37.5%); no EFFIS record since 2000, 85.6 ha (12.2%). The 2005 outline lies entirely under later fires. "No record" is not "never burned": EFFIS maps fires from about 30 ha and only since 2000.
3. *Q2, own maps.* The January 2022 fire (EFFIS 201504, 29 ha, at the lower size limit of EFFIS) is mapped with our own Sentinel-2 method, as is the April 2017 fire. The 2012 class relies on the EFFIS outline only, with this limit stated: Sentinel-2 images start in 2015.
4. *Q4, consequence.* The existing rule stays: a class with fewer than 500 pixels of 20 m (20 ha) inside one illumination class is reported but not compared. If the 3–4 year class stays below this size, Q4 is answered across the classes of about 9 and 14 years and longer, and the 3–4 year class is reported as a separate case.

**1 December 2026 — questions redefined (before any burn-area, illumination or time-series computation).** Reasons and details are in `decisions.md`.

*Why.* The attributes of the EFFIS burnt areas of Asturias (file listed in `data-register.md`) show that the bounding boxes of eleven earlier burnt areas, from 2005 to 2023, intersect the bounding box of the 2026 burn. Among them are the burnt areas of March 2012 (1,106 ha), April 2017 (758 ha) and January 2022 (29 ha). Two outlines have been intersected so far: the 2017 burn covers 44.4% of the 2026 burn, the 2023 burn 1%. The slope therefore holds patches with a different time since the last fire, inside one fire and one pair of images. The project now asks whether, and for how long, an earlier fire changes the trace of the next one.

*Questions from this date.*

- **Q1 (kept, reduced).** What area burned in the fire of 6 April 2026 at Bustantigo, mapped from the pair of 3 and 10 April 2026 in three ways (dNBR threshold, RBR threshold, unsupervised k-means classification), how accurate is each map, and what is the burnt area with a 95% confidence interval (`validation-protocol.md`)? The dependence on slope illumination is reported as accuracy per illumination class; this replaces the three area computations of version 1.
- **Q2 (new).** What share of the 2026 burn had burned before, and when? Result: a map of time since the last fire. Sources: EFFIS burnt areas since 2000; VIIRS active-fire detections 2012–2025 as an independent check; our own Sentinel-2 map of the April 2017 fire, made with the method of Q1.
- **Q3 (new).** How many years after the fire of April 2017 did the NBR of the burnt heath return to the level of neighbouring unburnt heath? Data: one clear image per year, late March to April, 2016–2026, relative orbit R037. Compared: ground burnt in 2017 and not burnt again before 2026, against unburnt control of the same illumination class.
- **Q4 (new).** Does the RBR of the 2026 fire differ between classes of time since the last fire (about 4, 9 and 14 years, and longer), inside the same illumination class? Second part: does a fixed dNBR threshold map a smaller share of the recently burnt patches than an RBR threshold does?

*Expectation for Q4, stated before the computation.* A study of shrublands in Portugal reports that prescribed burning lowers the RBR of the next wildfire by about 24% and that the effect lasts about five years (Fernández-Guisuraga et al., 2024, *Fire Ecology*). If the same holds here, the patch burnt in 2022 shows a lower RBR than older fuel, and the patch burnt in 2017 does not differ from older fuel. Any outcome is a result.

*Criterion for Q4.* The size of a difference that counts is written into this file as a number, taken from the spread of RBR in unburnt control measured for Q1, before Q4 is computed. A class of time since the last fire with fewer than 500 pixels of 20 m (20 ha) inside one illumination class is reported but not compared.

*Added measurement.* For each image of April 2026, the share of the burn that the L2A scene classification assigns to the shadow and dark classes.

*Withdrawn.* (1) Q2 of version 1, the fading of the trace of seven fires until November 2026: no computation was made; it needs long series in a cloud platform and is left for later work. (2) Q3 of version 1, the effect of the Sen2Cor terrain correction, and the processing-level check of 21 November: the screening of 29 November stays in `decisions.md` as screening; the analysis uses L2A only. (3) The checks of version 1 that belong to the withdrawn questions (negative control, autumn check, placebo fire, processing-level check).

*Field visit cancelled.* Eight months after the fire a visit cannot measure severity, cannot date the earlier fires, and its points, chosen by access, did not enter the area estimate. The maps are checked with images (`validation-protocol.md`).

*Tools.* Image search, first inspection and animation: Copernicus Browser. Rasters, vectors, terrain, sample, areas and maps: QGIS. Unsupervised classification: SNAP. Results are stored as GeoTIFF and GeoPackage. Google Earth Engine is not used.

*Limits added.* One fire is a case, not a rule. Older EFFIS outlines are coarser than recent ones, so the 2017 outline is mapped again from Sentinel-2 and the 2012 outline is used as published, with that limit stated. The classes of time since the last fire differ in size, and the smallest may be too small to compare.

**30 November 2026 — Q3 method fixed (before any illumination computation).** The Sen2Cor stand-alone processor (version 2.12.04) is distributed for Windows and Linux only, and our computer runs macOS. The two-run comparison of 29 November (item 4) is therefore not possible, and Q3 uses this method instead:

1. For each band, the ratio L2A / L1C is computed on near-flat ground (slope below 5°) inside the window around the burn. There the terrain correction has almost nothing to correct, so this ratio is the effect of the atmospheric correction alone. Its median is the *atmospheric factor* of the band, and its spread (5th to 95th percentile) is the uncertainty of that factor.
2. On sloping ground, the ratio L2A / L1C divided by the atmospheric factor is the *terrain factor*: what the terrain correction did to that pixel.
3. The terrain factor is reported per class of slope illumination cos i, for unburnt heath, burnt ground and invariant surfaces, for B8A and B12, together with the difference NBR(L2A) − NBR(L1C).
4. Over-correction is reported if, for the same cover, L2A reflectance in the lowest illumination class exceeds that on near-flat ground by more than the spread between near-flat pixels (criterion unchanged).

Limit: the atmospheric factor is assumed constant over the window; it changes with altitude, so near-flat pixels are compared within the same altitude band (steps of 200 m), and the number of near-flat pixels per band is reported.

**29 November 2026 — review of the plan (before any burn-area, illumination or time-series computation).** Reasons and details are in `decisions.md`.

1. *Q2 reworded.* Q2 now reads: how does the spectral trace of fires of February–April 2026 in the mountain heathlands of Asturias change from the first clear post-fire image until November 2026, and what part of that change is **seasonal background** — the change of slope illumination and the normal seasonal change of vegetation between the date of the pre-fire image and each later date — rather than recovery after the fire? Secondary question: does the seasonal background differ between classes of slope illumination? Reason: a comparison with the same day of earlier years removes illumination and normal phenology together and cannot give the share of illumination alone.
2. *Seasonal background for Q2.* For each pixel, the expected NBR for each day of the year is fitted to all clear observations of 2023–2025 from the same relative orbit (one annual and one half-yearly harmonic). The number of clear observations per fire and year is counted and reported first. The same-day comparison of version 1 (same day of year ± 5 days, 2024 and 2025) is kept as the simple version, and both are reported side by side. Pixels burnt in 2023–2025 are excluded as before.
3. *Unit of analysis for Q2.* The unit is the fire. Results are given per fire; within a fire, uncertainty is estimated by spatial block bootstrap, with the block size taken from the range of the semivariogram of NBR in unburnt control and fixed before the computation. No significance is computed from pixel counts.
4. *Q3 redesigned.* Main comparison: the L1C product is processed twice with the Sen2Cor stand-alone processor, with and without the terrain correction, using the terrain model named in the L2A metadata (`CopernicusDEM30`); the difference between the two runs is the effect of the terrain correction alone. Slope illumination cos i is computed on that terrain model and on PNOA MDT05, and both are reported. The ratio L2A / L1C of version 1 is kept as a description only, because it mixes the atmospheric and the terrain correction. If the stand-alone processor cannot be run, Q3 is limited to that description and says so.
5. *Wording of the entry of 21 November 2026.* The sentence "The B12 increase cannot come from atmospheric scattering; ... it shows that the Sen2Cor terrain correction changes values on our slopes" claims too much for one pixel: absorption by gases also lowers B12 at the top of the atmosphere. The check added on that day stays unchanged.
6. *Q1 accuracy assessment.* The design, the definition of burnt, the reference data and the labelling are fixed in `validation-protocol.md`. Field points chosen by access are a separate check and do not enter the area estimate.
7. *Reproducibility.* Every published number is recomputed by a script in `code/` and stored in `results/`.

**26 November 2026 — corrections to the Data section (no change to questions, methods or criteria).** (1) Tile: only 29TPJ is used; lesson 5.1 showed that 29TPH does not contain the whole burn. (2) The L1C products of 3 and 10 April 2026, already required by the processing-level check and by Q3, are now listed under Data. (3) Field date moved from 28–29 November to the first clear day between 5 and 12 December 2026, for time reasons; the field points are still collected before the Q1 accuracy assessment.

**23 November 2026 — Q3 added (before any computation).** Same reason as the processing-level check below: lesson 5.3 showed the terrain correction changing B12 on our slopes as much as the atmospheric correction changes B2. Q3 turns that observation into a question with its own method and criterion (see Questions and Methods).

**21 November 2026 — processing-level check added (before any computation).** Reason: in lesson 5.3 the same pixel of the 3 April 2026 image (lat 43.3468, lon −6.6746) gave, top of atmosphere (L1C) against bottom of atmosphere (L2A), B2 0.1213 → 0.0848 and B12 0.166 → 0.198. The B12 increase cannot come from atmospheric scattering; together with the visibly flattened slope shading in L2A it shows that the Sen2Cor terrain correction changes values on our slopes by an amount comparable to the atmospheric correction. Change: Q1 is computed a second time with both bands taken from L1C (top-of-atmosphere reflectance, no atmospheric or terrain correction), as a sensitivity check of the result to the L2A corrections. Bands from different processing levels are never mixed in one index. The main analysis stays on L2A; the criterion is in the Checks table.
