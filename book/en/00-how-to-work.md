---
title: "How to work with this book"
---

## What the book gives

By the last lesson you will have three things.

**Understanding.** What a satellite image really is: not a picture but a table of measurements of reflected light. What each band measures, where the numbers in the file come from, what the atmosphere does to them and why the same slope looks different in two images. Why burnt ground, grass, shrubs and bare ground look different to the satellite – and where it confuses them.

**Skill.** To find the right image and explain why this one was chosen. To calculate an index, build a map, check it against a reference labelling and state the area together with its margin of error. To check ready-made data from others on your own area. To get vegetation height from a laser survey and tell grass from bare ground in an image. To compare different dates and separate real change from noise.

**A finished study.** A checked map of the 2026 fire near Bustantigo, the fire history of the study area since 1985, where shrub is in every place of the area from two laser surveys, and grass and bare ground from images of three years, the slope chronicle – and the answers to the questions of the prologue: do the shrubs come back, does the pasture stay, is bare ground exposed, and over how many years. All of it can be shown: files, maps, numbers and the path by which they were obtained.

And one more thing that does not show in the table of contents: the habit of working so that the result can be defended. The question first, then the data; the criterion first, then the calculation; every number with its source.

## What the book does not give

- **Programming.** Here everything is done by hand in ready-made programs. This is deliberate: first we need to understand what happens to the image, and only then hand it over to code. The same skills in code will come in one of the next books in the series.
- **The whole of remote sensing.** Radar images, thermal imaging of the surface, hyperspectral imaging, neural networks – these are outside the book; from thermal data we take only ready-made active fire points. We take a solid foundation and what the project needs.
- **A statistics course.** We apply the sample and the confidence interval and explain them just enough to understand every step.
- **A "click here" recipe.** If you need a burn scar map in ten minutes, there are ready-made instructions online. This book is for those who want to understand why the map came out as it did and whether it can be trusted.

## What you need to know beforehand

How to use a computer: folders, files, a browser, installing programs. School mathematics: percentages, fractions, the graph of a function. English at the level of button names.

Experience with maps is useful but not required. We explain physics, terms and programs from scratch at the moment they are needed.

## What you need to have

| What | What for | Price |
|---|---|---|
| A computer with Windows, macOS or Linux | all the work | — |
| About 40 GB of free space | one Sentinel-2 image takes roughly 1 GB, and the burn scar map needs only a few; the laser survey sheets and the PlanetScope images will also take space; this is an estimate, which we will refine when we download them | — |
| QGIS 4.4 or newer | maps, terrain, areas, point sampling, labelling, laser point clouds, indices | free |
| SNAP | processing Sentinel-2 images: one grid, masks, indices | free |
| A browser and a Copernicus Data Space account | to search for, view and download Sentinel-2 images | free |
| A Planet account in the Education and Research programme | PlanetScope images for grass and bare ground | free for university students and researchers, on application from a university e-mail address |
| A spreadsheet program: Excel or LibreOffice Calc | tables, charts, checking sums | LibreOffice Calc is free |

The book was written on a MacBook with an Intel processor. Where a step looks different on Windows or Linux, the lesson says so directly, in a line marked "Windows / Linux".

Nothing needs to be installed yet. Installing the programs, the project folders and the routine for saving work are the first lesson.

## How a lesson is organised

One lesson is one topic, covered in full. A lesson can be read on its own: everything its steps need is explained in the lesson itself, even if it came up before. We repeat on purpose – that is how things are remembered.

Each lesson is a piece of the study, not a manual for a program. So it starts with reasoning, then comes the hands-on work, then the conclusion:

- **Research route** – a short block at the very start: which stage of the study we are at, what is already built and what we build today. The whole way is on the page "The research route".
- **Where we are** – what the project already has and which question we are tackling now.
- **What we will have at the end** – the result: a file, a map, a table or a number.
- **Research** – why the project needs this step, what is already known about it, what ways there are to do it, which one we choose and why, and what could mislead us.
- **How to do it** – detailed instructions, step by step, with nothing skipped. Before a calculation, the data that go into it are written out. After every step comes a check: what the result should be.
- **What we got and what it means** – the result, what it tells us about our question and where its limits are.
- **Three questions** – right after the result, while it is still in front of us: why we did it this way and what would happen otherwise.
- **Why we can trust it** – where the data come from, how we checked the result and what has not been checked yet.
- **Worth knowing** – a story or a fact on the topic.
- **Programmer's tips** – techniques that save time and protect against losing work.
- **New terms** – every word with a simple explanation.
- **Possible mistakes** – what usually goes wrong and how to fix it.
- **Try it on your own data** and **Three exercises** – in the lessons before the method check: where to put in your own fire and your own image, and exercises on the topic of the lesson and on earlier ones, so that nothing is forgotten.
- **Exercise** – from the method check on: a single one, the main skill of the lesson on your own data.
- **What we can do now**, **What we saved**, **Sources**.

The answers to the questions and exercises are hidden under a button. Try on your own first.

The research route is worth coming back to: with every lesson, more of it will make sense.

## How to learn so that it works

**Do it, don't read it.** Open the program and repeat every step. A lesson that was read is forgotten in a week; a lesson that was done stays.

**Compare the numbers.** After every step we give a number or a picture for checking. If you got something different, do not go on; look in "Possible mistakes". A mismatch almost always means one of three things: a different file, a different coordinate reference system, a skipped step.

**Save as in the lesson.** Our file and folder names are not random: ten lessons later you will find the layer you need in a second.

**Then take your own fire.** The best way to check that you have understood is to walk the same path in another place. Every lesson says what to change for that.

**Do not be afraid of mistakes.** Where a step is easy to get wrong, we say so in "Possible mistakes" and show how to notice it. A mistake whose cause you found yourself teaches more than three successful steps.

## What you can take from the repository

The book and all the project materials are openly available: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing>

| Folder | What is in it |
|---|---|
| `research/analysis-plan.md` | the research plan: problem, questions, area, data, methods and criteria, written down before the calculations; changes with date and reason |
| `research/decisions.md` | why the project is set up the way it is |
| `research/data-register.md` | the list of all source files with checksums: with it you can download exactly the same images |
| `research/validation-protocol.md` | how the map is checked |

The images themselves are not in the repository: they are too large. The lessons show how to download them from the original source.

The text and figures of the book can be used under the CC BY 4.0 licence, the code under the Apache 2.0 licence. This means: take them, change them, teach from them – with credit to the author.

## If you find a mistake

Write to us: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/issues/new>

So that we can sort it out quickly, name the lesson and the language, quote the place with the mistake and, if a step does not work, tell us what you did, the full text of the error message, your system and the version of the program. Every correction helps everyone who comes after you.
