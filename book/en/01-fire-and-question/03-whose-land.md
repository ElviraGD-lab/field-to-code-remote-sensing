---
title: "1.3 Whose land is it"
---

## Where we are

We have a QGIS project in the coordinate reference system EPSG:32629 and the outline of the burn scar of 6 April 2026 from EFFIS, `work/effis_294223.gpkg`, with an area of 700.18 ha. In the EFFIS record the fire has one municipality – Allande. But the fire burnt on the boundary between two municipalities, and our slope is the site of the whole study. Before we measure anything more on it, we need to know whose land it is on. The question of the lesson: what part of the burn scar lies in Allande, and what part in Tineo?

## What we will have at the end

- The official boundaries of all 78 municipalities of Asturias, saved locally with a date: `data/ideas_<date>/ideas_concejos.gpkg`.
- The burn scar cut along the municipal boundary, with the area of each piece: `work/effis_294223_by_concejo.gpkg`.
- The answer as a number: how many hectares of the burn scar are in Allande and how many in Tineo.
- A skill: taking data from a web service, intersecting two layers and calculating the areas of the pieces correctly.

## Why the study needs this

A municipality in Asturias is called a **concejo** (in Asturian, *conceyu*). It is the first thing anyone asks about a place in Asturias: the concejo appears in fire records (EFFIS even has a field for it), in statistics, in any conversation with the local administration about the slope. If we trust the EFFIS record, we will assign the whole fire to Allande – and everything we later calculate "by municipality" will be wrong.

So today we do what an engineer does with any claim made by someone else: we put an independent official source beside it and check. The plan is simple:

1. take the official boundaries of the concejos from the government of Asturias;
2. save them locally;
3. cut the burn scar along them;
4. calculate the area of each piece and check the sum.

## Step 1. What a feature service is

In lesson 1.1 we already took data from the internet: the OpenStreetMap basemap through `XYZ Tiles`. A basemap is a **picture**. The server sends ready-made square tiles of an image, and QGIS puts them together into a map. We can look at it, but we cannot calculate with it: a picture has no features, no table and no areas.

There are services of another kind – they send **the features themselves**: outlines with attributes, the same as in our GeoPackage. The most widespread standard for such services is **WFS, Web Feature Service** [1]. In QGIS a layer from a WFS service behaves like an ordinary vector layer: it has an attribute table, and we can select from it with an expression, measure it, intersect it and save it locally to a file.

| | Picture service (XYZ, WMS) | Feature service (WFS) |
|---|---|---|
| what the server sends | a ready-made image | outlines and their attributes |
| attribute table | no | yes |
| can be measured and intersected | no | yes |
| what we use it for | the basemap | data for calculation |

The official boundaries of the concejos are maintained by the government of Asturias. It publishes them in its spatial data infrastructure **IDEAS** (*Infraestructura de Datos Espaciales de Asturias*), among other ways through the WFS service `UnidadesAdministrativas` – "administrative units" [2].

## Step 2. We connect the service and load the concejos

**Data**

- service: IDEAS, `UnidadesAdministrativas`, WFS;
- address: `https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer`
- licence: CC BY 4.0; the source is credited with the formula "Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias" [3].

A service is connected once, as we connected `XYZ Tiles` in lesson 1.1: we give the connection a name and enter the address. After that QGIS remembers it.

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

Now about `EPSG:25830`. This is ETRS89 / UTM zone **30N** – not our zone 29. The government of Asturias keeps all its data in zone 30, although the zone boundary, the meridian 6° west, divides the region in two, and our slope lies further west, in zone 29 (lesson 1.1). We reproject nothing: QGIS aligns the layers on the fly, as it aligned the EFFIS outline in degrees with the project in metres.

**Check.** We switch the layer on: the grey concejo outlines lie on the basemap, and the coastline matches. We select the layer `effis_294223` and put it above the concejos layer in the `Layers` panel (drag it with the mouse). Now the main thing is visible: **the boundary between two concejos runs right through the burn scar**.

![IDEAS concejo boundaries over burn scar 294223: the boundary between Allande and Tineo crosses the burn scar. Boundaries: Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias; outline © European Union, EFFIS.](../../images/ch01-03-concejos-over-burn.jpg)

Open the layer's attribute table: right-click → `Open Attribute Table`. It has six fields:

