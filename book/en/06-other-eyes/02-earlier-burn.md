---
title: "6.2 Not everything blue is our fire"
---

## Where we left off

We gave the 3 and 10 April images the same stretch. The unburnt ground became the same colour on both dates, and the 10 April burn scar turned blue. But a dark blue patch remained east of the burn scar, and it's already visible on 3 April, three days before the fire.

## What we want to know

**The main idea of this lesson: a burn scar is what changed between the 'before' and 'after' images, not what's blue on one image.** It's like footprints in snow: a fresh footprint differs from yesterday's not in its shape, but in the fact that yesterday it wasn't there.

**The question:** is the patch to the east part of our fire, or something else? And does it get in the way of our analysis?

**Our hypothesis before we start:**

1. The patch is an older burn scar, not our fire. Its reflectance hardly changed between 3 and 10 April.
2. The patch lies outside our frame, that is, outside the area we're analysing.

**How we'll know we were wrong:**

- **Hypothesis 1 is wrong** if the B8A reflectance in the patch changed by more than 10% between 3 and 10 April.

  Where the 10% comes from. We've already measured the change in B8A at an unburnt point: +7.7%. In the middle of the burn scar it was −24%. So a 10% threshold sits above what happens on unburnt ground and below what a fire produces.
- **Hypothesis 2 is wrong** if the patch's coordinates fall inside the frame.

**The plan, in three steps:**

1. We find the edges of the frame in degrees.
2. We put a pin in the middle of the patch and read its coordinates: is it inside the frame?
3. We compare the reflectance in the patch on the two dates: has it changed?

## Starting data

| Quantity | Value | Source |
|---|---|---|
| EFFIS burn scar outline, longitude | from −6.6930 to −6.6566 | EFFIS record 294223, field `bbox` |
| EFFIS burn scar outline, latitude | from 43.3285 to 43.3642 | same |
| Frame margin round the outline | 1 km | our rules for choosing images: frame = burn scar outline plus 1 km on each side |
| 1° of longitude at our latitude | 80.9 km | already calculated: 111.32 km × cos(43.35°) |
| 1° of latitude | 111.32 km | on a spherical Earth, a degree of latitude is the same everywhere |
| Pin 1 (middle of the burn scar) | Lat 43.3468, Lon −6.6746; X 8847.3, Y 9806.6 | Pin Manager |
| Pin 2 (outside the burn scar) | Lat 43.3468, Lon −6.7000; X 8641.4, Y 9812.3 | Pin Manager |
| Pin 1, B8A | 3 April 0.1773; 10 April 0.1344 (−24%) | Pin Manager |
| Pin 2, B8A | 3 April 0.2175; 10 April 0.2343 (+7.7%) | Pin Manager |
| Pixel size in the X and Y columns | 10 m | SNAP counts pixels on the product's finest grid, 10 m |

## Step 1: The edges of the frame in degrees

The frame is the burn scar outline pushed out by 1 km in every direction. The EFFIS outline is given in degrees, so we need to convert the 1 km into degrees too.

**In longitude (west–east):** 1 km = 1 / 80.9 ≈ 0.0124°.

- west: −6.6930 − 0.0124 = **−6.7054**;
- east: −6.6566 + 0.0124 = **−6.6442**.

**In latitude (south–north):** 1 km = 1 / 111.32 ≈ 0.0090°.

- south: 43.3285 − 0.0090 = **43.3195**;
- north: 43.3642 + 0.0090 = **43.3732**.

The frame: longitude from −6.7054 to −6.6442, latitude from 43.3195 to 43.3732.

**Let's check it a second way**, through pixels. In the X and Y columns, Pin Manager counts 10 m pixels. Between Pin 1 and Pin 2:

- along X: 8847.3 − 8641.4 = 205.9 pixels;
- 205.9 × 10 m = 2059 m ≈ **2.06 km**.

From the degrees we got 0.0254° × 80.9 ≈ 2.05 km. The two methods agree to within 10 m, that is, within one pixel. So 80.9 km per degree of longitude is the right figure, and we can trust the edges of the frame.

## Step 2: A pin in the middle of the patch

1. We click on the 10 April image window.
2. On the toolbar, we choose the **Pin placing tool** (the pin icon).
3. We click in the middle of the dark blue patch east of the burn scar. **Pin 3** appears.
4. In Pin Manager, we write down Pin 3's **X**, **Y**, **Lon** and **Lat**.
5. We copy the pin onto the 3 April image: we select Pin 3 in Pin Manager and click the **Transfer the selected pins to other products** button. In the list, we tick the 3 April product.

We compare the pin's Lon with the eastern edge of the frame, −6.6442:

- if Lon is **greater** than −6.6442 (closer to zero), the pin is east of the frame, **outside the frame**;
- if Lon is between −6.7054 and −6.6442 and Lat is between 43.3195 and 43.3732, it's **inside the frame**.

We work out the distance from the edge as before:

**distance (km) = (Lon of the pin − Lon of the edge) × 80.9**

