# Code

Scripts that recompute the numbers published in the book and in `../results/`.

- One script per result. The script name, its inputs (as listed in `../data-register.md`) and its output file are written at the top of the script.
- A script reads the original files and writes only to `../results/`.
- The published numbers come from the steps of the book, done in QGIS, SNAP and Copernicus Browser (rule 2 in `../README.md`). These scripts are checks of those steps on the same input files: if a script and the book disagree, the difference is found and explained in `../decisions.md` before anything is published.

Scripts:

- `screening_effis_study_square.py` - screening for the design revision of 6 December 2026: EFFIS records 2000-2026 in the 10 km square and land area by number of fires (not a result).
- `area_effis_294223.py` - area (ellipsoid WGS 84 and plane UTM 29N), perimeter, parts and vertices of the EFFIS burnt area 294223; book page "One fire in open sources".
- `area_by_concejo_294223.py` - areas of the EFFIS burnt area 294223 cut by the IDEAS concejo boundaries (ellipsoid WGS 84 and plane UTM 29N), sum check, and areas of the two whole concejos; book page "Whose land".
- `border_allande_tineo.py` - length of the Allande-Tineo border inside the burn, hectares moved by one metre of border shift, and comparison of the IDEAS border with the IGN national register (legal status, distance between the lines); book page "Whose land".
- `area_by_mfe25_294223.py` - the MFE25 forest map under the EFFIS burnt area 294223: invalid geometries, areas of the pieces by tesela (ellipsoid WGS 84), sum check, size of the tesela that holds the burn; book page "What grew before the fires".
- `last_fire_classes_294223.py` - EFFIS burnt areas that touch burn 294223 and the burn split by the last earlier fire (screening with the EFFIS file, which starts in 2016; not the fire history of the study); book page "The slope has burnt before".
- `burn_map_check_2026.py` - counts, accuracies with standard errors and burnt area with its interval for the two 2026 burn maps against the reference labels, and the area each map draws inside the check area; book page "Can we trust the map?".
- `esfire30_check.py` - ESFire30 polygons on Allande and Tineo, the share of EFFIS outlines of 2016-2025 covered by ESFire30 of the same year, missed outlines and VIIRS points far from any ESFire30 polygon; book page "ESFire30: a ready-made fire history".
- `fire_history_patches.py` - fire history of every place 1985-2026 (ESFire30 and the 2026 burn, overlay, aggregation by shape) and the fire patches of the 10 km study area (non-forest land 400-1200 m, dissolve by fire years, patches of at least 5 ha); book pages "How many times and when every place burnt" and "Patches and the boundary of the study area".
- `fire_calendar.py` - fire calendar of the land of the study: area burnt per year, burnt land by number of fires and by year of the last fire, interval between the last two fires of a place, months of the EFFIS outlines; book page "The fire calendar of the slope".
- `third_coverage_flight_days.py` - flight days of the 102 sheets of the third laser coverage from the GPS time of the points.
