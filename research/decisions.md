# Decisions

Why the project is designed the way it is. Each entry states what was decided and why. New entries are added at the top with their date. Findings marked *screening* are not results.

## 16 December 2026 — engineering review before the burn map

**Q1 is the reference, not the check of the history.** The 2026 map (Sentinel-2, 20 m, one pair) cannot validate a history built from Landsat mosaics (about 30 m; a geographic grid of about 20 m × 28 m here) with another rule. Q1 now gives the outline that calibrates the history threshold, and the history has its own accuracy sample. The criterion of Q1 is the accuracy of the burnt class, not overall accuracy, which a window of mostly unburnt land would pass by itself.

**The Landsat record is four instruments.** TM, ETM+, OLI and OLI-2 differ in band limits; the mosaics bring them together, the 2025–2026 scenes are another product. Clear observations per period and the mosaic–scene seam are checked before any threshold is fixed. Fires burn in February–April, the cloudiest months, so gaps are the main risk for small pasture burns.

**Labels before maps.** The validation protocol already says so; the order of the book is changed to follow it.

**Historical orthophotos 1956–57, 1968–70 and the slope chronicle withdrawn.** Descriptive, outside Q1–Q4, about a third of the labelling; the study has a hard end on 5 January 2027. The 2003 orthophoto stays (pre-fire state for 2004–2005).

All changes: `analysis-plan.md`, *Changes* 16 December 2026.

## 13 December 2026 — three additions before any computation

The plan gives a yes-or-no answer to whether fire leaves lasting grassland (Q3), but not how much grassland one fire gives. **Pasture-years per fire** is added as a secondary measure: the excess of grassland over unburnt land, summed over the first 9 years after a fire. It uses the same labels and links the study to the practical choice between burning and clearing; costs are not part of this study.

**The record is extended back to 1956.** The Principado de Asturias has published orthophotos of the whole region from 1956–57 and 1968–70 (0.5 m). Labelling the same plots on these dates shows what the slope was before the fire history starts and how woody cover changed where no fire is known: the strongest check on the alternative explanation that shrub spreads because grazing declined. It adds about 40% more plot-dates to the labelling (three dates to the seven PNOA dates) and stays descriptive. While writing the addition, a gap was found: fires of 2000–2005 had no orthophoto before them; the 2003 orthophoto (and SIGPAC, if its date fits) closes part of it.

**A slope chronicle** — the same windows on every date from 1956 to 2026, as a time-lapse — shows the change to readers who will not read tables. It is a figure, not an analysis.

All three are recorded under *Changes* in `analysis-plan.md` and repeated in the second registration.

## 11 December 2026 — two wording corrections in the plan

A review of the book found two wording errors in `analysis-plan.md`: "twice" for 6 years against 4 years (it is one and a half times) and the third PNOA-LiDAR coverage given as 2022–2026 (it is 2022–2025). Both are corrected and recorded under *Changes* in the plan. Nothing in the method changes; the OSF registration of 7 December 2026 keeps the old wording.

## 9 December 2026 — a question for the discussion, outside this study

**Why fires in western Asturias grow large.** While reading the terrain under the 2026 burn, a hypothesis came up: fires in the west of Asturias grow large because the winds there are strong, and because the area is far from the centre, thinly populated and hard to reach, so the first crews arrive later. Official figures agree that the western forest districts have the largest fires: the largest mean fire size (Pola de Allande 37.9 ha) and the largest share of large fires (Principado de Asturias, Estrategia integral de prevención y lucha contra los incendios forestales 2026–2030, environmental study, annex 2). Other likely parts of the answer: continuous shrub with few fields or woods to break a fire; many fires on the same day (28 days with more than 100 fires since 1983, same source); the wind on the day of the fire rather than the mean wind (the fire seasons come with dry land winds from the north-east or the south: Plan anual de prevención, vigilancia y extinción 2025–2026). A state reinforcement brigade (BRIF-A and the winter BRIF-i) has its base in Tineo (MITECO).

