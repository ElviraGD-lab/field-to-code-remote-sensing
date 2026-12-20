---
title: "Project specification"
---

## What this page is

Before any engineering project, a specification is written: what we are doing, for whom, from which data, by which route, and how we will know that the result is right. This is our specification. We wrote it before starting the work, after studying how others have carried out similar studies: scientific papers on fires and on what grows after them, guides to checking maps, descriptions of open data. At that time, on 7 December, we had not calculated anything yet. Many of the methods mentioned here we ourselves know only by name so far – we will take each one apart from scratch when we get to it.

The specification was written in advance on purpose. If it is said beforehand what each result will mean, the conclusion cannot later be quietly adjusted to fit what we would like. So we have put the full version of this plan in the project's open repository [1], and on 7 December 2026, before labelling any images, we registered it in OSF, an open registry of research plans: https://doi.org/10.17605/OSF.IO/7MDUA. There the date and the text are fixed for good. If the plan has to change, we write the change next to it – with the date and the reason. We did so on 13 December 2026, before any calculations: on the same plots we added the old aerial photographs of Asturias from 1956–57, 1968–70 and 2003, the number of years of pasture that one fire gives, and the chronicle of the slope – the same places in every image, from the oldest to today's. On 18 December 2026, before the fire history and before any labelling, we made more precise how we check the fire map and the fire history, and after a test on fires already known from an existing database we simplified the way we work (the last section of this page).

## Why this study

In Asturias, slopes are set on fire deliberately, most often at the end of winter and in spring. According to the services of Asturias, in 2024 almost four fifths of the 86 investigated fires were deliberate, and 29% were set by shepherds and livestock farmers to bring fresh grass to the slope [2]. Some see such burning as a cheap way to keep pasture open. Others see it as the reason why the slopes are growing poorer: after a fire the ground stands bare, and rain washes the soil off the steep slope.

Who is right? Scientists have studied what grows after fire in neighbouring mountains – in Galicia, León and the Pyrenees – usually on small plots and after a single fire [3–5]. In a short search we did not find measurements for the mountain heath of Asturias over a whole slope, over twenty years and after several fires in a row. This is not yet a claim: before writing a scientific paper we will carry out a full literature search.

Our answer is needed by those who decide what to do with the mountains of Asturias and by those who work on them. It will help with three questions. First: does the slope manage to grow over before the next fire? If it does, burning keeps it in an endless cycle of "shrubs – fire – shrubs". Second: does fire give the pasture people burn for? If not, it is worth thinking about clearing without fire. Third: where does the slope begin to break down, and where is protection from erosion needed first?

## What exactly we want to know

The main question of the book:

> **What do repeated fires do to a mountain slope in Asturias: do the shrubs come back, does the pasture stay or is bare ground exposed – and over how many years?**

It splits into three parts. Do the shrubs come back after a fire – and in how many years? Does grass take the place of the shrubs for long? Does bare ground increase with each new fire?

But before answering, we have to make sure that we can find burnt ground in images. All the answers will rest on where and when it burnt, and we will learn that from images. So the first thing we do is test the method on the 2026 fire, which is well documented: we map it from satellite images, check it against the best images available on the day of the check, and calculate its area together with how far we may be wrong. That area is not a discovery in itself. It will tell us whether we can find burnt ground from the change between images. We will build the history of past fires on the same principle, and check its accuracy separately.

## What is known – and what we expect

Fire burns the shrubs above ground. After a fire, gorse and heather grow back from surviving roots and from seeds in the soil, so after a single fire the shrubs should come back within a few years. Three things can prevent this. Livestock eat the young shoots straight after the fire – and grass is left. Fires come more often than the shrubs can grow – and the plants have nothing left to grow back from. Rain washes away the soil while the slope is bare – and there is nothing left to grow in. If the first is stronger, we will see pasture. If the second and third are, there will be more bare ground with every fire.

What others have seen: in a heathland in Galicia the shrubs came back in four years [3]; in the Pyrenees in about fifteen years, and fire did not turn the shrubland into meadow [4], while clearing restored the meadow better than fire [6]. On bare ground the studies disagree: in one park in Galicia there was more of it where fires had been repeated [7], while in other shrublands of north-west Spain the frequency of fires explained soil losses less well than the severity of the fire in the soil [8]. So we write down in advance: we expect the shrubs to come back in four to fifteen years and fire not to leave pasture for long; about bare ground we expect nothing. Any outcome will be a result, including an honest "these data cannot tell".

