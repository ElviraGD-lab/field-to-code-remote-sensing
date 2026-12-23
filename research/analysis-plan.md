# Research plan

**What repeated fires do to a mountain slope in Asturias: does the shrub come back, does pasture stay, or does bare ground open up, and how many years does it take?**

Version 2.1, 7 December 2026. Version 1 (4 December 2026) was revised after an internal review of the design, before any burn-area, land-cover or time-series computation; only screening counts of EFFIS records had been made. Version 2.1 adds the definitions an analysis plan needs before registration (classes, exclusions, missing data, models); no computation was made between versions 2 and 2.1. What changed and why is listed under *Changes* at the end. Any later change is added there with its date and reason, and results are then reported under both versions.

**Registration in two steps.** (1) This plan is registered on the Open Science Framework (OSF) now, before the fire history is built and before any plot is drawn. (2) The plot sample (coordinates and stratum, no labels), the patch inventory and the resulting sample sizes are registered as a separate registration linked to the first, before any plot is labelled; OSF does not allow files to be added to a registration after it is submitted. The links are added here.

- First registration (this plan, version 2.1): submitted on OSF on 7 December 2026, https://doi.org/10.17605/OSF.IO/7MDUA
- Second registration (plot sample, patch inventory, sample sizes): to be added before labelling.

## 1. The problem

**Fire as a way to make pasture.** In Asturias most of the burnt area comes from fires set on purpose. In 2024 the regional fire investigation teams wrote 86 reports; 79% of the investigated burnt area came from intentional fires, and of that area 29% was burnt by shepherds and livestock farmers to renew pasture and 33.7% by agricultural burns left to spread [1]. Fire is used in winter and spring: of the 2,693 burnt areas of Asturias in the EFFIS database (2000 to October 2026), 64% of the burnt area burned in February, March and April [2]. Pastoral fire has shaped these mountains for about a thousand years [3].

**The rules changed.** Since 2017 the regional forest law no longer requires burnt land to be closed to grazing, except wooded land [4].

**The slopes may be degrading.** Soil loss after fire grows with the share of bare ground [5]. In a natural park of southern Galicia, rocky and sparsely vegetated areas grew between 2010 and 2020 where fires recurred [6]; in shrublands of north-western Spain, two fires within ten years did not change soil loss or regrowth compared with one [7]. The evidence disagrees.

**The background is changing too.** Shrub spreads over mountain pastures of northern Spain without fire, as people leave and livestock declines [8]. Mean temperature in Asturias rose by about 1.5 °C over the last 50 years [9].

**What may be missing.** Field studies in Galicia, León and the Pyrenees describe regrowth after single fires on plots [10–13]. A short search found no landscape-scale measurement, over two decades or more, of what grows back after repeated pasture fires in the mountain heathlands of Asturias. This is not yet a finding: a systematic search (section 9) is made and recorded before any claim of a gap is written.

## 2. Who needs the answer, and for which decision

The answer is meant to support three decisions of the regional administration and of the people who manage the mountains:

1. **Fire interval against recovery.** If shrub returns faster than the slope is burnt again, burning keeps the slope in a permanent shrub–fire cycle. The recovery time (Q2) set against the observed fire interval tells whether this is so.
2. **Fire as a pasture tool.** If fire does not leave lasting grassland where shrub was (Q3), the main reason given for burning does not hold on these slopes, and clearing without fire is the alternative to weigh.
3. **Where the slope degrades.** If bare ground grows with repeated fire (Q4), those places are the priority for erosion control and restoration.

Deliverables for these users: the maps and tables of the study area, all data and code in open formats, the method written so that it can be repeated anywhere in Asturias, and a short summary in Spanish with maps.

## 3. Questions

- **Q1. Method check.** Can burnt areas be mapped from satellite images on these slopes accurately enough to build the fire history? Tested on the fire of 6 April 2026 near Bustantigo (Allande and Tineo): burnt area with a 95% confidence interval from an independent reference sample. The burn map itself is not a research finding; it validates the mapping method used for the fire history (5.2).
- **Q2.** How many years after a fire does shrub cover return to its pre-fire level? This is the cycle after which the slope is ready to burn again.
- **Q3.** Does fire leave lasting grassland where shrub was? This is the claim behind pasture burning.
- **Q4.** Does the share of bare ground and rock grow with repeated fire? This is the question of slope degradation.

## 4. Conceptual model and expectations

**How the slope can respond to fire.** Fire removes the shrub above ground. Gorse and heath regenerate after fire from surviving roots and stumps or from seed stored in the soil, so shrub is expected to return within a few years after a single fire [10, 12]. Three things can stop or slow that return: (a) grazing right after the fire, which removes the young shrub and favours grass; (b) fires that come back before the shrub has matured and refilled its reserves; (c) loss of soil on steep slopes while the ground is bare, which leaves less to regrow from. If (a) dominates, grass stays (Q3); if (b) and (c) dominate, bare ground grows with each fire (Q4). The model is a frame for the questions, checked against the literature in the systematic search; it is not assumed to be true.

**Expectations stated before the computation.** In Galician heathland, shrub cover reached its pre-fire value four years after a fire [10]; in the Pyrenees, shrub returned about 15 years after a single burn and fire did not turn shrubland into grassland [12]; clearing restored Pyrenean grassland better than burning [13]. For bare ground the evidence disagrees [6, 7]. From these:

- **E2:** shrub returns to its pre-fire cover within about 4 to 15 years after a fire. A recovery time outside this range is a finding to explain.
- **E3:** fire does not leave lasting grassland where shrub was. Lasting grassland on burnt points, beyond the change on unburnt points (5, 8.6), contradicts E3.
- **E4:** no expectation of direction; both outcomes are reported with the same weight.

Any outcome is a result: lasting grassland, no lasting grassland, or "cannot be told with these data".

## 5. Design

**Before–after with control (BACI).** Every sample point is seen on orthophotos before and after each fire, so each point is its own control in time. Unburnt points of the same kind of land, seen on the same dates, give the background change (shrub spreading without fire, flight dates, interpreter drift). A fire effect is the change on burnt points beyond the change on unburnt points.

**Fire is not placed at random.** People burn where it suits them: near villages and tracks, on certain slopes and aspects. A screening of the 2026 burn (3 December 2026) found a mean aspect of about 112° on its unburnt patches against 290–322° on the patches burnt before. Burnt and unburnt points are therefore compared within classes of aspect and slope, and elevation, slope, aspect, illumination and distance to the nearest settlement and road are recorded at every point and used as covariates (8.6).

**Classes, fixed now.** Aspect: north (315°–45°), east (45°–135°), south (135°–225°), west (225°–315°); land with slope below 5° forms a separate class "flat". Slope: below 15°, 15°–30°, above 30°. Both are computed from the MDT02 terrain model at the plot centre.

