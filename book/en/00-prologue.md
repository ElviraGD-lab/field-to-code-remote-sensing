---
title: "Prologue. The slope that burns again"
---

## One night in April

On 6 April 2026 a fire started in the mountains of western Asturias, near the village of Bustantigo, between the municipalities of Allande and Tineo. The European system EFFIS recorded it under number 294223: start at 01:30, area 700 hectares [1]. In the EFFIS database it is the largest burn scar in Asturias for 2026.

![The burn scar near Bustantigo in the Sentinel-2 image of 10 April 2026, SWIR view: burnt ground is dark brown, live vegetation green. The dark patch on the right, near La Cebedal, is another, earlier burn scar. Contains modified Copernicus Sentinel data (2026); place labels © OpenStreetMap contributors.](../images/ch00-prologue-swir-2026-04-10.jpg)

The forest was hardly affected. According to the EFFIS record, broadleaved forest makes up about 1% of the burnt area; the other 99% is assigned to the class "other natural land": neither forest nor fields [1]. In Asturias this is what mountain slopes under shrubs and grass look like – heather, gorse, pasture. What exactly grew there before the fire we will establish in the first part of the book.

## Not the first time

We laid the outlines of past fires from the same EFFIS database over the 2026 burn scar. The slope burnt in 2012, twice in 2017, and in 2022 and 2023. Inside the 2026 burn scar, almost half of the area (46%) last burnt in 2017, more than a third (38%) in 2012, and about 5% in 2022–2023. Only 12% had not burnt since 2000 [2]. This is a quick calculation from the EFFIS outlines. In lesson 1.5 we repeat it with the downloadable EFFIS database, which starts in 2016, and in lesson 7.1 we map the 2012 fire ourselves from satellite images.

And this is not a peculiarity of one place. The EFFIS database for Asturias holds 2,693 burn scars from 2000 to October 2026. Almost two thirds of their area – 64% – burnt in February, March and April, not in summer. Allande and Tineo alone have 290 records [1].

## Why the slopes burn

In Asturias, spring fires are not caused by heat. Fire here is mainly the work of people. In 2024 the teams that investigate fires in Asturias produced 86 reports; according to the annual prevention plan, 79% of the investigated area burnt in deliberate fires. Among deliberate fires, the largest areas came from agricultural burns that were left to burn unattended (34%) and from burns by shepherds and livestock farmers to bring fresh grass to the slope (29%) [3]. In 2019 the press, citing reports from the same teams, wrote that about 70% of deliberate fires are set to renew pasture [4].

This is a very old practice. The sediments of mountain lakes in the Cordillera Cantábrica show that about a thousand years ago fire, together with grazing, destroyed the high-mountain pine forests, and today's treeless slopes are largely a legacy of this [5]. Fire here is not an accident but a way of managing the land.

Since 2017 the law of Asturias no longer requires a burnt slope to be closed to grazing: the mandatory ban remains only for forests with trees [6]. This is the subject of a dispute: some see burning as a cheap way to keep pasture open, others as the reason why the slopes are growing poorer and degrading.

## What fire does to a slope

Science gives answers here that do not add up to one picture.

**Do the shrubs come back?** In Galicia a heathland regained its former shrub cover four years after a fire [7]. In the Pyrenees thorny shrubs came back about 15 years after a burn [8]. The timing depends on the shrub species, the severity of the fire and grazing.

**Does fire give pasture?** In the Pyrenees a single burn did not turn shrubland into grassland: the shrubs came back, and the young shoots soon became inedible for livestock [8]. An experiment in the same area showed that clearing restores grassland better than fire, and that the soil is depleted more after fire [9].

**Is bare ground exposed?** Here the studies directly contradict each other. In a natural park in the south of Galicia, images from 2010–2020 showed more rocky patches with sparse vegetation where fires were repeated [10]. But in the shrublands of north-west Spain, two fires in ten years changed neither soil loss nor regrowth compared with a single fire – fire severity mattered more [11]. Why this matters: the more bare ground there is on a slope, the more soil is carried away from it [12].

And one more thing. Shrubs spread across the mountains of northern Spain even without fire: people leave, there is less livestock, pastures become overgrown [13]. So we cannot simply compare the slope before and after the fire – we have to compare it with a neighbouring slope that did not burn in the same years.

What we did not find: a measurement for the mountain heath of Asturias, where slopes are burnt for pasture – over the whole slope and over twenty years. We did not search for long and we do not claim that no such study exists. We claim that our slope lets us do it.

## What has changed

According to the series of AEMET weather stations for 1970–2022, the mean temperature in Asturias has risen by about 1.5 °C – more in spring, winter and autumn than in summer [14]. A warm spring is the burning season. Whether the slopes have become drier we have not yet checked with data; that is a question for the lessons on weather. One slope cannot separate the effect of climate from the effect of fire, so in this book climate is a condition, not a conclusion.

