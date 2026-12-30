# Results

One file per published result, as a plain CSV table: the first row holds the column names. The input files are named as in `../data-register.md`; the commit is the one that last changed the file.

Results:

- `area_effis_294223.csv` - area and perimeter of the EFFIS burnt area 294223.
- `area_by_concejo_294223.csv` - areas of the EFFIS burnt area 294223 by concejo, their sum and the areas of Allande and Tineo.
- `border_allande_tineo.csv` - the Allande-Tineo border inside the burn: length, sensitivity of the split, legal status and distance to the IGN line.
- `area_by_mfe25_294223.csv` - pieces of the burnt area 294223 by MFE25 tesela with their attributes, sum check and the size of tesela 260372.
- `last_fire_classes_294223.csv` - classes of the last earlier fire on burn 294223 from the EFFIS file, with the sum check; screening, not study strata.
- `reference_sample_2026-12-19.csv` - the 225 units of the reference sample for the check of the 2026 burn map: stratum, random point, centre of its 20 m Sentinel-2 pixel (`../validation-protocol.md`, section 3; drawn in QGIS, seed 20260406; `../decisions.md`, 19 and 20 December 2026). No labels.
- `reference_labels_round1_2026-12-20.csv` - round 1 of the reference labels of the same 225 units: label (burnt, unburnt, unclear), what was seen, source and date (`../validation-protocol.md`, sections 2, 4, 5; `../decisions.md`, 20 December 2026, evening). Labelled before any burn index or map of 2026; round 2 follows on another day.
- `reference_labels_2026-12-21.csv` - the reference labels of the 225 units, both rounds and the final label (`../validation-protocol.md`, section 5; column names: `../decisions.md`, 22 December 2026). Round 1 from 20 December 2026 (after the entry of 22:22 in `../decisions.md`) to 00:58 on 21 December; round 2 from the evening of 21 December to about 00:15 on 22 December, in another random order with round 1 hidden, after a night's sleep (about 20 hours later); third look on 22 December before 00:29. `round1_date` and `round2_date` give the day each round started. The rounds agree on 224 of 225 units (99.6%; one person against themselves, a measure of consistency, not of correctness); the one disagreement (unit 65: unclear, then burnt) was looked at a third time with both rounds hidden and stays unclear. Final labels: burnt 109, unburnt 110, unclear 6. In five units (2, 20, 120, 129, 144) the round 2 note said "charred on half or less" while the label is burnt in both rounds (a wrong item picked in the list); on 22 December 2026, before any burn index and knowing both labels, these units were looked at again and `note_final` was set to "charred on most of the unit". Labels and `note_round2` are unchanged. Committed before any burn index or map of 2026 (lesson 4.7 had read the two NBR bands at three other pixels: `../decisions.md`, 22 December 2026).
- `burn_map_check_2026.csv` - check of the dNBR and RBR burn maps of 2026 against the reference labels: counts by stratum, label and map value; user's, producer's and overall accuracy of the burnt class with standard errors (stratified ratio estimators); area mapped inside the check area; burnt area from the sample with its 95% interval, unclear units counted as burnt and as unburnt (`../decisions.md`, 25 December 2026). The book page computes the area with rounded intermediate steps and gives 0.1 ha less.
- `esfire30_check_allande_tineo.csv` - check of the ESFire30 fire history on Allande and Tineo: polygons of 1985-2025 by year, EFFIS outlines of 2016-2025 and the part covered by ESFire30 of the same year, EFFIS outlines missed, VIIRS points farther than 375 m from any ESFire30 polygon (`../decisions.md`, 26 December 2026).
- `fire_history_by_n_fires.csv` - places of the fire history 1985-2026 and their area by number of fires, including the parts of fires outside Allande and Tineo (`../decisions.md`, 27 December 2026, morning).
- `fire_history_2026_burn.csv` - the land of the 2026 burn by the number of earlier fires since 1985.
- `study_area_patches.csv` - inventory of the 209 fire patches of at least 5 ha in the 10 km study area: fire years, number of fires, last year, area (ha, planar EPSG:32629) and centroid (`../decisions.md`, 27 December 2026).
- `study_area_summary.csv` - the numbers of the study area: square, land of the study, burnt land, connected pieces, patches by stratum, small pieces, the patch at the point below Bustantigo.
- `fire_calendar_by_year.csv` - area burnt per year on the land of the study, 1985-2026 (`../decisions.md`, 30 December 2026).
- `fire_calendar_burnt_land.csv` - the burnt land of the study by number of fires and by year of the last fire.
- `fire_calendar_interval.csv` - land that burnt twice or more by the interval between the last fire and the one before it, with the cumulative share.
- `fire_calendar_months_effis.csv` - EFFIS outlines of 2017-2024 that touch the 10 km square by month: number of fires and area of the whole outlines.
- `third_coverage_flight_days.csv` - points of every sheet of the third laser coverage by flight day, from the GPS time of the points (`../data-register.md`).
- `reference_areas.csv` - the reference areas for the grass and bare thresholds: 20 of bare ground, 20 of grass and 20 of shrub, chosen on the orthophotos with the NDVI layers switched off. Centre in EPSG:32629, quarter of the 10 km square (1 north-west, 2 south-west, 3 north-east, 4 south-east), side of the area (15 m) and of the guard square around it (21 m). No guard square touches the burnt land of the study or the burn of 2026 (`../analysis-plan.md`, *Changes*, 30 December 2026, late night).

Screening tables (not results; used only for design decisions):

- `screening_effis_study_square.csv` — EFFIS records 2000–2026 in the 10 km square of plan version 1; used for the design revision of 6 December 2026.