## How to compare fairly

We cannot look at a slope after a fire and say "it got worse": the slope changes without fire too. In the mountains of northern Spain shrubs are spreading on their own, because there are fewer people and fewer livestock [9]. So we look at each place **before and after the fire**, and beside it at similar land that **did not burn** in the same years. The effect of fire is what changed on the burnt place over and above what changed on the unburnt one. This is how such comparisons are set up in science: "before and after, with a control".

There is another trap. People do not set fires just anywhere, but where it suits them: closer to villages and roads, on particular slopes. Places that have burnt many times may differ from the rest even without fire – in steepness, aspect, elevation. So we compare like with like, and for each place we record its terrain and its distance to a village and a road.

And finally: a hundred points inside one fire are not a hundred independent observations but one fire looked at in detail. So we count how many separate burnt patches we have, not how many points.

## Where

We search inside two municipalities – Allande and Tineo – only on open mountain land (shrubland, heath, meadow, rock) and at the same elevation as our slope. How large an area to take is decided by a rule written down now. We start with a 10 × 10 km square around the 2026 fire and enlarge it until, among places that burnt once, twice, three times or more, each group has at least eight separate burnt patches: with fewer, we cannot tell whether a difference is due to chance. If there are not enough places that burnt three times, we merge them with those that burnt twice. How many such places there really are we will learn when we map the fire history ourselves.

## What we will learn it from

**Aerial photographs are our main ground truth.** Spain photographs itself from the air every few years; over our slope there are photographs from 2006, 2009, 2011, 2014, 2017, 2020 and 2023, Asturias also has older photographs from 1956–57, 1968–70 and 2003, and the 2026 photograph is awaiting release. The detail is 25–50 cm: in such photographs shrubs, grass and bare ground can be told apart by eye. From them we will learn what grew at each place in each year of survey.

**Satellites – to see every year and the whole area.** The aircraft comes once every three years, the satellite every few days. The satellite sees less detail (10–30 m), but it sees light invisible to the eye, and in that light burnt ground, grass and shrubs differ most. For the 2026 fire we take the European Sentinel-2 satellites: they have the most detailed free imagery. For the fire history since 2000 we take the American Landsat satellites. Sentinel-2 has only been flying since 2015, while Landsat has imaged continuously since 1972. But since 2000 the Landsat satellites have carried four different instruments, and their bands differ a little. So we do not take single images but ready-made bi-monthly mosaics, in which the images of all the instruments are brought to one scale, and we check the accuracy of the history separately for different years.

**An airborne laser – to check ourselves.** Spain has also measured its surface with a laser: an instrument on an aircraft measures the height of the ground and of everything that grows on it [10]. Grass, shrubs and bare ground differ in height. This is a way to check our labelling of the aerial photographs not by eye but with an instrument.

**Ready-made fire databases – for checking only.** There is the European database of fire outlines, EFFIS; the Spanish fire statistics, in which a report with the date and cause is filled in for every fire (EGIF); and a satellite that detects the heat of active fire (VIIRS). We cannot build the history on them: EFFIS has seen things differently in different years – since 2018 it has also searched for fires in more detailed images and has started to find small ones [11] – and EGIF has no outlines. But checking our history against them is very useful: if we have missed a fire or found an extra one, it will show.

**Terrain, maps, weather.** An elevation model with a 2 m grid will give the steepness of the slope and its aspect. The official forest map will show where the open mountain land is. Municipal boundaries, villages and roads, livestock and weather data come from open official sources.

All of this is free, and we download everything ourselves as the work goes on. We will ask the administration of Asturias for data on authorised burns and fire investigations, but the project does not depend on them.

## The route

The work will go like this.

**First we learn to find a burn scar.** We take a satellite image from before the 2026 fire and one from after it. For each point we calculate a number that shows how the surface has changed; such a number is called an index. Where the change is above a threshold, it has burnt. We will calculate two versions of such an index, the second of which depends less on how much vegetation the place had before the fire [12], and keep the one that proves more accurate. We will check the accuracy at random places on independent images, using the method accepted in the profession [13]. We label those places before we calculate the index, so that the answer cannot be fitted to the map.

