---
title: "Prologue: When the mountain burns"
---

## What happened on 6 April 2026

At 01:30 on the night of 6 April 2026, a slope caught fire near the village of Bustantigo. Bustantigo is a mountain parish in Allande, a concejo, as municipalities are called in Asturias, in the west of the region. In Asturias, a parish is part of a municipality: a few villages around one church.

It wasn't the only fire. The European service EFFIS maps burn scars across the whole of Europe from satellite images. In Asturias, it recorded 31 fires that started on that day.[^1]

We take the largest of them: **700 hectares**. It's the largest burn scar in Asturias in 2026.[^1]

It wasn't forest that burned. According to EFFIS, 98.9% of the burnt area is open land without trees: scrub and grass. Broadleaf forest makes up 1.1%.[^1]

And this isn't the first time the place has burned. In April 2017, EFFIS recorded a burn scar of 758 hectares here. It covers 44% of what burned in 2026.[^1]

**Almost half of this slope has burned twice in nine years.**

## Why Asturias burns in spring

In Asturias, the big fires don't come in summer, as they do in the south of Spain. They come at the end of winter and in spring.

From 1984 to 2024, Asturias had 73 large fires, each of more than 500 hectares. Forty of them happened in February, March or April. That's 54.8%.[^2]

2026 was no different. From January to October, EFFIS recorded 442 burn scars in Asturias, and 387 of them were in February, March or April.[^1] Working out the share: 387 / 442 × 100 ≈ 88%.

And it's mostly not forest that burns. Of all the area burnt in Asturias in 2011–2024, 81.7% was land without trees.[^2]

**The typical Asturian fire means the end of winter or spring, scrub and a mountain slope.**

## Why we need to know how much burned

The area and the boundary of a burn scar aren't just for a report. Decisions depend on them:

1. **The law.** Spain's forestry law forbids changing the use of burnt forest land for at least 30 years.[^3] To apply it, we need to know where the edge of the burn scar runs.
2. **Plans.** The Asturian plan for preventing and fighting forest fires for 2026–2030 is built on the areas of past fires.[^2]

**A mistake in the area doesn't stay on paper: it feeds into decisions.**

## One fire, two figures and no uncertainty

How much burned at Bustantigo? There are two open sources:

- EFFIS gives **700 ha**;[^1]
- the open catalogue of Spain's large wildfires, edu.forestry.es, gives **681 ha**. Its outline was drawn on a Sentinel-2 image from 8 April, and its author warns that the boundaries may be out by hundreds of metres.[^4]

The difference between the figures is small: 700 − 681 = 19 ha. As a percentage: 19 / 700 × 100 ≈ 2.7%.

The problem is something else. Neither figure comes with an uncertainty. We don't know whether 700 means 'from 690 to 710' or 'from 600 to 800'. A surveyor never hands in a measurement without an estimate of its uncertainty. The area of a burn scar is just as much a measurement.

**The right answer to 'how much burned?' is a figure, its uncertainty and an explanation of how we got them.**

## Why measuring is harder in the mountains

A satellite doesn't see fire. It measures the light reflected by the ground. A burnt slope reflects light differently from a living one, and that difference is how burn scars are found.

But in the mountains, the amount of light also depends on the slope itself: which way it faces and how high the sun is.

Sentinel-2 passes over Asturias in the morning, at about 11:20 UTC. The table shows the share of direct light the surface gets at that moment. One means the rays fall on the surface at right angles. Zero means the rays just graze it.[^5]

| Date | Sun elevation | Flat ground | North slope, 25° | South slope, 25° |
|---|---|---|---|---|
| 20 February | 32° | 0.54 | 0.16 | 0.81 |
| 3 April | 49° | 0.75 | 0.43 | 0.93 |
| 21 June | 66° | 0.91 | 0.69 | 0.96 |

What we see here:

1. **The south slope** gets almost the same light all year round: from 0.81 to 0.96.
2. **The north slope** gets about four times as much light in June as in February: 0.69 / 0.16 ≈ 4.3.

For a spring fire, this matters. The 'before' image is taken with the sun low, and each 'after' image with the sun higher and higher. From one image to the next, the north slope gets more light, even if nothing on it has changed.

Sentinel-2 images reach us already processed, and that processing corrects the lighting of the slopes using a terrain model. But the quality report for these data notes that on shaded slopes the correction can be too strong.[^6]

**So we can't take the numbers from the slopes on trust. We need to check both the light itself and the correction for it.**

## What's already known

Parts of this have already been studied:

1. **How burn scars are found.** Images from before and after the fire are compared. The authors of the method themselves advise using images from the same season.[^7]
2. **The trace fades over time.** In Portugal, researchers worked it out from fires between 1984 and 2022: the index used to find burn scars loses 0.0009 for every day between the fire and the image. After 110 days, the loss is more than 0.1.[^8]
3. **Season and terrain distort the result.** This was shown in Alaska.[^9] In Greece, it was shown that differences in how the slopes are lit get in the way too.[^10]

