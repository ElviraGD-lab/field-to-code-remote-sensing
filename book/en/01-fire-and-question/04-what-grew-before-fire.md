---
title: "1.4 What grew on the slope before the fire"
---

## Where we are

We have the outline of the burn scar of 6 April 2026, `work/effis_294223.gpkg`, 700.18 ha, and we know that it lies in two concejos, Allande and Tineo. Our main question is what repeated fires do to the slope: do the shrubs come back, does the pasture stay or is bare ground exposed. To say "it came back", we need to know what was there before. The question of the lesson: what grew on the slope before the fires, according to the official forest map – and how much detail does that map have about our slope?

## What we will have at the end

- The official forest map of Asturias, downloaded locally with a date: `data/mfe25_<date>/mfe_principadodeasturias/MFE_12.shp`.
- The burn scar cut along the units of this map, with the area of each piece: `work/effis_294223_by_mfe25.gpkg`.
- The answer: what the official map says about the slope (vegetation type, shares of shrubs, grass and ground without vegetation), from images of which year and in how much detail.
- A skill: reading someone else's thematic map as an engineer – from its description, its date and the size of its units; repairing invalid geometry before an intersection.

## Why the study needs this

All three of our questions about the slope are comparisons with what was there before:

- **Q2**, do the shrubs come back – we need to know how much shrub cover there was;
- **Q3**, does the pasture stay – how much grass there was;
- **Q4**, is bare ground exposed – how much ground was without vegetation.

The first thing a researcher does is look at what the state already knows about this. In Spain the vegetation of the whole country is described by the official forest map. Today we take it, lay it over our slope and look honestly at what it can tell us and what it cannot.

The plan:

1. understand how this map is made;
2. download it and read its description;
3. open it in QGIS and find the map unit under the burn scar;
4. repair the map's geometry;
5. cut the burn scar along the map units;
6. calculate the areas and understand what this means for the study.

## Step 1. How the forest map is made

The **Mapa Forestal de España** (MFE) is the forest map of Spain. It is maintained by the Ministry for the Ecological Transition (MITECO), and it is the basis of the National Forest Inventory (Inventario Forestal Nacional, IFN). The current generation of the map is **MFE25**, at a scale of 1:25,000 [1].

How it is made. A specialist photo interpreter looks at PNOA orthophotos – the same aerial photographs we saw in the prologue – and divides the land into units with uniform vegetation. Then some of the units are checked in the field [1]. Such a unit is called a **tesela**. As a rule, the smallest tesela is 1 hectare; there are exceptions for some cover types [2]. There is no largest: if the interpreter sees the same vegetation type over tens of square kilometres, it can be a single tesela.

For each tesela the interpreter records in the table:

- the vegetation **type** (*tipo estructural*): forest, shrubland, meadow, pasture, rock and so on;
- the **cover fractions** (*fracción de cabida cubierta*, FCC): what part of the ground, seen from above, is covered by trees, shrubs and grass – in per cent.

Two things that matter to us follow straight away.

**The date of the map is the date of the images**, not the date of publication and not the date of the file. The map shows the land as it was in the orthophotos.

**The detail of the map is the size of the tesela.** Everything inside one tesela is the same for the map. If our slope turns out to be inside a large tesela, the map will say about it only what is true on average for the whole of that tesela.

We will check both things today.

## Step 2. We download the map and read its description

**Data**

- MITECO page "MFE25, base cartográfica IFN4. Principado de Asturias": <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> [3]
- File: "Archivo Shapefile del MFE25, base cartográfica IFN4. Principado de Asturias", given on the page as 84.8 MB; it downloads as the archive `mfe_principadodeasturias.zip`.
- Terms: the data may be used freely and at no cost, crediting the ministry as author and owner of the data with the line "© Ministerio para la Transición Ecológica y el Reto Demográfico" [3]. In the metadata catalogue this map has the CC BY 4.0 licence [4].

