"""Areas of the EFFIS burnt area 294223 by concejo (Allande and Tineo).

Recomputes, independently of QGIS, the numbers of the book page "Whose land":
the burnt area 294223 is cut by the official concejo boundaries of Asturias (IDEAS),
and each piece is measured on the WGS 84 ellipsoid and on the plane of
WGS 84 / UTM zone 29N (EPSG:32629). Also measures the two whole concejos.

Inputs (data-register.md):
  1. modis.ba.poly.shp from effis_layer.zip (EFFIS burnt areas)
  2. ideas_concejos.gpkg, layer concejos: IDEAS WFS UnidadesAdministrativas, layer Concejos,
     saved without changes (EPSG:25830)
Output: ../results/area_by_concejo_294223.csv

Usage: python area_by_concejo_294223.py <modis.ba.poly.shp> <ideas_concejos.gpkg>
"""
import pathlib
import sys

import geopandas as gpd
from pyproj import Geod

OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "area_by_concejo_294223.csv"
GEOD = Geod(ellps="WGS84")


def ell_ha(geom_wgs84):
    area_m2, _ = GEOD.geometry_area_perimeter(geom_wgs84)
    return abs(area_m2) / 1e4


def main(shp, gpkg):
    fire = gpd.read_file(shp, where="id = '294223'").to_crs(32629)
    assert len(fire) == 1, "record 294223 not found"
    conc = gpd.read_file(gpkg, layer="concejos")
    assert len(conc) == 78, f"expected 78 concejos, got {len(conc)}"
    conc29 = conc.to_crs(32629)
    pieces = gpd.overlay(fire[["id", "geometry"]], conc29[["CODIGO_INE", "CONCEJO", "geometry"]], how="intersection")
    whole_ell = ell_ha(fire.to_crs(4326).geometry.iloc[0])
    whole_utm = fire.geometry.iloc[0].area / 1e4
    rows = []
    total_ell = total_utm = 0.0
    for _, p in pieces.iterrows():
        g = p.geometry
        parts = list(getattr(g, "geoms", [g]))
        small = [q.area for q in parts if q.area < 1000]
        ell = ell_ha(gpd.GeoSeries([g], crs=32629).to_crs(4326).iloc[0])
        c = conc[conc["CODIGO_INE"] == p["CODIGO_INE"]].iloc[0]
        total_ell += ell
        total_utm += g.area / 1e4
        rows.append({
            "concejo": p["CONCEJO"],
            "codigo_ine": p["CODIGO_INE"],
            "burn_area_ellipsoid_ha": round(ell, 2),
            "burn_area_utm29n_ha": round(g.area / 1e4, 2),
            "share_of_burn_pct": round(100 * ell / whole_ell, 1),
            "parts": len(parts),
            "small_parts_m2": ";".join(f"{a:.1f}" for a in small),
            "concejo_area_ellipsoid_ha": round(ell_ha(gpd.GeoSeries([c.geometry], crs=25830).to_crs(4326).iloc[0]), 1),
            "concejo_area_utm30n_ha": round(c.geometry.area / 1e4, 1),
            "concejo_area_utm29n_ha": round(conc29[conc29["CODIGO_INE"] == p["CODIGO_INE"]].geometry.iloc[0].area / 1e4, 1),
            "concejo_st_area_shape_ha": round(c["st_area_shape_"] / 1e4, 1),
        })
    # sums of the unrounded piece areas
    rows.append({"concejo": "SUM", "burn_area_ellipsoid_ha": round(total_ell, 2), "burn_area_utm29n_ha": round(total_utm, 2)})
    rows.append({"concejo": "WHOLE_BURN", "burn_area_ellipsoid_ha": round(whole_ell, 2), "burn_area_utm29n_ha": round(whole_utm, 2)})
    cols = list(rows[0])
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w") as f:
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(r.get(k, "")) for k in cols) + "\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
