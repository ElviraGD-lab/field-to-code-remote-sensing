# Validation protocol for the burnt-area map (Q1)

Version 1, 29 November 2026. Written before the sample is drawn and before any burnt-area map is computed. Changes are dated at the end of this file and in `decisions.md`.

The protocol follows Olofsson et al. (2014) for the design and Stehman (2014) for the estimators, because our strata are not the classes of the final map.

## 1. What is being checked

The map of the area burnt in the fire that started on 6 April 2026 near Bustantigo (Allande, Asturias), made from the Sentinel-2 pair of 3 and 10 April 2026.

**Study area:** the union of the EFFIS burnt area 294223 and our quick outline (`quick_perimeter_Polygon.shp`), with a buffer of 1 km.

**Unit:** one pixel of the Sentinel-2 20 m grid (tile 29TPJ, folder `R20m`).

## 2. What counts as burnt

A unit is **burnt** if fire of April 2026 consumed or scorched the vegetation on more than half of its 20 m × 20 m area.

- **Burnt:** charred or scorched heath, gorse, grass or trees over more than half of the unit.
- **Unburnt:** vegetation not affected by this fire, bare rock, roads, water, buildings, and ground burnt in an earlier fire but not in this one.
- **Unclear:** the reference data do not allow a decision.

Unclear units are reported. The area is computed twice, counting them once as burnt and once as unburnt, and both figures are published.

## 3. Sample

- **Design:** stratified random sample of units.
- **Strata**, built from the quick outline only (drawn before any index was computed):
  1. *inside*: units more than 60 m inside the quick outline;
  2. *edge*: units within 60 m of the quick outline, on either side (three pixels each way);
  3. *outside*: the rest of the study area.
- **Sample size:** computed from the areas of the three strata with the sample-size formula for stratified random sampling given by Olofsson et al. (2014), for a target standard error of overall accuracy of 0.02, with at least 75 units in each stratum. The stratum areas, the assumed accuracies, the resulting sizes and the random seed are recorded in `decisions.md` before the draw.
- **The sample file** (unit centre coordinates, stratum, no labels) is committed to `results/` before any unit is labelled.

## 4. Reference data

For each unit the label comes from the best source available, in this order, and the source is recorded:

1. **Aerial orthophoto of the 2026 national flight** (PNOA; flight over Asturias from 5 July to 19 September 2026 according to the PNOA project status table), if it is published by the time the units are labelled. It was flown three to five months after the fire: charred shrub stems and bare ground are expected to be still visible, new grass may hide lightly burnt ground. This limit is reported.
2. **PlanetScope images** (about 3 m) of April 2026, if access has been granted by the time the units are labelled.
3. **Sentinel-2 10 m bands** of 3, 8, 10 and 20 April 2026, in true colour and in false colour. This is the same sensor as the map, so it is not independent; units labelled only from this source are flagged, and the accuracy is also reported without them.

## 5. Labelling

- The interpreter is the author.
- Labels are made **before** the burnt-area maps (dNBR, RBR, classification) are produced, and without looking at any burn index.
- Every unit is labelled twice, on different days, in a different random order. The agreement between the two rounds is reported. A unit with two different labels is looked at a third time; if still undecided, it is *unclear*.
- For each unit we record: label, source, date of labelling, and one line of what was seen.

## 6. Field visit

The field visit is a separate check, not part of the area estimate.

- Before the visit we list the sample units that lie within 100 m of a road or path. These are visited; they are a subset chosen by access, not at random.
- At each unit: position accuracy of 5 m or better, photographs in the four directions and of the ground, and the label burnt / unburnt / edge / unclear with what was seen (charcoal, burnt stems, regrowth cover in steps of 25%, type of vegetation, slope aspect).
- The field labels are compared with the office labels of the same units. The agreement is reported with the number of units; it tells us how far the office labels can be trusted.
- Additional points outside the sample (where the public outlines disagree, north and south slopes) are described in the book but do not enter any estimate.

The visit takes place eight months after the fire: it cannot measure burn severity, and it is not used for that.

## 7. Analysis

- Error matrix in proportions of area, with the estimators of Stehman (2014) for strata that differ from the map classes.
- User's and producer's accuracy of the burnt class, overall accuracy, each with its standard error.
- **Burnt area with a 95% confidence interval**, estimated from the reference labels, for each map (each threshold and the classifier).
- The pass criteria are those of `analysis-plan.md` (overall accuracy at least 85%; otherwise the causes are analysed, nothing is tuned).
- Kappa is not reported.

## 8. Limits stated in advance

- No reference source is perfect: the orthophoto is late, PlanetScope has less spectral information, Sentinel-2 10 m is the same sensor.
- One interpreter: the two labelling rounds measure consistency, not correctness.
- Units of 20 m at the edge of the burn are mixed by nature; the *edge* stratum exists to measure exactly this.

## References

- Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., Wulder, M. A. (2014). Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148, 42–57. https://doi.org/10.1016/j.rse.2014.02.015
- Stehman, S. V. (2014). Estimating area and map accuracy for stratified random sampling when the strata are different from the map classes. *International Journal of Remote Sensing* 35, 4923–4939. https://doi.org/10.1080/01431161.2014.930207

## Changes

**1 December 2026 (before the sample is drawn).** The field visit is cancelled and section 6 no longer applies: eight months after the fire it cannot measure severity, and its points, chosen by access, never entered the area estimate. Three maps are assessed with the same sample: the dNBR threshold, the RBR threshold and the unsupervised classification. Access to PlanetScope images is being requested.

**30 November 2026 (before the sample is drawn).** Flight dates of the 2026 orthophoto completed from the PNOA status table; the rule for choosing the reference source made explicit: the best source available on the day the labelling starts is used, and that day and the sources available are recorded in `decisions.md`.