**Unit of inference.** The fire patch: a connected area with the same sequence of fires since 2000. Points inside one patch are not independent; the number of patches, not the number of points, is the sample size.

## 6. Study area

**Search area:** the concejos of Allande and Tineo.

**Rule, fixed now, applied after the fire history (7.2) and before the sample:**

1. Within the search area, keep natural non-forest land (shrub, heath, grassland, rock) from 400 to 1,200 m (the 2026 burn spans about 460–1,090 m).
2. Count the fire patches of each stratum: 0, 1, 2 and 3 or more fires since 2000.
3. The study area is the smallest square centred on the 2026 burn, starting at 10 km × 10 km and growing in steps of 5 km within the search area, that holds at least 8 patches in each burnt stratum. Eight is a practical minimum for estimating the variation between patches; with fewer, an interval is not reported for that stratum.
4. If the stratum "3 or more" cannot reach 8 patches within the search area, strata 2 and "3 or more" are merged into "2 or more", and Q4 is answered as a comparison of 1 fire against 2 or more, not as a trend.

**Screening of 6 December 2026** (EFFIS records only, whole land, no mask; not a result). Land of the 10 km × 10 km square centred on the 2026 burn by the number of EFFIS fires from 2000 to 2026 (the fire of 2026 included): none on 4,707 ha, 1 on 3,932 ha, 2 on 1,239 ha, 3 on 106 ha, 4 on 16 ha. The stratum "3 or more" is probably too small in this square, which is why the rule above exists.

## 7. Data

| Data | Source | Use |
|---|---|---|
| Sentinel-2 L2A, tile T29TPJ, relative orbit R037 | Copernicus Data Space Ecosystem | burn map 2026 (Q1); check of the fire history from 2017 |
| Landsat bi-monthly mosaics, 30 m, surface reflectance with a clear-sky mask, 1997–2024 [14] | Copernicus Data Space Ecosystem | fire history 2000–2024; trajectories at sample points |
| Landsat 8–9 surface reflectance (Collection 2 Level-2), 2025–2026 | U.S. Geological Survey (USGS EarthExplorer) | fire history 2025–2026, processed like the mosaics |
| PNOA orthophotos 2006, 2009, 2011, 2014, 2017, 2020, 2023 (25–50 cm) and 2026 (flown 5 July – 19 September 2026, pending); SIGPAC 1997–2003 and the 1956–57 flight as context | IGN, historical PNOA service | reference cover at the sample points |
| PNOA-LiDAR point clouds, 1st (2008–2015), 2nd (2015–2021) and 3rd (2022–2025) national coverages; flight years over the study area read from the CNIG metadata before use [17] | CNIG | independent check of the cover labels (vegetation height) |
| EFFIS burnt areas 2016–2026 (downloadable database) | European Forest Fire Information System | calibration and check of the fire history; not used to define strata |
| VIIRS active fires (375 m), 2012–2026 | NASA FIRMS | date of the 2026 fire; fires missing from the history |
| MDT02 terrain model (2nd coverage) | CNIG | slope, aspect, elevation, illumination |
| Spanish Forest Map 1:25,000 (MFE25) | MITECO | vegetation in 2006–2007 (PNOA 2006–2007 orthophotos; published 2012); study-area mask |
| Municipal boundaries (concejos) | IDEAS, Principado de Asturias | search area; location of the burn |
| Settlements and roads | to be chosen (official national topographic data preferred) | covariates: distance to settlement and road |
| Grazing: livestock by concejo, pasture eligibility of land parcels | to be checked for open access | context for Q3; reported as a limit if not available |
| Station records | AEMET | weather of the first years after each fire |
| Spanish forest fire statistics (EGIF): one record per fire, with date, municipality, cause and, where recorded, the point of origin; all sizes | MITECO, public search and download (Excel, XML) [19] | check of the fire history (fires per concejo and year, small fires); causes of the fires in the study area |
| Published reports of the administration: annual fire plans and the fire strategy 2026–2030 (causes, investigations) | Principado de Asturias [1] | context on causes; no dependence on unpublished data |
| Records of the administration: authorised burns, fire investigations, clearing | Principado de Asturias, on request | to explain single fires in the history; the project does not depend on them and uses them only if obtained |

Every file used is listed in `data-register.md` with its source, date and checksum.

## 8. Methods

### 8.1 Burn map of 2026 (Q1)

Image pair: 3 April 2026 (pre-fire) and 10 April 2026 (post-fire), chosen by `image-selection-criteria.md`. Bands on one 20 m grid. NBR = (B8A − B12) / (B8A + B12); dNBR = NBR(pre) − NBR(post); RBR = dNBR / (NBR(pre) + 1.001) [15]. Clouds, shadows and water are masked; the scene classification (SCL) is checked against the images before it is used, and where it fails a manual mask is drawn. A threshold for each index is chosen from the index values over unburnt land and over the core of the burn and is recorded before the accuracy sample is labelled.

Two maps are compared, dNBR and RBR. The map with the higher accuracy of the burnt class is kept; if the two differ by less than one standard error, RBR is kept, because it is designed for places with little vegetation before the fire, which is where reburns happen [15]. Burns of other years and false detections are removed with an outline drawn on the images; the map is turned into an outline and its area is computed on the WGS 84 ellipsoid. Sample size, reference data and the area with a 95% confidence interval follow `validation-protocol.md`.

### 8.2 Fire history 2000–2026, one method for all years

EFFIS is not used to build the history, because its detection changed over time: it maps burnt areas from MODIS (250 m) and added Sentinel-2 in 2018 to find small fires [2]. In the 10 km square EFFIS holds 7 records for 2000–2015 and 48 for 2016–2026; a count of fires per place from EFFIS would depend on the period. The history is built with one sensor family and one rule for all years:

1. **Index.** NBR from the Landsat bi-monthly mosaics (clear-sky values only); 2025–2026 from Landsat 8–9 scenes processed the same way.
2. **Detection.** A burn is a drop of NBR between two consecutive bi-monthly periods larger than a threshold. The threshold is calibrated on fires of known outline — the 2026 burn mapped in 8.1 and the EFFIS outlines of 2017 and 2022–2023 — and fixed before the other years are mapped.
3. **Minimum area: 5 ha** (about 55 Landsat pixels): well above single-pixel noise and well below the size EFFIS records reliably, so that small pasture burns are kept.
4. **Check.** Every detected burn is looked at on the images; VIIRS active-fire points from 2012 outside any detected burn are inspected to find missed fires; EFFIS outlines from 2016 are compared with ours; fires per concejo and year are compared with the national fire statistics (EGIF), which also record small fires and their causes. Differences are reported.
5. **Known weakness.** Landsat 5 stopped imaging in November 2011 and Landsat 8 started in 2013; in 2012 the mosaics rest on Landsat 7, whose images have had gaps since 2003 [18]. The completeness of the 2012 mosaics over the study area is checked before 2012 is mapped; where they fail, Sentinel-2 cannot help (it starts in 2015) and the gap is reported.

