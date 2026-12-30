---
title: "1.4 What grew on the slope before the fire"
---

> **Research route.** Stage 1 of 8 – the place and the question. We have the outline and the boundaries. Today we look at what grew on the slope according to the official forest map. This is the starting state of the slope and the limit of open mountain land, inside which all the comparison will be made.

## Where we are

We have the outline of the burn scar of 6 April 2026, `work/effis_294223.gpkg`, 700.18 ha, and we know that it lies in two concejos, Allande and Tineo. Our main question is what repeated fires do to the slope: do the shrubs come back, does the pasture stay or is bare ground exposed. Every part of this question is a comparison: we can say "it came back" only if we know what was there before. The question of the lesson: what grew on the slope before the fires, according to the official forest map – and how much detail does that map have about our slope?

## What we will have at the end

- The official forest map of Asturias, downloaded locally with a date: `data/mfe25_<date>/mfe_principadodeasturias/MFE_12.shp`.
- The burn scar cut along the units of this map, with the area of each piece: `work/effis_294223_by_mfe25.gpkg`.
- The answer: what the official map says about the slope (vegetation type, shares of shrubs, grass and ground without vegetation), from images of which year and in how much detail.
- The ability to read someone else's thematic map as an engineer – from its description, its date and the size of its units – and to repair invalid geometry before an intersection.

## Research

**Why the project needs this.** All three of our questions about the slope have the same structure: how much shrub cover, grass and bare ground there is after the fires compared with before them. So the first thing we need is a starting point: what grew on the slope before the series of fires. And the first thing a researcher does is look at what the state already knows about it.

**What is known.** The vegetation of the whole of Spain is described by the official forest map, the **Mapa Forestal de España** (MFE). It is maintained by the Ministry for the Ecological Transition (MITECO), and it is the basis of the National Forest Inventory (Inventario Forestal Nacional, IFN). The current generation of the map is **MFE25**, at a scale of 1:25,000 [1].

This is how it is made. A specialist photo interpreter looks at PNOA orthophotos – aerial photographs of Spain – and divides the land into units with uniform vegetation. Then some of the units are checked in the field [1]. Such a unit is called a **tesela**. The smallest tesela is usually 1 hectare; there are exceptions for some cover types [2]. There is no largest: if the interpreter sees the same vegetation type over tens of square kilometres, it can be a single tesela. For each tesela the interpreter records the vegetation **type** (*tipo estructural*) – forest, shrubland, meadow, pasture, rock – and the **cover fractions** (*fracción de cabida cubierta*, FCC): what part of the ground, seen from above, is covered by trees, shrubs and grass, in per cent [2].

Two things follow straight away. **The date of the map is the date of the images**, not the date of publication and not the date of the file: the map shows the land as it was in the orthophotos. **The detail of the map is the size of the tesela**: everything inside one tesela is the same for the map.

**The options.**

1. **The MFE25 forest map.** Its fields describe exactly what we are asking about: the shares of shrubs, grass and vegetation in general, and the height of the shrubs. But it has only one date.
2. **SIOSE**, Spain's official land occupation database. It was made at the same scale of 1:25,000 for 2005, 2009, 2011 and 2014, with a smallest unit of 0.5–2 ha, and was then replaced by a new high-resolution database, SIOSE AR [8]. Several dates are tempting. But comparing editions made in different ways means measuring the change in method and the change in the land at the same time. For the same reason we take a single fire history made with one method for all the years, rather than piecing it together from different databases.
3. **CORINE Land Cover**, the European land cover map. Its smallest unit is 25 ha [7] – too coarse for one slope.
4. **Our own measurements**: vegetation height from laser scanning, and satellite images. This is the main route of our study, but it needs methods we do not know yet.

