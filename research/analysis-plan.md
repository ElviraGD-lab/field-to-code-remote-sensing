# Research plan

**What repeated fires do to a mountain slope in Asturias: does the shrub come back, does pasture stay, or does bare ground open up, and how many years does it take?**

Version 1, 4 December 2026. Written before any burn-area, land-cover or time-series computation. Any later change is listed under *Changes* at the end, with its date and reason, and results are then reported under both versions.

## 1. The problem

**Fire as a way to make pasture.** In Asturias most of the burnt area comes from fires set on purpose. In 2024 the regional fire investigation teams wrote 86 reports; 79% of the investigated burnt area came from intentional fires, and of that area 29% was burnt by shepherds and livestock farmers to renew pasture and 33.7% by agricultural burns left to spread [1]. Fire is used in winter and spring: of the 2,693 burnt areas of Asturias in the EFFIS database (2000 to October 2026), 64% of the burnt area burned in February, March and April [2]. Pastoral fire has shaped these mountains for about a thousand years [3].

**The rules changed.** Since 2017 the regional forest law no longer requires burnt land to be closed to grazing, except wooded land [4].

**The slopes may be degrading.** Soil loss after fire grows with the share of bare ground [5]. In a natural park of southern Galicia, rocky and sparsely vegetated areas grew between 2010 and 2020 where fires recurred [6]; in shrublands of north-western Spain, two fires within ten years did not change soil loss or regrowth compared with one [7]. The evidence disagrees.

**The background is changing too.** Shrub spreads over mountain pastures of northern Spain without fire, as people leave and livestock declines [8]. Mean temperature in Asturias rose by about 1.5 °C between 1970 and 2022 [9].

**What is missing.** Field studies in Galicia, León and the Pyrenees describe regrowth after single fires on plots [10–13]. We did not find a landscape-scale measurement, over two decades or more, of what grows back after repeated pasture fires in the mountain heathlands of Asturias. A short search is not a systematic review; a full review is made before any result is written up.

## 2. Questions

- **Q1.** What burned in the fire of 6 April 2026 near Bustantigo (Allande and Tineo), how large is the burnt area with a 95% confidence interval, and was it shrub or grassland before the fire? This is the first step: it fixes where the slope burned in 2026.
- **Q2.** How many years after a fire does shrub cover return to its pre-fire level? This is the cycle after which the slope is ready to burn again.
- **Q3.** Does fire leave lasting grassland where shrub was? This is the claim behind pasture burning.
- **Q4.** Does the share of bare ground and rock grow with the number of fires? This is the question of slope degradation.

## 3. Study area

A square of 10 km × 10 km centred on the centroid of the EFFIS burnt area 294223 (43.3468° N, 6.6746° W), limited to non-forest natural land (shrub, heath, grassland, rock) and to elevations from 400 to 1,200 m. The 2026 burn spans about 460–1,090 m. The square holds patches burnt 0, 1, 2 and 3 times since 2000 and unburnt land of the same kind for comparison. The exact mask (from the Spanish Forest Map MFE25 and the terrain model) is committed before the sample is drawn.

## 4. Data

| Data | Source | Use |
|---|---|---|
| Sentinel-2 L2A, tile T29TPJ, relative orbit R037 | Copernicus Data Space Ecosystem | burn map 2026; fire outlines 2017 and 2022–2023; cover maps 2017–2026 |
| Landsat bi-monthly mosaics, 30 m, surface reflectance with a clear-sky mask, 1997–2024 [14] | Copernicus Data Space Ecosystem | year-by-year trajectory of each sample point between orthophoto dates and before Sentinel-2; fire outline 2012 |
| PNOA orthophotos 2006, 2009, 2011, 2014, 2017, 2020, 2023 (25–50 cm) and 2026 (flown 5 July – 19 September 2026, pending); SIGPAC 1997–2003 and the 1956–57 flight as context | IGN, historical PNOA service | reference cover at the sample points |
| EFFIS burnt areas 2000–2026 | European Forest Fire Information System | fire history (first version) |
| VIIRS active fires (375 m), 2012–2026 | NASA FIRMS | date of the 2026 fire; fires missing from EFFIS |
| MDT02 terrain model (2nd coverage) | CNIG | slope, aspect, elevation mask |
| Spanish Forest Map 1:25,000 (MFE25) | MITECO | vegetation in 2006–2007 (PNOA 2006–2007 orthophotos; published 2012); study-area mask |
| Municipal boundaries (concejos) | IDEAS, Principado de Asturias | location of the burn |
| Station records | AEMET | weather of the first years after each fire |

Every file used is listed in `data-register.md` with its source, date and checksum.

