"""Fire history of every place (1985-2026) and fire patches of the study area.

Recomputes the numbers of the book pages "How many times and when every place burnt" and
"Patches and the boundary of the study area" (analysis-plan.md, Changes of 26 December 2026;
decisions.md, 26 and 27 December 2026) with the same QGIS algorithms the reader runs:

1. ESFire30 polygons of 1985-2025 that touch Allande or Tineo, with a numeric year.
2. The 2026 burn: the RBR burn map turned into 8-connected polygons; burnt patches of at least
   125 pixels (5 ha) kept; geometry fixed (structure); year 2026.
3. All fires in one layer, overlaid on itself (Union), fixed, lines and empty shapes removed,
   identical pieces aggregated by their WKT: fire_years (sorted), n_fires (distinct years),
   last_year.
4. The study area: 10 x 10 km square around the centroid of the 2026 burn, axis-parallel in
   EPSG:32629, cut to Allande and Tineo; MFE25 UsoMFE = Desarbolado (fixed); MDT02 averaged to
   10 m and kept between 400 and 1200 m; the fire history on that land, dissolved by fire_years
   with disjoint parts kept separate; patches of at least 5 ha.

Areas are planar, EPSG:32629.

Note on reproducibility: the overlay cuts almost coinciding borders into slivers, and how they are
cut depends on the order of the features. The areas of land, burnt land and patches do not change,
but the counts of pieces, places and patches can differ slightly with the feature order. With the
layer esfire30_search made in the book this script gives the numbers of the book; built from the
ESFire30 folder it gives 210 patches instead of 209 (71 instead of 70 with two fires). See
decisions.md, 27 December 2026.

Inputs (data-register.md): the layer esfire30_search.gpkg made in the book page on ESFire30, or the
folder ESFire30_1985_2025 (BA_<year>.shp); the 2026 RBR burn map
(GeoTIFF, 1 = burnt, 0 = not burnt; made in the book page "Threshold"); ideas_concejos.gpkg (IDEAS);
the MFE25 Asturias shapefile MFE_12.shp (MITECO); a mosaic of the four MDT02 sheets 0026-3, 0026-4,
0050-1, 0050-2 (CNIG), e.g. a GDAL VRT.
Work folder: any empty folder for intermediate files.
Outputs: ../results/fire_history_by_n_fires.csv, ../results/fire_history_2026_burn.csv,
         ../results/study_area_patches.csv, ../results/study_area_summary.csv

Run with the Python of QGIS 4.4:
python fire_history_patches.py <esfire30_search.gpkg or ESFire30 folder> <burn_rbr.tif> <ideas_concejos.gpkg> <MFE_12.shp> <MDT02 mosaic> <work folder>
"""
import collections
import csv
import os
import pathlib
import sys

from qgis.core import (QgsApplication, QgsCoordinateReferenceSystem, QgsGeometry, QgsPointXY,
                       QgsVectorLayer)

APP = QgsApplication([], False)
APP.initQgis()
from processing.core.Processing import Processing  # noqa: E402

Processing.initialize()
import processing  # noqa: E402

RES = pathlib.Path(__file__).resolve().parent.parent / "results"
UTM = QgsCoordinateReferenceSystem("EPSG:32629")
CONCEJOS = "\"CONCEJO\" IN ('ALLANDE', 'TINEO')"
POINT = (688474, 4801954)   # the burnt point below Bustantigo used in the book


def layer(path):
    lay = QgsVectorLayer(str(path), pathlib.Path(str(path)).stem, "ogr")
    if not lay.isValid():
        raise SystemExit(f"cannot open {path}")
    return lay


def ha(lay):
    return sum(f.geometry().area() for f in lay.getFeatures()) / 1e4


