---
title: "1.3 Whose land is it"
---

> **Research route.** Stage 1 of 8 – the place and the question. We have the project and the outline of the fire. Today we find out whose land burnt and split the burn scar between Allande and Tineo. Inside these two municipalities we will look for the fire history.

## Where we are

We have a QGIS project in the coordinate reference system EPSG:32629 and the outline of the burn scar of 6 April 2026 from EFFIS, `work/effis_294223.gpkg`. We measured its area ourselves: 700.18 ha on the ellipsoid. In the EFFIS record the fire has one municipality, Allande. But the fire burnt along the boundary between two municipalities, and according to the research route the whole study is carried out inside these two municipalities, Allande and Tineo. Before we build anything more on this land, we need to know where it ends and where the boundary between them runs. The question of the lesson: what part of the burn scar lies in Allande and what part in Tineo – and how much does this answer depend on how accurately the boundary is drawn?

## What we will have at the end

- The official boundaries of all 78 municipalities of Asturias, saved locally with a date: `data/ideas_<date>/ideas_concejos.gpkg`.
- The burn scar cut along the municipal boundary, with the area of each piece: `work/effis_294223_by_concejo.gpkg`.
- The answer as a number: how many hectares of the burn scar are in Allande and how many in Tineo, and how many hectares move from one municipality to the other if the boundary is shifted by one metre.
- The ability to take features from a web service, cut one layer with the boundaries of another and check the result: by the sum, and by its sensitivity to the boundary.

## Research

**Why the project needs this.** A municipality in Asturias is called a **concejo** (in Asturian, *conceyu*). For us, the boundaries of the two concejos are the outer frame of the study: the research route says that we look for places to compare only inside Allande and Tineo. So we need accurate, official boundaries, and they will stay in the project until the end of the work. The second reason is a check. The EFFIS record assigns the whole fire to Allande. The `COMMUNE` field holds one name, and from it we cannot tell whether the burn scar lies in one concejo or two. This is a claim, and we will check it the way an engineer checks any claim made by someone else: by putting an independent official source beside it.

**What is known.** The official municipal boundaries of Spain are kept by the National Geographic Institute (IGN) in the Database of Jurisdictional Boundaries (BDLJE). This database comes with two honest caveats. First: the accuracy of the lines corresponds at best to a scale of 1:25,000, except on stretches that have been re-surveyed on the ground. Second: some lines are "provisional", without legal force: the parties have not agreed where exactly the boundary runs [6]. The government of Asturias publishes its own concejo boundaries in its spatial data infrastructure IDEAS (*Infraestructura de Datos Espaciales de Asturias*). Inside the region these lines repeat the BDLJE; the only thing of its own in IDEAS is the coastline, taken from a detailed regional map at 1:5000 [5].

**The options – where to get the boundaries.**

1. **The national IGN database.** It can be downloaded as a shapefile from the CNIG Download Centre or obtained through a web service [6]. This is the original source, but it covers the whole of Spain, and we need two concejos.
2. **The regional IDEAS layer** through a web service. Inside Asturias the lines are the same as in the BDLJE, the layer holds only the 78 concejos, and the Asturian name and the municipality code are added to the Spanish name.
3. **OpenStreetMap.** It has boundaries, but it is not an official source, and we will not rely on it in the study.

**File or service.** We have already taken data from the internet: the OpenStreetMap basemap through `XYZ Tiles`. A basemap is a picture. The server sends ready-made square tiles of an image, and QGIS puts them together into a map. We can look at it, but we cannot calculate with it: a picture has no features, no table and no areas. There are services of another kind that send the features themselves – outlines with attributes, the same as in our GeoPackage. The most widespread standard for such services is **WFS, Web Feature Service** [1]. In QGIS a layer from a WFS service behaves like an ordinary vector layer: it has a table, and we can select from it with an expression, measure it, intersect it and save it locally to a file.

| | Picture service (XYZ, WMS) | Feature service (WFS) |
|---|---|---|
| what the server sends | a ready-made image | outlines and their attributes |
| attribute table | no | yes |
| can be measured and intersected | no | yes |
| what we use it for | the basemap | data for calculation |

**Our choice and why.** We take the IDEAS layer through its WFS service `UnidadesAdministrativas` [2]. For our boundary between Allande and Tineo it gives the same line as the national database, so we lose nothing in the answer. And we get exactly what we need: 78 concejos, the municipality code, and the layer that the administration of Asturias itself uses. To be fair, choosing IGN would have given the same answer. Convenience decides it, not accuracy.

