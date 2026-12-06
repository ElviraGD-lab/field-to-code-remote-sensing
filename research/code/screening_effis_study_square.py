"""Screening (not a result): EFFIS burnt areas 2000-2026 in the 10 km x 10 km square of the
research plan, version 1. Used for the design revision of 6 December 2026 (analysis-plan.md,
Changes): number of EFFIS records before and after 2016, and land area by number of EFFIS fires.

Inputs:
  - EFFIS burnt-area shapefile modis.ba.poly.shp from effis_layer.zip (data-register.md),
    path given as the first argument; records from 2016.
  - EFFIS API, records of Asturias before 2016 (the shapefile has none):
    https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/
Output: ../results/screening_effis_study_square.csv and a summary printed to the screen.

The whole land of the square is counted (no forest or elevation mask). Records with less than
0.5 ha inside the square are ignored. Each EFFIS record counts as one fire.

Usage: python screening_effis_study_square.py <path to modis.ba.poly.shp>
"""
import json
import pathlib
import sys
import urllib.request

import geopandas as gpd
import pandas as pd
from shapely.geometry import Point, box, shape

API = ("https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/"
       "?country=ES&province=Asturias&firedate__lt=2016-01-01&limit=100")
CENTRE = (-6.6746, 43.3468)   # centroid of EFFIS burnt area 294223 (analysis-plan.md, version 1)
HALF = 5000                   # metres: 10 km x 10 km square
OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "screening_effis_study_square.csv"


def fetch(url):
    rows = []
    while url:
        with urllib.request.urlopen(url.replace("http://", "https://"), timeout=120) as r:
            page = json.load(r)
        rows += page["results"]
        url = page["next"]
    return rows


def main(shp_path):
    c = gpd.GeoSeries([Point(*CENTRE)], crs=4326).to_crs(32629).iloc[0]
    square = box(c.x - HALF, c.y - HALF, c.x + HALF, c.y + HALF)
    new = gpd.read_file(shp_path, bbox=(-6.8, 43.25, -6.55, 43.45))[["id", "FIREDATE", "geometry"]]
    old = gpd.GeoDataFrame([{"id": str(r["id"]), "FIREDATE": r["firedate"][:10],
                             "geometry": shape(r["shape"])} for r in fetch(API)], crs=4326)
    fires = pd.concat([old, new.to_crs(4326)]).to_crs(32629)
    fires = fires[fires.intersects(square)].copy()
    fires["geometry"] = fires.geometry.buffer(0).intersection(square)
    fires["ha_in_square"] = fires.area / 1e4
    fires = fires[fires.ha_in_square > 0.5]
    fires["year"] = fires.FIREDATE.astype(str).str[:4].astype(int)
    fires = fires.sort_values("FIREDATE")
    OUT.parent.mkdir(exist_ok=True)
    fires[["id", "FIREDATE", "year", "ha_in_square"]].round(2).to_csv(OUT, index=False)
    print("EFFIS records in the square:", len(fires))
    print("  2000-2015:", int((fires.year < 2016).sum()), " 2016-2026:", int((fires.year >= 2016).sum()))
    # land area by number of fires: split the square by every fire outline
    pieces = [(square, 0)]
    for g in fires.geometry:
        nxt = []
        for p, n in pieces:
            inside, outside = p.intersection(g), p.difference(g)
            if inside.area > 1:
                nxt.append((inside, n + 1))
            if outside.area > 1:
                nxt.append((outside, n))
        pieces = nxt
    by_n = pd.DataFrame([(n, p.area / 1e4) for p, n in pieces], columns=["fires", "ha"]).groupby("fires").ha.sum()
    print("land area (ha) by number of EFFIS fires since 2000:")
    for n, ha in by_n.items():
        print(f"  {n}: {ha:.0f}")


if __name__ == "__main__":
    main(sys.argv[1])
