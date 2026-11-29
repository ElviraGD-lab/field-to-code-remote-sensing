---
title: "6.3 A quick burn scar outline"
---

## Where we left off

We know that a burn scar is what changed between 3 and 10 April, and that the near-infrared band falls when it does. The patch to the east turned out to be a different fire, almost 3 km outside our frame. So everything blue inside the frame on the 10 April image that wasn't there on 3 April is our fire.

## What we want to know

**The main idea of this lesson: a quick outline is a working sketch, not an answer.** It's like a field sketch drawn by hand before a survey: we plan the fieldwork from it, but we don't put an area taken from it into the report. We need it to lay out the points for our field visit.

**The question:** what area does an outline drawn by hand on the 10 April image give, and how close is it to the official 681 and 700 ha?

**Our hypothesis before we start:** the area will come out slightly larger than the official figures. We're drawing only the outer boundary and not cutting out the unburnt islands inside. We expect between 681 and 770 ha.

**How we'll know we were wrong:** if the area comes out below 613 ha or above 770 ha.

Where these limits come from. We take ±10% of the official figures:

- lower: the smaller figure, 681, minus 10% = 681 × 0.9 ≈ **613 ha**;
- upper: the larger figure, 700, plus 10% = 700 × 1.1 = **770 ha**.

A hand drawing on an image with a 20 m pixel can't be more precise than that, so 10% is a fair tolerance for a sketch.

**The plan, in three steps:**

1. We draw the outline in SNAP on the 10 April image.
2. We save it to a file.
3. We open the file in QGIS and work out the area in two ways.

## Starting data

| Quantity | Value | Source |
|---|---|---|
| Area according to EFFIS | 700 ha | EFFIS record 294223, field `AREA_HA` |
| Area according to the forestry service | 681 ha | edu.forestry.es, fire record |
| Pixel size of B8A, B11, B12 | 20 m | file names in the `R20m` folder |
| Area of one 20 m pixel | 20 × 20 = 400 m² = 0.04 ha | 1 ha = 10,000 m² |
| Coordinate system of the image | UTM, zone 29N (EPSG:32629) | tile record sheet `MTD_TL.xml` |

To get a feel for the scale: 700 ha / 0.04 ha = **17,500 pixels**. That's our burn scar on the image.

## Step 1: Drawing the outline in SNAP