1. We open the MITECO page and click the link "Archivo Shapefile…". The browser downloads the file.
2. In the folder `bustantigo/data/` we create the folder `mfe25_<date>`, with today's date in place of `<date>`, for example `mfe25_2026-12-05`. We put the archive there and unpack it in the same place: a double click on the archive in Finder. Windows: right-click the archive → `Extract All…`. Linux: right-click → `Extract Here`.

If you downloaded it in Safari, it may have unpacked the archive itself into the `Downloads` folder. In that case we move the whole folder `mfe_principadodeasturias` into `mfe25_<date>`.

**Check.** The folder `mfe25_<date>/mfe_principadodeasturias/` contains nine files, 292 MB together in our case: the layer `MFE_12` with the extensions `.shp`, `.shx`, `.dbf`, `.prj`, `.CPG`, `.sbn`, `.sbx`, `.shp.xml`, and the table `MaximaActualidadMFE25_50_Dic2021_dd.xlsx`.

The `.xlsx` table is the description of the data, like `readme.txt` for EFFIS in lesson 1.2. We open it in any spreadsheet program: Numbers or Excel on macOS, Excel on Windows, LibreOffice Calc on all three systems. What matters most for us in it:

- the `Metadatos` sheet: the file was assembled in December 2021 as "Mapa Forestal de España. Máxima actualidad" – the most recent map available for each province;
- the `Publicación` sheet: for the Principado de Asturias the most recent map is MFE25, published in **2012**;
- the `Dicc_datos` sheet: what each field means;
- the `TIPESTR25` sheet: the list of vegetation types with their definitions.

The description does not say which images the Asturias map was made from. That is in Spain's official metadata catalogue: for the Principado de Asturias, PNOA orthophotos from **2006–2007** [4]. Over our slope, of these two years only the PNOA photographs of 2006 exist: we checked this in the IGN historical orthophoto service when we wrote the prologue [5].

So there are three different dates, and only one of them matters for the study:

| Date | What it is |
|---|---|
| 2006–2007 | the images the map was drawn from – **the time it shows** |
| 2012 | publication of the Asturias map |
| December 2021 | assembly of the file we downloaded |

The fields we will need (definitions from the `Dicc_datos` sheet):

| Field | What it holds |
|---|---|
| `Poligon` | the tesela number; according to the data dictionary it can repeat – there may be several rows with the same number |
| `DesTipEstr` | the vegetation type: `Bosque` (forest), `Arbustedos` (shrubland), `Herbazal-Pastizal` (natural pasture), `Prados` (meadows) and others |
| `Superficie` | the area of the tesela in hectares, calculated on the plane of the layer's system |
| `FormArbust` | what kind of shrubland it is |
| `FCCARB` | the share of ground under tree crowns, % |
| `FCCMAT` | the share of ground under shrubs that do not stand under trees, % |
| `FCCHER` | the share of ground under grass, % |
| `FCCTOT` | the share of ground under vegetation of any kind: trees, shrubs and grass together, % |
| `HMMAT` | the mean height of the shrubs, in **decimetres** |

One more number follows from `FCCTOT`, the most important one for Q4: `100 − FCCTOT` is the share of ground that no vegetation covers when seen from above: rock, bare soil.

## Step 3. We open the map and find the tesela under the burn scar

1. We open the project `bustantigo.qgz`.
2. Menu `Layer` → `Add Layer` → `Add Vector Layer…`
3. In the `Source` field we click `…` and choose the file `MFE_12.shp` in the folder `data/mfe25_<date>/mfe_principadodeasturias/`. `Add`, then `Close`.

The layer `MFE_12` has appeared in the project: 33,726 teselas for the whole of Asturias. Its coordinate reference system is `EPSG:25830`, UTM zone 30, like the concejo boundaries in lesson 1.3. QGIS read it from the `.prj` file and aligns the layer with the project on the fly.

**Check.** `Show Feature Count` for the layer `MFE_12` gives 33,726.

The teselas cover everything with coloured fills. We put the layer `effis_294223` above the layer `MFE_12` in the `Layers` panel (drag it with the mouse) so that we can see the burn scar.

Now we look at what the map says about our slope.