**Our choice and why.** For now we take MFE25. It is an official map of vegetation specifically, with exactly the quantities we need and with clear words for them: this way we will learn how the state names and measures shrubland, pasture and ground without vegetation. We take it as a starting point, knowing in advance that its single date and the size of its teselas will limit what it can tell us. We have not checked SIOSE on our slope; if needed, that can be done later.

**What could mislead us, and how we will notice.**

- **Three dates.** The map has a date of images, a date of publication and a date of file. Mixing them up means assigning the vegetation to the wrong year. Check: we find in the description and in the metadata catalogue which images the map was made from.
- **An average instead of a measurement.** If the slope lies inside a large tesela, its numbers are the average for the whole tesela, not for the slope. Check: we measure the area of the tesela and compare it with the burn scar.
- **Zeros that do not mean "nothing grows".** Cover fractions are recorded only for forest and shrub land. For agricultural units, such as `Prados` meadows, all the FCC fields are zero: they simply were not described [2]. Check: before counting "bare ground", we read which land use the tesela is assigned to.
- **Units.** The map gives the shrub height in decimetres. Check: the description.
- **Plane area.** The tesela's own area in the table is calculated on the plane of the layer's system. Check: we measure on the ellipsoid, as always.
- **Invalid geometry.** A large map drawn by people contains polygons with errors; an intersection stops on them. Check and cure: the `Fix geometries` tool before the intersection.
- **Slivers where lines meet**, between the EFFIS outline and tesela boundaries drawn by different people from different images. Check: the sum of the pieces equals the whole burn scar.

## How to do it

### Step 1. We download the map and read its description

**Why.** To get our own dated copy of the map, and to find out what its fields mean and what time it shows before we build conclusions on it.

**Data**

- MITECO page "MFE25, base cartográfica IFN4. Principado de Asturias": <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> [3]
- File: "Archivo Shapefile del MFE25, base cartográfica IFN4. Principado de Asturias", given on the page as 84.8 MB; it downloads as the archive `mfe_principadodeasturias.zip`.
- Terms: the data may be used freely and at no cost, crediting the ministry as author and owner of the data with the line "© Ministerio para la Transición Ecológica y el Reto Demográfico" [3]. In the metadata catalogue this map has the CC BY 4.0 licence [4].

1. We open the MITECO page and click the link "Archivo Shapefile…". The browser downloads the file.
2. In the folder `bustantigo/data/` we create the folder `mfe25_<date>`, with today's date in place of `<date>`, for example `mfe25_2026-12-05`. We put the archive there and unpack it in the same place: on macOS, a double click on the archive in Finder. Windows: right-click the archive → `Extract All…`. Linux: right-click → `Extract Here`.

If you downloaded it in Safari, it may have unpacked the archive itself into the `Downloads` folder. In that case we move the whole folder `mfe_principadodeasturias` into `mfe25_<date>`.

**Check.** The folder `mfe25_<date>/mfe_principadodeasturias/` contains nine files, 292 MB together in our case: the layer `MFE_12` with the extensions `.shp`, `.shx`, `.dbf`, `.prj`, `.CPG`, `.sbn`, `.sbx`, `.shp.xml`, and the table `MaximaActualidadMFE25_50_Dic2021_dd.xlsx`.

The `.xlsx` table is the description of the data, like `readme.txt` for the EFFIS database. We open it in any spreadsheet program: Numbers or Excel on macOS, Excel on Windows, LibreOffice Calc on all three systems. What matters most for us in it:

- the `Metadatos` sheet: the file was assembled in December 2021 as "Mapa Forestal de España. Máxima actualidad" – the most recent map available for each province;
- the `Publicación` sheet: for the Principado de Asturias the most recent map is MFE25, published in **2012**;
- the `Dicc_datos` sheet: what each field means;
- the `TIPESTR25` sheet: the list of vegetation types with their definitions.

