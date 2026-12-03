# From Field to Code: Remote Sensing from Scratch

**Del campo al código: teledetección desde cero**

Learn remote sensing the way an engineer works: start with a real question about real fires, make a plan, choose the data and the method, check every result, and finish with an answer you can defend.

Book 2 of the *From Field to Code* series. Written in Spanish and English.

**Read the book:** https://elviragd-lab.github.io/field-to-code-remote-sensing/

**The series:** https://elviragd-lab.github.io

> Status: work in progress (started November 2026). Lessons are published as the project moves forward.

## The question

On 6 April 2026 a wildfire burned the hills near Bustantigo, between Allande and Tineo (Asturias, Spain). It was not the first fire on this slope: parts of it burned in 2012, 2017 and 2022. In Asturias most of the burnt area comes from fires set on purpose, many of them to renew pasture, and repeated spring fires on steep slopes are blamed for soil loss. So the book asks: **what do repeated fires do to a mountain slope — does the shrub come back, does pasture stay, or does bare ground open up, and how many years does it take?**

We map the 2026 burn and check how far the map can be trusted, then follow every patch of the slope through national aerial photographs (2006–2026) and Sentinel-2 images. No previous knowledge of remote sensing, physics or programming is needed: everything is explained when it is first used.

## The series

*From Field to Code* is a series of open books for engineers and field specialists who want to work with spatial data the way the industry does today. Each book follows one real project from the question to a published result.

This is book 2. All books of the series are listed at https://elviragd-lab.github.io.

## Research

The questions, data, methods and pass criteria were recorded before any computation, and every later change is listed with its date and reason. Everything is in [`research/`](research/):

- [`analysis-plan.md`](research/analysis-plan.md) — questions, methods, criteria;
- [`image-selection-criteria.md`](research/image-selection-criteria.md) — rules for choosing the images;
- [`validation-protocol.md`](research/validation-protocol.md) — how the burnt-area map is checked;
- [`data-register.md`](research/data-register.md) — every input file with its checksum;
- [`decisions.md`](research/decisions.md) — dated log of decisions and findings;
- [`code/`](research/code/) and [`results/`](research/results/) — scripts and tables behind every published number.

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
- Contains modified Copernicus Sentinel data (2026), processed by the author.

© 2026 Elvira Gayanova