def main(es_dir, burn_tif, concejos, mfe, dem, work):
    w = pathlib.Path(work)
    w.mkdir(parents=True, exist_ok=True)
    con = f"{concejos}|layername=concejos"
    run = processing.run

    # 1. ESFire30 polygons touching Allande or Tineo
    run("native:extractbyexpression", {"INPUT": con, "EXPRESSION": CONCEJOS,
                                        "OUTPUT": str(w / "search_area.gpkg")})
    if es_dir.endswith(".gpkg"):
        es_search = es_dir   # the layer esfire30_search made in the book page on ESFire30
    else:
        years = [str(pathlib.Path(es_dir) / f"BA_{y}.shp") for y in range(1985, 2026)]
        run("native:mergevectorlayers", {"LAYERS": years, "CRS": UTM, "ADD_SOURCE_FIELDS": True,
                                          "OUTPUT": str(w / "esfire30_merged.gpkg")})
        run("native:extractbylocation", {"INPUT": str(w / "esfire30_merged.gpkg"), "PREDICATE": [0],
                                          "INTERSECT": str(w / "search_area.gpkg"),
                                          "OUTPUT": str(w / "esfire30_search_raw.gpkg")})
        run("native:fieldcalculator", {"INPUT": str(w / "esfire30_search_raw.gpkg"), "FIELD_NAME": "year",
                                        "FIELD_TYPE": 1, "FIELD_LENGTH": 0, "FIELD_PRECISION": 0,
                                        "FORMULA": 'to_int(right("layer", 4))',
                                        "OUTPUT": str(w / "esfire30_search.gpkg")})
        es_search = str(w / "esfire30_search.gpkg")
    n_es = layer(es_search).featureCount()

    # 2. The 2026 burn as an outline with a year
    run("gdal:polygonize", {"INPUT": burn_tif, "BAND": 1, "FIELD": "DN", "EIGHT_CONNECTEDNESS": True,
                            "EXTRA": "", "OUTPUT": str(w / "rbr_polygons.gpkg")})
    run("native:extractbyexpression", {"INPUT": str(w / "rbr_polygons.gpkg"),
                                        "EXPRESSION": '"DN" = 1 AND round(area($geometry) / 400) >= 125',
                                        "OUTPUT": str(w / "fire_2026_patches.gpkg")})
    run("native:fixgeometries", {"INPUT": str(w / "fire_2026_patches.gpkg"), "METHOD": 1,
                                  "OUTPUT": str(w / "fire_2026_valid.gpkg")})
    run("native:fieldcalculator", {"INPUT": str(w / "fire_2026_valid.gpkg"), "FIELD_NAME": "year",
                                    "FIELD_TYPE": 1, "FIELD_LENGTH": 0, "FIELD_PRECISION": 0,
                                    "FORMULA": "2026", "OUTPUT": str(w / "fire_2026.gpkg")})
    burn_ha = ha(layer(w / "fire_2026.gpkg"))

    # 3. Fire history of every place
    run("native:mergevectorlayers", {"LAYERS": [es_search, str(w / "fire_2026.gpkg")],
                                      "CRS": UTM, "ADD_SOURCE_FIELDS": False,
                                      "OUTPUT": str(w / "fires_1985_2026.gpkg")})
    fires_ha = ha(layer(w / "fires_1985_2026.gpkg"))
    run("native:union", {"INPUT": str(w / "fires_1985_2026.gpkg"), "OVERLAY": None,
                         "OUTPUT": str(w / "fires_union.gpkg")})
    run("native:fixgeometries", {"INPUT": str(w / "fires_union.gpkg"), "METHOD": 1,
                                  "OUTPUT": str(w / "fires_union_valid.gpkg")})
    run("native:extractbyexpression", {"INPUT": str(w / "fires_union_valid.gpkg"),
                                        "EXPRESSION": "geometry_type($geometry) = 'Polygon' AND area($geometry) > 0",
                                        "OUTPUT": str(w / "fires_union_clean.gpkg")})
    agg = [
        {"aggregate": "concatenate_unique", "delimiter": ",", "input": 'to_string("year")', "length": 0,
         "name": "years", "precision": 0, "sub_type": 0, "type": 10, "type_name": "text"},
        {"aggregate": "count_distinct", "delimiter": ",", "input": '"year"', "length": 0,
         "name": "n_fires", "precision": 0, "sub_type": 0, "type": 2, "type_name": "integer"},
        {"aggregate": "maximum", "delimiter": ",", "input": '"year"', "length": 0,
         "name": "last_year", "precision": 0, "sub_type": 0, "type": 2, "type_name": "integer"}]
    run("native:aggregate", {"INPUT": str(w / "fires_union_clean.gpkg"), "GROUP_BY": "geom_to_wkt($geometry)",
                             "AGGREGATES": agg, "OUTPUT": str(w / "fire_history_raw.gpkg")})
    run("native:fieldcalculator", {"INPUT": str(w / "fire_history_raw.gpkg"), "FIELD_NAME": "fire_years",
                                    "FIELD_TYPE": 2, "FIELD_LENGTH": 0, "FIELD_PRECISION": 0,
                                    "FORMULA": "array_to_string(array_sort(string_to_array(\"years\", ',')), ',')",
                                    "OUTPUT": str(w / "fire_history.gpkg")})
    hist = layer(w / "fire_history.gpkg")
    by_n, n_places, weighted, mismatch = collections.defaultdict(lambda: [0, 0.0]), 0, 0.0, 0
    for f in hist.getFeatures():
        a, n = f.geometry().area(), f["n_fires"]
        if len(f["fire_years"].split(",")) != n:
            mismatch += 1
        key = "9-10" if n >= 9 else str(n)
        by_n[key][0] += 1
        by_n[key][1] += a
        n_places += 1
        weighted += a * n
    with open(RES / "fire_history_by_n_fires.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["n_fires", "places", "area_ha"])
        for k in sorted(by_n, key=lambda s: int(s.split("-")[0])):
            wr.writerow([k, by_n[k][0], round(by_n[k][1] / 1e4, 1)])
        wr.writerow(["total", n_places, round(sum(v[1] for v in by_n.values()) / 1e4, 1)])
    # history of the land under the 2026 fire, before 2026
    before = collections.Counter()
    for f in hist.getFeatures():
        ys = f["fire_years"].split(",")
        if "2026" in ys:
            before[len(ys) - 1] += f.geometry().area() / 1e4
    with open(RES / "fire_history_2026_burn.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["fires_before_2026", "area_ha"])
        for k in sorted(before):
            wr.writerow([k, round(before[k], 1)])

    # 4. Study area and patches
    run("native:centroids", {"INPUT": str(w / "fire_2026.gpkg"), "ALL_PARTS": False,
                             "OUTPUT": str(w / "burn_centre.gpkg")})
    centre = next(layer(w / "burn_centre.gpkg").getFeatures()).geometry().asPoint()
    run("native:rectanglesovalsdiamonds", {"INPUT": str(w / "burn_centre.gpkg"), "SHAPE": 0, "WIDTH": 10000,
                                            "HEIGHT": 10000, "ROTATION": 0, "SEGMENTS": 5,
                                            "OUTPUT": str(w / "square_10km.gpkg")})
    run("native:intersection", {"INPUT": str(w / "square_10km.gpkg"), "OVERLAY": str(w / "search_area.gpkg"),
                                "INPUT_FIELDS": [], "OVERLAY_FIELDS": [], "OUTPUT": str(w / "search_square_10km.gpkg")})
    run("native:extractbyattribute", {"INPUT": mfe, "FIELD": "UsoMFE", "OPERATOR": 0, "VALUE": "Desarbolado",
                                       "OUTPUT": str(w / "mfe_desarbolado.gpkg")})
    run("native:fixgeometries", {"INPUT": str(w / "mfe_desarbolado.gpkg"), "METHOD": 1,
                                  "OUTPUT": str(w / "mfe_desarbolado_valid.gpkg")})
    run("native:intersection", {"INPUT": str(w / "search_square_10km.gpkg"),
                                "OVERLAY": str(w / "mfe_desarbolado_valid.gpkg"), "INPUT_FIELDS": [],
                                "OVERLAY_FIELDS": [], "OUTPUT": str(w / "mfe_square_10km.gpkg")})
    run("gdal:warpreproject", {"INPUT": dem, "SOURCE_CRS": None, "TARGET_CRS": UTM, "RESAMPLING": 5,
                               "NODATA": None, "TARGET_RESOLUTION": 10, "OPTIONS": "", "DATA_TYPE": 0,
                               "TARGET_EXTENT": None, "TARGET_EXTENT_CRS": None, "MULTITHREADING": False,
                               "EXTRA": "", "OUTPUT": str(w / "dem10.tif")})
    run("native:rastercalc", {"LAYERS": [str(w / "dem10.tif")],
                              "EXPRESSION": '("dem10@1" >= 400) AND ("dem10@1" <= 1200)', "EXTENT": None,
                              "CELL_SIZE": None, "CRS": None, "OUTPUT": str(w / "band_400_1200.tif")})
    run("gdal:polygonize", {"INPUT": str(w / "band_400_1200.tif"), "BAND": 1, "FIELD": "DN",
                            "EIGHT_CONNECTEDNESS": False, "EXTRA": "", "OUTPUT": str(w / "band_polygons.gpkg")})
    run("native:extractbyexpression", {"INPUT": str(w / "band_polygons.gpkg"), "EXPRESSION": '"DN" = 1',
                                        "OUTPUT": str(w / "band_in.gpkg")})
    run("native:intersection", {"INPUT": str(w / "mfe_square_10km.gpkg"), "OVERLAY": str(w / "band_in.gpkg"),
                                "INPUT_FIELDS": [], "OVERLAY_FIELDS": [], "OUTPUT": str(w / "land_10km.gpkg")})
    run("native:intersection", {"INPUT": str(w / "fire_history.gpkg"), "OVERLAY": str(w / "land_10km.gpkg"),
                                "INPUT_FIELDS": ["fire_years", "n_fires", "last_year"], "OVERLAY_FIELDS": [],
                                "OUTPUT": str(w / "burnt_land_10km.gpkg")})
    run("native:dissolve", {"INPUT": str(w / "burnt_land_10km.gpkg"), "FIELD": ["fire_years"],
                            "SEPARATE_DISJOINT": True, "OUTPUT": str(w / "patches_all_10km.gpkg")})
    run("native:extractbyexpression", {"INPUT": str(w / "patches_all_10km.gpkg"),
                                        "EXPRESSION": "area($geometry) >= 50000",
                                        "OUTPUT": str(w / "patches_10km.gpkg"),
                                        "FAIL_OUTPUT": str(w / "small_pieces_10km.gpkg")})
    patches, small = layer(w / "patches_10km.gpkg"), layer(w / "small_pieces_10km.gpkg")
    rows = []
    for f in patches.getFeatures():
        c = f.geometry().centroid().asPoint()
        rows.append([f["fire_years"], f["n_fires"], f["last_year"], round(f.geometry().area() / 1e4, 2),
                     round(c.x()), round(c.y())])
    rows.sort(key=lambda r: (r[1], r[0], -r[3]))
    with open(RES / "study_area_patches.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["patch", "fire_years", "n_fires", "last_year", "area_ha", "centroid_x", "centroid_y"])
        for i, r in enumerate(rows, 1):
            wr.writerow([i] + r)
    strata = collections.defaultdict(lambda: [0, 0.0])
    for r in rows:
        k = "3+" if r[1] >= 3 else str(r[1])
        strata[k][0] += 1
        strata[k][1] += r[3]
    pin = QgsGeometry.fromPointXY(QgsPointXY(*POINT))
    pin_patch = next((f for f in patches.getFeatures() if f.geometry().intersects(pin)), None)
    summary = [
        ("esfire30_fires_touching_allande_tineo", n_es),
        ("burn_2026_patch_ha", round(burn_ha, 2)),
        ("fires_1985_2026", layer(w / "fires_1985_2026.gpkg").featureCount()),
        ("union_pieces", layer(w / "fires_union.gpkg").featureCount()),
        ("clean_pieces", layer(w / "fires_union_clean.gpkg").featureCount()),
        ("places", n_places),
        ("places_years_not_equal_n_fires", mismatch),
        ("sum_fire_areas_ha", round(fires_ha, 1)),
        ("sum_place_area_times_n_fires_ha", round(weighted / 1e4, 1)),
        ("burn_centre_x", round(centre.x(), 1)),
        ("burn_centre_y", round(centre.y(), 1)),
        ("square_ha", round(ha(layer(w / "square_10km.gpkg")), 1)),
        ("square_in_allande_tineo_ha", round(ha(layer(w / "search_square_10km.gpkg")), 1)),
        ("non_forest_in_square_ha", round(ha(layer(w / "mfe_square_10km.gpkg")), 1)),
        ("land_of_study_ha", round(ha(layer(w / "land_10km.gpkg")), 1)),
        ("burnt_land_ha", round(ha(layer(w / "burnt_land_10km.gpkg")), 1)),
        ("connected_pieces", layer(w / "patches_all_10km.gpkg").featureCount()),
        ("patches_5ha", patches.featureCount()),
        ("patches_5ha_ha", round(ha(patches), 1)),
        ("small_pieces", small.featureCount()),
        ("small_pieces_ha", round(ha(small), 1)),
        ("patches_1_fire", strata["1"][0]), ("patches_1_fire_ha", round(strata["1"][1], 1)),
        ("patches_2_fires", strata["2"][0]), ("patches_2_fires_ha", round(strata["2"][1], 1)),
        ("patches_3plus_fires", strata["3+"][0]), ("patches_3plus_fires_ha", round(strata["3+"][1], 1)),
        ("patch_at_point_fire_years", pin_patch["fire_years"] if pin_patch else ""),
        ("patch_at_point_ha", round(pin_patch.geometry().area() / 1e4, 1) if pin_patch else ""),
    ]
    with open(RES / "study_area_summary.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["quantity", "value"])
        wr.writerows(summary)
    for k, v in summary:
        print(k, v)


if __name__ == "__main__":
    if len(sys.argv) != 7:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
    sys.stdout.flush()
    os._exit(0)   # QGIS can crash while tearing down a headless application