1. In the `Layers` panel we select the layer `MFE_12`.
2. We switch on `Identify Features` and click in the middle of the burn scar.
3. In the `Identify Results` panel we read the fields of the tesela.

![The Identify Results panel for tesela 260372 under the burn scar, scrolled twice. Left: Poligon 260372, Superficie 17651.08…, DesTipEstr Arbustedos, and in the (Derived) section an ellipsoidal area of 17627 ha. Right: FCCMAT 65, HMMAT 12, FCCHER 20, FCCTOT 85. Data © Ministerio para la Transición Ecológica y el Reto Demográfico.](../../images/ch01-04-identify-tesela.jpg)

Under the middle of the burn scar we have tesela `260372`:

| Field | Value | What it means |
|---|---|---|
| `DesTipEstr` | `Arbustedos` | shrubland |
| `FormArbust` | `Tojares mixtos (incluyendo tojo-brezales, …)` | gorse (*tojo*) mixed with heather and other shrubs |
| `FCCARB` | 0 | no trees |
| `FCCMAT` | 65 | shrubs cover 65% of the ground |
| `FCCHER` | 20 | grass – 20% |
| `FCCTOT` | 85 | vegetation together – 85%; so 15% of the ground is without vegetation |
| `HMMAT` | 12 | shrub height 12 dm, that is, 1.2 m |
| `Superficie` | 17651.08… | the area of the tesela – **17,651 hectares** |

The last row is the main one. Our whole burn scar is 700 hectares. The tesela it lies in is twenty-five times larger. We look at it as a whole.

1. Menu `Edit` → `Select` → `Select Features by Expression…` (the layer `MFE_12` is selected).
2. In the left field we write:

```
"Poligon" = 260372
```

3. `Select Features`, then `Close`.
4. Menu `View` → `Zoom to Selection`. With keys: macOS – `Cmd+J`; Windows and Linux – `Ctrl+J`.

Note that in lesson 1.2 we wrote the burn scar number in single quotes, `'294223'`, because all the fields there were text. Here `260372` has no quotes: the `Poligon` field is a number. Check: right-click the layer → `Properties…` → `Fields` tab; in the `Type` column `Poligon` has `Integer64` – a whole number.

![Tesela 260372 selected (yellow) in full, with burn scar 294223 (green) inside it. Data © Ministerio para la Transición Ecológica y el Reto Demográfico; outline © European Union, EFFIS.](../../images/ch01-04-tesela-selected.jpg)

**Check.** One tesela is selected. It fits into a rectangle 22 kilometres from west to east and 28 from north to south, and our burn scar is a small patch inside it.

We clear the selection: `Edit` → `Select` → `Deselect Features from All Layers`.

## Step 4. We repair the map's geometry

Now we need to cut the burn scar along the teselas, as we cut it along the concejos in lesson 1.3. But with this map `Intersection` will not work straight away: it stops with an error saying that one of the features has invalid geometry.

What **invalid geometry** is. A polygon has rules: its boundary does not cross itself, a hole lies inside the outer boundary, and so on. Imagine an outline drawn as a figure of eight: where is the "inside" of such a shape? Its area is undefined, and there is nothing to intersect it with. In a large map drawn by people such errors are unavoidable. The layer `MFE_12` has 15 of them in 33,726 teselas. None touches our burn scar – we checked – but by default `Intersection` checks the whole layer and stops at the first error.

The right order of work: first repair the geometry, then intersect. QGIS has the tool `Fix geometries` for this [6].

1. `Processing` → `Toolbox` (macOS `Cmd+Alt+T`; Windows and Linux `Ctrl+Alt+T`).
2. In the search field we type `fix`. In the `Vector geometry` group we open `Fix geometries`.
3. `Input layer`: `MFE_12 [EPSG:25830]`.
4. `Repair method`: we leave `Structure`. This method first repairs each ring of the polygon, then assembles the outer boundaries and subtracts the holes [6] – for map units that have an outer boundary and holes, this is what we need.
5. `Fixed geometries`: we leave `[Create temporary layer]`.
6. `Run`. For us the job took about 16 seconds. Then `Close`.

