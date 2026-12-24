# From Field to Code: Remote Sensing from Scratch

**Del campo al código: teledetección desde cero**

Learn remote sensing the way an engineer works: start with a real question about real fires, make a plan, choose the data and the method, check every result, and finish with an answer you can defend.

Book 2 of the *From Field to Code* series. Written in Spanish and English, with a Russian edition.

**Read the book:** https://elviragd-lab.github.io/field-to-code-remote-sensing/

**The series:** https://elviragd-lab.github.io

> Status: work in progress (started November 2026). Lessons are published as the project moves forward.

## The question

On 6 April 2026 a wildfire burned the hills near Bustantigo, between Allande and Tineo (Asturias, Spain). It was not the first fire on this slope: the EFFIS database already shows fires there in 2017 and 2022–2023, and the book takes the fire history since 1985 from a published burnt-area dataset built from Landsat (ESFire30). In Asturias most of the burnt area comes from fires set on purpose, many of them to renew pasture, and repeated spring fires on steep slopes are blamed for soil loss. So the book asks: **what do repeated fires do to a mountain slope — does the shrub come back, does pasture stay, or does bare ground open up, and how many years does it take?**

We map the 2026 burn and check how far the map can be trusted, take the fire history of the area since 1985 (ESFire30 up to 2025, our own map for 2026), and measure the vegetation of every place instead of estimating it by eye: height from three national airborne laser surveys (2012, 2020–21, 2024–26) for shrub, and PlanetScope images in spring and late summer for green grass and bare ground. Places that burned are compared with land of the same aspect and slope that did not burn. Aerial photographs from 1956–57 to 2023 make a chronicle of the slope. No previous knowledge of remote sensing, physics or programming is needed: everything is explained when it is first used.

## The series

*From Field to Code* is a series of open books for engineers and field specialists who want to work with spatial data the way the industry does today. Each book follows one real project from the question to a published result.

This is book 2. All books of the series are listed at https://elviragd-lab.github.io.

## Research

The problem, the questions, the data, the methods and the pass criteria are written down before any computation; any later change is listed with its date and reason. The plan was registered on the Open Science Framework on 7 December 2026, before the fire history was built: https://doi.org/10.17605/OSF.IO/7MDUA. Version 3.0 of the plan (24 December 2026) replaces plot labelling by measurement and is registered again before the fire history is counted per place. Everything is in [`research/`](research/):

- [`analysis-plan.md`](research/analysis-plan.md) — the research plan: problem, questions, study area, data, methods, criteria;
- [`image-selection-criteria.md`](research/image-selection-criteria.md) — rules for choosing the images of the burn map;
- [`validation-protocol.md`](research/validation-protocol.md) — how the burn map of 2026 is checked;
- [`data-register.md`](research/data-register.md) — every input file with its checksum;
- [`decisions.md`](research/decisions.md) — why the project is designed this way;
- [`code/`](research/code/) and [`results/`](research/results/) — scripts and tables of the screening and, as they are computed, of the study results (see the plan, section 11).

## Read and build

The book is written in [MyST Markdown](https://mystmd.org). To build it locally:

```bash
npm install -g mystmd@1.12.0
cd book
myst start
```

## Licence

- Code: Apache License 2.0 (`LICENSE`)
- Text and figures: CC BY 4.0 (`LICENSE-docs`)
- Contains modified Copernicus Sentinel data (2026), processed by the author; burnt areas © European Union, EFFIS (CC BY 4.0). Other data: see the figure captions and [`research/data-register.md`](research/data-register.md).

© 2026 Elvira Gayanova
