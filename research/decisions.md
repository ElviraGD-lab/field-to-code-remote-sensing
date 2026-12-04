# Decision log

Dated record of the decisions and findings of the project, newest first. Each entry says what was decided, why, and where it is written down. A finding marked *screening* or *sketch* is not a result.

## 4 December 2026 — the project is a research project for Asturias

**Scope.** Every step of the book and of the project is chosen only by what the research question needs and by current good practice. No course requirement sets lessons, order, tools or formats.

**Methods of Q1.** Two burn maps (dNBR and RBR, each with a threshold); k-means only as exploration of cover groups; no clipping by rectangle or municipality; results in GeoTIFF (COG) and GeoPackage (`analysis-plan.md`, *Changes*, 4 December 2026).

**Lesson plan.** 38 lessons in eight parts: vectors, raster on the terrain model, physics, images, burn map, map accuracy, what grows back after fire (orthophoto interpretation and supervised classification), answers.

## 3 December 2026 — research question redefined; tools by step; formats

**Question.** The project now asks what repeated fires do to the mountain slope: whether shrub returns, grassland stays or bare ground opens, and how fast (`analysis-plan.md`, *Changes*, 3 December 2026). Reasons: in Asturias most of the burnt area comes from fires set on purpose, with pasture renewal one of the two main motives (official prevention plan 2025–2026, 2024 data: 79% of the investigated burnt area intentional, 29% of that for pasture) and burn mostly shrubland in winter and spring; the regional law no longer bans grazing on burnt land since 2017 (Ley del Principado de Asturias 2/2017); recurrent fires on steep slopes are named as a main cause of soil loss in western Asturias. The question comes from that problem, not from a method.

**Withdrawn as main questions.** (1) RBR of the 2026 fire by time since the last fire (Q4 of 1 December): each class is one or two contiguous patches (computed on 3 December from EFFIS outlines and the MDT02 terrain model: 2012 one patch of 262.6 ha; 2017 two patches, 283.1 and 37.1 ha; 2022–2023 two patches, 27.9 and 3.8 ha; no record since 2000 five patches, mean aspect about 112° against 290–322° for the other classes), so class differences are confounded with place; and without field data a lower RBR cannot be told from less fuel. (2) A proposal of the same day on how much burnt area standard maps lose was considered and not adopted.

**Orthophotos over the burn.** The IGN historical PNOA service returns imagery over the burn for 2006, 2009, 2011, 2014, 2017, 2020 and 2023, for SIGPAC (1997–2003) and for the 1956–57 flight; no imagery for 2004–2005, 2007–2008, 2010, 2012–2013, 2015–2016, 2018–2019, 2021–2022 and 2024 (requests of 128 × 128 pixels around 43.3468° N, 6.6746° W, 3 December 2026). The 2026 flight over Asturias took place from 5 July to 19 September 2026; its products are pending.

**Tools by step.** Image processing in SNAP 14.0.0, where it is made for the product (checked operators: `Resample` with nearest-neighbour upsampling by default, `Subset` with a vector file, `Collocate`, `BandMaths`, `KMeansClusterAnalysis`, `Random-Forest-Classifier`, `Land-Sea-Mask` with a geometry); vectors, terrain, interpretation, sample and areas in QGIS 4.4.0 (its built-in k-means works on vector points only); search and animation in Copernicus Browser. This replaces the tools entry of 1 December 2026.

**Formats.** SNAP products are kept in BEAM-DIMAP (`.dim` with its `.data` folder); the three final burnt-area maps are exported to GeoTIFF; vectors are GeoPackage, with Shapefile copies where SNAP reads them. This replaces the formats entry of 29 November 2026.

## 1 December 2026 — QGIS version