The help on the right of the tool window says that valid geometries are returned unchanged: the tool repairs only invalid ones.

![The Fix geometries window: Input layer – MFE_12, Repair method – Structure, Fixed geometries – temporary layer](../../images/ch01-04-fix-geometries.jpg)

Why a temporary layer. The repaired map is an intermediate step: we need it only for the intersection. A temporary layer exists while QGIS is open and takes no space on disk. And the original file in `data/` stays as we downloaded it – a rule we have kept since lesson 1.2.

**Check.** The layer `Fixed geometries` has appeared in the project. `Show Feature Count` gives 33,726: the same number of teselas as before, none lost.

## Step 5. We cut the burn scar along the teselas

Everything is as in lesson 1.3, only with teselas instead of concejos.

1. In `Processing Toolbox` we search for `intersection` and in the `Vector overlay` group open `Intersection`.
2. `Input layer`: `effis_294223 [EPSG:32629]`.
3. `Overlay layer`: `Fixed geometries [EPSG:25830]`.
4. `Input fields to keep`: `…`, we tick only `id`, `OK`.
5. `Overlay fields to keep`: `…`, we tick `Poligon`, `DesTipEstr`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `OK`.
6. `Intersection`: `…` → `Save to File…`, folder `work/`, name `effis_294223_by_mfe25.gpkg`.
7. `Run`, then `Close`.

![The Intersection window: Input layer – effis_294223, Overlay layer – Fixed geometries; from the burn scar the field id, from the map nine fields; output – work/effis_294223_by_mfe25.gpkg](../../images/ch01-04-intersection.jpg)

We take the `Superficie` field on purpose. It is the area of the **whole tesela**, not of the piece. After the intersection it will stand next to the area of the piece, and we will see at once what part of the tesela the burn scar takes up.

**Check.** The layer `effis_294223_by_mfe25`: `Show Feature Count` gives `[6]`; `Properties…` → `Information`: `EPSG:32629` – the burn scar's system, as in lesson 1.3.

## Step 6. We calculate the areas of the pieces

The project settings from lesson 1.2 are in place: `Project` → `Properties…` → `General` → `Measurements`, `Ellipsoid` – `WGS 84`, areas in `Hectares`.

1. Right-click the layer `effis_294223_by_mfe25` → `Open Attribute Table`.
2. `Layer` → `Toggle Editing`.
3. `Open Field Calculator`. `Create a new field`, `Output field name`: `area_ell_ha`, `Output field type`: `Decimal number (real)`. Expression:

```
$area
```

4. `OK`, then `Layer` → `Toggle Editing` → `Save`.
5. We click the header of the `area_ell_ha` column until the largest piece is at the top.

**Data**

- pieces: `work/effis_294223_by_mfe25.gpkg`, 6 features, EPSG:32629;
- ellipsoid: WGS 84;
- the whole burn scar (lesson 1.2): 700.18 ha.

What we got:

| `Poligon` | `DesTipEstr` | Piece, ha | Share of the burn scar | Whole tesela (`Superficie`), ha |
|---|---|---|---|---|
| 260372 | Arbustedos | 691.98 | 98.8% | 17,651 |
| 271236 | Bosque | 8.06 | 1.2% | 585 |
| 261898 | Prados con setos | 0.07 | | 4 |
| 266859 | Bosque | 0.05 | | 670 |
| 261894 | Prados | 0.01 | | 4 |
| 261836 | Prados | 0.01 | | 7 |
| total | | 700.18 | 100% | |

![The attribute table of effis_294223_by_mfe25: six pieces, the largest Arbustedos, 691.98 ha](../../images/ch01-04-areas-table.jpg)

**Check by the sum.** We add up by hand: `691.98 + 8.06 + 0.07 + 0.05 + 0.01 + 0.01 = 700.18`. Exactly the area of the whole burn scar: nothing was lost in the cutting.