**How to cut the burn scar.** QGIS has three similar tools, and it matters which one we choose:

- `Select by Location` will tell us which concejos the burn scar touches, but not how many hectares are in each;
- `Clip` will cut the burn scar along the boundaries, but the pieces will keep only the attributes of the burn scar: we will not know which piece is in which concejo [4];
- `Intersection` will cut the burn scar and give each piece the attributes of both layers: the burn scar number and the concejo name [4].

We need the third.

**What could mislead us, and how we will notice.**

- **The service did not send everything.** The connection may break halfway. Check: we count the features; there should be 78.
- **The service has changed.** Tomorrow the boundaries on the server may be updated. So we save a local copy, with the date in the folder name.
- **Old values in new pieces.** `Intersection` cuts only the geometry and copies the field values into each piece as they are [4]. The area of the whole burn scar would end up in both pieces. So we calculate the areas again after cutting.
- **Gaps and overlaps.** If the concejo boundaries overlapped somewhere, the sum of the pieces would be larger than the whole; if there were a gap between them, smaller. Check: the sum of the pieces equals the area of the whole burn scar.
- **An inaccurate or disputed boundary.** The line may be drawn to an accuracy of metres, or have no legal force at all. Check: we measure how many hectares move from one concejo to the other when the boundary is shifted, and look up the status of this line in the national database.

## How to do it

### Step 1. We connect the service and load the concejos

**Why.** To get the official concejo boundaries as features we can calculate with.

**Data**

- service: IDEAS, `UnidadesAdministrativas`, WFS;
- address: `https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer`
- licence: CC BY 4.0; the source is credited as the IDEAS terms ask: "Origen de los datos: Administración del Principado de Asturias" [3]. The holder of the concejo boundaries themselves, as the layer description says, is the Instituto Geográfico Nacional (IGN), so captions of the boundaries name it as well.

A service is connected once, like the `XYZ Tiles` basemap: we give the connection a name and enter the address. After that QGIS remembers it.

1. We open the project `bustantigo.qgz`.
2. Menu `Layer` → `Data Source Manager`. With keys: macOS – `Cmd+L`; Windows and Linux – `Ctrl+L`.
3. In the left column of the window we choose the `WFS / OGC API - Features` tab.
4. In the `Server Connections` section we click `New`. The window for a new connection opens. We need two fields in it and leave the rest as they are:
   - `Name`: `IDEAS Unidades Administrativas`;
   - `URL`: the service address from the **Data** block above.
5. `OK`. The connection appears in the `Server Connections` list.

![The new WFS connection window: Name – IDEAS Unidades Administrativas, URL – the service address; the other fields at their defaults](../../images/ch01-03-wfs-new-connection.jpg)

6. We click `Connect`. QGIS asks the service which layers it has and shows the list. There are three: `Asturias` (the boundary of the region), `Concejos` (municipalities) and `Localidades` (settlements).
7. We choose the line `Concejos` – `UnidadesAdministrativas:Concejos`.
8. Below, the `Coordinate Reference System` field says `EPSG:25830`. We do not change it.
9. `Add`, then `Close`.

![The Data Source Manager window, WFS / OGC API - Features tab: the IDEAS Unidades Administrativas connection, the Concejos layer selected, EPSG:25830](../../images/ch01-03-wfs-concejos.jpg)

At the bottom of the window there is a tick box `Only request features overlapping the view extent`. We leave it alone. It affects only drawing: QGIS loads for the map what is visible on screen, and loads the rest when we move the map. For huge layers this saves time. The feature count and saving to a file do not depend on it: QGIS still takes all the features from the service. We tested both settings of the box: in both cases 78 concejos arrive, and all 78 go into the file.

**Check.** Right-click the layer `UnidadesAdministrativas:Concejos` in the `Layers` panel → `Show Feature Count`. A number in square brackets appears next to the layer name: `[78]`. Asturias has 78 concejos – all of them have arrived.

### Step 2. We look at what has arrived

**Why.** Before calculating, to understand which coordinate reference system the layer is in and what is in its table.