**Not part of this study.** The registered plan does not change: the study asks what repeated fires do to the slope, not why fires start or grow. The hypothesis can be tested with the national fire statistics alone: each fire report records size, cause, wind speed and direction at the start, and the times of detection and of arrival of the first crews (EGIF fire report form, MITECO). It may serve the discussion or a separate study. When EGIF is checked for Allande and Tineo, the report of the fire of 6 April 2026 is read for wind and arrival times, if it is already published.

## 7 December 2026 — definitions added before registration (research plan, version 2.1)

The plan was read as a reviewer reads a registration: everything that decides how a result is computed must be fixed before the data are seen. Version 2 named classes of aspect and slope, mixed models and the handling of unusable plots without defining them. Version 2.1 defines them (aspect in four 90° classes and "flat" below 5°; slope below 15°, 15°–30°, above 30°; bootstrap of patches for every interval; the three mixed models with their effects; rules for plots not visible, plots that change land use and plots with clearing; no imputation; the list of exploratory analyses). The registration is made in two steps because OSF does not allow files to be added to a submitted registration: the plan now, the plot sample with the patch inventory as a linked second registration before labelling. No computation was made between versions 2 and 2.1.

## 6 December 2026 — design revised before any computation (research plan, version 2)

An internal review read the plan as a referee, a remote-sensing engineer, a scientist and a regional environmental administrator would. Its findings and the changes are listed in `analysis-plan.md` (*Changes*, 6 December). The main ones:

**The fire history must come from one method.** EFFIS holds 7 records for 2000–2015 and 48 for 2016–2026 in the 10 km square around the 2026 burn (*screening*, `code/screening_effis_study_square.py`, `results/screening_effis_study_square.csv`). Its detection changed (MODIS, then Sentinel-2 from 2018), so a fire count from EFFIS would mix fire with the year of mapping. The history is now built from Landsat for all years with one threshold and a 5 ha minimum; EFFIS and VIIRS only check it.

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

**Burn map of 2026: two indices, not a classifier zoo.** The standard for burn mapping is a burn index with a threshold, checked against reference data. We compare dNBR and RBR and keep the better; RBR is a robust alternative to dNBR and RdNBR (Parks et al. 2014), and a relative index depends less on sparse vegetation before the fire, which is our reasoning for reburns (wording corrected 16 December 2026). Unsupervised k-means is used only to explore which cover groups the slope shows.

**Fire history beyond EFFIS.** EFFIS maps fires from MODIS and may miss small pasture burns. Our own outlines replace EFFIS for 2012 (Landsat), 2017 and 2022–2023 (Sentinel-2), and VIIRS active-fire points from 2012 are used to look for fires that EFFIS does not record. EFFIS records whose bounding boxes intersect the 2026 burn: 248890 (9 August 2005), 8736 (30 March 2012), 10242 (20 April 2017), 11461 (15 October 2017), 45519 (18 November 2020), 48042 and 48043 (24 March 2021), 48685 (3 April 2021), 201504 (2 January 2022), 201501 (7 May 2022), 214237 (29 March 2023) — candidates, checked against the outlines in the work.

**No field campaign.** Cover over two decades cannot be measured in the field today; it is read on the orthophotos. A field visit months after the fire would not measure burn severity either.

**Tools by step.** Image processing in SNAP 14 (made for Sentinel-2 products: one grid for bands of three resolutions, two dates in one product, spectra, indices, masks, k-means, random forest); vectors, terrain, fire history, orthophoto interpretation, sample and areas in QGIS 4.4 (its built-in k-means works on vector points only); search and time series in Copernicus Browser. The same work in code is planned for a later book of the series.

**Formats.** BEAM-DIMAP only while processing in SNAP; every result in GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage.

**Publication.** If there is a result, it is submitted to a peer-reviewed journal; the journal is chosen by the result.
