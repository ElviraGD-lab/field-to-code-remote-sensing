# Results

One file per published result, as a plain CSV table: the first row holds the column names. The script that writes each file, and through it the input files (by their names in `../data-register.md`), is given in the list below; the commit is the one that last changed the file.

Results:

- `area_effis_294223.csv` - area and perimeter of the EFFIS burnt area 294223 (`../code/area_effis_294223.py`).
- `area_by_concejo_294223.csv` - areas of the EFFIS burnt area 294223 by concejo, their sum and the areas of Allande and Tineo (`../code/area_by_concejo_294223.py`).
- `border_allande_tineo.csv` - the Allande-Tineo border inside the burn: length, sensitivity of the split, legal status and distance to the IGN line (`../code/border_allande_tineo.py`).
- `area_by_mfe25_294223.csv` - pieces of the burnt area 294223 by MFE25 tesela with their attributes, sum check and the size of tesela 260372 (`../code/area_by_mfe25_294223.py`).
- `last_fire_classes_294223.csv` - classes of the last earlier fire on burn 294223 from the EFFIS file, with the sum check (`../code/last_fire_classes_294223.py`); screening, not study strata.

Screening tables (not results; used only for design decisions):

- `screening_effis_study_square.csv` — EFFIS records 2000–2026 in the 10 km square of plan version 1 (`../code/screening_effis_study_square.py`); used for the design revision of 6 December 2026.