**Coordinate reference system.** The layer arrived in `EPSG:25830` – ETRS89 / UTM zone **30N**. This is one of the three systems we considered when choosing the project's system. IDEAS serves the layer in zone 30, although our slope lies west of the meridian 6° W, in zone 29. Nothing needs to be reprojected: QGIS aligns the layers on the fly, as it aligned the EFFIS outline in degrees with the project in metres.

**Check.** We switch the layer on: the concejo outlines lie on the map, and the coastline matches. We select the layer `effis_294223` and drag it with the mouse above the concejos layer in the `Layers` panel. Now the main thing is visible: **the boundary between two concejos runs right through the burn scar**.

![IDEAS concejo boundaries over burn scar 294223: the boundary between Allande and Tineo crosses the burn scar. Boundaries: Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN); outline © European Union, EFFIS.](../../images/ch01-03-concejos-over-burn.jpg)

**The table.** Right-click the concejos layer → `Open Attribute Table`. The table has six fields:

| Field | What it holds |
|---|---|
| `OBJECTID` | the internal number of the feature in the IDEAS database |
| `CODIGO_INE` | the municipality code of the Spanish National Statistics Institute (INE): Allande `33001`, Tineo `33073`; `33` is the code of the province of Asturias |
| `CONCEJO` | the Spanish name, in capitals: `ALLANDE`, `TINEO` |
| `CONCEYU` | the Asturian name: `ALLANDE`, `TINÉU` |
| `st_area_shape_` | the area calculated in the IDEAS database, in square metres |
| `st_length_shape_` | the length of the boundary, in metres |

The INE code is the most reliable field for linking data from different sources: names are written in different ways (Tineo, TINEO, Tinéu), but there is only one code.

### Step 3. We save a copy locally

**Why.** A layer from a service lives on the server. Tomorrow the server may not respond, or the boundaries on it may be updated, and then nobody can repeat our result. So what the service gave us today we save in `data/` – like any downloaded data, unchanged and with a date.

1. In the folder `bustantigo/data/` we create the folder `ideas_<date>`, with today's date in place of `<date>`, for example `ideas_2026-12-04`. The convention is the same as with the EFFIS database: the date in the folder name says which version of the data our numbers come from.
2. Right-click the layer `UnidadesAdministrativas:Concejos` → `Export` → `Save Features As…`
3. `Format`: `GeoPackage`.
4. `File name`: we click `…`, choose the folder `data/ideas_<date>/`, name `ideas_concejos`.
5. `Layer name`: `concejos`.
6. `CRS`: we leave `EPSG:25830`. `data/` holds what we received, in the form in which we received it; we reproject only our own results, in `work/`.
7. `Add saved file to map` is ticked. `OK`.

![The Save Vector Layer As window: GeoPackage, file data/ideas_2026-12-04/ideas_concejos.gpkg, layer concejos, EPSG:25830](../../images/ch01-03-save-concejos.jpg)

A layer from the file has appeared in the project. In the `Layers` panel it is called `ideas_concejos — concejos`: first the file name, then the name of the layer inside it. The service layer `UnidadesAdministrativas:Concejos` is no longer needed: right-click → `Remove Layer…`. The connection to the service stays in `Data Source Manager`.

**Check.** Right-click the layer `ideas_concejos — concejos` → `Show Feature Count` gives `[78]`. Right-click → `Properties…` → `Information` tab: the `Coordinate Reference System (CRS)` section says `EPSG:25830`, and the `Feature count` line `78`.

### Step 4. We cut the burn scar along the boundaries

**Why.** To get pieces of the burn scar, each of which knows which concejo it lies in.

Let us imagine it on paper. We lay tracing paper with the burn scar outline over the map of municipalities and trace the burn scar again, and where a boundary runs through it, we trace the boundary too. We get two pieces, and on each we write: "burn scar 294223, Allande" and "burn scar 294223, Tineo". This is exactly what `Intersection` does.

Intersection is one of the QGIS processing tools. They are all collected in one panel, `Processing Toolbox`.

1. Menu `Processing` → `Toolbox`. The `Processing Toolbox` panel opens on the right. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the panel we type `intersection`. In the `Vector overlay` group we find `Intersection` and open it with a double click.
3. `Input layer`: `effis_294223 [EPSG:32629]` – what we cut.
4. `Overlay layer`: `ideas_concejos — concejos [EPSG:25830]` – what we cut with.
5. `Input fields to keep`: we click `…`, tick only `id`, `OK`. From the burn scar we need only its number.
6. `Overlay fields to keep`: we click `…`, tick `CODIGO_INE` and `CONCEJO`, `OK`.
7. `Intersection` is the name of the output file: we click `…` → `Save to File…`, folder `work/`, name `effis_294223_by_concejo.gpkg`.
8. `Run`. When the completion message appears at the bottom of the window, `Close`.