The description does not say which images the Asturias map was made from. That is in Spain's official metadata catalogue: for the Principado de Asturias, PNOA orthophotos from **2006–2007** [4]. Over our slope, of these two years only the PNOA photographs of 2006 exist: this can be seen in the IGN historical orthophoto service [5].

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
| `UsoIFN` | which land use the tesela is assigned to: forest, treeless "monte" with shrubs, agriculture and others |
| `Superficie` | the area of the tesela in hectares, calculated on the plane of the layer's system |
| `FormArbust` | what kind of shrubland it is |
| `FCCARB` | the share of ground under tree crowns, % |
| `FCCMAT` | the share of ground under shrubs that do not stand under trees, % |
| `FCCHER` | the share of ground under grass, % |
| `FCCTOT` | the share of forest land under vegetation of any kind: trees, shrubs and grass together, % |
| `HMMAT` | the mean height of the shrubs, in **decimetres** |

One more number follows from `FCCTOT`, the most important one for the question about bare ground: `100 − FCCTOT` is the share of ground that no vegetation covers when seen from above: rock, bare soil. But only where `FCCTOT` is recorded at all, that is, on forest and shrub land.

### Step 2. We open the map and read the tesela under the burn scar

**Why.** To find out what the map says about our slope.

1. We open the project `bustantigo.qgz`.
2. Menu `Layer` → `Add Layer` → `Add Vector Layer…`
3. In the `Source` field we click `…` and choose the file `MFE_12.shp` in the folder `data/mfe25_<date>/mfe_principadodeasturias/`. We click `Add`, then `Close`.

The layer `MFE_12` has appeared in the project. Its coordinate reference system is `EPSG:25830`, UTM zone 30, like the concejo boundaries. QGIS read it from the `.prj` file and aligns the layer with the project on the fly.

**Check.** Right-click the layer `MFE_12` → `Show Feature Count` gives 33,726 teselas for the whole of Asturias.

The teselas cover everything with coloured fills. We drag the layer `effis_294223` with the mouse above the layer `MFE_12` in the `Layers` panel so that we can see the burn scar.

1. In the `Layers` panel we select the layer `MFE_12`.
2. We switch on the `Identify Features` tool and click in the middle of the burn scar.
3. In the `Identify Results` panel we read the fields of the tesela.

![The Identify Results panel for tesela 260372 under the burn scar, scrolled twice. Left: Poligon 260372, Superficie 17651.08…, DesTipEstr Arbustedos, and in the (Derived) section an ellipsoidal area of 17627 ha. Right: FCCMAT 65, HMMAT 12, FCCHER 20, FCCTOT 85. Data © Ministerio para la Transición Ecológica y el Reto Demográfico.](../../images/ch01-04-identify-tesela.jpg)

Under the middle of the burn scar we have tesela `260372`:

| Field | Value | What it means |
|---|---|---|
| `DesTipEstr` | `Arbustedos` | shrubland |
| `UsoIFN` | `Monte desarbolado. Matorral` | treeless land under shrubs |
| `FormArbust` | `Tojares mixtos (incluyendo tojo-brezales, …)` | gorse (*tojo*) mixed with heather and other shrubs |
| `FCCARB` | 0 | no trees |
| `FCCMAT` | 65 | shrubs cover 65% of the ground |
| `FCCHER` | 20 | grass – 20% |
| `FCCTOT` | 85 | vegetation together – 85%; so 15% of the ground is without vegetation |
| `HMMAT` | 12 | shrub height 12 dm, that is, 1.2 m |
| `Superficie` | 17651.08… | the area of the tesela – **17,651 hectares** |

The last row is the main one. Our whole burn scar is 700 hectares, and the tesela it lies in is over seventeen thousand.

### Step 3. We look at the tesela as a whole and measure it

**Why.** To check whether this is a measurement of our slope or an average over a large territory.

1. In the `Layers` panel we select the layer `MFE_12`. Menu `Edit` → `Select` → `Select Features by Expression…`
2. In the left field we write:

```
"Poligon" = 260372
```