1. We open the 10 April image in the B8A–B11–B12 composite with the common stretch (the min and max we've already entered for both images).
2. We zoom out so that **the whole burn scar, including its southern end, fits in the window** with a little room to spare. If an edge of the burn scar runs off the edge of the window, the outline won't reach it.
3. On the toolbar, we choose the **Polygon drawing tool**. Next to it is a similar icon, the **Polyline drawing tool**: that one draws a line, and a line has no area. When we hover the mouse over an icon, SNAP shows a tooltip with its name.
4. We click along the edge of the blue patch, point by point, working our way round the burn scar. We put a point roughly every 5–10 pixels, that is, every 100–200 m. There's no need to trace every pixel.
5. **We put the last point with a double click.** The polygon closes and fills with colour. Without the double click, the shape isn't saved.

```{figure} ../../images/ch06-snap-quick-perimeter-2026-04-10.jpg
:label: en-fig-ch06-snap-quick-perimeter-2026-04-10
:alt: Quick outline drawn in SNAP on the 10 April image: the closed polygon fills with colour.
:width: 100%

Quick outline drawn in SNAP on the 10 April image: the closed polygon fills with colour. Contains modified Copernicus Sentinel data (2026).
```

**What we trace:** only the outer boundary of the blue. We don't cut out the unburnt islands inside. We leave the patch to the east alone.

**Checking that we've got a polygon.** SNAP puts the shape into the `geometry` vector layer by itself:

1. In **Product Explorer**, we expand the 10 April product → the **Vector Data** folder.
2. We double-click `geometry`. A table opens.
3. In the `geometry` column, the row should begin with `POLYGON`. If it says `LINESTRING`, we've drawn a line.

One more check: right-click on the shape in the image → **WKT from Geometry**. SNAP shows the shape as text: its type and the coordinates of all its vertices. Ours:

`POLYGON ((-6.678362572607401 43.36268254719551, ...`

```{figure} ../../images/ch06-snap-wkt-from-geometry.jpg
:label: en-fig-ch06-snap-wkt-from-geometry
:alt: The WKT from Geometry window: the type POLYGON, the vertex coordinates and, at the bottom, Geometry CRS: WGS84(DD).
:width: 100%

The **WKT from Geometry** window: the type `POLYGON`, the vertex coordinates and, at the bottom, **Geometry CRS: WGS84(DD)**. Contains modified Copernicus Sentinel data (2026).
```

At the bottom of the window it says **Geometry CRS: WGS84(DD)**. So the vertices are in degrees: longitude, latitude. The first vertex is at longitude −6.6784, latitude 43.3627, the north-western edge of the burn scar.

## Step 2: Saving the outline to a file

1. In **Product Explorer**, we select `geometry` in the **Vector Data** folder. It has to be there, not in the Masks folder: from Masks, the export option isn't available.
2. **Vector → Export → Geometry as Shapefile**.
3. We open the project's working folder → `data`, and create a `vector` subfolder with the **New Folder** button.
4. In the **Save As** field, we type `quick_perimeter.shp` and click **Save**.

```{figure} ../../images/ch06-snap-geometry-polygon-export.jpg
:label: en-fig-ch06-snap-geometry-polygon-export
:alt: Top, the geometry layer table showing POLYGON; centre, the Export Geometry as ESRI Shapefile window.
:width: 100%

Top, the `geometry` layer table showing `POLYGON`; centre, the **Export Geometry as ESRI Shapefile** window. Contains modified Copernicus Sentinel data (2026).
```

SNAP adds the shape type to the name by itself. The folder now holds `quick_perimeter_Polygon.shp`. A shapefile isn't one file but several with the same name and different extensions (`.shp`, `.shx`, `.dbf`, `.prj`). They all have to stay together.

## Step 3: The area in QGIS, two ways

1. We open QGIS and drag `quick_perimeter_Polygon.shp` from the `data/vector` folder into the map window.
2. We open the attribute table (right-click on the layer → **Open Attribute Table**) and switch on editing (the pencil icon).
3. We open the **Field Calculator** (the abacus icon).

**Method 1: on the ellipsoid.** We create a new field:

- **Output field name:** `area_ell_h`
- **Output field type:** Decimal number (real), **Precision** 3
- **Expression:** `$area / 10000`

`$area` works out the area on the ellipsoid, the shape used to describe the Earth. The result is in square metres. We divide by 10,000, because there are 10,000 m² in 1 ha.

**Method 2: on the UTM plane.** Another field:

- **Output field name:** `area_utm_h`
- **Output field type:** Decimal number (real), **Precision** 3
- **Expression:** `area(transform($geometry, layer_property(@layer, 'crs'), 'EPSG:32629')) / 10000`

```{figure} ../../images/ch06-qgis-field-calculator-utm.jpg
:label: en-fig-ch06-qgis-field-calculator-utm
:alt: QGIS Field Calculator with the method 2 expression (area on the UTM 29N plane); preview: 713.675 ha.
:width: 100%

QGIS **Field Calculator** with the method 2 expression (area on the UTM 29N plane); preview: 713.675 ha.
```

This expression first converts the outline from WGS84 degrees into the image's coordinate system, UTM 29N, and then works out the area on the plane, in metres.

4. We click OK, save the edits (the floppy disk icon) and switch off editing.

**What we expect from the check.** The two methods should agree to within a fraction of a percent. Our site lies not far from the central meridian of the UTM zone, and there the flat projection hardly distorts areas at all. If the difference is more than 1%, something is wrong with the file's coordinate system.

## What we found

**The hypothesis held up.** The area of the quick outline is **713.6 ha**. It's inside the tolerance of 613 to 770 ha and, as we expected, slightly larger than both official figures.

| Method | Area |
|---|---|
| On the ellipsoid (`area_ell_h`) | 713.622 ha |
| On the UTM plane (`area_utm_h`) | 713.675 ha |

```{figure} ../../images/ch06-qgis-area-table.jpg
:label: en-fig-ch06-qgis-area-table
:alt: Attribute table of the outline with both areas: 713.622 ha (ellipsoid) and 713.675 ha (UTM).
:width: 100%

Attribute table of the outline with both areas: 713.622 ha (ellipsoid) and 713.675 ha (UTM).
```

**Checking the two methods against each other.** The difference: 713.675 − 713.622 = 0.053 ha, that is, 530 m². As a percentage: 0.053 / 713.622 × 100 ≈ **0.007%**. That's less than two 400 m² pixels over the whole burn scar. **Both methods give the same area, and we can trust the file's coordinate system.**

**Comparison with the official figures:**

- with EFFIS: 713.6 − 700 = 13.6 ha; 13.6 / 700 × 100 ≈ **+1.9%**;
- with the forestry service: 713.6 − 681 = 32.6 ha; 32.6 / 681 × 100 ≈ **+4.8%**.

In pixels: 713.6 / 0.04 ≈ **17,840 pixels**, against 17,500 for EFFIS. A difference of about 340 pixels.

**Why our outline is larger.** We traced only the outer boundary. Inside the burn scar, the image shows light islands: unburnt patches, roads, rocks. We didn't cut them out, so they're included in the area. Also, a freehand line cuts corners on the outside. Both reasons push the figure up, not down. That matches our hypothesis.

**What this means for the project.** The quick outline will do for planning the field visit: it's very close to the official size of the burn scar. But 713.6 ha isn't the answer to our first question. This figure has no error estimate, and the islands inside aren't accounted for. The answer will come from a burn scar map built from the bands and a sample of check points.

## If something goes wrong

1. **What we drew has disappeared.** The polygon didn't close: the last point has to be put with a double click. There's no need to save the shape separately: SNAP puts it into the `geometry` layer in Vector Data by itself.
2. **The `geometry` table says `LINESTRING`.** We drew with the Polyline tool, not the Polygon tool. We select the line with the **Select tool** (the arrow), delete it with the Delete key and draw again with the Polygon tool.
3. **The outline stops at the edge of the window.** The burn scar didn't fit on the screen. We delete the shape, zoom out and draw it again.
4. **The New Vector Data Container window never appeared.** That's normal: SNAP only shows it when the product already has several vector layers. The first shape goes straight into `geometry`.
5. **In the Vector → Export menu, the option is greyed out.** The `geometry` layer is selected in Masks rather than in Vector Data, or isn't selected at all.

:::{tip} Did you know?
The two ways of working out the area differed by 0.007%, and that isn't a mistake but a property of the projection. The flat UTM map stretches the ground very slightly, and the further from the zone's central meridian, the more it stretches. Our burn scar lies about 2.3° east of the central meridian of zone 29 (9° west), and there the stretching of areas is about a hundredth of a percent. For a 700 ha burn scar, that's about 0.05 ha, roughly 500 m²: exactly the difference we got.
:::

:::{admonition} Your data
- We draw the outline on the 'after' image with the same stretch as the 'before' image, so that the edge of the blue shows fairly.
- In the second method of working out the area, we replace `EPSG:32629` with the UTM zone of our own image. It's recorded in the tile record sheet `MTD_TL.xml` and can be seen in the tile name: the first two digits, for example 29 or 30.
- We take the tolerance for the hypothesis from the official figures for our own fire (EFFIS and the regional service).
:::

## Summary

**New terms**

- **Quick outline**: a burn scar boundary drawn by hand on an image; a sketch for planning the work, not an answer. Example: 713.6 ha on the 10 April image.
- **Shapefile**: a vector layer format made up of several files with the same name (`.shp`, `.shx`, `.dbf`, `.prj`). Example: `quick_perimeter_Polygon.shp`.
- **WKT** (Well-Known Text): a shape written as plain text, with its type and the coordinates of its vertices. Example: `POLYGON ((-6.6784 43.3627, ...`.
- **Area on the ellipsoid and on the plane**: two ways of working out an area, from the shape of the Earth and from the flat UTM map. Example: 713.622 and 713.675 ha.

**Key points**

- The outline closes with a double click; we check that the `geometry` table says `POLYGON`.
- We work out the area in two ways: agreement to within a fraction of a percent shows that the coordinate system is right.
- The quick outline is 2–5% larger than the official figures, because it includes the unburnt islands.
- The sketch will do for planning the field visit, but not as the answer to 'how much burned?'.

## Questions for an engineer

1. Why didn't we cut out the unburnt islands, if we can see them?

:::{dropdown} Answer
The quick outline is for planning the field visit, and the outer boundary is enough for that. The islands will be properly accounted for by the map built from the bands, where each pixel decides for itself whether it burned or not.
:::

2. SNAP recorded the outline in degrees (WGS84), but we want the area in metres. Why did QGIS still give the right answer?

:::{dropdown} Answer
`$area` works out the area on the ellipsoid and converts the degrees into metres by itself. In the second method we explicitly converted the outline into UTM, where the coordinates are already in metres. The two methods agreed.
:::

3. Can we use the quick outline to choose points for checking the map?

:::{dropdown} Answer
Yes, as a working boundary: points inside, on the edge and outside. The map itself is then checked against those points, not against the outline.
:::

## Exercises

1. **Understand:** why can't we put the area of the quick outline in a report as the answer to 'how much burned?'?
2. **Fix it:** 'The area in square metres is 7,136,220, so that's 713,622 hectares.' What's wrong?
3. **Recall:** the 10 April image was listed in the catalogue with 43% cloud cover. Why did we take it anyway?

The answers are on the [Solutions](../solutions.md) page.

## The open question

We have a sketch of the burn scar and its area. But the slopes on the image are lit differently: the north-facing ones darker, the south-facing ones lighter, and the burn scar may look different on them. How much does the light itself change what the satellite sees on our slopes?

---

## Notes and sources

- Sentinel-2 L2A image of 10 April 2026, tile T29TPJ, orbit R037 (Copernicus Data Space Ecosystem), opened in SNAP 14.
- EFFIS area: record 294223, 700 ha. https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/ (accessed 21 November 2026)
- Forestry service area: edu.forestry.es, 681 ha (accessed 9 November 2026).
- SNAP help, 'Vector Data Management' page (version 13 pages; it works the same in SNAP 14): drawing a polygon (a double click closes the shape), the default `geometry` layer. https://step.esa.int/main/wp-content/help/versions/13.0.0/snap/org.esa.snap.snap.help/desktop/VectorDataManagement.html
- QGIS 4.2, Field Calculator: the functions `$area`, `area` and `transform`.