## The question

> **What do repeated fires do to a mountain slope in Asturias: do the shrubs come back, does the pasture stay or is bare ground exposed – and over how many years?**

We split it into four questions.

1. **What burnt on 6 April 2026, and how much?** A burn scar map built in two ways and checked against independent data, the area with an honest margin of error, and the answer to what burnt: shrubs or grass. This is the first step – without it there is nothing to compare.
2. **In how many years do the shrubs come back?** That is, when is the slope ready to burn again?
3. **Does fire give pasture for long?** Where there were shrubs before the fire and grass five to ten years later, and how this differs from slopes that did not burn.
4. **Does bare ground increase with each fire?** We compare patches that burnt once, twice and three times, with the same time since the last fire and taking into account which way the slope faces.

How we will answer, and which differences count as real, is written down before the calculations, with the date, in the project's open repository [2]. Any outcome is a result: "fire gives pasture", "it does not", and "these data cannot tell".

## Two eyes

How do we find out what grew on the slope in 2006? It was photographed from an aircraft. The Spanish aerial photography programme PNOA photographs every part of the country every few years; over our burn scar there are photographs from 2006, 2009, 2011, 2014, 2017, 2020 and 2023, and the 2026 photograph has already been taken and is awaiting release; there are also older ones – from 1997–2003 and 1956–1957 [15]. In photographs with a 25 cm pixel, shrubs, grass and bare ground can be told apart by eye.

This is the **first eye** – the truth about land cover at individual points. We will scatter random points over the slope, mark on each aerial photograph what grows at each point, and get the history of every point: before the fire, after it, three years later, six years later…

The **second eye** is the Sentinel-2 satellites. They have imaged the whole slope every few days since 2015, but with a 10–20 m pixel. Using the points from the aerial photographs, we will teach a program to tell shrubs, grass and bare ground apart in Sentinel-2 images, check it on other points and get land cover maps by year. The years before Sentinel-2 and the gaps between flights will be covered by the Landsat series: two-monthly mosaics since 1997 with a 30 m pixel [19].

Land cover is studied this way in other mountains of Europe too [16, 17]. There is also an honest risk: with the usual greenness index, grass and shrubs in the mountains can hardly be told apart; the red-edge band and autumn images help more [18]. We will check this first, before the land cover maps. If the program tells them apart poorly, the answer will rest on the points from the aerial photographs, and the satellite will give only "vegetation or bare ground".

## What this gives, and to whom

**Those responsible for fires and for the slopes.** How many years a slope stays pasture after a burn and when it becomes fuel again – numbers for decisions about clearing, burning, and whether to close a burn scar to grazing.

**Livestock farmers.** An argument based on numbers: what fire gave on this slope and what was left ten years later.

**Those fighting erosion.** Where bare ground was exposed after repeated fires – and so where the soil is being carried away.

**Those who study fire.** A measurement for Atlantic mountain heath that can be set beside the studies from Galicia and the Pyrenees. All data are open, every step is recorded, the calculation can be repeated.

**Those who are learning.** A complete study from the question to a checked answer, which can be repeated on your own slope.

## What we do not do

- We do not look for who started the fire. We measure what the fire did to the slope.
- We do not measure soil or grazing: there are no field plots, and we do not know how much livestock there was on each patch. This is the main limit of the answer to the third question.
- We do not derive a law from one case. One slope is one slope. The strength of the work is a long series of years and an honest check; extending the answer to the whole region is the next step.

## How we work

We keep to rules that let an outsider check the work.

- The question, the method of checking and the threshold are written down **before** the calculation, with the date, in an open repository. If the plan changes, the change is written down too, with the reason.
- Every number in the book has a source or a calculation that can be repeated.
- The data are only open and official: Sentinel-2 images of the Copernicus programme, aerial photographs and the elevation model of the Spanish National Geographic Institute (IGN, CNIG), EFFIS fire outlines, NASA satellite fire points.
- A result that was not confirmed is published in the same way as one that was.
- The conclusions come from the data, not from what we would like.

The tools are free, and for each step we take the one that does it best: Copernicus Browser to search for and view images; QGIS for maps, terrain, areas, point sampling and labelling aerial photographs; SNAP for processing satellite images and classification. No programming is needed in this book.

This work is a scientific study for Asturias. If there is a result, we will publish it in a scientific journal.

## How the book is organised

The book is the diary of this study. It has 39 lessons in eight parts: what happened on the slope and what we want to find out; rasters, using an elevation model; what the satellite measures; images and how to make them comparable; the burn scar map; whether the map can be trusted; what grows after fire; the answers. Each lesson covers one topic and ends with a finished piece of the study: a file, a map, a number or a decision.

It is written for an engineer who knows how to work in the field or in the office but has never opened a satellite image. Physics, terms, programs – everything is explained from scratch at the moment it is needed, and builds only on what has already been covered.