And we check it a second way, through pixels: the distance along X from Pin 1 to the new pin, multiplied by 10 m, should match (Lon of the pin − (−6.6746)) × 80.9.

## Step 3: Did the patch change between the dates?

1. In the Pin Manager filter, we keep `B8A`, `B11` and `B12`.
2. We click on the 3 April window and write down Pin 3's three numbers.
3. We click on the 10 April window and write down Pin 3's three numbers.
4. We work out the change in each band, as for Pin 1 and Pin 2:

**change (%) = (10 April value − 3 April value) / 3 April value × 100**

We look at B8A: if the change is less than 10% either way, the patch hasn't changed; if it's more, it has.

## What we found

**Hypothesis 2 held up; hypothesis 1 only half did.** The patch really isn't our fire, and it lies outside the frame. But it hasn't stood still: in a week its reflectance rose sharply.

### Where the patch is

Pin Manager showed Pin 3 at X 9389.0, Y 9733.0, Lon −6.607562, Lat 43.352047.

- **The latitude**, 43.3520, lies between 43.3195 and 43.3732: in latitude, the patch is level with the frame.
- **The longitude**, −6.6076, is greater than −6.6442, that is, closer to zero. **The patch is east of the frame.**

How far east:

- from the eastern edge of the EFFIS burn scar: −6.607562 − (−6.6566) = 0.049038°; 0.049038 × 80.9 ≈ **3.97 km**;
- from the eastern edge of the frame: −6.607562 − (−6.6442) = 0.036638°; 0.036638 × 80.9 ≈ **2.96 km**.

**Checking a second way.** From Pin 1 to Pin 3:

- from the degrees: −6.607562 − (−6.6746) = 0.067038°; 0.067038 × 80.9 ≈ 5.423 km;
- from the pixels: 9389.0 − 8847.3 = 541.7 pixels; 541.7 × 10 m = 5417 m ≈ 5.417 km.

The difference is 6 m, less than one pixel. **The patch lies almost 3 km beyond the eastern edge of the frame and doesn't enter our analysis.**

```{figure} ../../images/ch06-snap-pin3-2026-04-03.jpg
:label: en-fig-ch06-snap-pin3-2026-04-03
:alt: Pin 3 in the middle of the patch to the east, with the common stretch: 3 April on the left, 10 April on the right. Below, Pin Manager with the 3 April values: B8A = 0.0201.
:width: 100%

**Pin 3** in the middle of the patch to the east, with the common stretch: 3 April on the left, 10 April on the right. Below, **Pin Manager** with the 3 April values: B8A = 0.0201. Contains modified Copernicus Sentinel data (2026).
```

### How the patch changed

| Pin 3 | B8A | B11 | B12 |
|---|---|---|---|
| 3 April | 0.0201 | 0.072 | 0.0961 |
| 10 April | 0.0822 | 0.1396 | 0.1527 |

```{figure} ../../images/ch06-snap-pin3-2026-04-10.jpg
:label: en-fig-ch06-snap-pin3-2026-04-10
:alt: The same with the 10 April window active: Pin 3's B8A = 0.0822. The patch has become lighter in a week.
:width: 100%

The same with the 10 April window active: Pin 3's B8A = 0.0822. The patch has become lighter in a week. Contains modified Copernicus Sentinel data (2026).
```

We work out the change with the formula from Step 3:

- **B8A:** 0.0822 − 0.0201 = 0.0621. 0.0621 / 0.0201 ≈ 3.09 → **+309%**. The reflectance rose about fourfold.
- **B11:** 0.1396 − 0.072 = 0.0676. 0.0676 / 0.072 ≈ 0.939 → **+94%**.
- **B12:** 0.1527 − 0.0961 = 0.0566. 0.0566 / 0.0961 ≈ 0.589 → **+59%**.

B8A changed by +309%, and the threshold was 10%. **The part of hypothesis 1 that says 'the reflectance hardly changed' is wrong.**

### Could it be the weather and the sun?

The first thought is that it wasn't the ground that changed but the conditions of the acquisition: different weather, a different sun. Let's check that with our control point. Pin 2 is on unburnt ground in the same images, with the same sun and the same atmosphere. Its B8A changed by only +7.7%. If the weather and the sun explained everything, the patch would have changed by roughly the same amount. Instead, it changed 309 / 7.7 ≈ 40 times more. **So the ground in the patch itself has changed.**

### What the patch is

Let's look at which way the reflectance moved. Here the direction matters:

- **Our fire (Pin 1):** B8A **fell** by 24%. That's what a fire looks like: the plants that reflected near-infrared light have burned.
- **The patch (Pin 3):** B8A **rose** fourfold. That's the opposite direction: not 'it burned', but 'it got lighter after burning'.

And one more comparison. On 3 April, B8A in the patch was 0.0201, while at the unburnt Pin 2 it was 0.2175. 0.0201 / 0.2175 ≈ 0.09: the patch reflected less than a tenth of what a living slope reflects. That's what an almost black surface looks like: fresh charcoal. On 10 April, B8A in the patch is 0.0822, which is 0.0822 / 0.2343 ≈ 0.35 of Pin 2. Still three times darker than a living slope, so still a burn scar, but no longer so black.