**Then we use the same skill to build the fire history.** We go through the Landsat images from 2000 onwards and look for places where the vegetation disappeared. We compare summer with summer: the same season of two consecutive years. Between winter and spring the slope changes without any fire; from one summer to the next it is almost the same, and the loss of vegetation shows against a quiet background. The fires of 2026 we find in Sentinel-2 images, in the same way that we checked on the map of the fire. We tune the rule for "what counts as a fire" on fires we already know, and only then apply it to all the years. Very small fires, under 5 ha, we do not map: the smaller the patch, the easier it is to take a chance change in the image for a fire, and extra fires would spoil the whole comparison. Pasture burns can be even smaller – we will name this as a limit. We look at each burn scar we find by eye and check it against the ready-made databases. Then we check the accuracy of the whole history in the same way as the 2026 map: at random places, separately for different years. In Asturias fires burn in late winter and spring, when there is most cloud over the mountains, so we count in advance how many clear images there are in each season of each year. The weak point is known in advance: in 2012 only one Landsat satellite was working, and its images have stripes of missing data [14]; we will check whether these images are enough for us.

**Then we choose places and look at them through the years.** We lay out random 30 × 30 m plots over the study area – the same size as a Landsat pixel, so that the photograph and the satellite describe nearly the same piece of land. The ready-made Landsat mosaics lie on their own grid, with cells of about 20 × 28 m, so the rule for carrying their values to a plot is fixed in advance. On each plot we place nine points, in a three-by-three grid, always the same ones. On each aerial photograph we write down what lies under each point: shrub, grass, bare ground, rock or tree. The share of shrub on a plot is the number of points with shrub out of nine. So as not to see what we want to see, we label blind: while labelling we see neither the fire history nor the class of the plot, and the years come in random order. A fresh burn is of course visible in the image, so we draw conclusions only by comparing with unburnt places. The list of plots is fixed before labelling begins.

**We check our labelling.** One person does the labelling, so we check it in two ways: we label some plots again a week later without looking at the first attempt, and we compare the labelling with the ready-made map of vegetation height that Spain built from the laser survey. This way we will learn how far the labelling can be trusted.

**We fill the gaps between flights.** From the Landsat summer mosaics we follow how the vegetation on each plot changed year by year. On steep slopes the image also depends on how the sun lights the slope; we will check this and correct for it if necessary.

**We make one map of the whole area, for 2023.** We teach a program, using our plots, to tell shrubs, grass and bare ground apart in an image. But first we will check whether the satellite can tell grass from shrubs on our slope at all [15]. If it cannot, the map will be simpler, and the answers will rest on the plots.

**And we answer – by rules written down now.** We consider the shrubs to have come back when their share has reached the pre-fire level, with a tolerance of no less than one point in nine (11 percentage points) and no less than the error of our labelling: a difference smaller than the error cannot be told apart from it. We consider the pasture to have stayed if, six years after the fire and later, grass occurs in place of the shrubs noticeably more often than on unburnt land in the same years. Six years is one and a half times longer than the shrubs took to come back in Galicia: grass that holds on that long is no longer the usual start of regrowth. We consider bare ground to have increased if its share grows with the number of fires on similar slopes, with the same time since the last fire. And each time we check whether the difference is due to chance: how this is done we will work out on the spot.

## How we will know the result can be trusted

We accept the map of the 2026 fire if it finds at least 85% of the real burn and if at least 85% of what it calls burnt really burnt. We publish the overall share of correct places too, but we do not judge by it: around the burn there is a lot of unburnt land that any map gets right; if not, we work out why and write about it, adjusting nothing. We check every burn scar in our history against the ready-made databases and explain the discrepancies, and for the history as a whole we publish how many fires it missed and how many extra ones it found. For the labelling we publish how well it agreed with itself and with the laser survey; if some classes get confused, we merge them and say so. For the vegetation map we publish its accuracy. Next to every result for burnt places we show the same for unburnt ones.

## What we will not be able to do

We do not know how much livestock grazed at each place – this is the main limitation of the answer about pasture. Clearing without fire can be confused with a fire; we mark it where we see it in the aerial photographs. Fires before 2000 and fires under 5 ha will remain unknown. The aerial photographs were taken every few years and in different months, and grass looks different in spring and at the end of summer. And most importantly: one study area is a case, not a law for the whole of Asturias. The effect of climate cannot be separated with one study area: for us climate is a condition, not a conclusion.

## What we will have at the end