## 5. Methods

### 5.1 Burn map of 2026 (Q1)

Image pair: 3 April 2026 (pre-fire) and 10 April 2026 (post-fire), chosen by `image-selection-criteria.md`. Bands on one 20 m grid. NBR = (B8A − B12) / (B8A + B12); dNBR = NBR(pre) − NBR(post); RBR = dNBR / (NBR(pre) + 1.001) [15]. Clouds, shadows and water are masked; the scene classification (SCL) is checked against the images before it is used, and where it fails a manual mask is drawn. A threshold for each index is chosen from the index values over unburnt land and over the core of the burn and is recorded before the accuracy sample is labelled.

Two maps are compared, dNBR and RBR. The map with the higher accuracy of the burnt class is kept; if the two differ by less than one standard error, RBR is kept, because it is designed for places with little vegetation before the fire, which is where reburns happen [15]. Burns of other years and false detections are removed with an outline drawn on the images; the map is turned into an outline and its area is computed on the WGS 84 ellipsoid. Accuracy and the area with a 95% confidence interval follow `validation-protocol.md`.

What burned (shrub or grassland) is read at the sample points of section 5.3 on the orthophoto of 2023, the last before the fire.

### 5.2 Fire history

For each place in the study area: the number of fires since 2000 and the year of the last one. First version from EFFIS outlines. Then replaced by our own outlines made with the method of 5.1: Sentinel-2 for 2017 and 2022–2023, Landsat for 2012. VIIRS active-fire points from 2012 outside any outline are inspected on the images to find fires missing from EFFIS. Burns visible on the orthophotos but absent from all sources are recorded as such. Fires before 2000 are not known and are reported as a limit.

### 5.3 Reference cover from orthophotos (Q1–Q4)

**Sample.** Points drawn at random in the study area, stratified by the number of fires since 2000 (0, 1, 2, 3 or more) and, for burnt strata, by years since the last fire; at least 100 m apart; at least 50 points per stratum where the stratum is large enough, otherwise all of it. The sample file (coordinates and stratum, no labels) is committed before any point is labelled.

**Labelling.** At each point and orthophoto year, a circle of 10 m radius is interpreted: cover of shrub, herbaceous, bare soil or rock, trees, other, in steps of 10%; the dominant class is the largest. An interpretation key with examples is written before labelling. The interpreter does not see the fire-history layer while labelling. The flight date of each orthophoto over the area is recorded, because grass looks different in spring and in late summer. A random 10% of points is labelled again at least a week later; agreement is reported.

### 5.4 Trajectories between orthophoto dates

At each sample point, NDVI and NBR from the Landsat bi-monthly mosaics (1997–2024) and from Sentinel-2 (2017–2026). Only observations marked clear by the clear-sky mask are used; gap-filled values are not. The trajectories describe what happens between orthophoto dates; the answers to Q2–Q4 rest on the orthophoto labels.

### 5.5 Cover maps

Whether Sentinel-2 separates grass from shrub on this slope is checked first, from the spectra and the seasonal course at labelled points (season, red-edge, short-wave infrared [16]); an unsupervised k-means is used only to see which groups the slope shows. If the classes separate, a random forest is trained on labelled points and checked on separate points; otherwise the maps are reduced to vegetation and bare ground. The accuracy of every map is reported. The maps give the area of each class and the years between flights; they do not replace the point labels.

### 5.6 Measures and criteria

- **Q2.** Shrub cover against years since the last fire. Recovery time of a patch: years until the median shrub cover of its points reaches the pre-fire median minus 10 percentage points. Unburnt points over the same years give the background trend.
- **Q3.** Share of points that were shrub-dominant before a fire and are herbaceous-dominant 6 years or more after it, against the share of unburnt points that turned from shrub to herbaceous over the same years. Lasting grassland is reported if the burnt share exceeds the unburnt share and the 95% interval of the difference excludes zero.
- **Q4.** Bare soil and rock cover against the number of fires, at the same time since the last fire (± 2 years) and the same aspect class. An increase is reported if the trend is positive and its 95% interval excludes zero.
- **Unit of inference.** The fire patch: points inside one patch are not independent. Intervals come from a bootstrap over patches; numbers of points are reported but not used as the sample size.

## 6. Checks

| Check | Pass if |
|---|---|
| Surface reflectance range | values roughly 0–1 after the offset of the processing baseline |
| Clear image | no clouds, shadows, haze or snow over the area of interest (visual, true colour and short-wave infrared) |
| Burn map accuracy (Q1) | overall accuracy ≥ 85%; otherwise the causes are analysed and reported, nothing is tuned to pass |
| Repeat labelling | agreement reported for every class; classes with agreement below 80% are merged and the merge is reported |
| Cover map accuracy | user's and producer's accuracy reported for every class |
| Negative control | unburnt points: the change of shrub, herbaceous and bare cover over the period is reported next to every burnt result |
| Landsat and Sentinel-2 overlap | over 2017–2024, the trajectories of the two sensors at the same points are compared before they are joined |

