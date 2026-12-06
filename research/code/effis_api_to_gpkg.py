"""EFFIS burnt areas of Asturias before 2016, from the EFFIS API to a GeoPackage.

Why: the EFFIS burnt-area shapefile (effis_layer.zip) and the EFFIS WFS start in 2016.
Older burnt areas (2000-2015) are only served by the EFFIS API, as JSON that GIS programs
do not open. This script reads them and writes a GeoPackage with the same field names as
the shapefile (all fields as text, as in the shapefile).

Input:  https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/
        ?country=ES&province=Asturias&firedate__lt=2016-01-01
Output: ../data/effis_api_asturias_2000_2015.gpkg, layer effis_api_2000_2015, EPSG:4326
Licence of the data: EFFIS, CC BY 4.0, (c) European Union. Changes: format (JSON to
GeoPackage), field subset, dates without time zone.

Usage: python effis_api_to_gpkg.py
"""
import hashlib
import json
import pathlib
import urllib.request

import geopandas as gpd
from shapely.geometry import shape

URL = ("https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/"
       "?country=ES&province=Asturias&firedate__lt=2016-01-01&limit=100")
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "effis_api_asturias_2000_2015.gpkg"


def fetch(url):
    rows = []
    while url:
        with urllib.request.urlopen(url.replace("http://", "https://"), timeout=120) as r:
            page = json.load(r)
        rows += page["results"]
        url = page["next"]
    return rows


def main():
    rows = fetch(URL)
    records = [{
        "id": str(r["id"]),
        "FIREDATE": r["firedate"][:10],
        "LASTUPDATE": (r["lastupdate"] or "")[:10],
        "COUNTRY": r["country"],
        "PROVINCE": r["province"],
        "COMMUNE": r["commune"],
        "AREA_HA": str(r["area_ha"]),
        "geometry": shape(r["shape"]),
    } for r in rows]
    gdf = gpd.GeoDataFrame(records, crs="EPSG:4326").sort_values("FIREDATE")
    if OUT.exists():
        OUT.unlink()
    gdf.to_file(OUT, layer="effis_api_2000_2015", driver="GPKG")
    print(f"{len(gdf)} burnt areas, {gdf['FIREDATE'].min()} to {gdf['FIREDATE'].max()}")
    print("sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