The work continues in QGIS 4.4.0 (released 20 November 2026, https://qgis.org/download/). Checked on our installation: like 4.2.2, it has k-means only for vector points, so the unsupervised classification stays in SNAP.

## 1 December 2026 — questions redefined; field visit cancelled; tools

**Fire history of the slope.** In the attributes of all EFFIS burnt areas of Asturias (retrieved 19 November 2026), the bounding boxes of these records intersect the bounding box of the 2026 burn (294223): 248890 (9 August 2005, 34 ha), 8736 (30 March 2012, 1,106 ha), 10242 (20 April 2017, 758 ha), 11461 (15 October 2017, 46 ha), 45519 (18 November 2020, 21 ha), 48042 and 48043 (24 March 2021, 12 and 46 ha), 48685 (3 April 2021, 43 ha), 201504 (2 January 2022, 29 ha), 201501 (7 May 2022, 2 ha), 214237 (29 March 2023, 1,178 ha). A bounding box is larger than the outline: this is a list of candidates. The outlines intersected so far are those of 2017 (44.4%) and 2023 (1%).

**Images for the history exist.** Copernicus Data Space catalogue, queried 1 December 2026 for tile T29TPJ, relative orbit R037, level L2A: spring 2017 — 26 March, 5, 10, 15, 25 and 30 April, 5, 15 and 20 May; 2016 — 10 and 20 April; 2018 to 2025 — six to nine products each year between 25 March and 25 April. Cloud cover over the area of interest not yet checked.

**New questions.** Q1 kept and reduced; Q2 time since the last fire; Q3 years of spectral recovery after 2017; Q4 trace of the 2026 fire by time since the last fire. → `analysis-plan.md`, *Changes*, 1 December.

**Literature read so far (abstracts only; full records to be confirmed here before they are cited in the book).** Fernández-Guisuraga et al. (2023), *Fire Ecology*: higher RBR in reburnt areas of the western Mediterranean Basin after fire-free periods of 10–15 years, with pre-fire fuel density from LiDAR. Fernández-Guisuraga et al. (2024), *Fire Ecology*: prescribed burning lowers the RBR of the next wildfire in shrublands of Portugal by about 24%, for about five years. Beltrán-Marcos et al. (2024), *Fire Ecology*: in Atlantic sites of Spain, frequent earlier fires of low to moderate severity go with a dominance of fire-prone shrublands. Saberi et al. (2023), *Fire Ecology*: satellite severity indices read differently in short-interval reburns. We did not find a measurement of this kind for the Atlantic heathlands of Asturias; three database queries are not a literature review.

**Bibliographic records confirmed (1 December 2026, publisher pages read).**
- Fernández-Guisuraga, J. M., Calvo, L. (2023). Fuel build-up promotes an increase in fire severity of reburned areas in fire-prone ecosystems of the western Mediterranean Basin. *Fire Ecology* 19, 72. https://doi.org/10.1186/s42408-023-00232-0 — wildfires of Sierra del Teleno (August 2012) and Bejís (August 2022), fire-free periods of 10–15 years, Landsat RBR, pre-fire PNOA LiDAR.
- Fernández-Guisuraga, J. M., Fernandes, P. M. (2024). Prescribed burning mitigates the severity of subsequent wildfires in Mediterranean shrublands. *Fire Ecology* 20. https://doi.org/10.1186/s42408-023-00233-z — mainland Portugal, 78 overlaps of prescribed burns and wildfires larger than 10 ha, fuel age 1–11 years, mean RBR about 24% lower than in untreated 200 m buffers, effect barely beyond 5 years.
- Beltrán-Marcos, D., Suárez-Seoane, S., Fernández-Guisuraga, J. M., Azevedo, J. C., Calvo, L. (2024). Fire regime attributes shape pre-fire vegetation characteristics controlling extreme fire behavior under different bioregions in Spain. *Fire Ecology* 20. https://doi.org/10.1186/s42408-024-00276-w — eight large wildfires of 2017–2022; the Atlantic sites are in Galicia, none in Asturias.
- Saberi, S. J., Harvey, B. J. (2023). What is the color when black is burned? Quantifying (re)burn severity using field and satellite remote sensing indices. *Fire Ecology* 19, 24. https://doi.org/10.1186/s42408-023-00178-3

**EFFIS record counts used in the prologue.** Attributes file of 19 November 2026: 2,693 burnt areas in Asturias from May 2000 to October 2026, 160,109 ha in total; 63.7% of that area and 69.7% of the records started in February, March or April; 290 records in Allande and Tineo. Record 294223: 1.1% broadleaved forest, 98.9% other natural land cover.

**Withdrawn.** The series of seven fires (Q2 of version 1) and the terrain-correction question (Q3 of version 1). No result existed for either.

**Field visit cancelled.** It could not measure severity eight months after the fire, could not date earlier fires, and its points did not enter the area estimate.

**Tools and formats.** Main tool: QGIS 4.2.2. Checked on our installation: it has no k-means for rasters (its k-means works on vector points), so the unsupervised classification is made in SNAP and exported. Results are stored as GeoTIFF (OGC standard; the cloud-optimised profile is an OGC standard since July 2023, https://docs.ogc.org/is/21-026/21-026.html) and GeoPackage, which QGIS, SNAP, ArcGIS and GDAL-based code all open.

**Reference data.** Access to PlanetScope images is being requested through the Education and Research programme; the order of sources in the validation protocol is unchanged.

## 30 November 2026 — open points of 29 November closed

**Sen2Cor.** The stand-alone processor 2.12.04 has installers for Windows and Linux only (https://step.esa.int/main/snap-supported-plugins/sen2cor/sen2cor-v2-12/); our computer runs macOS and has no container software. Q3 therefore separates the atmospheric and the terrain correction with near-flat ground as the reference. → `analysis-plan.md`, *Changes*, 30 November.

**Reference data for the accuracy assessment.** PNOA status table: flight over Asturias from 5 July to 19 September 2026, 0.20 m, production pending; no orthophoto of 2026 is published yet. Rule: on the day the labelling starts we use the best source then available, in the order of the validation protocol, and record it here. → `validation-protocol.md`, *Changes*.

**Bibliographic records confirmed.**
- Han, L. et al. (2026). An Improved Framework for Forest Fire Severity Assessment in Mountainous Areas Based on the dNBR Index: A Case Study from Central Yunnan, China. *Remote Sensing* 18(8), 1118. https://doi.org/10.3390/rs18081118
- Silva-Cardoza, A. I. et al. (2022). Evaluating a New Relative Phenological Correction and the Effect of Sentinel-Based Earth Engine Compositing Approaches to Map Fire Severity and Burned Area. *Remote Sensing* 14(13), 3122. https://doi.org/10.3390/rs14133122
- Rodríguez-Puerta, F. et al. (2024). Five-Year Evaluation of Sentinel-2 Cloud-Free Mosaic Generation Under Varied Cloud Cover Conditions in Hawai'i. *Remote Sensing* 16(24), 4791. https://doi.org/10.3390/rs16244791
- Morresi, D. et al. (2022). Mapping burn severity in the western Italian Alps through phenologically coherent reflectance composites derived from Sentinel-2 imagery. *Remote Sensing of Environment*. https://doi.org/10.1016/j.rse.2021.112800
- An optical satellite-based analysis of phenology and post-fire vegetation recovery in UK upland moorlands (2024). *Environmental and Sustainability Indicators*. https://doi.org/10.1016/j.indic.2024.100492
- Verbyla, Kasischke, Hoy (2008): *International Journal of Wildland Fire* 17(4), 527–534. Stehman (2014): *International Journal of Remote Sensing* 35, 4923–4939.

**Law.** Ley 43/2003 de Montes, article 50: change of forest use of burnt forest land is forbidden for at least 30 years (wording introduced by Ley 10/2006).

**Same-season images.** The processing outline of the Normalized Burn Ratio method (FIREMON, Landscape Assessment) asks that pre-fire and post-fire scenes match phenologically as far as possible.

**Overlap with the 2017 burn recomputed.** EFFIS burnt area 10242 (April 2017) covers 44.4% of burnt area 294223 (2026): 312.9 of 704.0 ha on a 5 m grid.

**Screening script.** `code/screen_l1c_l2a.py` now reads the bands with `rasterio`; the run on our computer reproduces the numbers of 29 November.

## 29 November 2026 — review of the whole plan

**Q2 reworded.** A comparison with the same day of earlier years removes the seasonal change of illumination and the normal seasonal change of vegetation together; it cannot give the share of illumination alone. Q2 now asks how much of the fading is seasonal background and how much is recovery after the fire; the role of slope illumination becomes a secondary question answered by illumination classes. The seasonal background is taken from all clear observations of 2023–2025, with the same-day comparison kept as the simple version. → `analysis-plan.md`, *Changes*.

**Q3 redesigned.** The ratio L2A / L1C mixes the atmospheric correction with the terrain correction. The clean comparison is the same L1C product processed twice with Sen2Cor, with and without the terrain correction. The L2A metadata name the terrain model used (`CopernicusDEM30`), so slope illumination is computed on that model as well as on PNOA MDT05. → `analysis-plan.md`, *Changes*.

**Wording of 21 November corrected.** We wrote that the increase of B12 from L1C to L2A in one pixel "cannot come from atmospheric scattering" and therefore shows the terrain correction. Scattering is not the only atmospheric effect: gases absorb part of the light in B12, and removing that absorption also raises the surface reflectance. One pixel cannot separate the two. → `analysis-plan.md`, *Changes*.

**Screening of L1C against L2A (not a result).** Script `code/screen_l1c_l2a.py`, products of 3 April 2026, pixels of scene classes 4 and 5, no terrain model. Window of 10 km × 10 km around the burn: ratio L2A / L1C in B12 from 0.94 (5th percentile) to 2.51 (95th), median 1.35; NBR(L2A) − NBR(L1C) from −0.099 to −0.052, median −0.074. Whole tile: B12 ratio 0.99 to 1.96, median 1.23; NBR difference −0.100 to −0.032, median −0.066. Reading: single bands change by a factor that depends strongly on the place, which a uniform atmosphere cannot produce; the normalised index changes little and almost equally everywhere. This is why Q3 is kept, and why we do not assume in advance that illumination has a large effect on the burn index.

**Validation protocol written** before the sample is drawn: definition of burnt, strata, reference data, labelling, field visit as a separate check. → `validation-protocol.md`.

**Unit of analysis for Q2 is the fire**, not the pixel; uncertainty within a fire by spatial block bootstrap. → `analysis-plan.md`, *Changes*.

**Reproducibility.** Every published number gets a file in `results/` and a script in `code/` that recomputes it from the files of `data-register.md`. Work done by hand in SNAP and QGIS is repeated by script as a second computation.

**Sources.** The book and the research use only official sources (EFFIS, Copernicus and ESA, national and regional administrations, statistical offices), peer-reviewed papers and software documentation, each with its address and the date it was checked.

**The figure of 786 ha.** An earlier note gave 786 ha for this fire "according to EFFIS". EFFIS holds two burnt areas in Allande with the same start, 6 April 2026 at 01:30: number 294223 with 700 ha (our fire, centre 43.3468° N, 6.6746° W) and number 294226 with 86 ha, about 15 km to the south (centre 43.2112° N, 6.6120° W). 700 + 86 = 786. The likely origin of 786 ha is the sum of both; the page where the figure was first seen was not saved. We use 700 ha for our fire.

**Checked today.**
- SNAP: current version 14.0.0 (released 18 August 2026), with an installer for Intel Macs. https://step.esa.int/main/download/snap-download/
- QGIS 4.2: released 3 July 2026. https://qgis.org/project/visual-changelogs/visualchangelog42/
- Google Earth Engine, non-commercial use: monthly quota since 27 April 2026; Community tier 150 EECU-hours, Contributor tier 1,000 EECU-hours with a billing account. https://developers.google.com/earth-engine/guides/noncommercial_tiers
- RBR thresholds of Parks et al. (2014), Table 3, all plots: 0.035 unchanged / low, 0.130 low / moderate, 0.298 moderate / high; calibrated on 18 forest fires of the western United States. We use them only for comparison. https://doi.org/10.3390/rs6031827
- Operational L2A products are processed with the terrain correction switched on; the L2A Data Quality Report lists over-correction in shaded areas as a known issue. https://sentinel.esa.int/documents/247904/685211/Sentinel-2-L2A-Data-Quality-Report
- National orthophoto flight 2026 over Asturias: flight date 5 July 2026 in the project status table; orthophoto not yet published. https://pnoa.ign.es/web/portal/pnoa-imagen/estado-del-proyecto
- PlanetScope: the Education and Research Basic programme gives university members 3,000 km² per month free of charge, on application. https://www.planet.com/markets/education-and-research/
- Jahanianfard et al. (2025): dNBR falls by 0.0009 for each added day between fire and image; after 110 days the loss exceeds 0.1. https://doi.org/10.5194/essd-17-4957-2025
- Olofsson et al. (2014), Stehman (2014), Verbyla et al. (2008), Veraverbeke et al. (2010): bibliographic records confirmed.

The points left open on this day were closed on 30 November 2026 (entry above).

## 29 November 2026 — quick outline (sketch)

Outline of the burn scar drawn by hand in SNAP on the image of 10 April 2026: 713.6 ha (713.622 ha on the ellipsoid, 713.675 ha in UTM 29N). EFFIS: 700 ha; edu.forestry.es: 681 ha. Used only to plan the sample and the field day.

## 29 November 2026 — a darker patch east of the burn

A patch about 4 km east of the EFFIS outline is already dark on 3 April 2026, before our fire, and becomes brighter by 10 April. It is an earlier burn outside the area of interest and is not part of this fire.

## 26 November 2026 — field day and tile

Field day moved to December 2026. Only tile 29TPJ is used: tile 29TPH does not contain the whole burn. → `analysis-plan.md`, *Changes*.

## 25 November 2026 — relative orbit R080

Tile 29TPJ is also imaged from orbit R080, but only its western part (longitude −7.77° to −6.97°); the burn (−6.69° to −6.66°) is not covered. All images of the project are from orbit R037.

## 23 November 2026 — Q3 added

How much the Sen2Cor terrain correction changes reflectance and burn indices on these slopes. → `analysis-plan.md`.

## 21 November 2026 — processing-level check added

Q1 is computed a second time from L1C only. → `analysis-plan.md`.

## 20 November 2026 — tools

The image is read and inspected in SNAP; vectors, maps and areas in QGIS; the time series of the seven fires in Google Earth Engine.

## 19 November 2026 — fires, cloud mask, products

- Seven fires for Q2 by one rule: EFFIS burnt areas of Asturias that started between 1 February and 30 April 2026, at least 200 ha.
- Earlier fires at Bustantigo: the EFFIS burnt area of April 2017 (758 ha) covers 44% of the 2026 burn; that of March 2023 (1,178 ha) covers 1%.
- The L2A scene classification is not used as the cloud mask: on the image of 8 April 2026 it classes much of the burn scar as shadow.
- Computations use the full SAFE products, not image exports from the browser.
- Analysis plan committed before any computation.

## 11 November 2026 — image pair

Pre-fire image 3 April 2026, post-fire image 10 April 2026. The image of 8 April 2026 has two small clouds over the area of interest and is kept as an alternative.

## 10 November 2026 — image selection criteria

Written and committed before the search. → `image-selection-criteria.md`.

## 9 November 2026 — terrain and light

Slope illumination is part of Q1 and Q2 from the start; no factor is excluded in advance, and any outcome is a result.