| Field | What it holds |
|---|---|
| `OBJECTID` | the internal number of the feature in the IDEAS database |
| `CODIGO_INE` | the municipality code of the Spanish National Statistics Institute (INE): Allande `33001`, Tineo `33073`; `33` is the code of the province of Asturias |
| `CONCEJO` | the Spanish name, in capitals: `ALLANDE`, `TINEO` |
| `CONCEYU` | the Asturian name: `ALLANDE`, `TINÉU` |
| `st_area_shape_` | the area calculated in the IDEAS database, in square metres |
| `st_length_shape_` | the length of the boundary, in metres |

The INE code is the most reliable field for linking data from different sources: names are written in different ways (Tineo, TINEO, Tinéu), but there is only one code.

## Step 3. We save a copy locally

A layer from a service lives on the server. Tomorrow the server may not respond, or the boundaries on it may be updated, and then nobody can repeat our result. So what the service gave us today we save in `data/` – like any downloaded data, unchanged and with a date.

1. In the folder `bustantigo/data/` we create the folder `ideas_<date>`, with today's date in place of `<date>`, for example `ideas_2026-12-04`. This is the same convention as with the EFFIS database in lesson 1.2: the date in the folder name says which version of the data our numbers come from.
2. Right-click the layer `UnidadesAdministrativas:Concejos` → `Export` → `Save Features As…`
3. `Format`: `GeoPackage`.
4. `File name`: `…`, folder `data/ideas_<date>/`, name `ideas_concejos`.
5. `Layer name`: `concejos`.
6. `CRS`: we leave `EPSG:25830`. `data/` holds what we received, as we received it; we reproject only our own results, in `work/`.
7. `Add saved file to map` is ticked. `OK`.

![The Save Vector Layer As window: GeoPackage, file data/ideas_2026-12-04/ideas_concejos.gpkg, layer concejos, EPSG:25830](../../images/ch01-03-save-concejos.jpg)

A layer from the file has appeared in the project. In the `Layers` panel it is called `ideas_concejos — concejos`: first the file name, then the name of the layer inside it. The service layer `UnidadesAdministrativas:Concejos` is no longer needed: right-click → `Remove Layer…`. The connection to the service stays in `Data Source Manager`.

**Check.** `Show Feature Count` for the layer `ideas_concejos — concejos` gives `[78]`. Right-click → `Properties…` → `Information` tab: `EPSG:25830`, `Feature count` – `78`.

## Step 4. We cut the burn scar along the boundaries

We need to cut the burn scar outline along the concejo boundaries so that each piece knows which concejo it lies in. This operation is called an **intersection**. It takes the common part of the features of two layers and gives each piece the attributes of both: from the burn scar its number, from the concejo its code and name.

Imagine it on paper. We lay tracing paper with the burn scar outline over the map of municipalities and trace the burn scar again, but where a boundary runs through it, we trace the boundary too. We get two pieces, and on each we write: "burn scar 294223, Allande" and "burn scar 294223, Tineo". This is exactly what `Intersection` does.

Intersection is one of the QGIS processing tools. They are all collected in one panel, `Processing Toolbox`.

1. Menu `Processing` → `Toolbox`. The `Processing Toolbox` panel opens on the right. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the panel we type `intersection`. In the `Vector overlay` group we find `Intersection` and open it with a double click.
3. `Input layer`: `effis_294223 [EPSG:32629]` – what we cut.
4. `Overlay layer`: `ideas_concejos — concejos [EPSG:25830]` – what we cut with.
5. `Input fields to keep`: we click `…`, tick only `id`, `OK`. From the burn scar we need only its number.
6. `Overlay fields to keep`: `…`, we tick `CODIGO_INE` and `CONCEJO`, `OK`.
7. `Intersection` (this is the name of the output file): we click `…` → `Save to File…`, folder `work/`, name `effis_294223_by_concejo.gpkg`.
8. `Run`. When the completion message appears at the bottom of the window, `Close`.

![The Intersection window: Input layer – effis_294223, Overlay layer – concejos; from the burn scar we take the field id, from the concejos CODIGO_INE and CONCEJO; output – work/effis_294223_by_concejo.gpkg](../../images/ch01-03-intersection.jpg)

Why do we take only `id` from the burn scar, and not the fields `area_ell_ha` and `area_utm_ha` from lesson 1.2? Because `Intersection` cuts **only the geometry**. It copies the field values into each piece as they are [4]. The area of the whole burn scar, 700.18 ha, would end up in both pieces, and the table would be telling an untruth. Fields that describe the size of a feature – area, length, perimeter – are calculated again after any cutting. That is what we do in the next step.

