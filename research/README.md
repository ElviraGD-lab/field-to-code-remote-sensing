# Research files

Everything needed to check and repeat the research behind the book.

| File | What it is |
|---|---|
| [`analysis-plan.md`](analysis-plan.md) | The research plan: the problem, the questions, the study area, the data, the methods and the criteria, written before the computations. |
| [`decisions.md`](decisions.md) | Why the project is designed the way it is. |
| [`image-selection-criteria.md`](image-selection-criteria.md) | Rules for choosing the images of the burn map, written before the search. |
| [`validation-protocol.md`](validation-protocol.md) | How the burn map of 2026 is checked: what counts as burnt, the sample, the reference data, the labelling. Written before the sample is drawn. |
| [`data-register.md`](data-register.md) | Every input file: name, source, download date, checksum; and the data still to be obtained. |
| [`code/`](code/) | Working scripts of the project, such as the screening of the EFFIS records cited in `decisions.md`. |
| [`results/`](results/) | Tables with the published numbers, one file per result. |

Rules:

1. A criterion, a threshold or a sample is committed before the result it judges.
2. Every number of the study comes from the steps of the book, done in QGIS, SNAP and Copernicus Browser on the files listed in `data-register.md`. The one exception is the exploratory test of 18 December 2026, recorded under *Changes* in `analysis-plan.md`; it decided a simplification of the method and is not a result.
3. Satellite images and other large files are not stored here; the register says how to download them again and how to check that they are the same files.
4. A change of plan is never silent: it is added under *Changes* in the file it changes and in `decisions.md`, with the date and the reason.