3. We click `Select Features`, then `Close`.
4. Menu `View` → `Zoom to Selection`. With keys: macOS – `Cmd+J`; Windows and Linux – `Ctrl+J`.

We wrote the burn scar number in the EFFIS database in single quotes, `'294223'`, because all the fields there were text. Here `260372` has no quotes: the `Poligon` field is a number. We check it: we right-click the layer → `Properties…` → `Fields` tab; in the `Type` column `Poligon` has `Integer64` – a whole number.

![Tesela 260372 selected (yellow) in full, with burn scar 294223 (green) inside it. Data © Ministerio para la Transición Ecológica y el Reto Demográfico; outline © European Union, EFFIS.](../../images/ch01-04-tesela-selected.jpg)

**Check.** One tesela is selected. It stretches over tens of kilometres, and our burn scar is a small patch inside it.

Now we measure it in the same way as everything else – on the ellipsoid. We switch on `Identify Features`, click the selected tesela and expand the `(Derived)` section in `Identify Results`. The `Area (Ellipsoidal)` line gives us 17,627 ha. We divide: `17627 / 700.18 = 25.2`. The tesela is twenty-five times larger than the burn scar.

We clear the selection: menu `Edit` → `Select` → `Deselect Features from All Layers`.

### Step 4. We repair the map's geometry

**Why.** To prepare the map for the intersection: otherwise `Intersection` will stop with an error.

What **invalid geometry** is. A polygon has rules: its boundary does not cross itself, a hole lies inside the outer boundary, and so on. Let us imagine an outline drawn as a figure of eight: where is the "inside" of such a shape? Its area is undefined, and there is nothing to intersect it with. How many such teselas our map has, the `Check validity` tool tells us. Menu `Processing` → `Toolbox`; in the search field of the `Processing Toolbox` panel we type `validity` and, in the group `Vector geometry`, double-click `Check validity`. `Input layer`: `MFE_12`. `Method`: `GEOS`. We leave the rest as it is: the three output layers stay temporary. `Run`, then `Close`. Three layers appear in the `Layers` panel; right-click the layer `Invalid output` → `Show Feature Count`: `[15]`. There are 15 invalid teselas out of 33,726. Right-click `Invalid output` → `Zoom to Layer(s)`: none of them lies on our burn scar. But by default `Intersection` checks the whole layer and stops at the first error, wherever it is. The three layers of the check are no longer needed: we remove them with a right-click → `Remove Layer…`.

The right order of work: first repair the geometry, then intersect. QGIS has the tool `Fix geometries` for this [6].

1. Menu `Processing` → `Toolbox`. With keys: macOS – `Cmd+Alt+T`; Windows and Linux – `Ctrl+Alt+T`.
2. In the search field at the top of the `Processing Toolbox` panel we type `fix`. In the `Vector geometry` group we open `Fix geometries` with a double click.
3. `Input layer`: `MFE_12 [EPSG:25830]`.
4. `Repair method`: we leave `Structure`. This method first repairs each ring of the polygon, then assembles the outer boundaries and subtracts the holes [6] – for map units that have an outer boundary and holes, this is what we need.
5. `Fixed geometries`: we leave `[Create temporary layer]`.
6. `Run`. For us the job took about 16 seconds. Then `Close`.

The help on the right of the tool window says that valid geometries are returned unchanged: the tool repairs only invalid ones.

![The Fix geometries window: Input layer – MFE_12, Repair method – Structure, Fixed geometries – temporary layer](../../images/ch01-04-fix-geometries.jpg)

Why a temporary layer. The repaired map is an intermediate step: we need it only for the intersection. A temporary layer exists while QGIS is open and takes no space on disk. And the original file in `data/` stays as we downloaded it.

**Check.** The layer `Fixed geometries` has appeared in the project. `Show Feature Count` gives 33,726: the same number of teselas as before, none lost.

### Step 5. We cut the burn scar along the teselas