In the studies we found and read, there's no such measurement for spring fires in the mountain scrub of Asturias.

## What we'll do

We'll answer three questions:

1. **How much burned at Bustantigo.** The answer is a figure with an uncertainty.
2. **How the trace of the fire changes on the images over the following months.** And how much of that change is just the ordinary turn of the season, as the sun climbs higher and the vegetation turns green, and how much is the burn scar itself recovering. We'll test this on the Bustantigo fire and on six more large fires from the same spring.
3. **What the terrain correction does to our numbers.**

We work with open Sentinel-2 images and free software: Copernicus Browser, SNAP, QGIS and Google Earth Engine.

We hold ourselves to four rules:

1. **Criteria before the calculation.** The questions, the methods and the signs that will tell us we were wrong are written down and published before we get the result.
2. **The burn scar map is checked against random points.** The rules for the check are written down in advance too.
3. **We go to the fire site.**
4. **We work out every number in two ways.**

What we don't claim:

- anything about how badly the fire damaged the soil and the plants: that would need measurements on the ground straight after the fire, and there aren't any;
- anything about the causes of the fires;
- anything about fires in general: seven fires from one spring are still just seven fires.

Any answer will be a result. That includes the answer 'the light hardly matters' and the answer 'they can't be separated'.

All of this can be repeated for any fire: Sentinel-2 images are open and free for anywhere on Earth. Wherever we need to plug in our own data, we'll show how.

**What we need isn't a pretty burn scar map, but a number we can trust, and to know how far we can trust it.**

## Notes and sources

[^1]: EFFIS, the European Forest Fire Information System, burnt areas data service (burnt areas API), records for Asturias, downloaded on 19 November 2026: burn scar 294223, Allande, start 6 April 2026 at 01:30, 700 ha, 98.9% other natural vegetation and 1.1% broadleaf forest; burn scar 10242, Allande, April 2017, 758 ha; number of burn scars by start date. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/>
[^2]: Principado de Asturias, *Estrategia de prevención y lucha contra los incendios forestales en Asturias (EPLIFA) 2026–2030*: 40 of the 73 large fires of 1984–2024 were in February, March or April (54.8%); 81.7% of the area burnt in 2011–2024 had no tree cover. <https://www.asturias.es/documents/d/guest/eplifa_2026-2030-con-anejos_03062026> (accessed 29 November 2026)
[^3]: Ley 43/2003, de 21 de noviembre, de Montes, artículo 50. <https://www.boe.es/buscar/act.php?id=BOE-A-2003-21339#a50>
[^4]: edu.forestry.es, 'Grandes Incendios Forestales 2026 en España': Allande, start 06/04/2026, 681 ha, outline drawn on a Sentinel-2 image of 08/04/2026; warning that outlines may be out by hundreds of metres. <https://edu.forestry.es/p/gif2026.html> (accessed 29 November 2026)
[^5]: Our calculation for latitude 43.36° N, longitude 6.67° W, 11:20 UTC. Sun position from the NOAA formulas; share of direct light = the cosine of the angle between the ray and the perpendicular to the slope. The sun elevation on 3 April was checked against the image record sheet: 49.3°.
[^6]: ESA, *Sentinel-2 L2A Data Quality Report*, section 'Terrain over-correction on shaded areas'. <https://sentinel.esa.int/documents/247904/685211/Sentinel-2-L2A-Data-Quality-Report> (accessed 29 November 2026)
[^7]: Key, C. H., Benson, N. C. (2006). *Landscape Assessment (LA)*. USDA Forest Service, RMRS-GTR-164-CD.
[^8]: Jahanianfard, D., Parente, J., Gonzalez-Pelayo, O., Benali, A. (2025). Multidecadal satellite-derived Portuguese Burn Severity Atlas (1984–2022). *Earth System Science Data* 17, 4957–4984. <https://doi.org/10.5194/essd-17-4957-2025> (accessed 29 November 2026)
[^9]: Verbyla, D. L., Kasischke, E. S., Hoy, E. E. (2008). Seasonal and topographic effects on estimating fire severity from Landsat TM/ETM+ data. *International Journal of Wildland Fire* 17, 527–534. <https://doi.org/10.1071/WF08038>
[^10]: Veraverbeke, S., Verstraeten, W. W., Lhermitte, S., Goossens, R. (2010). Illumination effects on the differenced Normalized Burn Ratio's optimality for assessing fire severity. *International Journal of Applied Earth Observation and Geoinformation* 12, 60–70. <https://doi.org/10.1016/j.jag.2009.10.004>