Fires before 2000 are not known and are reported as a limit.

### 8.3 Reference cover from orthophotos (Q1–Q4)

**Sample.** Points drawn at random in the study area, stratified by the number of fires since 2000 (0, 1, 2, 3 or more, or merged by rule 6.4) and, for burnt strata, by years since the last fire; at least 100 m apart; spread over as many patches as possible; random seed recorded. Sample size per stratum is computed from the patch inventory (6) and recorded with the sample. The sample file (coordinates and stratum, no labels) is committed and registered on OSF as the second registration (see the start of this plan) before any point is labelled. Plot-years are shown for labelling in random order of place and year.

**Plot.** A square of 30 m × 30 m centred on the point, aligned with the Landsat grid, so that labels and satellite values describe the same ground.

**Labelling.** On each plot and orthophoto year: cover of shrub, herbaceous, bare soil, rock, trees and other, in steps of 10%; the dominant class is the largest. An interpretation key with examples of each class on each orthophoto year is written before labelling. Labelling is blind: the interpreter does not see the fire history or the stratum, and plots are shown in random order of place and year. The flight date of each orthophoto over the area is recorded, because grass looks different in spring and in late summer.

**How the labels are checked.** One interpreter labels all plots; the labels are checked in two ways.

1. **Repeat.** A random 15% of plot-years is labelled again, blind, at least one week later; the agreement for each class and the mean absolute difference of cover are reported.
2. **Measurement.** On plots and years covered by PNOA-LiDAR, vegetation height from the point cloud is compared with the labels: the share of returns above 0.5 m against the labelled shrub and tree cover, and the share of ground returns against labelled bare soil and rock. Agreement is reported for every class.

### 8.4 Trajectories between orthophoto dates

At each plot, NDVI and NBR from the Landsat bi-monthly mosaics (1997–2024) and from Sentinel-2 (2017–2026). Only observations marked clear by the clear-sky mask are used; gap-filled values are not. Before the two sensors are joined, their values at the same plots over 2017–2024 are compared. On a few plots the mosaic values are compared with single Landsat scenes. The trajectories describe what happens between orthophoto dates; the answers to Q2–Q4 rest on the orthophoto labels.

**Terrain illumination.** On steep slopes the index depends on how the sun lights the slope. The relation of each index with the illumination (cosine of the solar incidence angle, from the terrain model) is checked; if it is strong, a topographic correction is applied before trajectories or maps are used, and the choice is recorded.

### 8.5 Cover maps

Whether Sentinel-2 separates grass from shrub on this slope is checked first, from the spectra and the seasonal course at labelled plots (season, red-edge, short-wave infrared [16]); an unsupervised k-means is used only to see which groups the slope shows. If the classes separate, a random forest is trained on labelled plots and checked on separate plots; otherwise the maps are reduced to vegetation and bare ground. The accuracy of every map is reported. The maps give the area of each class and the years between flights; they do not replace the plot labels.

### 8.6 Measures and criteria

- **Recovery threshold.** The threshold of "recovered" is the larger of 10 percentage points and the mean absolute difference of shrub cover between repeated labels (8.3), rounded up to the next 10 points. A difference smaller than the labelling error cannot be told from it.
- **Q2.** Shrub cover against years since the last fire. Recovery time of a patch: years until the median shrub cover of its plots reaches the pre-fire median minus the recovery threshold. Unburnt plots over the same years give the background trend.
- **Q3.** Share of plots that were shrub-dominant before a fire and are herbaceous-dominant 6 years or more after it, against the share of unburnt plots that turned from shrub to herbaceous over the same years. Six years is beyond the 4-year recovery seen in Galician heathland [10]: a grassland still there after one and a half times that time is not the normal first stage of regrowth. Lasting grassland is reported if the burnt share exceeds the unburnt share and the 95% interval of the difference excludes zero.
- **Q4.** Bare soil and rock cover against the number of fires, at the same time since the last fire (± 2 years) and the same aspect class. An increase is reported if the trend (or, under rule 6.4, the difference between 1 and 2 or more fires) is positive and its 95% interval excludes zero.
- **Statistics.** Plots nested in patches. Intervals are computed by bootstrap resampling of patches within strata (2,000 resamples, random seed recorded), because plots of one patch are not independent. Where every compared stratum has at least 8 patches, mixed-effects models are added, with the patch as a random effect and aspect class, slope class, elevation, distance to settlement and distance to road as fixed effects: Q2 — linear model of shrub cover on years since the last fire (as a factor of orthophoto intervals); Q3 — logistic model of the change from shrub-dominant to herbaceous-dominant (0/1) on burnt against unburnt; Q4 — linear model of bare cover (bare soil + rock) on the number of fires, with years since the last fire as a further fixed effect. Where a stratum has fewer than 8 patches, the result is described with the patch values and no interval is reported. The choice is recorded with the patch inventory, before labelling. If model residuals depart strongly from the assumptions, the bootstrap result is the main result and the model is secondary.
- **Q2 summary.** Recovery times of patches are reported as their median and range, with a 95% interval for the median by bootstrap of patches.
- **Multiple comparisons.** The three questions are separate, and each is answered by one comparison fixed here; no correction is applied.
- **Data exclusion.** A plot-year is excluded when the plot is not visible on that orthophoto (cloud, shadow, no coverage) and is recorded as "not visible". A plot is excluded from Q2–Q4 from the year it becomes built land, cropland or a forest plantation; these plots are counted and reported. Plots where clearing without fire is seen are kept and flagged, and results are reported with and without them. Classes with agreement below 80% in the repeat labelling are merged (section 9).
- **Missing data.** No imputation. The number of plot-years not visible is reported for every stratum and year. Satellite trajectories use clear-sky observations only.
- **Exploratory.** Everything not fixed in this section — cover maps, trajectories between orthophoto dates, the effect of terrain illumination, the effects of the covariates, the comparison of the fire history with the causes in EGIF — is exploratory and reported as such.

### 8.7 Specifications fixed while writing the registration

