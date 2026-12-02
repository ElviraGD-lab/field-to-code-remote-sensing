---
title: "Prologue. The slope that burns again"
---

## One night in April

On 6 April 2026 a fire started in the mountains of western Asturias, near the village of Bustantigo, between the municipalities of Allande and Tineo. The European system EFFIS recorded it under number 294223: start at 01:30, area 700 hectares [1]. In the EFFIS database it is the largest burn scar in Asturias for 2026.

![The burn scar near Bustantigo in the Sentinel-2 image of 10 April 2026, SWIR view: burnt ground is dark brown, living vegetation green. The dark patch on the right, near La Cebedal, is another, earlier burn scar. Contains modified Copernicus Sentinel data (2026); place labels © OpenStreetMap contributors.](../images/ch00-prologue-swir-2026-04-10.jpg)

The forest was hardly affected. According to the EFFIS record, broadleaved forest makes up about 1% of the burnt area; the other 99% is assigned to the class "other natural land": neither forest nor fields [1]. In Asturias this is what mountain slopes under shrubs and grass look like. What exactly grows there we will establish in the first part of the book; for now we will call this place heath.

The usual question after a fire is how much burnt. We will answer it. But when we opened the history of this slope, the question turned out to be a different one.

## Not the first time

In April 2017 there was already a fire here: 758 hectares, EFFIS record 10242. We laid the two outlines over each other: the 2017 burn scar covers about 44% of the 2026 burn scar [2]. Almost half of the slope burnt for the second time in nine years.

We looked further. The EFFIS database has ten more burn scars from 2005 to 2023 whose bounding boxes intersect the bounding box of the 2026 burn scar; among them are March 2012 and January 2022 [1]. A bounding box is always larger than the outline itself, so for now this is a list of candidates; which of them really reach our slope we will check in the first part.

And this is not a peculiarity of one place. The EFFIS database for Asturias holds 2,693 burn scars from 2000 to October 2026. Almost two thirds of their area – 64% – burnt in February, March and April, not in summer. Allande and Tineo alone have 290 records [1].

So the slope near Bustantigo is not "the site of a fire" but a place where fire returns. And inside the single burn scar of 2026, side by side, lie patches that had burnt four years before, nine years before, fourteen years before – and patches that had not burnt for longer.

## What is known about this

Does a past fire change the next one? Science gives different answers, and the answers contradict each other.

- **In the forests of the western USA** a reburn is more often weaker than the first fire: the past fire consumed the fuel, and new fuel grows slowly. This is how the authors of study [3] describe earlier work.
- **In Spain, in the Mediterranean climate,** it came out the other way round. In two large summer fires – Sierra del Teleno (2012) and Bejís (2022) – patches that had burnt 10–15 years earlier burnt more severely than the first time, especially in shrubland. According to laser scanning data, more fuel had built up in the understorey there [3].
- **In Portugal** prescribed burning in shrubland was tested. Where a prescribed burn had been carried out a few years before the fire, the satellite measure of fire severity was on average 24% lower than in the strip alongside. But this protection hardly lasts longer than five years [4].
- **In the north and west of Spain** eight large fires of 2017–2022 were compared. The conclusion for the Atlantic sites: frequent weak fires in the past are linked to easily burning shrubs remaining on the site [5]. The Atlantic sites of this study are in Galicia; not one is in Asturias.
- And one more thing: the satellite measures themselves read differently on reburn scars than on first burn scars. This has been shown for forests in the USA [6].

What we did not find: a measurement for the mountain heath of Asturias, where it burns at the end of winter and in spring. For how many years does a past fire act here – five, as in Portugal? Or after nine years does a patch already burn more severely, as in Mediterranean shrubland? We did not search for long and we do not claim that no such study exists. We claim that our slope lets us measure this.

## Why this slope

Such comparisons are usually hard: one fire was in the heat, another in the rain, one in the south, another in the north. Here everything that can be the same is the same. One fire, one night, one weather, one pair of satellite images – three days before the fire started and four days after it. The only thing that differs is when the patch last burnt. Nobody set up this experiment: the slope set it up itself.

## Four questions

1. **How much burnt in April 2026, and how far can we trust the map?** We will build the burn scar map in three ways, check each against independent images and give the area with a confidence interval – that is, not one number but a number with an honest margin of error.
2. **What part of this burn scar had burnt before, and when?** The result is a map of "how many years have passed since the last fire".
3. **In how many years did the heath recover after the 2017 fire** – so that the satellite stopped telling it apart from the neighbouring unburnt heath?
4. **Does what has already burnt burn differently?** We will compare the trace of the 2026 fire on patches of different "age" – and only where slope illumination is the same, so as not to confuse the effect of fire with the play of light and shade.