Four pieces are smaller than a tenth of a hectare – narrow strips at the edge of the burn scar, like the sliver on the concejo boundary in lesson 1.3: the EFFIS outline and the tesela boundaries were drawn by different people from different images, and scraps are left where they meet. The 8-hectare piece of forest is real: it is the edge of a neighbouring forest tesela that the burn scar outline reaches into.

## Step 7. What this means for the study

**What the map says.** Before the series of fires the slope was shrubland: gorse with heather about 1.2 m high. Shrubs covered about two thirds of the ground (65%), grass a fifth (20%), and 15% of the ground was without vegetation. Forest only at the edge. This is the first, official starting point for all three questions: how much shrub cover (Q2), grass (Q3) and ground without vegetation (Q4) there was on the slope before the series of fires.

**What the map cannot say.** There are two limits here, and we can now see both with our own eyes.

- **Time.** The map shows the slope from images of 2006–2007. After that the slope burnt in 2012, 2017, 2022–2023 and 2026 – in lesson 1.5 we will lay these fires over it. The map is "before the series of fires", but not "just before the 2026 fire".
- **Detail.** The whole burn scar lies inside one tesela of 17,651 hectares. The numbers 65, 20 and 15 are the interpreter's estimate for the whole of this huge tesela, not a measurement of our slope. Where on the slope the shrubs were denser and where sparser, the map does not know. In the same way, it cannot show how the slope changed after each fire.

**What follows from this.** The official map gives us the words (what to call shrubland, pasture, ground without vegetation) and a rough starting point. But Q2–Q4 cannot be answered from it. So later in the book we will look for ourselves: at PNOA aerial photographs at points on the slope, and at satellite images year by year (part 7). This is the very reason our study is needed: nobody has data that answer these questions for the slope.

And the layer `MFE_12` will be useful again: in lesson 1.5 it will help limit the study area to natural land – shrubland, pasture, rock – without fields or forest.

## Step 8. We write it down

In `log.txt` we add:

```
## 1.4 What grew before the fires — <today's date>
- MFE25 Asturias (MITECO), mfe_principadodeasturias.zip downloaded <date>, data/mfe25_<date>/
- layer MFE_12: 33726 teselas, EPSG:25830; published 2012, orthophotos PNOA 2006-2007
- 15 invalid geometries in MFE_12 -> Fix geometries (Structure), temporary layer
- Intersection effis_294223 x MFE25: work/effis_294223_by_mfe25.gpkg, EPSG:32629, 6 pieces
- Arbustedos (tesela 260372, 17651 ha): 691.98 ha (98.8 %) | Bosque 8.11 ha | Prados 0.09 ha | sum 700.18 ha
- tesela 260372: tojo-brezal, shrub 65 %, grass 20 %, no vegetation 15 %, shrub height 1.2 m (averages for the whole tesela)
```

In place of `<date>` and `<today's date>` we put our own dates.

The layer `Fixed geometries` is no longer needed: right-click → `Remove Layer…`.

**We save the project**: `Project` → `Save` (macOS `Cmd+S`, Windows and Linux `Ctrl+S`).

## Worth knowing

Every tesela in MFE25 has one more field – `ModeloComb`, the **fuel model**: how fire will spread through this vegetation. The models are taken from the system of R. C. Rothermel, in the version adopted by the ministry [2]. Model 5 in the data dictionary is dense green shrubland below one metre. Our tesela 260372 has `Parecido al modelo 5 pero con especies más inflamables o con restos de podasy pl de mayor talla`: similar to model 5, but the species burn more easily or the plants are taller. So already from the 2006 images, the state map described this slope as shrubland that burns particularly easily.

## Programmer's tips

- **The description first, then the data.** The table describing the fields answers questions you would otherwise have to guess: what units `HMMAT` is in, what `FCCTOT` includes.
- **Data have three dates.** The date of the images, the date of publication, the date of the file. For a study, the date of the images matters – the time the data show.
- **Look at the size of the unit.** An area field (`Superficie`, `AREA_HA`, `st_area_shape_`) next to your piece-by-piece result tells you at once whether it is a measurement of your place or an average over a large territory.
- **`Fix geometries` first, then the intersection.** Always repair someone else's map before an intersection: it is quick, and otherwise one geometry error somewhere at the edge of the map will stop the work.
- **Intermediate results go to a temporary layer.** Sources sit in `data/` unchanged, results in `work/`, and everything needed for only one step in temporary layers.

