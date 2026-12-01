# From Field to Code: Remote Sensing from Scratch

**Del campo al código: teledetección desde cero**

Learn remote sensing the way an engineer works: start with a real question about a real wildfire, make a plan, choose the data and the method, check every result, and finish with an answer you can defend.

Book 2 of the *From Field to Code* series. Written in Spanish and English.

**Read the book:** https://elviragd-lab.github.io/field-to-code-remote-sensing/

**The series:** https://elviragd-lab.github.io

> Status: work in progress (started November 2026). Lessons are published as the project moves forward.

## The question

On 6 April 2026 a wildfire burned the hills near Bustantigo, between Allande and Tineo (Asturias, Spain). It was not the first fire on this slope: almost half of the burn had already burned in April 2017, and public records list more fires here since 2005. How much burned this time, how far can the map be trusted, how many years does the heath take to recover, and does ground that burned a few years ago burn differently?

We answer it step by step with Sentinel-2 images and free tools. No previous knowledge of remote sensing, physics or programming is needed: everything is explained when it is first used, including the dead ends.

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