**Why.** To find out what part of the burn scar lies in each tesela, without losing its fields.

This is the same tool we used to cut the burn scar along the concejo boundaries, only with teselas instead of concejos.

1. In the `Processing Toolbox` search field we type `intersection`. In the `Vector overlay` group we open `Intersection` with a double click.
2. `Input layer`: `effis_294223 [EPSG:32629]` – what we cut.
3. `Overlay layer`: `Fixed geometries [EPSG:25830]` – what we cut with. The repaired layer, not `MFE_12`.
4. `Input fields to keep`: we click `…`, tick only `id`, `OK`.
5. `Overlay fields to keep`: we click `…`, tick `Poligon`, `DesTipEstr`, `UsoIFN`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `OK`.
6. `Intersection` is the name of the output file: we click `…` → `Save to File…`, folder `work/`, name `effis_294223_by_mfe25.gpkg`.
7. `Run`. When the completion message appears at the bottom of the window, `Close`.

![The Intersection window: Input layer – effis_294223, Overlay layer – Fixed geometries; from the burn scar the field id, from the map the tesela fields; output – work/effis_294223_by_mfe25.gpkg](../../images/ch01-04-intersection.jpg)

We take the `Superficie` field on purpose. It is the area of the **whole tesela**, not of the piece. After the intersection it will stand next to the area of the piece, and we will see at once what part of the tesela the burn scar takes up. We keep in mind: it is an old value copied into the piece as it is – it does not become the area of the piece.

**Check.** The layer `effis_294223_by_mfe25` has appeared in the project. `Show Feature Count` gives `[6]`. `Properties…` → `Information`: `EPSG:32629` – the result is in the burn scar's system, because the burn scar was the input layer.

### Step 6. We calculate the areas of the pieces and check them by the sum

**Why.** To get the answer in hectares and make sure that nothing was lost in the cutting.

First we check the project settings: menu `Project` → `Properties…` → `General` tab → `Measurements` section. It should say `Ellipsoid`: `WGS 84`, `Units for area measurement`: `Hectares`. `OK`.

1. Right-click the layer `effis_294223_by_mfe25` → `Open Attribute Table`.
2. We switch on editing: menu `Layer` → `Toggle Editing`.
3. On the table toolbar we click `Open Field Calculator` (the abacus icon).
4. `Create a new field` is ticked. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. In the expression field we write:

```
$area
```

`$area` is the area of the feature on the ellipsoid, in hectares, as chosen in the project settings. We click `OK`.

5. We save: menu `Layer` → `Toggle Editing` → `Save`.
6. We click the header of the `area_ell_ha` column until the largest piece is at the top.

**Data**

- pieces: `work/effis_294223_by_mfe25.gpkg`, 6 features, EPSG:32629;
- ellipsoid: WGS 84;
- the whole burn scar: 700.18 ha.

**Check.** We got:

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

We add up by hand: `691.98 + 8.06 + 0.07 + 0.05 + 0.01 + 0.01 = 700.18`. Exactly the area of the whole burn scar: nothing was lost in the cutting.

We look at the `Prados` pieces in the table: all their FCC fields are zero, and `UsoIFN` says `Agrícola`. This is not bare ground: cover fractions simply were not recorded for agricultural units.

### Step 7. We write it down

**Why.** So that a month from now we know where the numbers came from, what time they describe and what they mean.

In `log.txt` we add:

```
## What grew before the fires — <today's date>
- MFE25 Asturias (MITECO), mfe_principadodeasturias.zip downloaded <date>, data/mfe25_<date>/
- layer MFE_12: 33726 teselas, EPSG:25830; orthophotos PNOA 2006-2007 (over the slope: 2006), published 2012, file Dec 2021
- 15 invalid geometries in MFE_12 -> Fix geometries (Structure), temporary layer
- Intersection effis_294223 x MFE25: work/effis_294223_by_mfe25.gpkg, EPSG:32629, 6 pieces
- Arbustedos (tesela 260372): 691.98 ha (98.8 %) | Bosque 8.11 ha | Prados 0.09 ha | sum 700.18 ha
- tesela 260372: 17627 ha on the ellipsoid, 25 times the burn
- tesela 260372: tojo-brezal, shrub 65 %, grass 20 %, no vegetation 15 %, shrub height 1.2 m (averages for the whole tesela)
```