## New terms

| Term | What it is |
|---|---|
| MFE, MFE25 | Mapa Forestal de España – the official forest map of Spain; MFE25 is its generation at a scale of 1:25,000 |
| IFN | Inventario Forestal Nacional – the National Forest Inventory of Spain; the MFE is its basis |
| Tesela | a map unit with uniform vegetation; the smallest is, as a rule, 1 ha |
| Photo interpretation | drawing a map from aerial photographs by a specialist's eye, with sample checks in the field |
| Tipo estructural (`DesTipEstr`) | the vegetation type of a tesela: forest, shrubland, meadow, pasture, rock… |
| Fracción de cabida cubierta (FCC) | the share of ground covered by vegetation when seen from above, in per cent |
| Invalid geometry | a polygon that breaks the rules: its boundary crosses itself, a hole lies outside, and so on |
| Fix geometries | the QGIS tool that repairs invalid geometry |
| Temporary layer | a layer that exists only while QGIS is open and is not written to disk |
| Zoom to Selection | show the selected features in full on the map |

## Possible mistakes

**`Intersection` stops with the message "Feature (1738) from “MFE_12” has invalid geometry. Please fix the geometry or change the “Invalid features filtering” option…".** The original layer `MFE_12` is chosen in `Overlay layer` instead of the repaired one. Do step 4 and choose `Fixed geometries`.

**After `Zoom to Selection` the map did not move.** Nothing is selected: the expression selected 0 features. Check the tesela number and that the layer `MFE_12` is selected in the `Layers` panel.

**`Identify Results` shows the fields of the burn scar, not of the tesela.** The layer `effis_294223` is selected in the `Layers` panel. Select `MFE_12` and click again.

**After restarting QGIS there is no `Fixed geometries` layer.** That is how it should be: it is a temporary layer. The result of the intersection is saved in `work/`, and if you need the repaired map again, step 4 takes half a minute.

**The shrub height is 12 metres.** The `HMMAT` field is in decimetres: 12 dm = 1.2 m. The units of every field are in the `Dicc_datos` sheet of the description.

**The folder has no `MFE_12.shp`, only a `.zip`.** The archive is not unpacked. Unpack it in the same folder (step 2).

## Try it on your own data

MFE25 exists for the whole of Spain: on the same MITECO page, choose your own autonomous community. Find the tesela under your site, look at its type, cover fractions and area, and then find in the description which year's images the map of your province was made from. Outside Spain, look for a national forest map or vegetation map; for the whole of Europe there is CORINE Land Cover – but its smallest unit is 25 ha [7], and for one slope it is even coarser.

## Three questions

1. Why can the figures of 65% shrubs and 20% grass not be taken as a measurement of our slope?

   :::{dropdown} Answer
   They are the interpreter's estimate for the whole of tesela 260372, and it is 25 times larger than the burn scar – 17,651 ha. The map distinguishes nothing inside a tesela: where the shrubs were denser and where sparser, it does not know. It is an average over a huge territory.
   :::

2. Which year does the forest map of Asturias show, and why does this matter to us?

   :::{dropdown} Answer
   The map was drawn from PNOA orthophotos of 2006–2007 (over our slope, of 2006), published in 2012, and the file was assembled in 2021. It shows 2006–2007, that is, the slope before the fires of 2012, 2017, 2022–2023 and 2026. It is "before the series of fires", but not the state just before the 2026 fire.
   :::

3. Why did we repair the geometry of the whole map if no invalid tesela touches the burn scar, and why is the repaired layer temporary?

   :::{dropdown} Answer
   By default `Intersection` checks the whole layer and stops at the first invalid geometry, wherever it is. The repaired layer is an intermediate step needed only for the intersection: the source stays in `data/` unchanged, the result of the intersection is saved in `work/`, and the intermediate layer takes no space on disk.
   :::