The layers are in different coordinate reference systems: the burn scar in zone 29, the concejos in zone 30. QGIS brings the second layer into the system of the first, so the result ends up in the burn scar's system, `EPSG:32629`. That is what we need: we keep all our results in the project's system.

**Check.** The layer `effis_294223_by_concejo` has appeared in the project. `Show Feature Count` gives `[2]`. `Properties…` → `Information`: `EPSG:32629`. The attribute table has two rows: `ALLANDE` with code `33001` and `TINEO` with code `33073`; both have the `id` `294223`.

Click the western piece, Allande, with the `Identify Features` tool and expand the `(Derived)` section. The `Parts` line says 2. The second part is a tiny sliver, about 11 square metres: in one place the concejo boundary runs almost along the edge of the burn scar, and a narrow scrap is left between the two lines. The IDEAS boundaries and the EFFIS outline were drawn by different people from different data, so such slivers where they meet are normal. It does not affect the area: 0.001 ha.

![The burn scar cut by the concejo boundary into two pieces: Allande in the west, Tineo in the east. Boundaries: Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias; outline © European Union, EFFIS.](../../images/ch01-03-by-concejo.jpg)

## Step 5. We calculate the areas of the pieces

We calculate the area as in lesson 1.2, in two ways: on the ellipsoid (the main one) and on the UTM plane (the check). The project settings from that lesson have been kept: `Project` → `Properties…` → `General` → `Measurements` – `Ellipsoid`: `WGS 84`, areas in `Hectares`. Check that this is so.

1. We select the layer `effis_294223_by_concejo` and open its attribute table: right-click → `Open Attribute Table`.
2. We switch on editing: menu `Layer` → `Toggle Editing`.
3. On the table toolbar we click `Open Field Calculator` (the abacus icon).
4. `Create a new field` is ticked. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. In the expression field:

```
$area
```

`$area` is the area of the feature on the ellipsoid, in the project's units, that is, in hectares. `OK`.

5. `Open Field Calculator` again. `Output field name`: `area_utm_ha`, the same type. Expression:

```
area($geometry) / 10000
```

`$geometry` is the geometry of the feature; `area(...)` is its area on the plane, in the units of the layer's system, that is, in square metres of UTM 29N; we divide by 10,000 to get hectares. `OK`.

6. We save: `Layer` → `Toggle Editing` → `Save`.

**Data**

- pieces: `work/effis_294223_by_concejo.gpkg`, 2 features, EPSG:32629;
- ellipsoid: WGS 84; plane: UTM 29N;
- the whole burn scar (lesson 1.2): 700.18 ha on the ellipsoid, 700.23 ha on the plane.

What we got:

| Concejo | INE code | On the ellipsoid, ha | On the UTM 29N plane, ha | Share of the burn scar |
|---|---|---|---|---|
| Allande | 33001 | 402.89 | 402.91 | 57.5% |
| Tineo | 33073 | 297.29 | 297.31 | 42.5% |
| total | | 700.18 | 700.23 | 100% |

![The attribute table of effis_294223_by_concejo: Allande and Tineo, INE codes, the fields area_ell_ha and area_utm_ha](../../images/ch01-03-areas-table.jpg)

The share is the area of a piece divided by the area of the whole burn scar: `402.89 / 700.18 = 0.575`, that is, 57.5%.

**Check by the sum.** The pieces add up to 700.18 ha – exactly the area of the whole burn scar in lesson 1.2. So nothing was lost in the cutting and nothing was counted twice. This is the most important check in the lesson: if the concejo boundaries overlapped somewhere, the sum would be larger than the whole; if there were a gap between them, it would be smaller.

## Step 6. What this means for the study

The EFFIS record assigns the whole fire to Allande. In fact 297 hectares, more than two fifths of the burn scar, lie in Tineo. Three things follow for us:

- everything we calculate on the slope "by municipality", we calculate for two concejos, not one;
- the `COMMUNE` field from EFFIS is good as a hint of where to look, but not as an answer;
- the `concejos` layer is the first layer of our study area: the fire history of the slope will lie on it (lesson 1.5), and for every patch we will know which concejo it is in.

## Step 7. We write it down

In `log.txt` we add:

```
## 1.3 Whose land — <today's date>
- IDEAS WFS UnidadesAdministrativas, layer Concejos: 78 features, EPSG:25830
- saved as data/ideas_<date>/ideas_concejos.gpkg (layer concejos)
- Intersection effis_294223 x concejos: work/effis_294223_by_concejo.gpkg, EPSG:32629, 2 features
- Allande (INE 33001): 402.89 ha (57.5 %) | Tineo (INE 33073): 297.29 ha (42.5 %)
- sum 700.18 ha = whole burn (lesson 1.2); EFFIS COMMUNE says Allande only
```

