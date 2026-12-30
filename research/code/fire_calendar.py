"""Fire calendar of the land of the study, 1985-2026.

Recomputes the numbers of the book page "The fire calendar of the slope" (decisions.md,
30 December 2026) with the same QGIS algorithms the reader runs:

1. Area burnt per year: the fire outlines cut by the land of the study (Intersection),
   merged by year (Dissolve), area in hectares.
2. Burnt land by number of fires and by year of the last fire: area of the pieces of
   burnt_land_10km summed by n_fires and by last_year.
3. Interval between the last fire and the one before it, for the pieces that burnt twice or
   more: last_year minus the year before it in fire_years; area summed by interval.
4. Months: EFFIS outlines that touch the 10 km square, month read from FIREDATE; number of
   fires and area of the whole outlines (AREA_HA) by month.

Areas of items 1-3 are planar, EPSG:32629. One interval per place is counted (the last one).
Sums are sums of the rows as written, to one decimal.

Inputs (layers made in the book pages on the fire history and on the study area;
data-register.md): fires_1985_2026.gpkg (field year), land_10km_one.gpkg,
burnt_land_10km.gpkg (fields fire_years, n_fires, last_year), square_10km.gpkg,
effis_search.gpkg (EFFIS outlines of 2016-2025 in Allande and Tineo; fields FIREDATE, AREA_HA).
Outputs: ../results/fire_calendar_by_year.csv, ../results/fire_calendar_burnt_land.csv,
         ../results/fire_calendar_interval.csv, ../results/fire_calendar_months_effis.csv

Run with the Python of QGIS 4.4:
python fire_calendar.py <fires_1985_2026.gpkg> <land_10km_one.gpkg> <burnt_land_10km.gpkg> <square_10km.gpkg> <effis_search.gpkg>
"""
import collections
import csv
import pathlib
import sys

from qgis.core import QgsApplication, QgsVectorLayer

APP = QgsApplication([], False)
APP.initQgis()
from processing.core.Processing import Processing  # noqa: E402

Processing.initialize()
import processing  # noqa: E402

RES = pathlib.Path(__file__).resolve().parent.parent / "results"


def layer(path):
    lyr = QgsVectorLayer(path, pathlib.Path(path).stem, "ogr")
    if not lyr.isValid():
        sys.exit(f"cannot read {path}")
    return lyr


def write(name, header, rows):
    with open(RES / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows")


def main(fires_path, land_path, burnt_path, square_path, effis_path):
    fires, land, burnt = layer(fires_path), layer(land_path), layer(burnt_path)
    square, effis = layer(square_path), layer(effis_path)

    # 1. area per year
    cut = processing.run("native:intersection", {"INPUT": fires, "OVERLAY": land, "INPUT_FIELDS": ["year"],
                                                 "OVERLAY_FIELDS": [], "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    by_year = processing.run("native:dissolve", {"INPUT": cut, "FIELD": ["year"], "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    years = sorted((int(f["year"]), f.geometry().area() / 10000) for f in by_year.getFeatures())
    rows = [(y, f"{a:.1f}") for y, a in years]
    rows.append(("sum", f"{sum(round(a, 1) for _, a in years):.1f}"))
    write("fire_calendar_by_year.csv", ["year", "area_ha"], rows)

    # 2 and 3. burnt land by number of fires, by last year, by interval
    n_fires, last, gap = collections.Counter(), collections.Counter(), collections.Counter()
    for f in burnt.getFeatures():
        ha = f.geometry().area() / 10000
        n = int(f["n_fires"])
        n_fires[n] += ha
        last[int(f["last_year"])] += ha
        if n >= 2:
            ys = [int(y) for y in str(f["fire_years"]).split(",")]
            gap[int(f["last_year"]) - ys[n - 2]] += ha
    rows = [("n_fires", k, f"{v:.1f}") for k, v in sorted(n_fires.items())]
    rows += [("last_year", k, f"{v:.1f}") for k, v in sorted(last.items())]
    rows.append(("sum", "burnt land", f"{sum(n_fires.values()):.1f}"))
    write("fire_calendar_burnt_land.csv", ["group", "value", "area_ha"], rows)

    total = sum(gap.values())
    rows, run_sum = [], 0.0
    for k, v in sorted(gap.items()):
        run_sum += v
        rows.append((k, f"{v:.1f}", f"{100 * run_sum / total:.1f}"))
    rows.append(("sum", f"{sum(round(v, 1) for v in gap.values()):.1f}", ""))
    write("fire_calendar_interval.csv", ["interval_years", "area_ha", "cumulative_percent"], rows)

    # 4. months of the EFFIS outlines that touch the square
    near = processing.run("native:extractbylocation", {"INPUT": effis, "PREDICATE": [0], "INTERSECT": square,
                                                      "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    count, area = collections.Counter(), collections.Counter()
    for f in near.getFeatures():
        m = int(str(f["FIREDATE"])[5:7])
        count[m] += 1
        area[m] += float(f["AREA_HA"])
    rows = [(m, count[m], f"{area[m]:.1f}") for m in range(1, 13)]
    rows.append(("sum", sum(count.values()), f"{sum(round(v, 1) for v in area.values()):.1f}"))
    write("fire_calendar_months_effis.csv", ["month", "fires", "area_ha_whole_outlines"], rows)


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(*sys.argv[1:])
    APP.exitQgis()
