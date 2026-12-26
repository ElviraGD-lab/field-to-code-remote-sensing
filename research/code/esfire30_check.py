"""Check of the ESFire30 fire history on Allande and Tineo against EFFIS and VIIRS.

Recomputes, independently of QGIS, the numbers of the book page "ESFire30: a ready-made
fire history" (analysis-plan.md, 8.2, step 2): ESFire30 polygons of 1985-2025 that touch
the two concejos, by year; EFFIS outlines of 2016-2025 clipped to the concejos and the
part of their area covered by ESFire30 polygons of the same year; EFFIS outlines with no
ESFire30 polygon of the same year; VIIRS points in the concejos farther than 375 m from
any ESFire30 polygon. Areas are planar, EPSG:32629.

Inputs (data-register.md): the folder ESFire30_1985_2025 (BA_<year>.shp), modis.ba.poly.shp
(EFFIS), ideas_concejos.gpkg (IDEAS), viirs_spain.gpkg (VIIRS points of both satellites in
EPSG:32629, made in the book page "Fire from orbit").
Output: ../results/esfire30_check_allande_tineo.csv

Usage: python esfire30_check.py <ESFire30_1985_2025 folder> <modis.ba.poly.shp> <ideas_concejos.gpkg> <viirs_spain.gpkg>
"""
import csv
import pathlib
import sys

from osgeo import ogr, osr

ogr.UseExceptions()
OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "esfire30_check_allande_tineo.csv"
UTM = osr.SpatialReference()
UTM.ImportFromEPSG(32629)
UTM.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)


def to_utm(layer):
    s = layer.GetSpatialRef().Clone()
    s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return osr.CoordinateTransformation(s, UTM)


def valid(g):
    return g if g.IsValid() else g.MakeValid()


def main(es_dir, effis_shp, concejos, viirs):
    ds = ogr.Open(concejos)
    lay = ds.GetLayer(0)
    ct = to_utm(lay)
    area = None
    for f in lay:
        if f.GetField("CONCEJO") in ("ALLANDE", "TINEO"):
            g = f.GetGeometryRef().Clone()
            g.Transform(ct)
            area = g if area is None else area.Union(g)
    es = {}
    for year in range(1985, 2026):
        d = ogr.Open(str(pathlib.Path(es_dir) / f"BA_{year}.shp"))
        lay = d.GetLayer(0)
        ct = to_utm(lay)
        es[year] = []
        for f in lay:
            g = f.GetGeometryRef().Clone()
            g.Transform(ct)
            if g.Intersects(area):
                es[year].append(valid(g))
    rows = [["esfire30_polygons_touching_area", str(y), len(es[y])] for y in es]
    rows.append(["esfire30_polygons_touching_area", "1985-2025", sum(len(v) for v in es.values())])
    d = ogr.Open(effis_shp)
    lay = d.GetLayer(0)
    lay.SetAttributeFilter("COUNTRY = 'ES'")
    ct = to_utm(lay)
    effis = []
    for f in lay:
        year = int(f.GetField("FIREDATE")[:4])
        if 2016 <= year <= 2025:
            g = f.GetGeometryRef().Clone()
            g.Transform(ct)
            g = valid(g)
            if g.Intersects(area):
                effis.append((f.GetField("id"), year, f.GetField("FIREDATE")[:10], g.Intersection(area)))
    total = covered = 0.0
    missed = []
    for fid, year, date, g in effis:
        a = g.GetArea() / 1e4
        c = sum(h.Intersection(g).GetArea() for h in es[year] if h.Intersects(g)) / 1e4
        total += a
        covered += c
        if c == 0:
            missed.append((fid, date, a))
    rows += [
        ["effis_outlines_2016_2025_in_area", "", len(effis)],
        ["effis_area_ha_2016_2025_in_area", "", round(total, 1)],
        ["effis_area_ha_covered_same_year", "", round(covered, 1)],
        ["share_covered_same_year", "", round(covered / total, 3)],
        ["effis_outlines_without_same_year_esfire30", "", len(missed)],
        ["effis_area_ha_without_same_year_esfire30", "", round(sum(m[2] for m in missed), 1)],
        ["effis_outlines_without_same_year_esfire30_at_least_5_ha", "", sum(1 for m in missed if m[2] >= 5)],
    ]
    for fid, date, a in sorted(missed, key=lambda m: -m[2])[:4]:
        rows.append(["largest_missed_effis_outline", f"{fid} {date}", round(a, 1)])
    d = ogr.Open(viirs)
    lay = d.GetLayer(0)
    union = None
    for v in es.values():
        for h in v:
            union = h.Clone() if union is None else union.Union(h)
    near = union.Buffer(375)
    n_all = far = far_veg = 0
    for f in lay:
        g = f.GetGeometryRef()
        if not g.Within(area):
            continue
        n_all += 1
        if not g.Intersects(near):
            far += 1
            if f.GetField("TYPE") == 0 and int(str(f.GetField("ACQ_DATE"))[:4]) <= 2025:
                far_veg += 1
    rows += [
        ["viirs_points_in_area", "", n_all],
        ["viirs_points_farther_than_375_m", "", far],
        ["viirs_vegetation_points_farther_than_375_m_up_to_2025", "", far_veg],
    ]
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["quantity", "detail", "value"])
        w.writerows(rows)
    print(OUT)


if __name__ == "__main__":
    main(*sys.argv[1:5])