In place of `<date>` and `<today's date>` we put our own dates.

**We save the project**: `Project` → `Save` (macOS `Cmd+S`, Windows and Linux `Ctrl+S`).

## Worth knowing

The concejo boundaries in IDEAS were not drawn anew: they follow the Spanish database of jurisdictional boundaries (BDLJE), maintained by the National Geographic Institute. There is one exception – the coastline: IDEAS took it from its own 1:5000 map of Asturias, which is more detailed than the national one [5]. So the boundary between Allande and Tineo that we drew through the burn scar today is the same as in the country's official register, and the coast on the map is the most detailed one the region has.

## Programmer's tips

- **The feature count is the first check of anything that comes from a service.** `Show Feature Count` takes a second and tells you at once whether everything has arrived.
- **A service is not an archive.** Everything we take from a service and calculate with, we save locally in `data/` with a date. A year later you will be able to repeat the calculation on the same data.
- **Take only the fields you need into an intersection.** `Input fields to keep` and `Overlay fields to keep` give a short table, without old values that would become untrue after cutting.
- **The sum of the parts equals the whole.** After any cutting (`Intersection`, `Clip`, `Split`), add up the areas of the pieces and compare the total with the area of the whole.
- **A code instead of a name.** Link data by the INE code, not by name: `TINEO`, `Tineo` and `Tinéu` are three different words to a computer.

## New terms

| Term | What it is |
|---|---|
| Concejo (*conceyu*) | a municipality of Asturias; there are 78 of them |
| INE, INE code | Instituto Nacional de Estadística; the five-digit code of a municipality: two digits for the province and three for the municipality |
| IDEAS | Infraestructura de Datos Espaciales de Asturias – the spatial data infrastructure of the government of Asturias |
| WFS, Web Feature Service | a web service that sends the features themselves, with their attributes |
| XYZ Tiles, WMS | web services that send a ready-made image of the map |
| Data Source Manager | the QGIS window through which files, databases and web services are connected |
| Processing Toolbox | the QGIS panel with all the processing tools |
| Intersection | the common part of the features of two layers; each piece gets the attributes of both |
| Input layer / Overlay layer | the layer we cut / the layer we cut with |
| Multipart, parts | a feature made of several separate pieces; the number of parts is the `Parts` line in `Identify Results` |

## Possible mistakes

**After `Connect` the `Data Source Manager` window shows an empty list or an error.** Check the address: it must be pasted in full, with no space at the end. Check the internet connection. If the server of the government of Asturias does not respond, wait and try again later: this happens with any service.

**The layer has fewer than 78 concejos.** The service did not send all the features: this happens if the connection broke halfway. Remove the layer and add it again.

**`Intersection` gave an empty layer.** Check that `Input layer` is the burn scar and `Overlay layer` the concejos, and that both layers show on the map in the same place.

**Both pieces in the table have an area of 700.18.** You kept all the fields in `Input fields to keep`, and the old area of the burn scar was copied into both pieces. This is not a tool error: that is how the tool works. Calculate the areas again (step 5) into new fields, or repeat the intersection taking only `id` from the burn scar.

**The area is in square metres, not hectares.** `Hectares` is not chosen in the project settings (step 5), or the division by 10,000 is missing from the expression with `area($geometry)`.

**The sum of the pieces does not equal the area of the burn scar.** Compare like with like: ellipsoid with ellipsoid (700.18), plane with plane (700.23).

## Try it on your own data

Take your own outline – a burn scar, a plot, a forest compartment – and the municipal boundaries of your region. In Spain every region has its own spatial data infrastructure with WFS services; the National Geographic Institute has the boundaries for the whole country. Intersect the outline with the boundaries, calculate the areas of the pieces on the ellipsoid and check that their sum equals the area of the whole.

## Three questions

1. Why did we not trust the `COMMUNE` field in the EFFIS record?

   :::{dropdown} Answer
   The field can hold only one name, but a burn scar can lie in several municipalities. This is a claim that has to be checked against an independent official source. We checked it against the IDEAS boundaries: there are two concejos, Allande and Tineo, and more than two fifths of the burn scar is in Tineo.
   :::

