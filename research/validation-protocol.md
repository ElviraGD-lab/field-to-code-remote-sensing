# Validation protocol for the burn map of 2026 (Q1)

Version 1, 4 December 2026. Written before the sample is drawn and before any burn map is computed. Any later change is listed under *Changes* with its date and reason.

The design follows Olofsson et al. (2014); the estimators follow Stehman (2014), because the strata are not the classes of the final maps.

## 1. What is checked

The two maps of the area burnt in the fire that started on 6 April 2026 near Bustantigo (Allande and Tineo, Asturias), made from the Sentinel-2 pair of 3 and 10 April 2026: the dNBR map and the RBR map (`analysis-plan.md`, 5.1).

**Area checked:** the EFFIS burnt area 294223 with a buffer of 1 km.

**Unit:** one pixel of the Sentinel-2 20 m grid (tile T29TPJ).

## 2. What counts as burnt

A unit is **burnt** if the fire of April 2026 consumed or scorched the vegetation on more than half of its 20 m × 20 m area.

- **Burnt:** charred or scorched heath, gorse, grass or trees over more than half of the unit.
- **Unburnt:** vegetation not affected by this fire, bare rock, roads, water, buildings, and ground burnt in an earlier fire but not in this one.
- **Unclear:** the reference data do not allow a decision.

Unclear units are reported. The area is computed twice, counting them once as burnt and once as unburnt, and both figures are published.

## 3. Sample

- **Design:** stratified random sample of units.
- **Strata**, built from the EFFIS outline 294223, which is independent of our maps:
  1. *inside*: units more than 60 m inside the outline;
  2. *edge*: units within 60 m of the outline, on either side (three pixels each way);
  3. *outside*: the rest of the area checked.
- **Sample size:** from the areas of the three strata with the sample-size formula for stratified random sampling of Olofsson et al. (2014), for a target standard error of overall accuracy of 0.02, with at least 75 units in each stratum. Stratum areas, assumed accuracies, resulting sizes and the random seed are recorded in `decisions.md` before the draw.
- **The sample file** (unit centres, stratum, no labels) is committed to `results/` before any unit is labelled.

## 4. Reference data

The label of each unit comes from the best source available on the day labelling starts, in this order; the source of every label and that day are recorded:

1. **PNOA orthophoto of 2026** (flight over Asturias from 5 July to 19 September 2026), if published. It was flown three to five months after the fire: charred shrub stems and bare ground should still be visible; new grass may hide lightly burnt ground. This limit is reported.
2. **PlanetScope images** (about 3 m) of April 2026, if access is granted.
3. **Sentinel-2 10 m bands** of 3, 8, 10 and 20 April 2026, in true and false colour. On 8 and 20 April only the parts outside clouds and cloud shadows of the scene classification (SCL) are used; both images fail rule 4 of the image selection and are not used for the burn map (`data-register.md`). This is the same sensor as the maps, so it is not independent: units labelled only from this source are flagged, and accuracy is also reported without them.

## 5. Labelling

- Labels are made **before** the burn maps are produced, without looking at any burn index.
- Every unit is labelled twice, on different days, in a different random order. Agreement between the rounds is reported. A unit with two different labels is looked at a third time; if still undecided, it is *unclear*.
- For each unit we record: label, source, date, and one line on what was seen.

## 6. Analysis

- Error matrix in proportions of area, with the estimators of Stehman (2014).
- User's and producer's accuracy of the burnt class and overall accuracy, each with its standard error, for each map.
- **Burnt area with a 95% confidence interval** for each map.
- Pass criterion: overall accuracy at least 85% (`analysis-plan.md`, section 6); otherwise the causes are analysed and reported, nothing is tuned.
- Kappa is not reported.

## 7. Limits stated in advance

- No reference source is perfect: the orthophoto is late, PlanetScope has fewer bands, Sentinel-2 10 m is the same sensor.
- One interpreter: the two rounds measure consistency, not correctness.
- Units at the edge of the burn are mixed by nature; the *edge* stratum exists to measure this.

## References

- Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., Wulder, M. A. (2014). Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148, 42–57. https://doi.org/10.1016/j.rse.2014.02.015
- Stehman, S. V. (2014). Estimating area and map accuracy for stratified random sampling when the strata are different from the map classes. *International Journal of Remote Sensing* 35, 4923–4939. https://doi.org/10.1080/01431161.2014.930207

## Changes

**20 December 2026** (before any label and before any burn map). The sample of section 3 was drawn on 19 December 2026; its stratum areas, assumed accuracies, size and seed were recorded in `decisions.md` on 20 December 2026, after the draw, not before as section 3 requires. All of them were fixed in advance by this protocol and the plan, and the draw is reproduced exactly with seed 20260406 (225 of 225 units). The assumed accuracy in each stratum is the expected share of its dominant class (0.5 at the edge). Cross-references: in section 1, `analysis-plan.md` 5.1 means 8.1; in section 6, section 6 of the plan means section 9. The label source and the day labelling starts are recorded in `decisions.md` before the first label (section 4).

**18 December 2026** (before any map, sample or label exists). Pass criterion of section 6: user's and producer's accuracy of the burnt class, each at least 85%, instead of overall accuracy; overall accuracy is still reported. Reason: in a sample drawn around the burn most units are unburnt land that any map gets right. On 16 December 2026 the 2026 orthophoto was not published and access to PlanetScope was requested (Education and Research programme); if only Sentinel-2 is available when labelling starts, every label is flagged and the result is reported as agreement with the same sensor (section 7). Details: `analysis-plan.md`, *Changes* of 18 December 2026.
