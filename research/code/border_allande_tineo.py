"""The Allande-Tineo border across the EFFIS burnt area 294223.

Checks for the book page "Whose land":
1. length of the IDEAS concejo border inside the burn, and how many hectares one metre of
   border shift moves from one concejo to the other;
2. the same border in the national register of the National Geographic Institute (IGN):
   its legal status and the distance between the IDEAS vertices and the IGN line.

Inputs (data-register.md):
  1. modis.ba.poly.shp from effis_layer.zip (EFFIS burnt areas)
  2. ideas_concejos.gpkg, layer concejos (IDEAS WFS, saved without changes)
  3. IGN WFS INSPIRE administrative boundaries around the burn: the response to the GetFeature
     request in IGN below, saved as an XML file (retrieved with curl on 7 December 2026)
Output: ../results/border_allande_tineo.csv

Usage: python border_allande_tineo.py <modis.ba.poly.shp> <ideas_concejos.gpkg> <ign_response.xml>
"""
import pathlib
import re
import sys

import geopandas as gpd
from shapely.geometry import LineString, Point

OUT = pathlib.Path(__file__).resolve().parent.parent / "results" / "border_allande_tineo.csv"
IGN = ("https://www.ign.es/wfs-inspire/unidades-administrativas?service=WFS&version=2.0.0"
       "&request=GetFeature&typeNames=au:AdministrativeBoundary&srsName=urn:ogc:def:crs:EPSG::4258"
       "&bbox=43.3253,-6.7059,43.3691,-6.6426,urn:ogc:def:crs:EPSG::4258")
# IGN national codes: 34 + 03 (Asturias) + 33 + INE municipality number
IGN_ID = "M34033333001M34033333073"  # Allande (INE 33001) - Tineo (INE 33073)


def main(shp, gpkg, ign_xml):
    burn = gpd.read_file(shp, where="id = '294223'").to_crs(32629).geometry.iloc[0]
    conc = gpd.read_file(gpkg, layer="concejos").to_crs(32629)
    allande = conc[conc["CODIGO_INE"] == 33001].geometry.iloc[0]
    tineo = conc[conc["CODIGO_INE"] == 33073].geometry.iloc[0]
    border = allande.boundary.intersection(tineo.boundary).intersection(burn)

    xml = pathlib.Path(ign_xml).read_text(encoding="utf-8")
    member = [m for m in re.split(r"<wfs:member>", xml)[1:] if IGN_ID in m][0]
    status = re.search(r"<au:legalStatus>([^<]*)", member).group(1)
    since = re.search(r"<au:beginLifespanVersion>([^<]*)", member).group(1)[:10]
    v = list(map(float, re.findall(r"<gml:posList[^>]*>([^<]*)", member)[0].split()))
    ign = gpd.GeoSeries([LineString([(v[i + 1], v[i]) for i in range(0, len(v), 2)])], crs=4258).to_crs(32629).iloc[0]
    dist = [ign.distance(Point(p)) for g in getattr(border, "geoms", [border]) for p in g.coords]

    row = {
        "border_in_burn_m": round(border.length, 1),
        "ha_moved_per_metre_shift": round(border.length / 1e4, 3),
        "ign_line": IGN_ID,
        "ign_legal_status": status,
        "ign_version_date": since,
        "ideas_vertices_checked": len(dist),
        "max_distance_ideas_to_ign_m": round(max(dist), 3),
        "mean_distance_ideas_to_ign_m": round(sum(dist) / len(dist), 3),
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(",".join(row) + "\n" + ",".join(str(x) for x in row.values()) + "\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