![The Intersection window: Input layer – effis_294223, Overlay layer – concejos; from the burn scar we take the field id, from the concejos CODIGO_INE and CONCEJO; output – work/effis_294223_by_concejo.gpkg](../../images/ch01-03-intersection.jpg)

Why do we take only `id` from the burn scar, and not the fields `area_ell_ha` and `area_utm_ha` that we calculated earlier? Because `Intersection` cuts only the geometry and copies the field values into each piece as they are [4]. The area of the whole burn scar, 700.18 ha, would end up in both pieces, and the table would be telling an untruth. Fields that describe the size of a feature – area, length, perimeter – are calculated again after any cutting.

Our layers are in different coordinate reference systems: the burn scar in zone 29, the concejos in zone 30. QGIS brings the second layer into the system of the first, so the result ends up in the burn scar's system, `EPSG:32629`. That is what we need: we keep all our results in the project's system.

**Check.** The layer `effis_294223_by_concejo` has appeared in the project. `Show Feature Count` gives `[2]`. `Properties…` → `Information`: `EPSG:32629`. The attribute table has two rows: `ALLANDE` with code `33001` and `TINEO` with code `33073`; both have the `id` `294223`.

We click the western piece, Allande, with the `Identify Features` tool and expand the `(Derived)` section. The `Parts` line says 2. The second part is a tiny sliver, about 11 square metres: in one place the concejo boundary runs almost along the edge of the burn scar, and a narrow scrap is left between the two lines. The IDEAS boundaries and the EFFIS outline were drawn by different people from different data, so such slivers where they meet are normal. It does not affect the area: 0.001 ha.

![The burn scar cut by the concejo boundary into two pieces: Allande in the west, Tineo in the east. Boundaries: Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN); outline © European Union, EFFIS.](../../images/ch01-03-by-concejo.jpg)

### Step 5. We calculate the areas of the pieces and check them by the sum

**Why.** To get the answer in hectares and make sure that nothing was lost in the cutting and nothing was counted twice.

We calculate the area in the same way as the area of the whole burn scar, in two ways: on the ellipsoid (the main one) and on the UTM plane (the check). First we check the project settings: menu `Project` → `Properties…` → `General` tab → `Measurements` section. It should say `Ellipsoid`: `WGS 84`, `Units for area measurement`: `Hectares`. `OK`.

1. Right-click the layer `effis_294223_by_concejo` → `Open Attribute Table`.
2. We switch on editing: menu `Layer` → `Toggle Editing`.
3. On the table toolbar we click `Open Field Calculator` (the abacus icon).
4. `Create a new field` is ticked. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. In the expression field we write:

```
$area
```

`$area` is the area of the feature on the ellipsoid, in the units chosen in the project settings, that is, in hectares. We click `OK`.

5. `Open Field Calculator` again. `Create a new field` is ticked. `Output field name`: `area_utm_ha`. `Output field type`: `Decimal number (real)`. In the expression field:

```
area($geometry) / 10000
```

`$geometry` is the geometry of the feature; `area(...)` is its area on the plane, in the units of the layer's coordinate reference system, that is, in square metres of UTM 29N; we divide by 10,000 to get hectares. We click `OK`.

6. We save: menu `Layer` → `Toggle Editing` → `Save`.

**Data**

- pieces: `work/effis_294223_by_concejo.gpkg`, 2 features, EPSG:32629;
- ellipsoid: WGS 84; plane: UTM 29N;
- the whole burn scar: 700.18 ha on the ellipsoid, 700.23 ha on the plane.

**Check.** The table has two new columns. We got:

| Concejo | INE code | On the ellipsoid, ha | On the UTM 29N plane, ha | Share of the burn scar |
|---|---|---|---|---|
| Allande | 33001 | 402.89 | 402.91 | 57.5% |
| Tineo | 33073 | 297.29 | 297.31 | 42.5% |
| total | | 700.18 | 700.23 | 100% |