- **Dominant class ties.** If two classes have the same largest cover, the plot-year is recorded as "mixed" and keeps its cover values.
- **Recovery time and censoring.** Recovery time of a patch = years from the fire to the first orthophoto on which the median shrub cover of its plots is at least the pre-fire median minus the recovery threshold; the pre-fire median is taken on the last orthophoto before the fire. Patches not recovered by the last orthophoto are censored ("not recovered by year X"), not dropped. The median recovery time over patches is estimated with the Kaplan–Meier estimator, with a 95% interval by bootstrap of patches.
- **Bootstrap.** 2,000 resamples of patches with replacement within strata; percentile intervals; seed recorded.
- **Models.** Q2: shrub_cover ~ years_since_last_fire (factor of orthophoto intervals) + aspect_class + slope_class + elevation + distance_to_settlement + distance_to_road + (1 | patch), on burnt plot-years; the same model without the fire term on unburnt plots gives the background. Q3: change (0/1) ~ burnt + the same covariates + (1 | patch), logistic. Q4: bare_cover ~ number_of_fires + years_since_last_fire + the same covariates + (1 | patch), with number_of_fires as a numeric trend (1, 2, 3) or, under rule 6.4, a two-level factor. No interactions and no subgroup analyses are planned; any are exploratory.
- **Coding.** Treatment coding; reference levels: aspect north, slope below 15°, the first orthophoto interval after the fire, 1 fire (Q4), unburnt (Q3). Continuous covariates are centred and scaled (z-scores). Cover is used as percent without transformation.
- **Model failure.** If a model does not converge or the fit is singular, covariates are removed in this order until it converges: distance to road, distance to settlement, elevation; if it still fails, only the bootstrap result is reported.
- **Outliers.** No observation is removed as an outlier; unusual values are checked against the orthophoto, and any correction is logged with its reason.
- **Fire history.** Detected burns not confirmed on the images are not used.
- **Start and stop.** Labelling of the sample starts only after Q1 passes, the fire history is built and the sample is registered. The interpretation key is built on example plots outside the sample. All plots of the registered sample are labelled on all years in which they are visible. If the 2026 orthophoto is not yet published when the other years are done, results are reported without it and updated when it is added.
- **Terrain illumination.** cos(i) = cos(solar zenith) · cos(slope) + sin(solar zenith) · sin(slope) · cos(solar azimuth − aspect), for the date and time of each image.
- **Inference.** All intervals 95%, two-sided; no p-value thresholds.
- **Software.** Software and versions are recorded with the results.

## 9. Checks

| Check | Pass if |
|---|---|
| Surface reflectance range | values roughly 0–1 after the offset of the processing baseline |
| Clear image | no clouds, shadows, haze or snow over the area of interest (visual, true colour and short-wave infrared) |
| Burn map accuracy (Q1) | overall accuracy ≥ 85%; otherwise the causes are analysed and reported, nothing is tuned to pass |
| Fire history | detected burns compared with EFFIS outlines from 2016 and with VIIRS points; every difference explained or reported |
| Repeat labelling | agreement reported for every class; classes with agreement below 80% are merged and the merge is reported |
| Labels against LiDAR | agreement reported for every class and LiDAR year |
| Cover map accuracy | user's and producer's accuracy reported for every class |
| Negative control | unburnt plots: the change of shrub, herbaceous and bare cover over the period is reported next to every burnt result |
| Landsat and Sentinel-2 overlap | over 2017–2024, the trajectories of the two sensors at the same plots are compared before they are joined |
| Terrain illumination | relation of each index with illumination reported; correction applied if needed |
| Literature | systematic search recorded (databases, search string, date, counts) in `results/` before the introduction of any paper is written |

## 10. Limits stated in advance

- Grazing intensity is not measured at the plots; it is the main limit for Q3. Livestock counts by concejo and the grazing status of land parcels are used as context if openly available.
- Clearing without fire is recorded when seen on the orthophotos.
- Fires before 2000 are unknown; fires below 5 ha are not mapped.
- Orthophotos are a few years apart and flown in different months.
- One interpreter labels the plots; the labels are checked by repeat and by LiDAR, not by a second person.
- One landscape is a case, not a rule. Climate effects cannot be separated with one landscape and are reported as context.

## 11. Tools and formats

Image processing in SNAP 14 (one grid, two dates in one product, spectra, indices, masks, k-means, random forest); vectors, terrain, fire history, orthophoto interpretation, sample and areas in QGIS 4.4; image search and time series in Copernicus Browser. SNAP products are kept in BEAM-DIMAP while processing; every result is stored as GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage. Every published number is recomputed by a script in `code/` and stored in `results/` (scope clarified on 14 December 2026, see *Changes*).

## References

1. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data of 2024). https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519
2. EFFIS burnt areas database, Asturias, 2000–2026; attributes retrieved 19 November 2026 (`data-register.md`); EFFIS, Data and services: description of the burnt area mapping. https://forest-fire.emergency.copernicus.eu/applications/data-and-services
3. Morales-Molino, C. et al. (2022). Millennial land use explains modern high-elevation vegetation in the submediterranean mountains of Southern Europe. *Journal of Biogeography*.
4. Tribunal Constitucional, Sentencia 147/2017 on Ley del Principado de Asturias 2/2017. https://hj.tribunalconstitucional.es/HJ/fr/Resolucion/GetDocumentResolucion/25534; it refers to Sentencia 132/2017 of 14 November 2017 on the same law, https://hj.tribunalconstitucional.es/es/Resolucion/GetDocumentResolucion/25498
5. Vega, J. A. et al. (2005). Throughfall, runoff and soil erosion after prescribed burning in gorse shrubland in Galicia. *Land Degradation and Development*.
6. García-Redondo, C. et al. (2024). Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science*.
7. Fernández, C. (2023). Soil fire severity is more relevant than fire frequency in explaining soil, carbon and nitrogen losses and vegetation recovery after wildfire in NW Spain. *Journal of Environmental Management* 327: 116876. https://doi.org/10.1016/j.jenvman.2022.116876
8. González Díaz, J. A. et al. (2019). Dynamics of rural landscapes in marginal areas of northern Spain: past, present, and future. *Land Degradation & Development* 30(2): 141–150. https://doi.org/10.1002/ldr.3201
9. González Taboada, F. (CSIC), Herrera García, S. (IFCA-CSIC); Cátedra de Cambio Climático, Universidad de Oviedo. Article in The Conversation, republished in El Debate, 21 May 2025. https://www.eldebate.com/sociedad/sociedad-medio-ambiente/20250521/asturias-dirige-hacia-escenario-climatico-precedentes_299375.html
10. Fernández, C., Vega, J. A. (2016). Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems*.
11. Huerta, S. et al. (2022). Resilience of Mediterranean communities to fire depends on burn severity and type of ecosystem. *Fire Ecology*.
12. Mora, J. L. et al. (2022). Fire does not transform shrublands of *Echinospartum horridum* into grasslands in the Pyrenees. *Journal of Environmental Management*.
13. Alados, C. L. et al. (2019). Clearing vs. burning for restoring Pyrenean grasslands after shrub encroachment. *Cuadernos de Investigación Geográfica*.
14. Consoli, D. et al. (2024). A computational framework for processing time-series of earth observation data based on discrete convolution: global-scale historical Landsat cloud-free aggregates at 30 m spatial resolution. *PeerJ* 12: e18585. Collection description: https://documentation.dataspace.copernicus.eu/Data/ComplementaryData/Landsat_Bi_monthly_Mosaics.html
15. Parks, S. A., Dillon, G. K., Miller, C. (2014). A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3), 1827–1844.
16. Bayle, A. et al. (2019). Improved mapping of mountain shrublands using the Sentinel-2 red-edge band. *Remote Sensing*.
17. Instituto Geográfico Nacional. PNOA-LiDAR: first coverage 2008–2015, second 2015–2021, third 2022–2025. https://pnoa.ign.es/
18. U.S. Geological Survey. Landsat missions: Landsat 5 (imaging ended November 2011), Landsat 7 (scan line corrector failure, 31 May 2003), Landsat 8 (launched February 2013). https://www.usgs.gov/landsat-missions
19. Ministerio para la Transición Ecológica y el Reto Demográfico. Estadística General de Incendios Forestales (EGIF): national database of forest fires since 1968, filled from the standard fire report (more than 150 fields per fire); public search and download. https://www.miteco.gob.es/es/biodiversidad/temas/incendios-forestales/estadisticas-datos.html
20. Principado de Asturias, SITPA-IDEAS. Historical orthophoto AMS (B) 1956–1957: 1,410 photographs of the US Army Map Service, March 1956 – September 1957; 0.5 m; WMS, WMTS and ECW download. https://ideas.asturias.es/en/w/new-historical-orthophoto-ams-b-1956-1957 (accessed 14 December 2026; the earlier blog address no longer answers).
21. Principado de Asturias, SITPA-IDEAS. Historical orthophoto of 1970: flight of 1968–1970, 1:20,000, 2,403 frames, published at 0.5 m, rectified on MDT05. The news page about it no longer exists; orthophotos 1956–57, 1970, 1996, 2003 and later in the comparison viewer: https://ideas.asturias.es/en/visores-y-aplicaciones/visor-comparativo-ortofotos (accessed 13 December 2026).
22. Potapov, P. et al. (2020). Landsat Analysis Ready Data for Global Land Cover and Land Cover Change Mapping. *Remote Sensing* 12(3): 426. https://doi.org/10.3390/rs12030426

