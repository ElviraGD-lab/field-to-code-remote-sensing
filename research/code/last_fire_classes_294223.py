"""Last fire before 2026 on the EFFIS burnt area 294223, from the downloadable EFFIS file.

Recomputes, independently of QGIS, the numbers of the book page "The slope has burnt before":
the EFFIS burnt areas that touch burn 294223, and the burn split into classes by the last
earlier fire, newest first (2022-2023, 2017, no EFFIS fire since the start of the file).
This is a screening with the EFFIS file, which starts in February 2016; it is not the fire
history of the study (plan section 8.2: own history 2000-2026 from Landsat).

Input (data-register.md): modis.ba.poly.shp from effis_layer.zip
Output: ../results/last_fire_classes_294223.csv

Usage: python last_fire_classes_294223.py <modis.ba.poly.shp>
"""
import pathlib
import sys

import geopandas as gpd
from pyproj import Geod

OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "last_fire_classes_294223.csv"
GEOD = Geod(ellps="WGS84")
PERIODS = [("last_2022_2023", 2022, 2023), ("last_2017", 2017, 2017)]


def ell_ha(geom):
    g = gpd.GeoSeries([geom], crs=32629).to_crs(4326).iloc[0]
    return abs(GEOD.geometry_area_perimeter(g)[0]) / 1e4


def main(shp):
    allf = gpd.read_file(shp)
    first = allf["FIREDATE"].min()
    burn = allf[allf["id"] == "294223"].to_crs(32629)
    near = allf[allf.intersects(burn.to_crs(allf.crs).geometry.iloc[0]) & (allf["id"] != "294223")].to_crs(32629)
    near = near.sort_values("FIREDATE")
    year = near["FIREDATE"].str[:4].astype(int)
    rest = burn.geometry.iloc[0]
    whole = ell_ha(rest)
    rows = []
    for name, y0, y1 in PERIODS:
        fires = near[(year >= y0) & (year <= y1)]
        for _, f in fires.iterrows():
            piece = rest.intersection(f.geometry)
            rows.append([name, f["id"], f["FIREDATE"][:10], f["AREA_HA"], round(ell_ha(piece), 2), round(piece.area / 1e4, 2)])
        rest = rest.difference(fires.geometry.union_all())
    rows.append(["no_fire_since_2016", "", "", "", round(ell_ha(rest), 2), round(rest.area / 1e4, 2)])
    with OUT.open("w") as fo:
        fo.write("class,earlier_fire_id,earlier_fire_date,earlier_fire_area_ha_effis,piece_area_ellipsoid_ha,piece_area_utm29n_ha\n")
        for r in rows:
            fo.write(",".join(str(v) for v in r) + "\n")
        fo.write(f"# features_in_file={len(allf)} first_firedate={first} fires_touching_burn={len(near)}\n")
        fo.write(f"# sum_of_pieces_ellipsoid_ha={sum(r[4] for r in rows):.2f} whole_burn_ellipsoid_ha={whole:.2f}\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main(sys.argv[1])