![The attribute table of effis_294223_by_concejo: Allande and Tineo, INE codes, the fields area_ell_ha and area_utm_ha](../../images/ch01-03-areas-table.jpg)

The share is the area of a piece divided by the area of the whole burn scar: `402.89 / 700.18 = 0.575`, that is, 57.5%.

The pieces add up to 700.18 ha on the ellipsoid and 700.23 on the plane – exactly the area of the whole burn scar. So there are no gaps and no overlaps. We compare like with like: ellipsoid with ellipsoid, plane with plane. (If you add up the plane areas rounded to hundredths, you get 700.22: the missing hundredth is rounding, not a loss.)

### Step 6. We measure how much of the boundary runs through the burn scar

**Why.** To find out how much the answer depends on the accuracy of the boundary itself. For this we need the length of the boundary inside the burn scar: every metre of shift in the boundary moves a strip as long as this whole line and one metre wide from one concejo to the other.

The length can be measured without drawing the line. The perimeter of each piece consists of two parts: its own stretch of the burn scar edge and the concejo boundary. If we add up the perimeters of the two pieces, the whole edge of the burn scar enters the sum once, and the boundary twice, once for each piece. So:

```
border_m = (perimeter_allande + perimeter_tineo - perimeter_whole) / 2
```

`border_m` is the length of the boundary inside the burn scar in metres; `perimeter_allande` and `perimeter_tineo` are the perimeters of the pieces; `perimeter_whole` is the perimeter of the whole burn scar.

**The perimeters of the pieces.**

1. In the attribute table of the layer `effis_294223_by_concejo` we switch on editing: menu `Layer` → `Toggle Editing`.
2. `Open Field Calculator`. `Create a new field` is ticked. `Output field name`: `perim_m`. `Output field type`: `Decimal number (real)`. In the expression field:

```
perimeter($geometry)
```

`perimeter(...)` is the perimeter on the plane, in the units of the layer's coordinate reference system, that is, in UTM 29N metres [9]. We use it rather than `$perimeter` because `$perimeter` gives the perimeter in the project's units, which we set to kilometres; here the perimeter on the plane and on the ellipsoid differ by less than a metre. We click `OK`.

3. We save: `Layer` → `Toggle Editing` → `Save`.

**The perimeter of the whole burn scar.** There is no need to write it to a field; it is enough to look at it.

1. Right-click the layer `effis_294223` → `Open Attribute Table`.
2. `Open Field Calculator`. In the expression field we write `perimeter($geometry)`.
3. We read the `Preview` line under the expression field: `16285.70…`. We click `Cancel`: no field is created and the file does not change.

**Data**
- perimeters of the pieces: the field `perim_m` in `work/effis_294223_by_concejo.gpkg`;
- perimeter of the whole burn scar: `work/effis_294223.gpkg`, UTM 29N.

**Check.** We got: Allande – 12,842.0 m, Tineo – 12,122.8 m, the whole burn scar – 16,285.7 m. We substitute:

```
(12842.0 + 12122.8 - 16285.7) / 2 = 4339.6
```

The boundary runs through the burn scar for 4.34 km. Shifting it by one metre moves `4339.6 × 1 / 10000 = 0.43` hectares.

### Step 7. We write it down

**Why.** So that a month from now we know where the numbers came from and which version of the data they were obtained with.

In `log.txt` we add:

```
## Whose land — <today's date>
- IDEAS WFS UnidadesAdministrativas, layer Concejos: 78 features, EPSG:25830
- saved as data/ideas_<date>/ideas_concejos.gpkg (layer concejos)
- Intersection effis_294223 x concejos: work/effis_294223_by_concejo.gpkg, EPSG:32629, 2 features
- Allande (INE 33001): 402.89 ha (57.5 %) | Tineo (INE 33073): 297.29 ha (42.5 %)
- sum 700.18 ha = whole burn; EFFIS COMMUNE says Allande only
- border inside the burn 4339.6 m: 1 m of shift moves 0.43 ha between concejos
```

In place of `<date>` and `<today's date>` we put our own dates.

We save the project: menu `Project` → `Save` (macOS – `Cmd+S`, Windows and Linux – `Ctrl+S`).

## What we got and what it means

**The burn scar lies in two concejos.** 402.89 ha (57.5%) in Allande and 297.29 ha (42.5%) in Tineo. The EFFIS record assigns the whole fire to Allande, but in fact more than two fifths of the burn scar lie in Tineo. The `COMMUNE` field is good as a hint of where to look, but not as an answer.