The fourth question has a test that can fail. If our slope behaves like the Portuguese shrubland [4], a patch that burnt four years ago will give a weaker trace than the rest, and a patch burnt nine years ago will give the same trace as old stands. What difference counts as real we will write down as a number before the calculation. Any outcome is a result: "as in Portugal", "the opposite", and "these data cannot tell".

## What this gives, and to whom

**Those responsible for fires in the region.** If a past fire protects a patch for five years and then stops, that number is the interval at which it makes sense to plan prescribed burns and clearing, and a hint as to which patches near the villages are already "ripe".

**Those who watch over the land after a fire.** Spanish forest law forbids changing the use of burnt forest land for at least 30 years; exceptions are allowed only if the change was planned before the fire or if a public interest recognised by a separate law requires it [7]. This needs a map of "where and when it last burnt" – we will build it.

**Those who make burn scar maps.** A burn scar is found from the difference between the images before and after the fire. But on a patch that burnt recently there was little vegetation even before the fire – so the difference is smaller, and a map with one common threshold may miss part of a reburn. If so, areas are underestimated exactly where it burns most often. This is our assumption; we will test it with a number.

**Researchers.** A measurement for Atlantic heath that can be set beside the Mediterranean ones. All data are open, every step is recorded, the calculation can be repeated.

**Network and wind farm engineers.** The method is the same, the question is different: where along the line vegetation grows back faster and when it will become fuel again.

**Those who are learning.** A complete project from the first question to a checked answer, which can be repeated on your own fire.

## What we do not do

- We do not explain why the slope catches fire. The causes of fires are a separate subject.
- We do not measure how badly the soil and plants were damaged: that needs field plots straight after the fire, and there are none. We measure the trace the satellite sees.
- We do not derive a law from one case. One slope is one slope. The EFFIS database for Asturias holds thousands of burn scars; checking the same on all of them is the work of the next book in the series, *Cloud Native*, where it is done in code.

## How we work

We keep to rules that let an outsider check the work.

- The question, the method of checking and the threshold are written down **before** the calculation, with the date, in an open repository. If the plan changes, the change is written down too, with the reason.
- Every number in the book has a source or a calculation that can be repeated.
- The data are only open and official: Sentinel-2 images of the Copernicus programme, EFFIS outlines, NASA satellite fire points, and the maps and elevation model of the Spanish national centre CNIG.
- A result that was not confirmed is published in the same way as one that was.

The tools are free: Copernicus Browser to search for and view images; QGIS for all the work with maps, terrain and areas; SNAP for one step, the classification of an image. No programming is needed in this book.

## How the book is organised

The book is the diary of this project. It has 28 lessons in seven parts: the fire and the question; what the satellite measures; images; the burn scar map; whether the map can be trusted; the same slope burns again; the result. Each lesson covers one topic and ends with a finished piece of the project: a file, a map or a number.

It is written for an engineer who knows how to work in the field or in the office but has never opened a satellite image. Physics, terms, programs – everything is explained from scratch at the moment it is needed. Mistakes and dead ends stay in the text: they teach fastest.

We begin where any engineering work begins: we open the source and check what is written in it.

## Sources

1. European Forest Fire Information System (EFFIS). Burnt areas database, Asturias, 2000–2026. <https://forest-fire.emergency.copernicus.eu> – downloaded 19 November 2026; calculations from it – 1 December 2026.
2. Overlap of the EFFIS outlines 10242 and 294223, calculated in the project decision log, 30 November 2026: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/blob/main/research/decisions.md>
3. Fernández-Guisuraga, J. M., Calvo, L. (2023). Fuel build-up promotes an increase in fire severity of reburned areas in fire-prone ecosystems of the western Mediterranean Basin. *Fire Ecology* 19, 72. https://doi.org/10.1186/s42408-023-00232-0
4. Fernández-Guisuraga, J. M., Fernandes, P. M. (2024). Prescribed burning mitigates the severity of subsequent wildfires in Mediterranean shrublands. *Fire Ecology* 20. https://doi.org/10.1186/s42408-023-00233-z
5. Beltrán-Marcos, D., Suárez-Seoane, S., Fernández-Guisuraga, J. M., Azevedo, J. C., Calvo, L. (2024). Fire regime attributes shape pre-fire vegetation characteristics controlling extreme fire behavior under different bioregions in Spain. *Fire Ecology* 20. https://doi.org/10.1186/s42408-024-00276-w
6. Saberi, S. J., Harvey, B. J. (2023). What is the color when black is burned? Quantifying (re)burn severity using field and satellite remote sensing indices. *Fire Ecology* 19, 24. https://doi.org/10.1186/s42408-023-00178-3
7. Ley 43/2003, de 21 de noviembre, de Montes, artículo 50. Boletín Oficial del Estado, <https://www.boe.es/buscar/act.php?id=BOE-A-2003-21339>

Sources 3–7 accessed 1 December 2026.