In place of `<date>` and `<today's date>` we put our own dates.

The layer `Fixed geometries` is no longer needed: right-click → `Remove Layer…`.

We save the project: menu `Project` → `Save` (macOS – `Cmd+S`, Windows and Linux – `Ctrl+S`).

## What we got and what it means

**What the map says.** Before the series of fires the slope was shrubland: gorse with heather about 1.2 m high. Shrubs covered about two thirds of the ground (65%), grass a fifth (20%), and 15% of the ground was without vegetation. Forest only at the edge: 8 hectares on the edge of a neighbouring oak wood. This is the first, official starting point for all three questions: how much shrub cover, grass and bare ground there was on the slope before the series of fires.

**What the map cannot say.** There are two limits here, and we can now see both with our own eyes.

- **Time.** The map shows the slope from images of 2006. After that the slope burnt, and more than once: we have already seen the 2017 fire in the EFFIS database, covering almost half of our burn scar. The map is "before the series of fires", but not "just before the 2026 fire".
- **Detail.** The whole burn scar lies inside one tesela that is 25 times larger than the burn scar. The numbers 65, 20 and 15 are the interpreter's estimate for the whole of this huge tesela, not a measurement of our slope. Where on the slope the shrubs were denser and where sparser, the map does not know. Nor can it show how the slope changed after each fire.

**What follows from this.** The official map gives us the words – what to call shrubland, pasture, ground without vegetation – and a rough starting point. Our questions cannot be answered from it. So from here on we will measure for ourselves: vegetation height from airborne laser scanning, and grass and bare ground from satellite images. This is the very reason our study is needed: nobody has data that answer these questions for the slope.

And the layer `MFE_12` will be useful again: according to the research route it will show where on the land of Allande and Tineo the open mountain land lies – shrubland, pasture, rock – among which we will look for places to compare.

## Three questions

1. Why can the figures of 65% shrubs and 20% grass not be taken as a measurement of our slope?

   :::{dropdown} Answer
   They are the interpreter's estimate for the whole of tesela 260372, and it is 25 times larger than the burn scar – 17,627 ha on the ellipsoid. The map distinguishes nothing inside a tesela: where the shrubs were denser and where sparser, it does not know. It is an average over a huge territory.
   :::

2. Why did we take MFE25, even though SIOSE has several dates?

   :::{dropdown} Answer
   The fields of MFE25 describe exactly what we are asking about: the shares of shrubs, grass and vegetation, and the shrub height. The several dates of SIOSE are tempting, but its editions were made in different ways, and comparing editions would measure the change in method and the change in the land at the same time. One official date with its limits honestly stated is better than a series in which one cannot be separated from the other.
   :::

3. Why did we repair the geometry of the whole map if no invalid tesela touches the burn scar, and why is the repaired layer temporary?

   :::{dropdown} Answer
   By default `Intersection` checks the whole layer and stops at the first invalid geometry, wherever it is. The repaired layer is an intermediate step needed only for the intersection: the source stays in `data/` unchanged, the result of the intersection is saved in `work/`, and the intermediate layer takes no space on disk.
   :::

## Why we can trust it

- **Data.** The map is official, from the original source; our dated copy is in `data/`, unchanged. What the fields mean and what time the map shows, we took from its description and from the metadata catalogue, not from guesswork.
- **The sum.** The pieces add up to exactly the area of the whole burn scar.
- **Geometry.** The invalid teselas have been repaired, and there are as many as before; none of the 15 invalid ones touches the burn scar.
- **What has not been checked.** We do not know how accurately the interpreter estimated the cover fractions on our slope: the map does not give an accuracy for individual teselas. And this is an estimate from 2006 images, not an observation of the slope today. We will check such numbers with our own measurements: laser scanning and images.