**The answer hardly depends on the accuracy of the boundary.** Every metre of shift in the boundary moves 0.43 ha. Even if the line on the ground runs 10 metres to one side, that is 4.3 ha – 0.6% of the burn scar – and each share changes by less than a percentage point. Compare this with the edge of the burn scar itself under the same shift, one Sentinel-2 pixel, 20 m: the boundary would move `4339.6 × 20 / 10000 = 8.7` ha, while the area of the burn scar would change by about 33 ha. The uncertainty of the burn scar outline is about four times greater than the uncertainty of the boundary.

**The 11 m² sliver** where the lines meet is not an error but a trace of the fact that the two lines were drawn by different people from different data. It does not affect the area, but such slivers are worth remembering: they appear wherever layers from different sources meet, and we will come across them again when we lay our own outlines over other people's.

**For the study.** The `concejos` layer is now the outer frame of the study area. We will look for places to compare only inside Allande and Tineo, and for every patch of burn scar we will know which concejo it is in – by the INE code, not by name.

## Three questions

1. Why did we not trust the `COMMUNE` field in the EFFIS record?

   :::{dropdown} Answer
   The field can hold only one name, but a burn scar can lie in several municipalities. This is a claim that has to be checked against an independent official source. We checked it against the IDEAS boundaries: there are two concejos, Allande and Tineo, and more than two fifths of the burn scar is in Tineo.
   :::

2. Why did we cut the burn scar with `Intersection` and not with `Clip`?

   :::{dropdown} Answer
   `Clip` would also cut the burn scar along the boundaries, but the pieces would keep only the attributes of the burn scar, and we would not know which piece is in which concejo. `Intersection` gives each piece the attributes of both layers: the burn scar number and the concejo code and name.
   :::

3. Why did we measure the length of the boundary inside the burn scar when the areas had already been calculated?

   :::{dropdown} Answer
   To find out how much the answer depends on the accuracy of the boundary itself. The line is drawn to an accuracy of metres and could have been disputed. A length of 4.34 km means that a metre of shift moves 0.43 ha, and 10 m moves 0.6% of the burn scar. The answer is robust, and now we know this rather than assume it.
   :::

## Why we can trust it

- **Data.** The boundaries come from the official layer of the government of Asturias. Our dated copy is in `data/`, unchanged; all 78 concejos arrived.
- **The line itself.** Inside the region IDEAS repeats the national BDLJE database [5]. We checked this on our boundary (the calculation is in the project repository, `research/code/border_allande_tineo.py`): the vertices of the IDEAS line inside the burn scar lie no more than 6 cm from the line in the national IGN database. In that database the stretch of the Allande–Tineo boundary near the burn scar is marked as agreed, that is, not provisional [7].
- **The sum.** The sum of the pieces equals the area of the whole burn scar, both on the ellipsoid and on the plane.
- **Sensitivity.** The answer is robust to a shift in the boundary: a metre of shift moves 0.43 ha.
- **What has not been checked.** We do not know where the boundary runs on the ground: the accuracy of its drawing is at best 1:25,000 [6]. And we are still dividing the EFFIS outline, not the real burn scar: how well the two match, our own burn scar map will show.

## Worth knowing

The boundary we used today to cut the burn scar is not just a line on a map. From 1870, when the National Geographic Institute was founded, until the middle of the twentieth century, its surveyors drew up records of the demarcation of municipalities – *actas de deslinde* – and used them to put the boundaries on the national topographic map [8]. The digital lines came later, by digitising the printed maps, which is why their accuracy is limited to a scale of 1:25,000 [6]. And where neighbouring municipalities never reached agreement, the line in the database is still marked as provisional [6]. So behind the "agreed" status of our boundary stands the agreement of both sides.

## Programmer's tips

- **The feature count is the first check of anything that comes from a service.** `Show Feature Count` takes a second and tells you at once whether everything has arrived.
- **A service is not an archive.** Everything we take from a service and calculate with, we save locally in `data/` with a date. A year later the calculation can be repeated on the same data.
- **Take only the fields you need into an intersection.** `Input fields to keep` and `Overlay fields to keep` give a short table, without old values that would become untrue after cutting.
- **The sum of the parts equals the whole.** After any cutting (`Intersection`, `Clip`, `Split with lines`), add up the areas of the pieces and compare the total with the area of the whole.
- **The length of a shared boundary from perimeters.** The sum of the perimeters of the pieces minus the perimeter of the whole, divided by two. No need to draw the line.
- **A code instead of a name.** Link data by the INE code, not by name: `TINEO`, `Tineo` and `Tinéu` are three different words to a computer.

