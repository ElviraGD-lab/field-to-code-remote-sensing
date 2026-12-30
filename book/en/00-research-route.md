---
title: "The research route"
---

The study has one question and eight stages. Every lesson of the book is a step on one of them. This page shows the whole way at once: what we do at each stage, from what data, and by what rules we will judge the result. That way, in any lesson it is clear where we are and why we take today's step.

![The research route: the question and the plan, then eight stages from the place to the answers](../images/ch00-route.svg)

*Figure 1. The research route. Diagram by the author.*

## Eight stages

| Stage | What we do | Data | What we get |
|---|---|---|---|
| 1. The place and the question | we find the 2026 fire in open sources and lay the boundaries and the forest map over it | the EFFIS fire database, municipal boundaries, the forest map of Spain | the area we work in and what is already known about it |
| 2. The terrain | we learn to read a raster and build slope and aspect | a terrain model with a 2 m cell | slope classes: only like slopes can be compared |
| 3. What a satellite measures | we work out light, bands, sensors and the atmosphere | Sentinel-2 and Landsat images, VIIRS active fire points | an understanding of what stands behind the number in a pixel |
| 4. Comparable images | we choose images before and after the fire and put them on one grid | Sentinel-2, 3 and 10 April 2026 | two images that can be subtracted |
| 5. Method check | we calculate a burn index, draw the "burnt" line and check the map at 225 places labelled in advance | the same two images | the 2026 fire map and how far wrong we are |
| 6. The fire calendar | we take a ready-made burnt area map of Spain and check it on our own area | ESFire30 – burnt areas for every year from 1985 to 2025 [1]; EFFIS, VIIRS, images | how many times and when each place burnt; the boundary of the study area |
| 7. The vegetation calendar | we measure the height of the vegetation by laser scanning and the greenness of the slope on images of spring and late summer | airborne laser scanning of 2012, 2020–21 and 2024–26 [2]; PlanetScope images [3] | where there is shrub, trees and low vegetation on three dates; the greenness of the slope on six dates |
| 8. Answers | we draw up the fire calendar of the slope, compare burnt plots with unburnt ones, tell grass from bare ground among the low cover, and put together the record of the slope | both calendars; aerial photographs of 1956–2024 | the answers to the three questions and a film of how the slope changed |

## How to tell shrub from grass

We recognise shrub by its height. The laser on the aircraft measures the height of the ground and of everything growing on it at every place on the slope. Everything from half a metre to five metres is shrub; anything taller is trees.

Below half a metre, the laser cannot tell grass from bare ground. Here light helps: in spring grass is green, and bare ground and rock are not. This shows on PlanetScope satellite images, with a detail of about 3 m. Where the line between grass and bare ground runs, we set by places where the 2023 aerial photograph certainly shows meadow, certainly rock and certainly dense shrub.

The three laser surveys are different: each later one has more points. The first is too sparse and does not enter the comparison; the third we thin to the density of the second. And before we look for changes on burnt land, we compare the second and the third survey on unburnt land. The difference there is the limit below which a change cannot be told apart.

## How we compare

We compare a burnt place only with an unburnt place on a similar slope: the same steepness and the same aspect. People do not burn just anywhere but where it suits them – and places that have burnt many times differ from the rest even without fire. Where a place was measured by laser before the fire and after it, we look at how it changed next to how the unburnt land changed over the same years.

We count not points but fire patches. A thousand points inside one fire are one fire, looked at in detail.

We choose the study area by a rule. Inside Allande and Tineo, only on open mountain land at the height of our slope, from 400 to 1,200 m. We start with a 10 × 10 km square around the 2026 fire and widen it until each group – burnt once, twice, three times or more – has at least eight separate fire patches. With fewer, we cannot say whether a difference is due to chance.

## The rules for the answer

Written down in advance:

- **The 2026 fire map is good enough** if it has found at least 85% of the real burnt area and if at least 85% of what it called burnt really did burn.
- **Shrub has come back** when its share on burnt plots has reached its share on unburnt plots of the same slope, within 10 percentage points. The time this takes is the answer to the first question.
- **Pasture has stayed for a long time** if six years after the fire and later there is more grass on burnt plots than on unburnt ones, and the difference is not due to chance.
- **There is more bare ground** if its share grows with the number of fires at the same time since the last one.

What we expect is written down too: that shrub will come back in four to fifteen years and that fire will not leave pasture for long – that is how it was in neighbouring mountains [4, 5]. Studies disagree about bare ground, so here we expect nothing.

## What we will not find out

The ready-made burnt area map misses some fires and does not see fires smaller than 5 hectares. So the number of fires at a place is "at least", and fires before 1985 will remain unknown. Two fifths of the burnt land lie in pieces smaller than 5 hectares and do not enter the answers: we will show their area next to each answer. We can tell grass from bare ground only on the PlanetScope images of 2021 to 2026. And the effect of the climate cannot be separated with one study area.

## How to read the route in a lesson

At the start of every lesson there is a short block, "Research route". It says three things: which stage we are at, what is already built and what we build today. If the thread is lost in the middle of a lesson, go back to that block and to this page.

The stages go strictly in order. Each one stands on the ones before it: we cannot trust someone else's fire map until we have learnt to check our own, and we cannot check our own without having made the images comparable.

## Sources

1. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035
2. Instituto Geográfico Nacional. PNOA-LiDAR. <https://pnoa.ign.es/>
3. Planet. PlanetScope: product documentation. <https://docs.planet.com/data/imagery/planetscope/>
4. Fernández C., Vega J. A. 2016. Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems* 25(3): eSC12. https://doi.org/10.5424/fs/2016253-09119
5. Mora J. L., Badía-Villas D., Gómez D. 2022. Fire does not transform shrublands of *Echinospartum horridum* (Vahl) Rothm. into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management* 315: 115125. https://doi.org/10.1016/j.jenvman.2022.115125
