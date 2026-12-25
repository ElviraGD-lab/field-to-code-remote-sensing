"""Check of the two 2026 burn maps (dNBR and RBR) against the reference labels.

Recomputes, independently of QGIS, the numbers of the book page "Can we trust the map?":
counts by stratum, user's, producer's and overall accuracy of the burnt class with
stratified ratio estimators and their standard errors, the burnt area from the sample with
a 95% interval (unclear units counted once as burnt and once as unburnt), and the area
mapped by each map inside the check area (validation-protocol.md, section 6;
decisions.md, 25 December 2026).

Inputs: ../results/reference_sample_2026-12-19.csv, ../results/reference_labels_2026-12-21.csv,
the two burn maps (GeoTIFF, 20 m, EPSG:32629, 1 = burnt) and the check area (GeoPackage).
Output: ../results/burn_map_check_2026.csv

Usage: python burn_map_check_2026.py <burn_dnbr.tif> <burn_rbr.tif> <check_area_1km.gpkg>
"""
import csv
import math
import pathlib
import sys
from collections import Counter

import numpy as np
from osgeo import gdal, ogr

gdal.UseExceptions()
ogr.UseExceptions()

HERE = pathlib.Path(__file__).resolve().parent.parent / "results"
OUT = HERE / "burn_map_check_2026.csv"
AREA_HA = 2165.22
STRATA_HA = {"inside": 609.40, "edge": 181.61, "outside": 1374.21}
W = {h: a / AREA_HA for h, a in STRATA_HA.items()}


def value(ds, x, y):
    gt = ds.GetGeoTransform()
    c = int((x - gt[0]) // gt[1])
    r = int((gt[3] - y) // -gt[5])
    return int(ds.GetRasterBand(1).ReadAsArray(c, r, 1, 1)[0, 0])


def ratio(groups, yf, xf):
    num = sum(W[h] * sum(map(yf, g)) / len(g) for h, g in groups.items())
    den = sum(W[h] * sum(map(xf, g)) / len(g) for h, g in groups.items())
    r = num / den
    var = 0.0
    for h, g in groups.items():
        n = len(g)
        ys = [yf(u) for u in g]
        xs = [xf(u) for u in g]
        my, mx = sum(ys) / n, sum(xs) / n
        sy = sum((a - my) ** 2 for a in ys) / (n - 1)
        sx = sum((a - mx) ** 2 for a in xs) / (n - 1)
        sxy = sum((a - my) * (b - mx) for a, b in zip(ys, xs)) / (n - 1)
        var += W[h] ** 2 * (sy + r ** 2 * sx - 2 * r * sxy) / n
    return r, math.sqrt(var) / den


def mapped_pixels(tif, area_gpkg):
    ds = gdal.Open(tif)
    mem = gdal.GetDriverByName("MEM").Create("", ds.RasterXSize, ds.RasterYSize, 1, gdal.GDT_Byte)
    mem.SetGeoTransform(ds.GetGeoTransform())
    mem.SetProjection(ds.GetProjection())
    src = ogr.Open(area_gpkg)
    gdal.RasterizeLayer(mem, [1], src.GetLayer(0), burn_values=[1])
    inside = mem.ReadAsArray().astype(bool)
    a = ds.GetRasterBand(1).ReadAsArray()
    return int(inside.sum()), int(a[inside].sum())


def main(tif_dnbr, tif_rbr, area_gpkg):
    sample = {r["unit_id"]: r for r in csv.DictReader(open(HERE / "reference_sample_2026-12-19.csv"))}
    labels = {r["unit_id"]: r for r in csv.DictReader(open(HERE / "reference_labels_2026-12-21.csv"))}
    maps = {"dNBR": gdal.Open(tif_dnbr), "RBR": gdal.Open(tif_rbr)}
    units = []
    for uid, s in sample.items():
        x, y = float(s["pixel_centre_x"]), float(s["pixel_centre_y"])
        u = {"stratum": s["stratum"], "label": labels[uid]["label_final"]}
        for name, ds in maps.items():
            u[name] = value(ds, x, y)
        units.append(u)
    rows = []
    for name in maps:
        counts = Counter((u["stratum"], u["label"], u[name]) for u in units)
        for (h, lab, m), n in sorted(counts.items()):
            rows.append(["count", name, f"{h}/{lab}/{m}", n, ""])
        groups = {}
        for u in units:
            if u["label"] != "unclear":
                groups.setdefault(u["stratum"], []).append(u)
        mb = lambda u, k=name: u[k] == 1
        rb = lambda u: u["label"] == "burnt"
        for q, (yf, xf) in {
            "users_accuracy_burnt": (lambda u: mb(u) and rb(u), mb),
            "producers_accuracy_burnt": (lambda u: mb(u) and rb(u), rb),
            "overall_accuracy": (lambda u: mb(u) == rb(u), lambda u: 1),
        }.items():
            est, se = ratio(groups, yf, xf)
            rows.append([q, name, "", round(est, 4), round(se, 4)])
        n_px, burnt_px = mapped_pixels(tif_dnbr if name == "dNBR" else tif_rbr, area_gpkg)
        rows.append(["mapped_area_ha", name, f"{burnt_px} of {n_px} pixels x 0.04 ha", round(burnt_px * 0.04, 2), ""])
    for treat in ("burnt", "unburnt"):
        p = var = 0.0
        for h in W:
            g = [u for u in units if u["stratum"] == h]
            ys = [1 if u["label"] == "burnt" or (u["label"] == "unclear" and treat == "burnt") else 0 for u in g]
            m = sum(ys) / len(ys)
            s2 = sum((a - m) ** 2 for a in ys) / (len(ys) - 1)
            p += W[h] * m
            var += W[h] ** 2 * s2 / len(ys)
        se = math.sqrt(var) * AREA_HA
        est = p * AREA_HA
        rows.append([f"burnt_area_ha_unclear_as_{treat}", "sample", "95% interval", round(est, 1), round(se, 1)])
        rows.append([f"burnt_area_ha_unclear_as_{treat}_lower", "sample", "", round(est - 1.96 * se, 1), ""])
        rows.append([f"burnt_area_ha_unclear_as_{treat}_upper", "sample", "", round(est + 1.96 * se, 1), ""])
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quantity", "map", "detail", "value", "standard_error"])
        w.writerows(rows)
    print(OUT)


if __name__ == "__main__":
    main(*sys.argv[1:4])