## Worth knowing

Every tesela in MFE25 has one more field – `ModeloComb`, the **fuel model**: how fire will spread through this vegetation. The models are taken from the system of R. C. Rothermel, in the version adopted by the ministry [2]. Model 5 in the data dictionary is dense green shrubland below one metre. Our tesela 260372 has `Parecido al modelo 5 pero con especies más inflamables o con restos de podasy pl de mayor talla`: similar to model 5, but the species burn more easily, or there are pruning remains and the plants are taller. So already from the 2006 images, the state map described this slope as shrubland that burns particularly easily.

## Programmer's tips

- **The description first, then the data.** The table describing the fields answers questions you would otherwise have to guess: what units `HMMAT` is in, what `FCCTOT` includes, and for which land it is recorded at all.
- **Data have three dates.** The date of the images, the date of publication, the date of the file. For a study, the date of the images matters – the time the data show.
- **Look at the size of the unit.** An area field (`Superficie`, `AREA_HA`, `st_area_shape_`) next to your result tells you at once whether it is a measurement of your place or an average over a large territory.
- **Zero is not always zero.** Before calculating, check whether a zero means "there is nothing" or "not described".
- **`Fix geometries` first, then the intersection.** Always repair someone else's map before an intersection: it is quick, and otherwise one geometry error somewhere at the edge of the map will stop the work.
- **Intermediate results go to a temporary layer.** Sources sit in `data/` unchanged, results in `work/`, and everything needed for only one step in temporary layers.

## New terms

| Term | What it is |
|---|---|
| MFE, MFE25 | Mapa Forestal de España – the official forest map of Spain; MFE25 is its generation at a scale of 1:25,000 |
| IFN | Inventario Forestal Nacional – the National Forest Inventory of Spain; the MFE is its basis |
| SIOSE | Sistema de Información sobre Ocupación del Suelo de España – Spain's official land occupation database |
| Tesela | a map unit with uniform vegetation; the smallest is usually 1 ha |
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

**A meadow came out as "100% bare ground".** For `Prados` units the `FCCTOT` field is zero, because cover fractions are not recorded for agricultural land. The formula `100 − FCCTOT` works only for forest and shrub teselas.

**The folder has no `MFE_12.shp`, only a `.zip`.** The archive is not unpacked. Unpack it in the same folder (step 1).

## Try it on your own data

MFE25 exists for the whole of Spain: on the same MITECO page, choose your own autonomous community. Find the tesela under your site, look at its type, land use, cover fractions and area on the ellipsoid, and then find in the metadata catalogue which year's images the map of your province was made from. Outside Spain, look for a national forest map or vegetation map; for the whole of Europe there is CORINE Land Cover – but its smallest unit is 25 ha [7], and for one slope it is even coarser.

## Three exercises

1. What kind of forest reaches the edge of the burn scar? Click the 8 ha `Bosque` piece in the layer `MFE_12` (tesela 271236) with the `Identify Features` tool and read the fields `FormArbol`, `Especie1`, `Especie2` and `FCCARB`.

   :::{dropdown} Answer
   It is an oak wood: `FormArbol` is `Robledales de Q. robur y/o Q. petraea`, the main species is pedunculate oak (`Quercus robur`), the second is beech (`Fagus sylvatica`). The crowns cover 80% of the ground. According to EFFIS, the 2026 fire reached only 8 hectares into its edge.
   :::