2. The OpenStreetMap basemap and the IDEAS boundaries both come from the internet. Why can we not calculate the area of a concejo from the basemap, but can from the IDEAS layer?

   :::{dropdown} Answer
   The basemap is a picture service: the server sends a ready-made image, with no features and no table. A WFS service sends the features themselves – outlines with attributes – and QGIS works with them as with an ordinary vector layer: it measures, selects and intersects them.
   :::

3. Why did we calculate the areas again after the intersection instead of taking the field `area_ell_ha` from lesson 1.2?

   :::{dropdown} Answer
   `Intersection` cuts only the geometry and copies the field values into each piece as they are. The field `area_ell_ha` would hold the area of the whole burn scar, 700.18 ha, in both pieces. Fields that describe the size of a feature are calculated again after any cutting.
   :::

## Three exercises

1. What share of its territory did each concejo lose to the fire? Calculate the areas of Allande and Tineo on the ellipsoid (in the layer `ideas_concejos — concejos`: `Identify Features` → `(Derived)` → `Area (Ellipsoidal)`, or `Field Calculator` with `$area` in preview mode, without saving) and divide the burnt area in that concejo by it.

   :::{dropdown} Answer
   We got 33,937.1 ha for Allande and 54,085.1 ha for Tineo. Shares: `402.89 / 33937.1 = 0.0119`, that is, about 1.2% of the territory of Allande; `297.29 / 54085.1 = 0.0055`, about 0.55% of the territory of Tineo. Allande lost more in hectares, and its share of territory is also larger – more than twice as large.
   :::

2. (From lesson 1.2.) In the table of the layer `ideas_concejos — concejos`, the field `st_area_shape_` for Allande holds 339859611.6 – that is square metres, or 33,986.0 ha – while on the ellipsoid we got 33,937.1 ha. Where does a difference of almost 49 hectares come from?

   :::{dropdown} Answer
   `st_area_shape_` is a plane area calculated in the IDEAS system, `EPSG:25830`, that is, in UTM zone 30. Allande lies west of 6° W, outside zone 30, where the projection distorts areas more. The area on the ellipsoid does not depend on the zone, so that is the one we take, and we keep the plane area only as a check – the rule of lesson 1.2. (On the plane of zone 29 we get 33,938.7 ha – almost the same as on the ellipsoid.)
   :::

3. (From lesson 1.1.) In which concejo is the centre of the burn scar, the point `688473, 4801954` in EPSG:32629? Find it on the map as in lesson 1.1, with the `Coordinate` field at the bottom of the window, and click the layer `effis_294223_by_concejo` with `Identify Features`.

   :::{dropdown} Answer
   In Allande, INE code 33001. The boundary with Tineo runs further east.
   :::

## What we can do now

- Tell a picture service from a feature service and connect a WFS service.
- Save data from a service locally with a date and check that everything has arrived.
- Cut one layer with the boundaries of another using `Intersection`, taking only the fields we need into the result.
- Calculate the areas of the pieces again and check them by their sum.
- Check a source's claim against an independent official source.

## What we saved

| File | Where |
|---|---|
| `ideas_concejos.gpkg`, layer `concejos` – the 78 concejos of Asturias, IDEAS, EPSG:25830 | `bustantigo/data/ideas_<date>/` |
| `effis_294223_by_concejo.gpkg` – the burn scar by concejo, fields `id`, `CODIGO_INE`, `CONCEJO`, `area_ell_ha`, `area_utm_ha` | `bustantigo/work/` |
| the project with the layers `ideas_concejos — concejos` and `effis_294223_by_concejo` | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. Training Manual, Lesson: Web Feature Services. <https://docs.qgis.org/latest/en/docs/training_manual/online_resources/wfs.html> – accessed 4 December 2026.

1. Same source: WFS sends the features themselves, WMS a ready-made image.
2. Principado de Asturias, IDEAS. WFS service `UnidadesAdministrativas`, layer `Concejos`. <https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer> – retrieved 4 December 2026.
3. SITPA-IDEAS. Licencias y términos de uso. <https://ideas.asturias.es/licencias-terminos-uso> – accessed 4 December 2026.
4. QGIS Documentation. User Manual, Processing algorithms: Vector overlay → Intersection (the warning "Geometry modification only"). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html> – accessed 4 December 2026.
5. Principado de Asturias. Description of the layers of the service `UnidadesAdministrativas`. <https://sig.asturias.es/servicios/rest/services/UnidadesAdministrativas/MapServer/layers> – accessed 4 December 2026.
