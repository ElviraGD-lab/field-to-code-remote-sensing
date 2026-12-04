# Decisions

Why the project is designed the way it is. Each entry states what was decided and why. New entries are added at the top with their date. Findings marked *screening* are not results.

## 4 December 2026 — design of the project

**Start from the problem.** The project starts from a problem of Asturias — fires set to renew pasture, and the fear that repeated fires leave bare, eroding slopes — and asks what actually grows back (`analysis-plan.md`, section 1). Methods are chosen for that question and by current good practice, nothing else.

**One slope, read through time.** The slope near Bustantigo (Allande and Tineo) burned on 6 April 2026 and, according to EFFIS, also in 2012, 2017 and 2022–2023. Within the 2026 burn, the last earlier fire was in 2017 on 46% of the area, in 2012 on 38%, in 2022–2023 on 5%, and 12% has no EFFIS record since 2000 (*screening*: EFFIS outlines only, 3 December 2026). The slope therefore holds places burnt 0 to 3 times, next to each other, under the same climate.

**Not the 2026 burn alone.** Inside the 2026 burn each class of "last fire" is one to five contiguous patches, so class differences would be confounded with place (*screening*, same date: mean aspect about 112° for the unburnt patches against 290–322° for the others). The study area is therefore a 10 km × 10 km square with other burns and unburnt land of the same kind, and the fire patch is the unit of inference.

**Two eyes.** Answers rest on orthophoto interpretation at random points, because shrub, grass and bare ground are seen directly at 25–50 cm. The IGN historical PNOA service returns imagery over the burn for 2006, 2009, 2011, 2014, 2017, 2020 and 2023, for SIGPAC (1997–2003) and the 1956–57 flight (checked 3 December 2026); the 2026 flight is pending. Satellites give the area and the years between flights: Sentinel-2 from 2017, and Landsat bi-monthly mosaics from 1997 to 2024 (30 m surface reflectance with a clear-sky mask, available in the Copernicus Data Space Ecosystem). Only clear-sky Landsat values are used, because about 40% of the mosaic values are filled by computation.

**Burn map of 2026: two indices, not a classifier zoo.** The standard for burn mapping is a burn index with a threshold, checked against reference data. We compare dNBR and RBR and keep the better; RBR is designed for places with little pre-fire vegetation, which is the case of reburns. Unsupervised k-means is used only to explore which cover groups the slope shows.

**Fire history beyond EFFIS.** EFFIS maps fires from MODIS and may miss small pasture burns. Our own outlines replace EFFIS for 2012 (Landsat), 2017 and 2022–2023 (Sentinel-2), and VIIRS active-fire points from 2012 are used to look for fires that EFFIS does not record. EFFIS records whose bounding boxes intersect the 2026 burn: 248890 (9 August 2005), 8736 (30 March 2012), 10242 (20 April 2017), 11461 (15 October 2017), 45519 (18 November 2020), 48042 and 48043 (24 March 2021), 48685 (3 April 2021), 201504 (2 January 2022), 201501 (7 May 2022), 214237 (29 March 2023) — candidates, checked against the outlines in the work.

**No field campaign.** Cover over two decades cannot be measured in the field today; it is read on the orthophotos. A field visit months after the fire would not measure burn severity either.

**Tools by step.** Image processing in SNAP 14 (made for Sentinel-2 products: one grid for bands of three resolutions, two dates in one product, spectra, indices, masks, k-means, random forest); vectors, terrain, fire history, orthophoto interpretation, sample and areas in QGIS 4.4 (its built-in k-means works on vector points only); search and time series in Copernicus Browser. The same work in code is the subject of the book *Cloud Native* of the series.

**Formats.** BEAM-DIMAP only while processing in SNAP; every result in GeoTIFF (Cloud Optimized GeoTIFF) or GeoPackage.

**Publication.** If there is a result, it is submitted to a peer-reviewed journal; the journal is chosen by the result.
