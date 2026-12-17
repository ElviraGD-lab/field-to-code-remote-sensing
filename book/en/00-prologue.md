---
title: "Prologue. The slope that burns again"
---

## One night in April

In the night of 5 to 6 April 2026, a slope caught fire in the mountains of western Asturias, near the village of Bustantigo, between the municipalities of Allande and Tineo. The European Forest Fire Information System, EFFIS, recorded the fire under number 294223: start at 01:30, about 700 hectares [1]. Very little of what burnt was forest: according to the EFFIS record, 99% of the burn is “other natural land” [1]. The official forest map of Spain shows what that land is: shrubland, gorse mixed with heather [9].

![The burn scar near Bustantigo in the Sentinel-2 image of 10 April 2026, SWIR view: burnt ground is dark brown, live vegetation green. The dark patch on the right, near La Cebedal, is another, earlier burn scar. Contains modified Copernicus Sentinel data (2026); place labels © OpenStreetMap contributors.](../images/ch00-prologue-swir-2026-04-10.jpg)

And this was not the first time the slope had burnt. The EFFIS map shows that fire had passed over the same ground in earlier years. How many times, and exactly where, we will find out ourselves: that is part of the work.

## Why the slopes burn

In Asturias, spring fires are not caused by heat. Fire here is mainly the work of people. In 2024 the teams that investigate fires in Asturias looked into 86 cases. According to their data, 79% of these fires were deliberate. The most frequent were agricultural burns that were left to burn unattended (34% of the investigated fires) and burns by shepherds and livestock farmers to bring fresh grass to the slope for their animals (29%) [2]. The plan gives these percentages as shares of the burnt area, but each is a whole number of the 86 cases (1.16% is 1 case in 86), so we read them as shares of fires. The main fire season runs from January to mid-April, when there is little rain and the wind is dry; a second, smaller peak runs from July to October [2].

This is a very old practice: fire and grazing have been shaping the mountains of northern Spain for about a thousand years [3]. In 2017 the law of Asturias stopped requiring burnt slopes to be closed to grazing – the ban remained only for forests with trees [4].

Burning is the subject of a dispute. Some see fire as a cheap and familiar way to keep pasture open, so that the slope does not become overgrown with shrubs. Others see it as the reason why the slopes are growing poorer: after each fire the ground stands bare for a while, and rain washes the soil off the steep slope. Scientists who have studied this in neighbouring mountains have not reached a single answer either [5–7].

## What we want to know

> **What do repeated fires do to a mountain slope in Asturias: do the shrubs come back, does the pasture stay or is bare ground exposed – and over how many years?**

In plain words, three questions:

1. **Do the shrubs come back – and in how many years?** That is the time it takes the slope to grow over again and be ready to burn again.
2. **Does fire give pasture for long?** That is why people burn. We want to check whether grass really does take the place of the shrubs.
3. **Does bare ground increase with each fire?** Bare ground on a steep slope leaves the door open to erosion.

And before them there is a fourth, working question: **how accurately can we find burnt ground in images at all?** Without that, nothing else can be trusted. We will test it on the 2026 fire, and the history of earlier fires we will test separately.

## Why we cannot just go and look

We can climb the slope today and see what grows there today. But we need something else: what grew here before each fire over twenty years, what grew after, and how it changed year by year. We cannot walk into the past. And the slope is large: walking over and describing hundreds of hectares, plus neighbouring slopes for comparison, would take years.

This is where **remote sensing** comes in: measuring the land from a distance, without touching it. For a long time now, our slope has been regularly overflown by:

- **aircraft** that photograph the whole of Spain every few years. In these photographs every bush is visible; they are kept in an archive going back to the 1950s;
- **satellites** that image the same slope every few days. They see more than the eye does: in light that is invisible to us, living leaves, dry grass, burnt ground and bare ground look completely different. This is how a satellite notices a burn scar;
- **aircraft carrying a laser**, which measure the height of the ground and of everything that grows on it.

All of this is an open archive, free for anyone. In effect it is a time machine: we can look at our slope in 2006, 2011 and 2017 and compare.

## Yes, it looks complicated right now

Indices, sensors, classification, sampling, margin of error – right now these words probably mean little to you. They meant little to us too when we started. That is normal.

We will not learn everything at once and in isolation from the task. We are doing **one real project**, and we learn each method when we need it: what it is, why it works, how to do it with our own hands and how to check that the result is right. Each step builds only on what has already been covered. By the end of the book these steps will add up to a complete study – and to the ability to repeat it on any other slope.