2. (On ellipsoidal and plane areas.) The `Superficie` field of tesela 260372 says 17,651 ha, while on the ellipsoid we got 17,627 ha. Where does the difference of 24 hectares come from?

   :::{dropdown} Answer
   `Superficie` is calculated on the plane of the layer's system, `EPSG:25830`, that is, in UTM zone 30, and our tesela lies west of 6° W, beyond the edge of this zone, where the projection distorts areas more. The area on the ellipsoid does not depend on the zone, so that is the one we take.
   :::

3. (On intersecting layers.) The MFE25 map is in `EPSG:25830`, the burn scar in `EPSG:32629`. Which system did the result of the intersection end up in, and why?

   :::{dropdown} Answer
   In `EPSG:32629`, the burn scar's system. `Intersection` brings the `Overlay layer` into the system of the `Input layer`, and our input layer was the burn scar. This way all our results stay in the project's system.
   :::

## What we can do now

- Download an official thematic map and read its description: fields, units, which land a field is recorded for, dates.
- Tell the date of the images from the date of publication and the date of the file.
- Find the map unit under our site and judge from its size how much detail the map has about that site.
- Repair invalid geometry with `Fix geometries` before an intersection.
- Cut a site along someone else's map and check the areas by their sum.

## What we saved

| File | Where |
|---|---|
| the folder `mfe_principadodeasturias/` (layer `MFE_12`, description `.xlsx`) and the archive `mfe_principadodeasturias.zip`, if the browser did not unpack it itself | `bustantigo/data/mfe25_<date>/` |
| `effis_294223_by_mfe25.gpkg` – the burn scar by MFE25 tesela, fields `id`, `Poligon`, `DesTipEstr`, `UsoIFN`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `area_ell_ha` | `bustantigo/work/` |
| the project with the layers `MFE_12` and `effis_294223_by_mfe25` | `bustantigo/project_qgis/bustantigo.qgz` |
| the entry for this lesson | `bustantigo/log.txt` |

## Sources

Background reading: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Fix geometries; Vector overlay → Intersection. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> – accessed 5 December 2026.

1. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25). <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/mfe_25.html> – accessed 5 December 2026.
2. MITECO. Mapa Forestal de España. Máxima actualidad: data dictionary (`MaximaActualidadMFE25_50_Dic2021_dd.xlsx`, in the archive with the map), sheets `Dicc_datos` (FCC definitions – "de la superficie forestal"), `TIPESTR25`, `Publicación`, `ModeloCombustibles`; minimum tesela – MITECO, Metodología del MFE25: <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/metodologia-mfe-25-.html> – accessed 5 and 7 December 2026.
3. MITECO. MFE25, base cartográfica IFN4. Principado de Asturias (download page, terms of use). <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> – accessed 5 December 2026.
4. IDEE, metadata catalogue. Mapa Forestal de España 1:25.000 (MFE25), Base Cartográfica del Cuarto Inventario Forestal Nacional (IFN4): sources by autonomous community, licence. <https://www.idee.es/csw-codsi-idee/srv/api/records/ac11b891-6c6c-4458-b89c-2b73f593d019> – accessed 5 December 2026.
5. Instituto Geográfico Nacional. PNOA, orthophotos by year (WMS "PNOA histórico"), <https://www.ign.es/wms/pnoa-historico> – checked over the burn scar on 3 December 2026.
6. QGIS Documentation. Vector geometry → Fix geometries (Repair method: Linework, Structure). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> – accessed 5 December 2026.
7. Copernicus Land Monitoring Service. CORINE Land Cover (Minimum Mapping Unit 25 ha). <https://land.copernicus.eu/en/products/corine-land-cover> – accessed 5 December 2026.
8. Instituto Nacional de Estadística. Proyecto técnico de la Cuenta de los Ecosistemas: ficha SIOSE (ediciones 2005, 2009, 2011, 2014; escala 1:25.000; superficie mínima 0,5, 1 y 2 ha; sustituido por SIOSE AR). <https://ine.es/proyectos/proyecto_CEE_A.pdf> – accessed 7 December 2026.