References 3, 5–8 and 10–16 were found from abstracts; full texts and DOIs are checked before any result is written up.

## Changes

**23 December 2026 (before any burn index or map of the 2026 fire; no question, stratum, criterion or registered sample changes).** The registration on OSF keeps its text; this entry is repeated in the second registration.

1. *Order of the threshold of the 2026 burn map* (8.1). Section 8.1 says that the threshold of each index "is recorded before the accuracy sample is labelled", while `validation-protocol.md` (5) requires the sample to be labelled before any burn map exists. Both cannot hold: a threshold is a value of the index, and the index does not exist before the labels. Since 18 December (item 2 of that entry) the sample has been labelled first; the labels were committed before any index (8b731ad, 41330ca). The purpose of the sentence in 8.1, a threshold that does not depend on the labels, is kept as follows. The threshold of each index (dNBR, RBR) is chosen only from the values of that index over two calibration areas: unburnt land, the outside stratum (outline 294223 + 60 m to the edge of the area checked), and the core of the burn, the inside stratum (outline 294223 − 60 m), both without the 225 sample units. The method of choosing it and its value are recorded in `decisions.md` and committed before either map is compared with the labels. The labels are not looked at while the threshold is chosen. This keeps the reference sample independent of the data used to build the map, as accuracy assessment requires, and uses unburnt land outside the fire as the reference for change that is not fire, as burn-severity mapping does.

