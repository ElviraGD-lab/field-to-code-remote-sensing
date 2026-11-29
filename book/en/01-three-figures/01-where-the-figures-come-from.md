---
title: "1.1. Where the figures come from"
---

## Where we left off

The Bustantigo fire has two published burnt areas: 700 ha from EFFIS and 681 ha in the edu.forestry.es catalogue. Neither comes with an uncertainty.

## What we want to know

**The main idea of this lesson: a burnt area measured by satellite is a measurement made with an instrument that has a step. Two figures that differ by one step can't be told apart.** It's like two measurements of the same line with a tape marked in centimetres: if they differ by a centimetre, we don't know which is more accurate.

**The question:** is the difference between 700 and 681 ha a lot or a little for an instrument like this?

**Our hypothesis before the calculation:** 19 ha is roughly how much the area changes if we shift the edge of the burn scar by one step of the instrument.

**How we'll know we were wrong:** if shifting the edge by one step changes the area by less than half of that difference, that is, by less than 9.5 ha. Then the 19 ha is a real discrepancy, and it needs explaining.

**The plan, in three steps:**

1. We work out exactly what the satellite measures and what its step is.
2. We open the sources of both figures themselves.
3. We work out how much the area changes when the edge shifts by one step.

## Starting data

| Quantity | Symbol | Value | Source |
|---|---|---|---|
| Area according to EFFIS | A | 700 ha | EFFIS record 294223, field `area_ha`[^1] |
| Area according to the catalogue | — | 681 ha | edu.forestry.es, Allande fire record[^2] |
| Instrument step in the bands used to find burn scars | d | 20 m | Copernicus SentiWiki[^3] |
| Square metres in a hectare | — | 10,000 | 100 m × 100 m |

## Step 1: What the satellite measures

**Remote sensing is measuring without touching.** We don't walk the slope with a tape measure: we measure it from a distance, from a plane, a drone or a satellite.

The closest thing we know is aerial photography. But the Sentinel-2 satellite differs from it in three ways:

1. **It measures rather than photographs.** Each point of the image holds a number: the share of sunlight the surface reflected.
2. **It sees more than the eye.** The eye tells three colours apart. Sentinel-2 measures light in 13 narrow parts of the spectrum, called bands. Some of these bands are invisible to the eye: they're infrared light.[^3]
3. **It emits nothing itself.** The instrument only receives sunlight reflected by the ground. An instrument like this is called passive.[^3] So it depends on the sun: where there's little light, the measurement is worse.

The image is divided into cells, called pixels. Each pixel holds one number. Sentinel-2 has four bands with a 10 m pixel, six with a 20 m pixel and three with a 60 m pixel.[^3] The infrared bands used to find burn scars have a 20 m pixel.

**That's the step of our instrument: d = 20 m. The edge of a burn scar can't be drawn more precisely than one pixel.**

## Step 2: Opening the sources

**The figure 700.** EFFIS stores each burn scar as a numbered record. We open the record for our fire in the browser:

`https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/`

The page is text made of 'name: value' pairs. Almost the whole page is taken up by a long list of the outline's coordinates. The fields we need come at the very end, after it. We scroll down the page, or press `Ctrl+F` (`Cmd+F` on a Mac) and search for each in turn:

- `commune`: the municipality, Allande;
- `firedate`: the start of the fire, 2026-04-06T01:30;
- `area_ha`: the area in hectares, 700;
- `broadlea`: the share of broadleaf forest, 1.13%;
- `othernatlc`: the share of other natural vegetation, 98.87%;
- `lastupdate`: when the record was updated, 2026-04-09.

```{figure} ../../images/ch01-effis-record-294223.jpg
:label: en-fig-ch01-effis-record
:alt: EFFIS record 294223: the fields at the end of the page. Source: EFFIS.
:width: 70%

EFFIS record 294223: the fields at the end of the page. Source: EFFIS.
```

How EFFIS gets its outline: software marks the areas that have changed on the images by itself, then a person checks and corrects the result. It uses Sentinel-2 images with a 20 m pixel for this.[^4]

**The figure 681.** We open `https://edu.forestry.es/p/gif2026.html` and search the page for `Allande`. The fire record says:

- place: Allande–Tineo, Asturias;
- start: 06/04/2026;
- area: 681 ha;
- source: the outline was drawn on a Sentinel-2 image of 08/04/2026.

Under the record there are three maps showing the outline. They show that the author cut the unburnt islands out of the burn scar: they're outlined separately and aren't included in the area. At the top of the page there's a general warning: the boundaries may be out by hundreds of metres.[^2]

**A third figure: 786.** The project's early notes had one more figure: '786 ha according to EFFIS'. It isn't in record 294223. We checked where it could have come from.

EFFIS has a second burn scar in Allande with the same start, 6 April at 01:30. We open its record:

`https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294226/`

In it, `area_ha` is 86. Adding them up: 700 + 86 = 786.

But this is a different place. At the start of each record there's a `centroid` field: the centre of the burn scar, longitude first, then latitude. The centre of the second burn scar is at latitude 43.2112°. Ours is at 43.3468°. The difference: 43.3468 − 43.2112 = 0.1356°. One degree of latitude is about 111 km, so 0.1356 × 111 ≈ 15 km.

**The figure 786 is most likely the sum of two different burn scars in the same municipality, 15 km apart. The burnt area of our fire according to EFFIS is 700 ha.**

## Step 3: What shifting the edge by one pixel does