A checked map of the 2026 fire. The fire history of the study area since 2000: how many times and when each place burnt. The history of vegetation on the plots over twenty years, and a vegetation map of the whole study area. Answers to the three main questions – or an honest "these data cannot tell". A short note in Spanish for the administration of Asturias: what we have learnt and for which decisions it matters. All the data and calculations openly available, so that the work can be repeated on any slope. And a scientific paper, if there is a result.

## In what order we will learn it

The book follows the work. First, what an engineer can already do: find a fire in open sources and lay boundaries and the official vegetation map over it. Then, what a raster is, using an elevation model as a clear example. Then, what a satellite can measure at all: light, reflectance, instruments. Then, images: how to choose suitable ones and make them comparable. Next, the map of the 2026 fire and its check. With a checked method: the fire history, the choice of study area, labelling the aerial photographs, image time series and vegetation maps. And at the end: the answers, their limits and a note for those who make decisions.

## What we changed on 18 December 2026

Before computing the fire history and before labelling the plots, after a test on known fires, we changed five things in the way we work and added one measure. The questions and the comparison with unburnt places stay the same. The tolerance for "the shrubs have come back" is now counted in points: no less than one point in nine. Each change is recorded in the research plan, with its date and reason.

- **We look for past fires by comparing summer with summer.** Before, we planned to compare consecutive two-month periods. The test on fires already known from a ready-made database is recorded in the research plan, with its numbers [1]. Both ways find the burn scar equally well. But with consecutive periods the background changes with the season, and one rule for all years does not work. From one summer to the next the background is quiet, and one rule holds. We will make this comparison ourselves when we reach the fire calendar.
- **The fires of 2026 we find with Sentinel-2**, in the way we checked on the map of the fire. Separate Landsat images for the last two years are not needed.
- **Nine fixed points on a plot** instead of a share estimated by eye. Under a point there is always one answer, and it is the same point on every photograph.
- **Vegetation height comes from a ready-made map** [10] instead of our own calculation from the laser points.
- **One vegetation map**, for 2023, not one per year.
- **We added the measure "grass after the first, second and third fire"**: whether a repeated fire gives less grass, or grass for a shorter time, than the first one. It is exploratory: it does not change the rule for the answer about pasture.

## Sources

1. Project repository: the research plan (`research/analysis-plan.md`, version 2.1 of 7 December 2026, registered in OSF: https://doi.org/10.17605/OSF.IO/7MDUA) and decisions (`research/decisions.md`). <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/tree/main/research>
2. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data for 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
3. Fernández C., Vega J. A. 2016. Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems* 25(3): eSC12. https://doi.org/10.5424/fs/2016253-09119
4. Mora J. L., Badía-Villas D., Gómez D. 2022. Fire does not transform shrublands of *Echinospartum horridum* (Vahl) Rothm. into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management* 315: 115125. https://doi.org/10.1016/j.jenvman.2022.115125
5. Huerta S., Marcos E., Fernández-García V., Calvo L. 2022. Resilience of Mediterranean communities to fire depends on burn severity and type of ecosystem. *Fire Ecology* 18: 28. https://doi.org/10.1186/s42408-022-00156-1
6. Alados C. L. et al. 2019. Clearing vs. burning for restoring Pyrenean grasslands after shrub encroachment. *Cuadernos de Investigación Geográfica* 45(2): 441–468. https://doi.org/10.18172/cig.3589
7. García-Redondo C., Díaz-Raviña M., Regos A. 2024. Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science* 14: 13103. https://doi.org/10.3389/sjss.2024.13103
8. Fernández C. 2023. Soil fire severity is more relevant than fire frequency in explaining soil, carbon and nitrogen losses and vegetation recovery after wildfire in NW Spain. *Journal of Environmental Management* 327: 116876.
9. González Díaz J. A. et al. 2019. Dynamics of rural landscapes in marginal areas of northern Spain: past, present, and future. *Land Degradation & Development* 30(2): 141–150.
10. Instituto Geográfico Nacional. PNOA-LiDAR. <https://pnoa.ign.es/>
11. EFFIS. Data and services: how the burnt areas database is compiled. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
12. Parks S. A., Dillon G. K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827
13. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Open manuscript: <https://nottingham-repository.worktribe.com/output/728216>
14. U.S. Geological Survey. Landsat missions. <https://www.usgs.gov/landsat-missions>
15. Bayle A. et al. 2019. Improved mapping of mountain shrublands using the Sentinel-2 red-edge band. *Remote Sensing* 11: 2807. https://doi.org/10.3390/rs11232807