## New terms

| Term | What it is |
|---|---|
| Concejo (*conceyu*) | a municipality of Asturias; there are 78 of them |
| INE, INE code | Instituto Nacional de Estadística; the five-digit code of a municipality: two digits for the province and three for the municipality |
| IDEAS | Infraestructura de Datos Espaciales de Asturias – the spatial data infrastructure of the government of Asturias |
| BDLJE | Base de Datos de Límites Jurisdiccionales de España – the national database of the boundaries of municipalities, provinces and regions; maintained by IGN |
| Provisional line (*provisional*) | a stretch of boundary without legal force: the neighbours have not agreed where it runs |
| WFS, Web Feature Service | a web service that sends the features themselves, with their attributes |
| XYZ Tiles, WMS | web services that send a ready-made image of the map |
| Data Source Manager | the QGIS window through which files, databases and web services are connected |
| Processing Toolbox | the QGIS panel with all the processing tools |
| Intersection | the common part of the features of two layers; each piece gets the attributes of both |
| Clip | cuts a layer with the boundaries of another, but keeps only the attributes of the first |
| Input layer / Overlay layer | the layer we cut / the layer we cut with |
| Multipart, parts | a feature made of several separate pieces; the number of parts is the `Parts` line in `Identify Results` |
| Sliver | a tiny piece where two lines drawn from different data meet |

## Possible mistakes

**After `Connect` the `Data Source Manager` window shows an empty list or an error.** Check the address: it must be pasted in full, with no space at the end. Check the internet connection. If the server of the government of Asturias does not respond, wait and try again later: this happens with any service.

**The layer has fewer than 78 concejos.** The service did not send all the features: this happens if the connection broke halfway. Remove the layer and add it again.

**`Intersection` gave an empty layer.** Check that `Input layer` is the burn scar and `Overlay layer` the concejos, and that both layers lie in the same place on the map.

**Both pieces in the table have an area of 700.18.** You kept all the fields in `Input fields to keep`, and the old area of the burn scar was copied into both pieces. This is not a tool error: that is how the tool works. Calculate the areas again (step 5) into new fields, or repeat the intersection taking only `id` from the burn scar.

**The area is in square metres, not hectares.** `Hectares` is not chosen in the project settings (step 5), or the division by 10,000 is missing from the expression with `area($geometry)`.

**The perimeter came out as a number like 12.84.** You wrote `$perimeter` instead of `perimeter($geometry)`: that is the perimeter in kilometres, the project's units. Recalculate the field with `perimeter($geometry)`.

**The sum of the pieces does not equal the area of the burn scar.** Compare like with like: ellipsoid with ellipsoid (700.18), plane with plane (700.23).

## Try it on your own data

Take your own outline – a burn scar, a plot, a forest compartment – and the municipal boundaries of your region. In Spain every region has its own spatial data infrastructure with WFS services; the National Geographic Institute has the boundaries for the whole country. Intersect the outline with the boundaries, calculate the areas of the pieces on the ellipsoid and check that their sum equals the area of the whole. Then measure the length of the boundary inside the outline from the perimeters and calculate how many hectares a 10 m shift of the boundary moves.

## Three exercises

1. What share of its territory did each concejo lose to the fire? Calculate the areas of Allande and Tineo on the ellipsoid: in the layer `ideas_concejos — concejos`, select the concejo with the `Identify Features` tool and read the `Area (Ellipsoidal)` line in the `(Derived)` section, or open `Field Calculator`, write `$area` and read `Preview` without saving the field. Divide the burnt area in the concejo by this area.

   :::{dropdown} Answer
   We got 33,937.1 ha for Allande and 54,085.1 ha for Tineo. Shares: `402.89 / 33937.1 = 0.0119`, that is, about 1.2% of the territory of Allande; `297.29 / 54085.1 = 0.0055`, about 0.55% of the territory of Tineo. Allande lost more in hectares, and its share of territory is also larger – more than twice as large.
   :::