We don't have the length of the real outline yet. But we can work out the shortest outline possible for an area like this. Of all shapes with the same area, a circle has the shortest boundary. A real burn scar has a winding boundary, and it's longer.

**Formula 1. The radius of a circle with area A:**

r = √(A / π)

- r is the radius of the circle, m;
- A is the area, m²;
- π ≈ 3.1416.

We convert the area into square metres: 700 ha × 10,000 = 7,000,000 m².

r = √(7,000,000 / 3.1416) = √2,228,164 ≈ 1,493 m

**Formula 2. The circumference:**

L = 2 × π × r

- L is the length of the boundary, m.

L = 2 × 3.1416 × 1,493 ≈ 9,381 m

**Formula 3. The area of a strip one pixel wide along the boundary:**

ΔA = L × d

- ΔA is how much the area changes, m²;
- d is the width of the strip, one pixel: 20 m.

ΔA = 9,381 × 20 = 187,620 m² = 18.8 ha

**Checking a second way.** We work out the area of a circle with a radius 20 m larger and subtract the original:

π × 1,513² − π × 1,493² = 3.1416 × (2,289,169 − 2,229,049) = 3.1416 × 60,120 ≈ 188,873 m² = 18.9 ha

The two methods give 18.8 and 18.9 ha. They agree.

## What we found

**The hypothesis held up.** Shifting the edge by one pixel changes the area by at least 18.8 ha. The difference between the two sources is 19 ha. It's the same amount.

And 18.8 ha is a lower bound: it was worked out for a circle. The real boundary is longer, and a one-pixel shift will give more.

**So from these two figures we can't say which is more accurate. They agree to within one step of the instrument.**

There are other reasons for the difference besides the step:

- different images and dates;
- a different method: an outline drawn by hand, or software checked by a person;
- a different idea of what 'burned' means: the catalogue cuts the unburnt islands out of the outline, while the record doesn't show what EFFIS does with them.

**So our job isn't to choose one of the two figures but to get our own: with an uncertainty and an explanation of how we got it.**

## If something goes wrong

1. **The EFFIS record page is one solid block of text with no line breaks.** Some browsers show data this way. The `Ctrl+F` search works on it all the same.
2. **The fields we need aren't visible on the record page.** They're at the very end: almost the whole page is taken up by the `shape` field with the outline's coordinates.

:::{tip} Did you know?
Of all shapes with the same area, a circle has the shortest boundary. That's why a calculation for a circle always gives a lower bound: the real outline of a burn scar can't be shorter.
:::

:::{admonition} Your data
- We look up our own burn scar in EFFIS by its record number; in the address, we change only the number at the end.
- In Formula 1, we put in the area of our own burn scar in square metres.
- If one municipality has several burn scars with the same date, we compare the `centroid` field: it may be a different place.
:::

## Summary

**New terms**

- **Remote sensing**: measuring the surface without touching it, from a plane, a drone or a satellite. Example: the area of a burn scar from a Sentinel-2 image.
- **Band**: a narrow part of the spectrum in which the instrument takes a separate measurement. Example: Sentinel-2 has 13 of them.
- **Pixel**: a cell of the image holding one measured number. Example: 20 × 20 m in the bands used to find burn scars.
- **Passive instrument**: an instrument that receives reflected sunlight and emits nothing itself.

**Key points**

- A satellite is a measuring instrument, and it has a step: 20 m.
- Shifting the edge of a burn scar by one pixel changes the area by at least 18.8 ha.
- 700 and 681 ha differ by 19 ha, that is, by one step of the instrument. These figures can't tell us which is more accurate.
- We check a figure against the source's own record: 786 ha turned out to be the sum of two different burn scars.

## Questions for an engineer

1. **Why does the calculation for a circle give a lower bound in particular?**

:::{dropdown} Answer
For a given area, a circle has the shortest boundary. The real outline is longer, so a strip one pixel wide along it covers more than 18.8 ha.
:::

2. **Two sources give 700 and 681 ha. Can we say which one got it wrong?**

:::{dropdown} Answer
No. The 19 ha difference equals what a one-pixel shift of the edge gives. Without an uncertainty for both estimates, there's no way to tell.
:::

3. **How did we work out that 786 ha isn't the area of our fire?**

:::{dropdown} Answer
We opened the EFFIS records. The record for our burn scar says 700 ha. The second burn scar, of 86 ha, lies 15 km to the south: its centre is at latitude 43.2112°, not 43.3468°.
:::

## Exercises

1. **Understand:** what follows for our work from the fact that Sentinel-2 is a passive instrument?

2. **Fix it:** 'The edge of the burn scar was shifted by one pixel, so the area changed by 20 m².' What's wrong?

3. **Recall:** what share of the burn scars in Asturias in January–October 2026 fell in February, March and April, and how did we work it out?

The answers are on the [Solutions](../solutions.md) page.

## The open question

We've sorted out the figures, but we haven't yet seen the fire itself. What does a burn scar look like on an image, and is it as easy to see in ordinary colours as in the infrared bands?

## Notes and sources

[^1]: EFFIS, burnt areas data service (burnt areas API), records 294223 and 294226. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/> (accessed 29 November 2026)
[^2]: edu.forestry.es, 'Grandes Incendios Forestales 2026 en España'. <https://edu.forestry.es/p/gif2026.html> (accessed 29 November 2026)
[^3]: Copernicus SentiWiki, 'Sentinel-2 Mission'. <https://sentiwiki.copernicus.eu/web/s2-mission> (accessed 29 November 2026)
[^4]: EFFIS, 'Rapid Damage Assessment'. <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> (accessed 29 November 2026)
