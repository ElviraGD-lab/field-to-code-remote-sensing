# Results

One file per published result, as a plain CSV table: the first row holds the column names. The script that writes each file, and through it the input files (by their names in `../data-register.md`), is given in the list below; the commit is the one that last changed the file.

Results:

- `area_effis_294223.csv` - area and perimeter of the EFFIS burnt area 294223 (`../code/area_effis_294223.py`).
- `area_by_concejo_294223.csv` - areas of the EFFIS burnt area 294223 by concejo, their sum and the areas of Allande and Tineo (`../code/area_by_concejo_294223.py`).
- `border_allande_tineo.csv` - the Allande-Tineo border inside the burn: length, sensitivity of the split, legal status and distance to the IGN line (`../code/border_allande_tineo.py`).
- `area_by_mfe25_294223.csv` - pieces of the burnt area 294223 by MFE25 tesela with their attributes, sum check and the size of tesela 260372 (`../code/area_by_mfe25_294223.py`).
- `last_fire_classes_294223.csv` - classes of the last earlier fire on burn 294223 from the EFFIS file, with the sum check (`../code/last_fire_classes_294223.py`); screening, not study strata.
- `reference_sample_2026-12-19.csv` - the 225 units of the reference sample for the check of the 2026 burn map: stratum, random point, centre of its 20 m Sentinel-2 pixel (`../validation-protocol.md`, section 3; drawn in QGIS, seed 20260406; `../decisions.md`, 19 and 20 December 2026). No labels.
- `reference_labels_round1_2026-12-20.csv` - round 1 of the reference labels of the same 225 units: label (burnt, unburnt, unclear), what was seen, source and date (`../validation-protocol.md`, sections 2, 4, 5; `../decisions.md`, 20 December 2026, evening). Labelled before any burn index or map of 2026; round 2 follows on another day.
- `reference_labels_2026-12-21.csv` - the reference labels of the 225 units, both rounds and the final label (`../validation-protocol.md`, section 5). Round 1 on 20 December 2026 (finished after midnight), round 2 on the evening of 21 December 2026 in another random order with round 1 hidden. The rounds agree on 224 of 225 units (99.6%); the one disagreement (unit 65: unclear, then burnt) was looked at a third time with both rounds hidden and stays unclear. Final labels: burnt 109, unburnt 110, unclear 6. In five units (2, 20, 120, 129, 144) the round 2 note said "charred on half or less" while the label is burnt in both rounds (a wrong item picked in the list); on 22 December 2026, before any burn index, these units were looked at again and `note_final` was set to "charred on most of the unit". Labels and `note_round2` are unchanged. Committed before any burn index or map of 2026.

Screening tables (not results; used only for design decisions):

- `screening_effis_study_square.csv` — EFFIS records 2000–2026 in the 10 km square of plan version 1 (`../code/screening_effis_study_square.py`); used for the design revision of 6 December 2026.