2. (On ellipsoidal and plane areas.) In the table of the layer `ideas_concejos — concejos`, the field `st_area_shape_` for Allande holds 339859611.6 – that is square metres, or 33,986.0 ha – while on the ellipsoid we got 33,937.1 ha. Where does a difference of almost 49 hectares come from?

   :::{dropdown} Answer
   `st_area_shape_` is a plane area calculated in the IDEAS system, `EPSG:25830`, that is, in UTM zone 30. Allande lies west of 6° W, outside zone 30, where the projection distorts areas more. The area on the ellipsoid does not depend on the zone, so that is the one we take, and we keep the plane area only as a check. On the plane of zone 29 we get 33,938.7 ha (the calculation is in the project repository, `research/code/area_by_concejo_294223.py`) – almost the same as on the ellipsoid.
   :::

3. (On the project's coordinates.) In which concejo is the centre of the burn scar, the point `688473, 4801954` in EPSG:32629? Find it on the map with the `Coordinate` field at the bottom of the window and click the layer `effis_294223_by_concejo` with the `Identify Features` tool.

   :::{dropdown} Answer
   In Allande, INE code 33001. The boundary with Tineo runs further east.
   :::

## What we can do now

- Tell a picture service from a feature service and connect a WFS service.
- Save data from a service locally with a date and check that everything has arrived.
- Choose between `Select by Location`, `Clip` and `Intersection`, and cut one layer with the boundaries of another, keeping only the fields we need.
- Recalculate the areas of the pieces and check them by their sum.
- Measure the length of a shared boundary from perimeters and estimate how much the answer depends on the boundary.

## What we saved

| File | Where |
|---|---|
| `ideas_concejos.gpkg`, layer `concejos` – the 78 concejos of Asturias, IDEAS, EPSG:25830 | `bustantigo/data/ideas_<date>/` |
| `effis_294223_by_concejo.gpkg` – the burn scar by concejo, fields `id`, `CODIGO_INE`, `CONCEJO`, `area_ell_ha`, `area_utm_ha`, `perim_m` | `bustantigo/work/` |
| the project with the layers `ideas_concejos — concejos` and `effis_294223_by_concejo` | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. Training Manual, Lesson: Web Feature Services. <https://docs.qgis.org/latest/en/docs/training_manual/online_resources/wfs.html> – accessed 4 December 2026.

1. Same source: WFS sends the features themselves, WMS a ready-made image.
2. Principado de Asturias, IDEAS. WFS service `UnidadesAdministrativas`, layer `Concejos`. <https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer> – retrieved 4 December 2026.
3. SITPA-IDEAS. Licencias y términos de uso. <https://ideas.asturias.es/licencias-terminos-uso> – accessed 4 December 2026.
4. QGIS Documentation. User Manual, Processing algorithms: Vector overlay → Clip, Intersection (the warning "Geometry modification only"). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html> – accessed 4 December 2026.
5. Principado de Asturias. Description of the layers of the service `UnidadesAdministrativas`. <https://sig.asturias.es/servicios/rest/services/UnidadesAdministrativas/MapServer/layers> – accessed 4 December 2026.
6. Instituto Geográfico Nacional. Divisiones Administrativas de España (BDLJE): description, accuracy, provisional lines, formats. <https://datos.gob.es/es/catalogo/e00125901-spaignllm> – accessed 7 December 2026.
7. Instituto Geográfico Nacional. INSPIRE WFS service `unidades-administrativas`, layer `au:AdministrativeBoundary`, line Allande–Tineo (`M34033333001M34033333073`), field `legalStatus`: `agreed`. <https://www.ign.es/wfs-inspire/unidades-administrativas> – retrieved 7 December 2026. Licence: "BDLJE CC-BY 4.0 ign.es".
8. Instituto Geográfico Nacional. La hoja registral (Jornadas Ibéricas de Infraestructuras de Datos Espaciales, 2015): the history of municipal demarcation records since 1870. <https://idee.es/resources/presentaciones/JIIDE15/20151104/8_La_hoja_registral_JIIDE.pdf> – accessed 7 December 2026.
9. QGIS Documentation. User Manual, List of functions: Geometry functions → `perimeter`, `$perimeter`. <https://docs.qgis.org/latest/en/docs/user_manual/expressions/functions_list.html> – accessed 7 December 2026.