The conclusion: **the patch is a separate fire that burned shortly before 3 April 2026.** On 3 April it was covered in fresh black charcoal. Over the following week, the burn scar became noticeably lighter. Exactly why, whether the charcoal was washed away by rain, blown away by wind, or ash or bare soil showed through, we can't tell from two images. We don't know the exact date of this fire either: for that we'd need images from before 3 April.

### What this means for our project

1. **The patch doesn't get in the way of our analysis:** it's almost 3 km outside the frame.
2. **The main idea becomes more precise.** A burn scar is a change between 'before' and 'after', **and a change in a particular direction:** the near-infrared band falls. A rise isn't a fire; it's what happens to a burn scar afterwards.
3. **The trace of a fresh burn scar changes very quickly.** In a single week, B8A in the patch rose fourfold. This bears directly on our second question: how quickly the satellite stops seeing a fire. It turns out the fastest changes may come in the first days after a fire. That's why it matters so much that our 'after' image was taken only four days after the fire.

## If something goes wrong

1. **The pin appeared on only one image.** Pins belong to the product, not to the screen. We have to copy the pin with the **Transfer the selected pins to other products** button in Pin Manager.
2. **Lon looks 'smaller' even though the point is further east.** For negative numbers, closer to zero means greater: −6.6076 is greater than −6.6442. In west longitude, the further east, the closer to zero.
3. **The X column shows a number with an ellipsis.** The column is too narrow. We widen it by dragging the edge of its header with the mouse.

:::{tip} Did you know?
On 3 April, B8A in the patch was 0.02. That's almost the same as water, which absorbs near-infrared light almost completely. But water is dark in SWIR too, whereas the patch had a B12 of 0.096. That's how a satellite tells fresh charcoal from water: charcoal is dark in the near-infrared and noticeably lighter in SWIR.
:::

:::{admonition} Your data
- We work out the frame for our own fire in the same way: the edges of the outline plus a margin converted into degrees. For longitude, 111.32 × cos(latitude) km per degree; for latitude, 111.32 km per degree.
- We check any 'suspicious' patch nearby with three questions: is it inside the frame? Was it on the 'before' image? Which way did the near-infrared band change?
- We always put a control point on unburnt ground: only that shows how much change the weather and the sun produce.
:::

## Summary

**New terms**

- **Frame**: the area of analysis, the burn scar outline plus a margin on each side. Example: longitude from −6.7054 to −6.6442, latitude from 43.3195 to 43.3732.
- **Control point**: a point on ground that certainly didn't change; it shows how much change the acquisition conditions produce. Example: Pin 2, B8A +7.7% in a week.
- **Direction of change**: which way the reflectance changed between the dates. Example: a fire, B8A falls (Pin 1, −24%); an older burn scar getting lighter, B8A rises (Pin 3, +309%).

**Key points**

- Something blue on one image isn't necessarily our fire. Our fire is what changed between 'before' and 'after'.
- What matters isn't only the size of the change but also its direction: in a fire, the near-infrared band falls.
- We check for changes caused by the weather and the sun with a control point.
- A fresh burn scar can change a lot in the very first week.

## Questions for an engineer

1. To check 'weather or ground', why did we use Pin 2 rather than just comparing the two images by eye?

:::{dropdown} Answer
By eye we see the stretch, not the reflectance. Pin 2 gives a number: how much unburnt ground changes under the same acquisition conditions. Only with that can we say that +309% isn't the weather.
:::

2. The patch is outside the frame. Why did we bother with it at all?

:::{dropdown} Answer
So as not to include someone else's burn scar in our outline, and to test the method on a site where the answer is different. Along the way, we saw how quickly a fresh burn scar changes, and that bears on our second question.
:::

3. Could the patch have burned between 3 and 10 April, together with our fire?

:::{dropdown} Answer
No. On 3 April it was already dark, with B8A at 0.02. And between the dates, B8A didn't fall; it rose.
:::

## Exercises

1. **Understand:** why can't we tell from a single image whether a burn scar is fresh?
2. **Fix it:** 'The patch is blue on the image after the fire, so it burned on 6 April.' What's wrong?
3. **Recall:** a pixel in the band B12 file holds 2263. What reflectance is that, and why?

The answers are on the [Solutions](../solutions.md) page.

## The open question

We know that the other patch lies outside the frame and won't enter the analysis. Now we need to draw the boundary of what burned on 6 April specifically, and compare its area with the 681 ha and 700 ha from the official sources. We'll use this quick outline to plan the points for our field visit.

---

## Notes and sources

- Sentinel-2 L2A images of 3 and 10 April 2026, tile T29TPJ, orbit R037 (Copernicus Data Space Ecosystem), opened in SNAP 14.
- EFFIS burn scar outline, record 294223: bounds (bbox) longitude −6.6930…−6.6566, latitude 43.3285…43.3642. https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/ (accessed 21 November 2026)
- The project's rules for choosing images (frame = burn scar outline plus 1 km): `research/image-selection-criteria.md` in the book's repository.