## What this will give, and to whom

- **Those responsible for fires and for the mountains of Asturias** – numbers for decisions: how many years after a burn the slope becomes fuel again, whether fire gives pasture, where the slope begins to break down and where it needs protection from erosion.
- **Livestock farmers** – an argument based on facts: what fire gave on this slope and what was left ten years later.
- **Scientists** – a measurement for the mountain heath of Asturias that can be set beside studies from neighbouring regions.
- **Those who are learning** – a complete study from the question to a checked answer, which they can repeat themselves.

## What we do not do

- We do not look for who started the fire. We measure what the fire did to the slope.
- We do not measure soil or grazing: there are no field plots on the slope, and we do not know how much livestock grazed on each patch. This is the main limit of the answer about pasture.
- We do not derive a law for the whole of Asturias from one slope. One slope is one case. But the method can be repeated anywhere.

## How we work

We keep to rules that let any outsider check our work:

- what we will compare, how, and what each result will mean, we write down **before** the calculations, with the date, in the project's open repository;
- every number has a source or a calculation that can be repeated;
- the data are only open and official;
- a result that did not confirm our expectations is published in the same way as one that did;
- the conclusions come from the data, not from what we would like.

All the programs are free, and no programming is needed.

## First, the project specification

Every engineering project starts not with the work but with a specification: what exactly we are doing, for whom, from which data, by which methods, and how we will know that the result is right.

We wrote ours in advance, after studying how others carry out such studies: scientific papers on fires and vegetation recovery, guides to checking satellite maps, descriptions of open data. To be honest, many of the methods in this specification we ourselves know only by name so far – how they work and how they will help answer our question is something we still have to work out. The specification is a route map. We will follow it step by step and learn each method on the spot, when we get to it.

The full specification comes after the page on how to work with this book. You do not have to understand it straight away. It is worth coming back to: with every step you take, more of it will make sense.

## From the author

I love Asturias, and I am against these burns. It seems to me that the climate here has become drier and hotter. Weather station records confirm the heat: the mean temperature in Asturias has risen by about 1.5 °C over the last 50 years; for rainfall they show no clear trend so far [8]. And I know that fire on a steep slope means erosion. But in this book it is not I who draw the conclusions – it is the data. If it turns out that fire gives pasture for a long time, we will say so.

## Sources

1. EFFIS – European Forest Fire Information System. Record of burn scar 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
2. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (data for 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
3. Morales-Molino C. et al. 2022. Millennial land use explains modern high-elevation vegetation in the submediterranean mountains of Southern Europe. *Journal of Biogeography* 49(10): 1779–1792. https://doi.org/10.1111/jbi.14472
4. Tribunal Constitucional, Sentencia 147/2017 on Ley del Principado de Asturias 2/2017. <https://hj.tribunalconstitucional.es/HJ/fr/Resolucion/GetDocumentResolucion/25534> ; it refers to Sentencia 132/2017 of 14 November 2017 on the same law. <https://hj.tribunalconstitucional.es/es/Resolucion/GetDocumentResolucion/25498>
5. Mora J. L., Badía-Villas D., Gómez D. 2022. Fire does not transform shrublands of *Echinospartum horridum* (Vahl) Rothm. into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management* 315: 115125. https://doi.org/10.1016/j.jenvman.2022.115125
6. García-Redondo C., Díaz-Raviña M., Regos A. 2024. Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science* 14: 13103. https://doi.org/10.3389/sjss.2024.13103
7. Fernández C. 2023. Soil fire severity is more relevant than fire frequency in explaining soil, carbon and nitrogen losses and vegetation recovery after wildfire in NW Spain. *Journal of Environmental Management* 327: 116876. https://doi.org/10.1016/j.jenvman.2022.116876
8. González Taboada F. (CSIC), Herrera García S. (IFCA-CSIC); Cátedra de Cambio Climático, Universidad de Oviedo. Article in The Conversation, republished in El Debate on 21 May 2025. <https://www.eldebate.com/sociedad/sociedad-medio-ambiente/20250521/asturias-dirige-hacia-escenario-climatico-precedentes_299375.html>
9. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25), Principado de Asturias: the map polygon under the burn, “Tojares mixtos (incluyendo tojo-brezales, …)”. <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html>