## From the author

I love Asturias, and I am against these burns. I see for myself that the climate here has become drier and hotter, and I know that fire on a steep slope means erosion. But in this book it is not I who draw the conclusions – it is the data. If it turns out that fire gives pasture for a long time, we will say so.

We begin where any engineering work begins: we open the source and check what is written in it.

## Sources

1. European Forest Fire Information System (EFFIS). Burnt areas database, Asturias, 2000–2026. <https://forest-fire.emergency.copernicus.eu> – downloaded 19 November 2026; calculations from it – 1 December 2026.
2. Project repository: research plan, version 1 of 4 December 2026. <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/blob/main/research/analysis-plan.md>. Shares of the "last fire" inside the 2026 burn scar: a preliminary calculation from the EFFIS outlines, 3 December 2026; it will be repeated in the first part of the book.
3. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data for 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
4. Público, 6 March 2019: "Sorprenden a un pirómano provocando un incendio en Asturias, donde tres incendios continúan activos" (BRIPA data). <https://www.publico.es/sociedad/sorprenden-piromano-provocando-incendio-asturias.html>
5. Morales-Molino C. et al. (2022). Millennial land use explains modern high-elevation vegetation in the submediterranean mountains of Southern Europe. *Journal of Biogeography*. doi:10.1111/jbi.14472.
6. Tribunal Constitucional. Sentencia 147/2017, de 14 de diciembre (on Ley del Principado de Asturias 2/2017, de 24 de marzo). <https://hj.tribunalconstitucional.es/HJ/fr/Resolucion/GetDocumentResolucion/25534> ; current text: Ley 3/2004, de 23 de noviembre, de montes y ordenación forestal, art. 66.2, consolidated text BOE-A-2005-393: <https://www.boe.es/buscar/act.php?id=BOE-A-2005-393> (checked 5 December 2026).
7. Fernández C. et al. (2016). Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems*. doi:10.5424/fs/2016253-09119.
8. Mora J. L. et al. (2022). Fire does not transform shrublands of *Echinospartum horridum* into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management*. doi:10.1016/j.jenvman.2022.115125.
9. Alados C. L. et al. (2019). Clearing vs. burning for restoring Pyrenean grasslands after shrub encroachment. *Cuadernos de Investigación Geográfica*. doi:10.18172/cig.3589.
10. García-Redondo C. et al. (2024). Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science*. doi:10.3389/sjss.2024.13103.
11. Fernández C. (2022). Soil fire severity is more relevant than fire frequency in explaining soil, carbon and nitrogen losses and vegetation recovery after wildfire in NW Spain. *Journal of Environmental Management*. doi:10.1016/j.jenvman.2022.116876.
12. Vega J. A. et al. (2005). Throughfall, runoff and soil erosion after prescribed burning in gorse shrubland in Galicia (NW Spain). *Land Degradation and Development*. doi:10.1002/ldr.643.
13. González Díaz J. A. et al. (2018). Dynamics of rural landscapes in marginal areas of northern Spain: past, present, and future. *Land Degradation and Development*. doi:10.1002/ldr.3201.
14. Cátedra de Cambio Climático, Universidad de Oviedo: article by its authors published in El Debate on 21 May 2025. <https://www.eldebate.com/sociedad/sociedad-medio-ambiente/20250521/asturias-dirige-hacia-escenario-climatico-precedentes_299375.html>
15. Instituto Geográfico Nacional. PNOA, orthophotos by year (WMS "PNOA histórico"), <https://www.ign.es/wms/pnoa-historico> – checked over the burn scar on 3 December 2026.
16. Viana-Soto A. et al. (2022). Quantifying post-fire shifts in woody-vegetation cover composition in Mediterranean pine forests using Landsat time series and regression-based unmixing. *Remote Sensing of Environment*. doi:10.1016/j.rse.2022.113239.
17. Turtureanu P. D. et al. (2025). Landscape-scale analysis of shrub encroachment unveils the complexity of greening in the Carpathian Mountains. *Environmental Research Letters* 20: 104056. doi:10.1088/1748-9326/ae05b2.
18. Bayle A. et al. (2019). Improved mapping of mountain shrublands using the Sentinel-2 red-edge band. *Remote Sensing* 11: 2807. doi:10.3390/rs11232807.
19. Consoli D. et al. (2024). A computational framework for processing time-series of earth observation data based on discrete convolution: global-scale historical Landsat cloud-free aggregates at 30 m spatial resolution. *PeerJ* 12: e18585. doi:10.7717/peerj.18585; Landsat mosaics in the Copernicus Data Space Ecosystem – <https://documentation.dataspace.copernicus.eu/Data/ComplementaryData/Landsat_Bi_monthly_Mosaics.html> (accessed 4 December 2026).
