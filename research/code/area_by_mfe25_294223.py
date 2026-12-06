"""Spanish Forest Map MFE25 (Asturias) under the EFFIS burnt area 294223.

Recomputes, independently of QGIS, the numbers of the book page "What grew before the fires":
invalid geometries in the map and whether any of them touches the burn; the burn cut by the
map polygons (teselas) and measured on the WGS 84 ellipsoid; the sum check; the attributes and
the ellipsoidal area of the tesela that holds the burn.

Inputs (data-register.md):
  1. modis.ba.poly.shp from effis_layer.zip (EFFIS burnt areas)
  2. MFE_12.shp from mfe_principadodeasturias.zip (MITECO, MFE25 Asturias), unchanged
Output: ../results/area_by_mfe25_294223.csv

Usage: python area_by_mfe25_294223.py <modis.ba.poly.shp> <MFE_12.shp>
"""
import pathlib
import sys

import geopandas as gpd
import shapely
from pyproj import Geod

OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "area_by_mfe25_294223.csv"
GEOD = Geod(ellps="WGS84")
KEEP = ["Poligon", "DesTipEstr", "Superficie", "FCCARB", "FCCMAT", "FCCHER", "FCCTOT", "HMMAT"]


def ell_ha(geom, crs):
    g = gpd.GeoSeries([geom], crs=crs).to_crs(4326).iloc[0]
    return abs(GEOD.geometry_area_perimeter(g)[0]) / 1e4


def main(shp, mfe_path):
    burn = gpd.read_file(shp, where="id = '294223'").to_crs(32629)
    mfe = gpd.read_file(mfe_path)
    invalid = ~mfe.is_valid
    burn25830 = burn.to_crs(mfe.crs).geometry.iloc[0]
    # repair as QGIS "Fix geometries" with method Structure
    mfe.loc[invalid, "geometry"] = shapely.make_valid(mfe.loc[invalid, "geometry"].values, method="structure", keep_collapsed=False)
    touching = mfe[invalid & mfe.intersects(burn25830)]
    pieces = gpd.overlay(burn[["id", "geometry"]], mfe[KEEP + ["geometry"]].to_crs(32629), how="intersection", keep_geom_type=True)
    whole = ell_ha(burn.geometry.iloc[0], 32629)
    rows = []
    total = 0.0
    for _, p in pieces.iterrows():
        a = ell_ha(p.geometry, 32629)
        total += a
        r = {k: p[k] for k in KEEP}
        r["piece_area_ellipsoid_ha"] = round(a, 2)
        r["share_of_burn_pct"] = round(100 * a / whole, 1)
        rows.append(r)
    rows.sort(key=lambda r: -r["piece_area_ellipsoid_ha"])
    big = mfe[mfe["Poligon"] == rows[0]["Poligon"]]
    big_ell = sum(ell_ha(g, mfe.crs) for g in big.geometry)
    minx, miny, maxx, maxy = big.total_bounds
    with OUT.open("w") as f:
        cols = list(rows[0])
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(r[k]).replace(",", ";") for k in cols) + "\n")
        f.write(f"# teselas={len(mfe)} invalid={int(invalid.sum())} invalid_touching_burn={len(touching)}\n")
        f.write(f"# sum_of_pieces_ha={total:.2f} whole_burn_ha={whole:.2f}\n")
        f.write(f"# tesela {rows[0]['Poligon']}: rows={len(big)} area_ellipsoid_ha={big_ell:.0f} "
                f"bbox_km={((maxx - minx) / 1e3):.1f}x{((maxy - miny) / 1e3):.1f} burn_share_of_tesela_pct={100 * rows[0]['piece_area_ellipsoid_ha'] / big_ell:.1f}\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