## Three exercises

1. What part of tesela 260372 does our burn scar take up? Select the tesela (step 3), click it with `Identify Features` and take the ellipsoidal area, `Area (Ellipsoidal)`, from the `(Derived)` section. Divide the area of the `Arbustedos` piece by it.

   :::{dropdown} Answer
   We got an ellipsoidal area of 17,627 ha for the tesela. `691.98 / 17627 = 0.039`, that is, about 3.9%. The 2026 burn scar took up less than a twentieth of the tesela with which the map describes our slope.
   :::

2. (From lesson 1.2.) The `Superficie` field of tesela 260372 says 17,651 ha, while on the ellipsoid we got 17,627 ha. Where does the difference of 24 hectares come from?

   :::{dropdown} Answer
   `Superficie` is calculated on the plane of the layer's system, `EPSG:25830`, that is, in UTM zone 30, and our tesela lies west of 6° W, beyond the edge of this zone, where the projection distorts areas more. The area on the ellipsoid does not depend on the zone, so that is the one we take – the rule of lesson 1.2.
   :::

3. (From lesson 1.3.) The MFE25 map is in `EPSG:25830`, the burn scar in `EPSG:32629`. Which system did the result of the intersection end up in, and why?

   :::{dropdown} Answer
   In `EPSG:32629`, the burn scar's system. `Intersection` brings the `Overlay layer` into the system of the `Input layer`, and our input layer was the burn scar. This way all our results stay in the project's system.
   :::

## What we can do now

- Download an official thematic map and read its description: fields, units, dates.
- Tell the date of the images from the date of publication and the date of the file.
- Find the map unit under our site and judge from its size how much detail the map has about that site.
- Repair invalid geometry with `Fix geometries` before an intersection.
- Cut a site along someone else's map and check the areas by their sum.

## What we saved

| File | Where |
|---|---|
| the folder `mfe_principadodeasturias/` (layer `MFE_12`, description `.xlsx`) and the archive `mfe_principadodeasturias.zip`, if the browser did not unpack it itself | `bustantigo/data/mfe25_<date>/` |
| `effis_294223_by_mfe25.gpkg` – the burn scar by MFE25 tesela, fields `id`, `Poligon`, `DesTipEstr`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `area_ell_ha` | `bustantigo/work/` |
| the project with the layers `MFE_12` and `effis_294223_by_mfe25` | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Fix geometries; Vector overlay → Intersection. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> – accessed 5 December 2026.

1. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25). <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/mfe_25.html> – accessed 5 December 2026.
2. MITECO. Mapa Forestal de España. Máxima actualidad: data dictionary (`MaximaActualidadMFE25_50_Dic2021_dd.xlsx`, in the archive with the map), sheets `Dicc_datos`, `TIPESTR25`, `Publicación`; minimum tesela – MITECO, Metodología del MFE25: <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/metodologia-mfe-25-.html> – accessed 5 December 2026.
3. MITECO. MFE25, base cartográfica IFN4. Principado de Asturias (download page, terms of use). <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> – accessed 5 December 2026.
4. IDEE, metadata catalogue. Mapa Forestal de España 1:25.000 (MFE25), Base Cartográfica del Cuarto Inventario Forestal Nacional (IFN4): sources by autonomous community, licence. <https://www.idee.es/csw-codsi-idee/srv/api/records/ac11b891-6c6c-4458-b89c-2b73f593d019> – accessed 5 December 2026.
5. Instituto Geográfico Nacional. PNOA, orthophotos by year (WMS "PNOA histórico"), <https://www.ign.es/wms/pnoa-historico> – checked over the burn scar on 3 December 2026.
6. QGIS Documentation. Vector geometry → Fix geometries (Repair method: Linework, Structure). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> – accessed 5 December 2026.
7. Copernicus Land Monitoring Service. CORINE Land Cover (Minimum Mapping Unit 25 ha). <https://land.copernicus.eu/en/products/corine-land-cover> – accessed 5 December 2026.