## 7. Expectations stated before the computation

In Galician heathland, shrub cover reached its pre-fire value four years after a fire [10]; in the Pyrenees, shrub returned about 15 years after a single burn and fire did not turn shrubland into grassland [12]; clearing restored Pyrenean grassland better than burning [13]. For bare ground the evidence disagrees [6, 7]. Any outcome is a result: lasting grassland, no lasting grassland, or "cannot be told with these data".

## 8. Limits stated in advance

- Grazing intensity is not measured; it is the main limit for Q3.
- Clearing without fire is recorded when seen on the orthophotos.
- Fires before 2000 are unknown.
- Orthophotos are a few years apart and flown in different months.
- One landscape is a case, not a rule. Climate effects cannot be separated with one landscape and are reported as context.

## 9. Tools and formats

Image processing in SNAP 14 (one grid, two dates in one product, spectra, indices, masks, k-means, random forest); vectors, terrain, fire history, orthophoto interpretation, sample and areas in QGIS 4.4; image search and time series in Copernicus Browser. SNAP products are kept in BEAM-DIMAP while processing; every result is stored as GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage. Every published number is recomputed by a script in `code/` and stored in `results/`.

## References

1. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data of 2024). https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519
2. EFFIS burnt areas database, Asturias, 2000–2026; attributes retrieved 19 November 2026 (`data-register.md`).
3. Morales-Molino, C. et al. (2022). Millennial land use explains modern high-elevation vegetation in the submediterranean mountains of Southern Europe. *Journal of Biogeography*.
4. Tribunal Constitucional, Sentencia 147/2017 on Ley del Principado de Asturias 2/2017. https://hj.tribunalconstitucional.es/HJ/fr/Resolucion/GetDocumentResolucion/25534
5. Vega, J. A. et al. (2005). Throughfall, runoff and soil erosion after prescribed burning in gorse shrubland in Galicia. *Land Degradation and Development*.
6. García-Redondo, C. et al. (2024). Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science*.
7. Fernández, C. (2022). Soil fire severity is more relevant than fire frequency in shrublands of NW Spain. *Journal of Environmental Management*.
8. González Díaz, J. A. et al. (2018). Dynamics of rural landscapes in marginal areas of northern Spain. *Land Degradation and Development*.
9. Cátedra de Cambio Climático, Universidad de Oviedo; article by the authors in El Debate, 21 May 2025. https://www.eldebate.com/sociedad/sociedad-medio-ambiente/20250521/asturias-dirige-hacia-escenario-climatico-precedentes_299375.html
10. Fernández, C. et al. (2016). Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems*.
11. Huerta, S. et al. (2022). Resilience of Mediterranean communities to fire depends on burn severity and type of ecosystem. *Fire Ecology*.
12. Mora, J. L. et al. (2022). Fire does not transform shrublands of *Echinospartum horridum* into grasslands in the Pyrenees. *Journal of Environmental Management*.
13. Alados, C. L. et al. (2019). Clearing vs. burning for restoring Pyrenean grasslands after shrub encroachment. *Cuadernos de Investigación Geográfica*.
14. Consoli, D. et al. (2024). A computational framework for processing time-series of earth observation data. *PeerJ* 12: e18585. Collection description: https://documentation.dataspace.copernicus.eu/Data/ComplementaryData/Landsat_Bi_monthly_Mosaics.html
15. Parks, S. A., Dillon, G. K., Miller, C. (2014). A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3), 1827–1844.
16. Bayle, A. et al. (2019). Improved mapping of mountain shrublands using the Sentinel-2 red-edge band. *Remote Sensing*.

References 3, 5–8 and 10–16 were found from abstracts; full texts and DOIs are checked before any result is written up.

## Changes

**5 December 2026 (data description, no change of method).** The Spanish Forest Map for Asturias describes 2006–2007, not the years just before 2026: it was interpreted on PNOA 2006–2007 orthophotos and published in 2012 (IDEE metadata record ac11b891-6c6c-4458-b89c-2b73f593d019; MITECO data dictionary). The whole 2026 burn lies in one map unit (tesela 260372, shrubland, 17,627 ha). The map is therefore used as the study-area mask and as a coarse description of the slope before the fire series, not as a measurement of the slope; cover at the sample points comes from the orthophotos (5.3), as planned.
