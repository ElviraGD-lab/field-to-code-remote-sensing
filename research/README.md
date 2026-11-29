# Research files

Everything needed to check and repeat the research behind the book.

| File | What it is |
|---|---|
| [`analysis-plan.md`](analysis-plan.md) | Questions, data, methods and pass criteria, written before the computations. Every later change is dated under *Changes*. |
| [`image-selection-criteria.md`](image-selection-criteria.md) | Rules for choosing the images, written before the search. |
| [`validation-protocol.md`](validation-protocol.md) | How the burnt-area map is checked: what counts as burnt, the sample, the reference data, who labels the points and how. Written before the sample is drawn. |
| [`data-register.md`](data-register.md) | Every input file: product name, source, download date, checksum. |
| [`decisions.md`](decisions.md) | Dated log of decisions and findings, with the reason for each. |
| [`code/`](code/) | Scripts that recompute the published numbers. |
| [`results/`](results/) | Tables with the published numbers, one file per result, each naming the script and the inputs that produced it. |

Rules:

1. A criterion, a threshold or a sample is committed before the result it judges.
2. A number is published only if a file in `results/` holds it and a script in `code/` reproduces it from the files listed in `data-register.md`.
3. Satellite images and other large files are not stored here; the register says how to download them again and how to check that they are the same files.
4. A change of plan is never silent: it goes to *Changes* in the analysis plan and to `decisions.md`, with the date and the reason.
