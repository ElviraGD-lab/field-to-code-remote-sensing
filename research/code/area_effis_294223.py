"""Area and perimeter of the EFFIS burnt area 294223 (fire of 6 April 2026, Bustantigo).

Recomputes, independently of QGIS, the numbers of the book page "One fire in open sources":
area on the WGS 84 ellipsoid and on the plane of WGS 84 / UTM zone 29N (EPSG:32629), perimeter,
number of parts and vertices.

Input: modis.ba.poly.shp from effis_layer.zip (data-register.md), path as the first argument.
Output: ../results/area_effis_294223.csv

Usage: python area_effis_294223.py <path to modis.ba.poly.shp>
"""
import pathlib
import sys

import geopandas as gpd
from pyproj import Geod

OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "area_effis_294223.csv"


def main(shp):
    fire = gpd.read_file(shp, where="id = '294223'")
    assert len(fire) == 1, "record 294223 not found"
    geom_wgs84 = fire.to_crs(4326).geometry.iloc[0]
    area_ell_m2, perim_ell_m = Geod(ellps="WGS84").geometry_area_perimeter(geom_wgs84)
    utm = fire.to_crs(32629).geometry.iloc[0]
    parts = getattr(utm, "geoms", [utm])
    # counted as QGIS counts them: the closing point of each ring is included
    vertices = sum(len(p.exterior.coords) + sum(len(r.coords) for r in p.interiors) for p in parts)
    holes = sum(len(p.interiors) for p in parts)
    row = {
        "id": "294223",
        "area_effis_ha": fire["AREA_HA"].iloc[0],
        "area_ellipsoid_ha": round(abs(area_ell_m2) / 1e4, 2),
        "area_utm29n_ha": round(utm.area / 1e4, 2),
        "perimeter_ellipsoid_km": round(perim_ell_m / 1e3, 2),
        "perimeter_utm29n_km": round(utm.length / 1e3, 2),
        "parts": len(parts),
        "vertices": vertices,
        "holes": holes,
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(",".join(row) + "\n" + ",".join(str(v) for v in row.values()) + "\n")
    print(row)


if __name__ == "__main__":
    main(sys.argv[1])