**20 December 2026 (records corrected; before any label of the reference sample, before any index or map of the 2026 fire and before the fire history; items 1 and 2 correct earlier entries).** The registration on OSF (https://doi.org/10.17605/OSF.IO/7MDUA) keeps its text; these corrections are repeated in the second registration.

1. *Correction to the entry of 18 December 2026, evening.* Its heading says that no criterion changes. Item 3 of that entry changes the recovery threshold of Q2 (8.6): from the larger of 10 percentage points and the mean absolute difference of repeated labels, rounded up to the next 10 points, to the larger of one point of nine (11.1 percentage points) and that difference, rounded up to a whole number of points. No other question, stratum, control, unit of inference, criterion or model changed.
2. *Calibration of the fire-history threshold* (8.2, item 2; entry of 18 December, evening, item 1). The summer mosaics end with 2025, so the 2026 burn cannot calibrate the threshold on the mosaics. The threshold is calibrated on the EFFIS outlines of 2017 and 2022–2023 inside the study square and fixed in `decisions.md`, committed before the other years are mapped. The 2026 burn calibrates only the Sentinel-2 step. Because EFFIS outlines calibrate the threshold, the comparison of the history with EFFIS outlines (8.2, item 4) is reported but not counted as an independent check; the independent check is the accuracy sample of the history (entry of 18 December, item 3).
3. *Scope of Q1* (3). Q1 checks on these slopes the detection of a burn by the change of NBR between two dates and the step that maps 2026 from Sentinel-2. The history of 2000–2025 uses another product and the same season of consecutive years; its accuracy is measured by its own sample, not inferred from Q1. Q1 accuracy is measured on the April pair; for the summer pair 2025–2026, omission is checked against the 2026 outline and reported.
4. *Gap under the same-season rule* (entry of 18 December, item 3, clear observations). The gap is the number of years between the two compared periods; detections across more than one year are flagged and reported separately.
5. *Timing of the accuracy sample of the history* (entry of 18 December, item 3). Its strata and sample size are recorded in `decisions.md` and committed before any of its cells is labelled, and are repeated in the second registration.
6. *Changes of 16 and 17 December 2026* were withdrawn on 18 December 2026 (orthophotos 1956–57 and 1968–70 and the slope chronicle restored); their text is in the repository history.
7. *Section 1 and reference 1.* The percentages of the Plan anual (79%, 29% and 33.7%) are each a whole number of the 86 investigated fires (1.16% is 1 of 86); they are shares of fires, not of burnt area.
8. *Order of the reference sample* (`validation-protocol.md`, 3). Stratum areas, assumed accuracies, size and seed were recorded in `decisions.md` after the draw of 19 December 2026, not before. They were fixed in advance by the protocol, and the draw is reproduced exactly with seed 20260406 (225 of 225 units).
9. *Cross-references.* In section 3, "(5.2)" means 8.2. In `validation-protocol.md`, "5.1" means 8.1 and "section 6" means section 9. In the entry of 18 December, evening, item 6, the name is García Martino; the accent was also corrected in place in that entry.

**18 December 2026, evening (method simplified after an exploratory test; before the fire history, the sample and any label; no question, stratum, control, unit of inference, criterion or model changes).** The registration on OSF (https://doi.org/10.17605/OSF.IO/7MDUA) keeps its text; these changes are repeated in the second registration.

*What was computed before this entry, stated openly.* On 18 December 2026 the two ways of detecting a burn were tried on fires of known outline: 42 EFFIS outlines of 20 ha or more (2000–2023) in a window of 13 km x 13 km around the 2026 burn, with NBR from all Landsat Collection 2 Level-2 scenes of 1999–2025 (clear pixels only) averaged into bi-monthly values. This used scenes, not the CDSE mosaics named in section 7. As part of the test a draft yearly map with one fixed threshold was produced and its totals were seen (number of EFFIS fires found; area by number of detections). No plot, sample or label existed, and no outcome of Q2–Q4 can be read from it. The draft is not a result and is not used; the fire history is built anew from the mosaics by the rule below. The test and its numbers are kept with the project records and will be published with the data.

1. *Detection by the same season of consecutive years* (8.2, item 2; 7). Before: a drop of NBR between two consecutive bi-monthly periods. Now: a drop of NBR between the same bi-monthly period of two consecutive years; for each year the first period with clear values among May–June, July–August and September–October is used, and it is compared with the same period of the year before (if that is not clear, the nearest earlier year with a clear value in that period). Reason: in the test both ways found the same share of burnt pixels at 5% false detections (median 81% and 84%), but with consecutive periods the threshold needed for that ranged from 0.05 to 0.41 with the season, and one fixed threshold of 0.10 marked a median of 11% and up to 65% of land outside any EFFIS outline as burnt; with the same season of consecutive years the needed threshold ranged from 0.05 to 0.24 and the same fixed threshold marked a median of 5.5% (up to 36%; land outside EFFIS outlines includes real burns EFFIS did not record, so these shares are upper bounds). The plan requires one rule for all years; only the second way supports it. A single summer period is not enough: in 2012 no clear July–August value existed and the four fires of March 2012 were found only through May–June. The threshold is still calibrated on fires of known outline and fixed before the other years are mapped (8.2, item 2), now on the mosaics. Consequences: the year of a burn is the year of the first period that shows the drop; a fire that burns inside the compared period can be dated one year late, and a fire whose vegetation recovers before the next summer can be missed; both are part of the check of 8.2, item 4, and are reported as limits. The count of clear values (Changes of 18 December, item 3) is kept for the three periods used.
2. *2026 from Sentinel-2* (8.2, item 1; 7). Before: 2025–2026 from Landsat 8–9 scenes processed like the mosaics, with a seam check between the two products. Now: the mosaics cover the summers up to 2025; burns after the summer of 2025 are mapped from Sentinel-2 Level-2A with the method checked in Q1 (8.1), on a pair of the summers of 2025 and 2026 and with the 5 ha minimum. The Landsat 8–9 scenes and the seam check are dropped. Reason: one data source fewer; the Sentinel-2 method is the one whose accuracy is measured in Q1. The change of sensor in the last year is reported as a limit.
3. *Labelling on nine fixed points* (8.3, 8.6, 8.7). Before: cover of each class on the plot estimated by eye in steps of 10%. Now: each plot of 30 m x 30 m carries nine fixed points on a 3 x 3 grid with 10 m spacing, centred in the plot; on each orthophoto year the interpreter records the class under each point (shrub, herbaceous, bare soil, rock, trees, other, not visible). Cover of a class is the number of its points out of the visible points, as percent; the dominant class and the tie rule are unchanged. The same points are used on every date, so change is measured at fixed places. Reason: a class under a point is a simpler and more repeatable judgement than a share estimated by eye, and no number is typed by hand. Consequences: cover moves in steps of one point (11.1 percentage points on nine visible points); the recovery threshold becomes the larger of one point (11.1 percentage points) and the mean absolute difference of shrub cover between repeated labels, rounded up to a whole number of points; the repeat (8.3) reports, in addition, the share of points with the same class. Models and all other rules use cover in percent as before.
4. *Vegetation height from the MDSnV2.5 rasters* (7; 8.3, check 2). Before: vegetation height from the PNOA-LiDAR point clouds of three coverages. Now: the normalised vegetation height rasters MDSnV2.5 of CNIG (2.5 m; first and second PNOA-LiDAR coverages; vegetation classes 3, 4 and 5), read under each plot: the share of cells with vegetation height above 0.5 m against the labelled shrub and tree cover. The comparison of ground returns with labelled bare soil and rock is dropped unless the rasters allow an equivalent. Units and flight years over the area are read from the files before use. The third coverage is not part of this product; the check covers two dates. Reason: an official product in place of our own processing of point clouds; the check keeps its role. Known weakness, stated in advance: at 0.5–1 point per m2 low shrub is underestimated.
5. *One cover map* (8.5; exploratory). Before: cover maps by year. Now: one map for 2023, the year of the last orthophoto, trained and checked on the labelled plots as described. The years between flights are followed on the plots (8.4) with NBR of the same summer mosaics.
6. *Context added (descriptive, no inference).* The SIGPAC orthophoto layer (1997–2003) is labelled as one more date if its date over the area can be established and its quality allows the classes. The digitised forest map of the province of Oviedo of 1862 (García Martino; scale 1:250,000; digitised by the University of Oviedo, Zenodo record 15548737) is shown as context for the wider area; at that scale it says nothing about a single slope.
7. *Grass after the first, second and third fire (exploratory, added before the fire history, the sample and any label).* Burning is done to obtain pasture, so the yield of grass of each successive fire is reported: herbaceous cover and the share of herbaceous-dominant plots at each orthophoto date after the last fire, separately for plots burnt once, twice and three or more times, next to unburnt plots of the same years and the same aspect class; intervals by bootstrap of patches as in 8.6. It shows whether a repeated fire gives less grass, or grass for fewer years, than the first one. It does not change the criterion of Q3 and is reported as exploratory.

The study area rule (6) is unchanged.

**18 December 2026 (refinements before any burn map, index, fire history, sample or label exists; no question, stratum or inference rule of Q2–Q4 changes).** The registration on OSF (https://doi.org/10.17605/OSF.IO/7MDUA) keeps its text; these refinements are repeated in the second registration.

1. *Criterion of Q1* (9). Q1 stays the check of the mapping method. Its pass criterion becomes the accuracy of the burnt class: user's and producer's accuracy, each at least 85%. In a sample drawn around the burn most units are unburnt land that any map gets right, so overall accuracy would pass almost by construction; it is still reported. The sample-size rule of `validation-protocol.md` is unchanged.
2. *Order of work* (8.1). The reference sample of the burn map is labelled before any burn index is computed, as `validation-protocol.md` (5) requires.
3. *Fire history from four instruments* (8.2). The Landsat record of 2000–2026 comes from Landsat 5 TM, Landsat 7 ETM+, Landsat 8 OLI and Landsat 9 OLI-2, which differ in band limits; the bi-monthly mosaics are built from the GLAD Landsat archive, which brings them to a common normalised surface reflectance [14, 22]. One product, not one instrument, keeps the years comparable. Three steps are added to 8.2 before the threshold is fixed or used:
   - *Clear observations.* The number of clear-sky values of every bi-monthly period of every year is counted over the study area. Fires burn mostly in February–April, the cloudiest months, and grass regrows within months, so a long gap can hide a burn. A detection is a drop between two consecutive periods that both have a clear value; the length of the gap is stored with every detection, and burns detected across a gap longer than four months are flagged and reported separately.
   - *Seam between mosaics and scenes.* The mosaics and the Collection 2 Level-2 scenes of 2025–2026 are two products. NBR of both is compared at the same plots over the overlap years (2023–2025); if their mean difference is larger than one tenth of the detection threshold, the scenes are brought to the mosaics by a linear fit, recorded with its coefficients.
   - *Accuracy of the history.* A stratified random sample of 30 m cells (burn detected in a period, no burn detected) is labelled by eye on single Landsat scenes before and after the period (and Sentinel-2 from 2017), without seeing the detection, as burnt, unburnt or unclear. Omission and commission errors of the burnt class are reported for 2000–2011, 2012–2016 and 2017–2026. A period with omission above 30% is reported as incomplete, and the number of fires of plots in that period is reported as a lower bound. Strata and sample size are fixed in the second registration.
4. *Mosaic grid* (7, 8.3). The CDSE collection of the mosaics (`opengeohub-landsat-bimonthly-mosaic-v1.0.1`, checked 16 December 2026) holds 1997–2025 over the study area on a geographic grid (EPSG:4326, cells of 0.00025°, about 20 m east–west and 28 m north–south here; 8-bit, scale 0.004, nodata 255). Plots (30 m × 30 m, EPSG:25829) do not coincide with these cells, so the rule that carries mosaic values to plots is written in `decisions.md` before any value is extracted and repeated in the second registration. The 2025 mosaics join the seam comparison above.
5. *Reason for RBR* (8.1). RBR is kept when the two maps are within one standard error because [15] proposes it as a robust alternative to dNBR and RdNBR; that a relative index suits places with sparse vegetation before the fire, as after a recent fire, is our reasoning, not a finding of [15]. The rule is unchanged.
6. *Limits* (10). Labelling is blind to the fire history and the stratum, not to the burn itself: a fresh burn is visible on the orthophoto, and the comparison with unburnt plots is made after labelling. Bare soil and rock are a condition for erosion and a sign of degradation, not a measure of soil loss; soil loss is not measured.
7. *Reference data on 16 December 2026* (`validation-protocol.md`, 4). The PNOA orthophoto of 2026 is not published, not even as a provisional orthophoto (IGN status page: every product of the 2026 Asturias lot pending). Access to PlanetScope was requested through the Education and Research programme on 16 December 2026 (decision up to three weeks). Labels come from the best source available on the day labelling starts, in the order already set; if only Sentinel-2 is available, every label is flagged and the accuracy is reported as agreement with the same sensor, not independent accuracy.
8. *References.* Reference 4 adds Sentencia 132/2017, the main ruling on the same law, to which Sentencia 147/2017 refers; reference 22 is added.

**15 December 2026 (records completed; no computation, no change of a question, a stratum, a threshold or a criterion).** (1) Changes of 14 December, item (4), said that the reason for 9 years is written into the second registration; that registration does not exist yet, so the reason is recorded here: 9 years is the interval between the 2017 fire and the 2026 fire on the part of the 2026 burn that last burnt in 2017, so a patch of 2017 can be followed for the whole span before it burnt again; and it is longer than the 6 years of the criterion for Q3 (8.6), so grassland that outlasts the criterion is counted. The second registration repeats it. (2) Reference 21: the news address no longer answers (checked 15 December 2026); it is removed, and the comparison viewer stays. (3) Images of 8 and 20 April 2026: both fail rule 4 and are not used for the burn map; for reference labels only their parts outside clouds and cloud shadows of the scene classification are used. `validation-protocol.md` and `data-register.md` now say the same.

**14 December 2026 (wording and references corrected after a full review; no computation, no change of a question, a stratum, a threshold or a criterion).** (1) Section 2: the temperature rise is stated as the source states it, "over the last 50 years", not "between 1970 and 2022". (2) References 7, 8, 10 and 14 aligned with Crossref (year, full title, volume, authors); reference 20 moved to the current address of the same page; reference 21 keeps the viewer, the news page has no current address. (3) Section 11, scope of "every published number": the screening and the numbers of the first lessons (fire records, outlines, areas) have scripts in `code/`; the numbers of the study itself — fire history, plot labels, cover maps, recovery times and models — get a script in `code/` and a table in `results/` before they are written up. Numbers that only describe the inputs in the book (raster sizes, band values at a point) are recomputed in the review of each lesson and are not part of the results. (4) The secondary measure "pasture-years per fire" (13 December) sums the first 9 years after a fire; the reason for 9 and its consequence (with orthophotos up to 2026, only fires up to 2017 contribute nine years) are written into the second registration. (5) The 20 April 2026 image fails rule 4 of the image selection: a small cloud sits over the middle of the burn (`data-register.md`); it is not used for the burn map.

**13 December 2026 (three additions before any computation; no question, stratum, threshold or inference criterion of version 2.1 changes).** At this date no burn map, fire history, sample or label exists. The additions are fixed before the fire history is built and before the plot sample is registered; the second registration repeats them.

1. **Pasture-years per fire, a secondary measure for Q3.** Q3 asks whether fire leaves lasting grassland; it does not say how much grassland one fire gives, which is the quantity a herder weighs against clearing without fire. For each burnt patch and each orthophoto date after the fire: the share of its plots that were shrub-dominant before the fire and are herbaceous-dominant on that date, minus the share of unburnt plots of the same stratum that turned from shrub-dominant to herbaceous-dominant over the same interval. Pasture-years of the patch = the area under this excess share over the first 9 years after the fire (trapezoids between orthophoto dates; negative values kept; the fire date counts as zero excess). Integration stops at the next fire on the patch; patches followed for less than 9 years, or burnt again within 9 years, are listed and left out of the summary. Summary: median over patches with a 95% interval by bootstrap of patches (as in 8.7), for each number of fires where every stratum has at least 8 patches. Same labels, no new data. The answer to Q3 remains the criterion in 8.6; this measure is secondary and is not used to decide Q3.

2. **Historical orthophotos 1956–57, 1968–70 and 2003 (exploratory, descriptive).** The Principado de Asturias publishes orthophotos of the whole region from the AMS (B) flight of March 1956 – September 1957 (0.5 m, grey) and from the flight of 1968–70 (0.5 m, grey; rectified on the current MDT05, so position is not guaranteed where the ground has changed), and an orthophoto of 2003 (0.5 m, colour) [20, 21]. Every plot of the registered sample is labelled on these dates with the same blind protocol and the same 15% repeat. On the grey photos the classes are reduced to woody (shrub and trees), herbaceous, bare (soil and rock) and other; shrub and trees are kept apart only if the interpretation key shows that they separate. Before labelling, each plot is checked against fixed features (roads, buildings, field edges); a plot whose position cannot be confirmed within 15 m on a date is recorded as not visible on that date. Purpose: (a) the state of the slope before the fire history starts (fires before 2000 are unknown): pasture, shrub or woodland in 1956 and 1970; (b) the background trend of woody cover where no fire is known, the main alternative explanation in Q3. Gap found while writing this entry: fires of 2000–2005 have no labelled orthophoto before them in version 2.1. The 2003 orthophoto is labelled with the full classes and gives the pre-fire state for fires of 2004–2005; the flight date of the SIGPAC orthophoto over the study area is checked, and if it predates a fire of 2000–2003 it is used the same way. Fires with no orthophoto before them are counted and left out of Q2 and of the shrub-before condition of Q3. Everything else in this item is descriptive; no inference criterion is set.

3. **Slope chronicle (figures only).** For a fixed set of windows chosen before labelling (the 2026 burn and windows over burnt and unburnt land), image chips are cut from every orthophoto date from 1956–57 to 2026 and from one clear summer Sentinel-2 image per year since 2017, with the same extent, grid and scale, each named with its date and source. They are assembled into a time-lapse animation with the date on every frame. The chronicle illustrates the results; it is not used to answer any question.

**12 December 2026 (data source, no change of method; before any fire-history computation).** Section 7 named the Copernicus Data Space Ecosystem as the source of Landsat 8–9 surface reflectance for 2025–2026. That service holds Landsat 8–9 Collection 2 Level-1 only (top-of-atmosphere, not corrected for the atmosphere; CDSE news of 12 and 16 January and 7 July 2026). Surface reflectance of the same scenes is the USGS Collection 2 Level-2 product, so the source is now USGS EarthExplorer. The years, the sensor, the index and the detection rule (8.2) are unchanged.

**11 December 2026 (wording corrected; no computation, no change of a question, a stratum, a threshold or a criterion).** Found in a review of the book: (1) 8.6, Q3: six years is one and a half times the 4-year recovery seen in Galician heathland, not "twice"; the 6-year rule itself is unchanged. (2) 7 and reference 17: the third PNOA-LiDAR coverage is 2022–2025 (CNIG), not 2022–2026. The version registered on OSF on 7 December 2026 (https://doi.org/10.17605/OSF.IO/7MDUA) keeps the old wording; this note records the difference.

**7 December 2026, evening (version 2.1 completed while writing the OSF registration; no computation).** The OSF Preregistration form asks for exact formulas and model specifications. Those it required and the plan did not yet state are added in 8.7: handling of ties in the dominant class; censoring of patches not recovered and the Kaplan–Meier median; bootstrap details; the three model formulas; coding and scaling; the order of covariate removal if a model fails; no outlier removal; start and stop rules; the illumination formula. None changes a question, a stratum, a threshold or an inference criterion.

**7 December 2026 (version 2.1; before registration, no computation since version 2).** Reading version 2 as a reviewer of the registration showed definitions that were missing; they are fixed now so that they cannot be chosen after seeing results:

1. *Aspect and slope classes* defined (5): four 90° aspect classes and "flat" below 5°; slope below 15°, 15°–30°, above 30°.
2. *Statistics specified* (8.6): bootstrap of patches for intervals; the three mixed models named with their fixed and random effects; summary of recovery times; no correction for multiple comparisons, with the reason.
3. *Data exclusion and missing data* (8.6): rules for plots not visible, plots that change land use, plots with clearing; no imputation.
4. *Exploratory analyses* listed (8.6).
5. *Registration in two steps* (start of the plan; 8.3): the plan now; the sample, patch inventory and sample sizes as a linked second registration before labelling, because files cannot be added to a submitted OSF registration.

**6 December 2026 (version 2; design revised before any computation).** An internal review of version 1 found weaknesses that a referee would raise. Changes and reasons:

1. *Fire history from one method* (8.2). Version 1 built the history from EFFIS, Landsat for 2012 and Sentinel-2 for 2017–2023. EFFIS detection changed over time (7 records for 2000–2015 against 48 for 2016–2026 in the 10 km square), so fire counts would depend on the period. Now one Landsat-based method with a 5 ha minimum for all years, calibrated on known outlines; EFFIS only as a check.
2. *Study area by rule* (6). Version 1 fixed a 10 km square. A screening found about 122 ha burnt three or more times in it (2026 included), too little for the unit of inference. Now the area grows by a rule within Allande and Tineo until each burnt stratum has 8 patches; otherwise strata are merged and Q4 becomes a comparison.
3. *Design named and confounding addressed* (5). Before–after with control at every plot; covariates for where people burn.
4. *Labels checked by repeat and by LiDAR* (8.3); *plot of 30 m* to match Landsat; *recovery threshold* tied to the measured labelling error (8.6).
5. *Q1 framed as a method check* (3), because one burnt area is not a research finding; it validates the mapping used for the fire history.
6. *Independent fire records*: the national fire statistics (EGIF, one record per fire with cause) check the history, so the project does not depend on unpublished data of the administration.
7. *Conceptual model, expectations and users* added (2, 4); *terrain illumination* check (8.4); *statistics* chosen from the patch inventory (8.6); *systematic literature search* before any claim of a gap (1, 9); *OSF registration* before labelling.

Screening numbers used for these changes: `code/` and `results/` (EFFIS records in the 10 km square, 6 December 2026).

**5 December 2026 (data description, no change of method).** The Spanish Forest Map for Asturias describes 2006–2007, not the years just before 2026: it was interpreted on PNOA 2006–2007 orthophotos and published in 2012 (IDEE metadata record ac11b891-6c6c-4458-b89c-2b73f593d019; MITECO data dictionary). The whole 2026 burn lies in one map unit (tesela 260372, shrubland, 17,627 ha). The map is therefore used as the study-area mask and as a coarse description of the slope before the fire series, not as a measurement of the slope; cover at the sample points comes from the orthophotos, as planned.
