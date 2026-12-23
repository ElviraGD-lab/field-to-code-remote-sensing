---
title: "NBR"
site:
  hide_footer_links: true
---

> **Research route.** Stage 5 of 8 – method check. The answer key for the check is ready: the 225 points have final labels, recorded before any index. Today we calculate the first burn index – NBR – on two dates. But first we check whether the images hold anything that should be hidden under a mask: clouds, their shadows, water.

## Where we are

We have a working SNAP product: both dates, 3 and 10 April 2026, on one 20 m grid, in a window of 250 × 300 pixels around the burn scar. The bands are labelled with the date: `B8A_pre`, `B8A_post` and so on.

When we looked at the spectrum of one point before and after the fire, we saw the main thing. In a burnt pixel the near infrared (`B8A`) fell almost fivefold: 0.2367 → 0.0461. The shortwave infrared (`B12`) hardly changed: 0.1192 → 0.1171. And on the unburnt slope `B8A` even rose slightly: 0.2227 → 0.2412.

The eye sees this change at once. But the burn scar map has to put a number in each of the 75,000 pixels of the window, not at three points.

The question of the lesson: **how do we turn the physics of reflectance into one number for each pixel – and what on the images could spoil that number?**

## What we will have at the end

- Two new bands in the pair product: `NBR_pre` and `NBR_post` – the burn index in every pixel of the window, before and after the fire.
- A table of how many pixels the SCL class map put in each class on each date, and a decision on what to mask.
- An entry in the project log.

Skill: building an index from two bands in SNAP (`Band Maths`), and checking a ready-made cloud and shadow mask with our own eyes and numbers rather than taking its word for it.

## Before we start

- SNAP is open.
- The working pair product: `bustantigo/work/work/s2_pair_20m_window.dim` (with the folder `s2_pair_20m_window.data` next to it). We made it when we put the two dates on one grid.
- A calculator at hand.
- Time: about an hour.

## Research

### What the physics says

We already know how fire changes reflectance.

- **Near infrared** (`NIR`, for us band `B8A`, 0.865 µm) is reflected strongly by living leaves: the light is scattered many times inside the leaf and comes back out. When the leaf burns, reflectance falls.
- **Shortwave infrared** (`SWIR`, for us `B12`, 2.2 µm) is absorbed by the water in leaves. When the vegetation dries and burns, the water is gone, the ground is exposed, and reflectance usually rises.

Key and Benson, the authors of the burn assessment method in the FIREMON system (published by the US Forest Service), put it this way: these two bands respond most strongly to fire, and they respond in opposite directions – `NIR` falls after a fire, `SWIR` rises [1, p. LA-27].

In our pixel, `SWIR` hardly rose. So the change here is carried mainly by `NIR`. That is normal: how much `SWIR` rises depends on what was under the bush and how much ash and charcoal remain.

### Three ways to make one number out of two bands

**Way 1. Take the single band `B8A` after the fire.** The burn scar is dark in it. But recall how we calculated the illumination of the slopes: a slope facing the sun received 121% of the light of level ground, a north-facing one 59%. The same bush on a north-facing slope is half as bright in `B8A` as on a south-facing one. In a single band, a dark north-facing slope and a burn scar are easily confused.

**Way 2. Take the ratio `B12` / `B8A`.** We have already calculated it at three points. The ratio is not afraid of illumination: if both bands become darker by the same factor, their ratio does not change. But the ratio has no upper limit: when `B8A` is close to zero, the ratio shoots up to tens and hundreds. Comparing such numbers and drawing a boundary between them is awkward.

**Way 3. A normalized difference.** This is NBR (*Normalized Burn Ratio*):

```
NBR = (B8A - B12) / (B8A + B12)
```

The difference between the two bands is divided by their sum. Key and Benson explain why: dividing by the sum normalizes the overall brightness of the pixel and removes the effect of terrain within an image and of different illumination on different images [1, p. LA-27].

We check this ourselves, with numbers. In the burnt pixel on 3 April: (0.2367 − 0.1192) / (0.2367 + 0.1192) = 0.1175 / 0.3559 = 0.330. Now imagine that the same bush stands on a north-facing slope and receives 59% of the light: both bands are multiplied by 0.59. We get 0.1397 and 0.0703. NBR = (0.1397 − 0.0703) / (0.1397 + 0.0703) = 0.0694 / 0.2100 = 0.330. Exactly the same: the factor 0.59 appears in both the numerator and the denominator and cancels out.

NBR also has limits: it always lies between −1 and +1 [1, p. LA-34]. If `B8A` is greater than `B12`, NBR is positive – that is living vegetation. If it is smaller, NBR is negative. A fresh burn scar gives an NBR around zero and below zero [1, p. LA-35].

### Our choice

We take NBR – that is what the study plan says [2]. The bands are `B8A` and `B12`. Why `B8A` and not `B8`, when both are near infrared? `B8A` already lies on the same 20 m grid as `B12` – we do not need to recalculate anything. The study plan says the same: its NBR formula uses `B8A` [2].

Figure 1 shows the whole calculation on one burnt pixel.

![Figure 1. Burnt pixel 688550, 4802050: on 3 April B8A 0.2367 and B12 0.1192, NBR 0.33; on 10 April B8A 0.0461 and B12 0.1171, NBR −0.44](../../images/ch05-05-nbr-one-pixel.svg)

*Figure 1. One burnt pixel before and after the fire. The red bars are the near infrared `B8A`, the blue ones the shortwave `B12`. Before the fire the red bar is twice as tall as the blue one, and NBR is positive. After the fire the red bar has fallen below the blue one, and NBR has become negative. The numbers come from the pair product, Sentinel-2 L2A surface reflectance.*

### What can spoil the number: clouds, shadows, water

NBR is honest only where the satellite saw the ground itself.

- **A cloud** is bright in all bands. NBR on a cloud is a number that says nothing about the slope.
- **A cloud shadow** is dark in all bands. On it NBR is noisy, and a burn scar may "appear" where there is none.
- **Water** reflects almost no infrared light. NBR on it is the ratio of two very small numbers: noisy, and saying nothing about vegetation.

So before the calculation such pixels are masked. Where do we find them? The L2A product already contains a ready-made class map of the pixels – SCL (*scene classification*). It is made by the Sen2Cor program, the same one that removes the contribution of the air from the image. There are twelve classes, and they are listed right in the metadata of every product, in the file `MTD_MSIL2A.xml`:

| Number | Name in the metadata | What it is |
|---|---|---|
| 0 | `SC_NODATA` | no data |
| 1 | `SC_SATURATED_DEFECTIVE` | a saturated or defective pixel |
| 2 | `SC_CAST_SHADOW` | topographic shadow |
| 3 | `SC_CLOUD_SHADOW` | cloud shadow |
| 4 | `SC_VEGETATION` | vegetation |
| 5 | `SC_NOT_VEGETATED` | not vegetated |
| 6 | `SC_WATER` | water |
| 7 | `SC_UNCLASSIFIED` | could not be put in any class |
| 8 | `SC_CLOUD_MEDIUM_PROBA` | cloud, medium probability |
| 9 | `SC_CLOUD_HIGH_PROBA` | cloud, high probability |
| 10 | `SC_THIN_CIRRUS` | thin cirrus clouds |
| 11 | `SC_SNOW_ICE` | snow or ice |

We could simply mask everything SCL called cloud, shadow and water. But the study plan requires something else: first check SCL against the images, and only then use it; where it is wrong, draw the mask by hand [2]. The reason is simple. SCL is made by a program, by rules designed for the whole world. A burn scar is a rare case for those rules: dark, with no green, it looks both like shadow and like bare ground. If SCL has confused the burn scar with shadow and we mask the "shadows", we mask the burn scar – and our burn scar map loses the most important thing.

### How to check the mask with numbers

With our eyes we will see where each class lies. With numbers we will check one simple idea.

Topographic shadow depends on where the sun stands. On 3 and 10 April the satellite imaged the slope at the same time of day – this can be seen from the product names: `20260403T112109` and `20260410T112131`, that is, 11:21 UTC. And over seven days in early April, the height of the sun at noon changes by about three degrees. So **a real shadow is dark on both dates**. A pixel that was bright on 3 April and became dark on 10 April is not a shadow. It is something that happened between the dates.

The tool for this in SNAP is `Statistics`. It can calculate within a mask: how many pixels are in the mask and what their mean band value is. The masks of the SCL classes are already in our product: when we put the two dates on one grid, SNAP carried them over together with the bands and labelled them with the date – `scl_cloud_shadow_pre`, `scl_cloud_shadow_post` and so on.

### What could mislead us

- **Mixed-up bands.** `B8` instead of `B8A` – and the numbers will be slightly different. We check on one pixel by hand.
- **Mixed-up dates.** `NBR_pre` from the `_post` bands. We check: in the burnt pixel `NBR_pre` is positive and `NBR_post` negative.
- **A band calculated "on the fly".** The `Band Maths` window has a `Virtual` tick box: with it ticked, SNAP stores only the formula, not the numbers. We need the numbers on disk, so we untick it.

## How to do it

Each row of a table is one action. We go from top to bottom and check against the "What you should see" column.

### Step 1. We open the pair product

**Why.** All the calculations of the lesson happen inside this product.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | menu `File` | `Open Product...` | the file selection window |
| 2 | the selection window | folder `bustantigo/work/work/` → file `s2_pair_20m_window.dim` → `Open` | a new product `[1]` `s2_pair_20m_window` in `Product Explorer` (the number in brackets may be different) |
| 3 | `Product Explorer` | expand the product → `Bands` | among the bands: `B8A_pre`, `B12_pre`, `B8A_post`, `B12_post`, `quality_scene_classification_pre`, `quality_scene_classification_post` |
| 4 | `Product Explorer` | expand `Masks` | masks named `scl_…_pre` and `scl_…_post`, twelve for each date |

If the product is still open from last time, we skip this step.

### Step 2. We look at the class map

**Why.** First, to see what SCL thinks of each date.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | double-click `B8A_post` | the image of 10 April: the burn scar is a large dark patch |
| 2 | `Product Explorer` → `Bands` | double-click `quality_scene_classification_post` | the class image of 10 April in colours |
| 3 | the `Colour Manipulation` window (usually at the bottom left; if it is not there – menu `View` → `Tool Windows` → `Colour Manipulation`) | look at the table of classes | each class has its own colour and name, for example `VEGETATION`, `NOT_VEGETATED`, `TOPOGRAPHIC_AND_CASTED_SHADOWS` |
| 4 | the image tabs at the top | switch between `B8A_post` and `quality_scene_classification_post` | where the dark patch of the burn scar is, there is not vegetation but a mixture of "shadow", "not vegetated" and "unclassified" |
| 5 | `Product Explorer` → `Bands` | double-click `B8A_pre`, then `quality_scene_classification_pre` | on 3 April almost the whole window is `VEGETATION`; there are no clouds |

The class names in SNAP are a little longer than in the metadata: `SC_CAST_SHADOW` is `TOPOGRAPHIC_AND_CASTED_SHADOWS` here. It is the same class 2 – topographic shadow.

### Step 3. We count the pixels of each class

**Why.** "There are no clouds by eye" is not yet an answer. We count.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | click `B8A_pre` once | the band is selected |
| 2 | menu `Analysis` | `Statistics` | the `Statistics` window |
| 3 | the `Statistics` window | tick `Use ROI mask(s):` | below it, the list of the product's masks |
| 4 | the list of masks | tick all twelve masks `scl_…_pre` | |
| 5 | the `Statistics` window | `Refresh View` | a block of results for each mask; for an empty mask, instead of numbers, the message `The ROI-Mask '…' is empty.` |
| 6 | the result blocks | in each block find the line `#Pixels total:` and write the number down on paper | |
| 7 | `Product Explorer` → `Bands` | click `B8A_post` | |
| 8 | the list of masks | untick the `_pre` masks, tick all twelve masks `scl_…_post` | |
| 9 | the `Statistics` window | `Refresh View`; write down `#Pixels total:` for each mask | |

We got this:

| Class | 3 April | 10 April |
|---|---|---|
| 2 – topographic shadow | 995 | 4,987 |
| 4 – vegetation | 70,522 | 54,804 |
| 5 – not vegetated | 3,483 | 14,267 |
| 7 – unclassified | 0 | 942 |
| 0, 1, 3, 6, 8, 9, 10, 11 – no data, defective, cloud shadow, water, clouds, cirrus, snow | 0 | 0 |
| total | 75,000 | 75,000 |

**Check.** The total on each date is 75,000 = 250 × 300: every pixel of the window fell into exactly one class.

What we see. **There are no clouds, cloud shadows or water in our window on either 3 or 10 April.** But on 10 April "not vegetated" grew fourfold, "topographic shadow" fivefold, and "unclassified" appeared. Between the dates the slope did not turn and the sun hardly moved. So what became "shadow"?

### Step 4. We check the "shadows" with numbers

**Why.** To find out whether this is a real shadow. A real shadow is dark on both dates.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | click `B8A_pre` | |
| 2 | the `Statistics` window, the list of masks | leave ticks only on `scl_vegetation_post`, `scl_not_vegetated_post`, `scl_topographic_and_casted_shadows_post`, `scl_unclassified_post` | |
| 3 | the `Statistics` window | `Refresh View`; in each block write down the line `Mean:` | the mean `B8A` **on 3 April** in the pixels that SCL called this **on 10 April** |
| 4 | `Product Explorer` → `Bands` | click `B8A_post` | |
| 5 | the `Statistics` window | `Refresh View`; write down `Mean:` | the mean `B8A` **on 10 April** in the same pixels |
| 6 | `Product Explorer` → `Bands` | click `B8A_pre` | |
| 7 | the list of masks | ticks only on `scl_vegetation_pre` and `scl_topographic_and_casted_shadows_pre` | |
| 8 | the `Statistics` window | `Refresh View`; write down `Mean:` | the mean `B8A` on 3 April in the "shadow" and in the vegetation of 3 April |

We got this (mean reflectance in `B8A`):

| Pixels that SCL called… | 3 April | 10 April |
|---|---|---|
| vegetation on 10 April | 0.2637 | 0.2902 |
| topographic shadow on 10 April | 0.2942 | 0.1306 |
| "not vegetated" on 10 April | 0.2527 | 0.1365 |
| "unclassified" on 10 April | 0.2251 | 0.0539 |
| topographic shadow on 3 April | 0.2741 | — |
| vegetation on 3 April | 0.2640 | — |

We take the row "shadow on 10 April". On 3 April these pixels were even brighter than the vegetation: 0.2942 against 0.2637. Seven days later they were half as bright. A shadow does not behave like that – it is dark on both dates. These are pixels that changed between 3 and 10 April. The same goes for "not vegetated" and "unclassified". **SCL called the burn scar shadow, bare ground and "who knows what".**

And the "shadow of 3 April" is not real either: in `B8A` it is no darker than the vegetation (0.2741 against 0.2640). A real shadow would be noticeably darker.

**Decision.** We mask only what makes NBR meaningless: no data, defective pixels, cloud shadows, clouds, cirrus, water and snow (classes 0, 1, 3, 6, 8, 9, 10, 11). Our window has no such pixels on either date – the mask is empty, and we calculate NBR in all 75,000 pixels. We do not mask classes 2, 5 and 7: on our pair they cover the burn scar, not shadows.

### Step 5. NBR in one pixel – by hand

**Why.** Before trusting the formula to the program, we calculate it ourselves. Then we compare.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the image tabs | open the `B8A_post` image | |
| 2 | on the left, the `Pixel Info` tab | open it | |
| 3 | the image | move the mouse towards the burnt pixel until `Pixel Info` shows `Map-X` near `688550`, `Map-Y` near `4802050` | |
| 4 | `Pixel Info`, the `Bands` section | write down `B8A_pre`, `B12_pre`, `B8A_post`, `B12_post` (if a band is missing, open it with a double-click: `Pixel Info` shows only open bands) | `0.23670`, `0.11920`, `0.04610`, `0.11710` |
| 5 | the calculator | (0.2367 − 0.1192) / (0.2367 + 0.1192) | 0.1175 / 0.3559 = 0.3301 |
| 6 | the calculator | (0.0461 − 0.1171) / (0.0461 + 0.1171) | −0.0710 / 0.1632 = −0.4350 |
| 7 | the image | move the mouse to the unburnt pixel: `Map-X` near `687410`, `Map-Y` near `4802490`; write down the same four bands | `0.22270`, `0.09790`, `0.24120`, `0.09720` |
| 8 | the calculator | (0.2227 − 0.0979) / (0.2227 + 0.0979) and (0.2412 − 0.0972) / (0.2412 + 0.0972) | 0.3893 and 0.4255 |

What we see. In the burn scar NBR fell from +0.33 to −0.44. On the unburnt slope it hardly changed and even rose slightly: +0.39 → +0.43.

### Step 6. NBR before the fire – in the whole window

**Why.** To calculate the formula in each of the 75,000 pixels.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` | click the product name `s2_pair_20m_window` | the product is selected |
| 2 | menu `Raster` | `Band Maths...` | the `Band Maths` window |
| 3 | `Target product` | our product `s2_pair_20m_window` | |
| 4 | `Name` | delete what is there, type `NBR_pre` | |
| 5 | `Description` | `NBR, 3 April 2026` | |
| 6 | `Unit` and `Spectral wavelength` | leave them | |
| 7 | the tick box `Virtual (save expression only, don't store data)` | **untick** | |
| 8 | the tick box `Replace NaN and infinity results by` | leave it: it is ticked by itself and grey, that is, not available | the box is grey |
| 9 | the tick box `Generate associated uncertainty band` | leave it: it is grey and empty | the box is grey and empty |
| 10 | the `Band maths expression:` box | clear everything and type `(B8A_pre - B12_pre) / (B8A_pre + B12_pre)` | |
| 11 | the window | `OK` | a new band `NBR_pre` in `Bands`; SNAP opens its image straight away |

### Step 7. NBR after the fire

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` | click the product name | |
| 2 | menu `Raster` | `Band Maths...` | the `Band Maths` window |
| 3 | `Target product` | `s2_pair_20m_window` | |
| 4 | `Name` | `NBR_post` | |
| 5 | `Description` | `NBR, 10 April 2026` | |
| 6 | the tick box `Virtual (save expression only, don't store data)` | **untick** | |
| 7 | the tick boxes `Replace NaN and infinity results by` and `Generate associated uncertainty band` | leave them: both are grey, the first ticked by itself, the second empty | |
| 8 | the `Band maths expression:` box | `(B8A_post - B12_post) / (B8A_post + B12_post)` | |
| 9 | the window | `OK` | the band `NBR_post` and its image |

### Step 8. We compare the program with the calculator

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `NBR_post` image | mouse on the burnt pixel: `Map-X` near `688550`, `Map-Y` near `4802050` | |
| 2 | `Pixel Info` | read `NBR_pre` and `NBR_post` (both images are open) | about `0.3301` and `-0.4350` – as on the calculator |
| 3 | the image | mouse on the unburnt pixel: about `687410`, `4802490` | `NBR_pre` about `0.3893`, `NBR_post` about `0.4255` |
| 4 | the image tabs | switch between `NBR_pre` and `NBR_post` | on 3 April the slope is even; on 10 April there is a dark patch where the burn scar is |

### Step 9. NBR in the whole window – with numbers

**Why.** To see what values NBR takes in our window at all.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | click `NBR_pre` | |
| 2 | the `Statistics` window | untick `Use ROI mask(s):`; `Refresh View` | one table for the whole window |
| 3 | the table | write down `#Pixels total:`, `Minimum:`, `Maximum:`, `Median:` | `75000`; minimum about `-0.34`, maximum about `0.80`, median about `0.34` |
| 4 | `Product Explorer` → `Bands` | click `NBR_post`; `Refresh View` | minimum about `-0.51`, maximum about `0.75`, median about `0.34` |

What we see. The median is the same on both dates, about 0.34: most of the window is unburnt slope, and nothing changed for it. But the minimum on 10 April went deeper, to −0.51: that is the burn scar. The values at the extremes are the most burnt and the most alive pixels.

SNAP calculates the `Median` in the `Statistics` window from a histogram, so the third decimal place may differ slightly. `Minimum` and `Maximum` are exact.

### Step 10. We save

**Why.** The new bands `NBR_pre` and `NBR_post` so far live only in SNAP's memory. We save the same pair product we have worked in throughout the lesson, to the same file: `bustantigo/work/work/s2_pair_20m_window.dim`. We do not create a new file.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | `Product Explorer` | click the very top row of the product: `[1] s2_pair_20m_window` (the number in brackets may be different), not a band and not a mask | the product row is selected |
| 2 | menu `File` | `Save Product` | SNAP writes the product to the same file `s2_pair_20m_window.dim` and the folder `s2_pair_20m_window.data` next to it. If SNAP does open a file selection window or ask about replacing, choose the same folder `bustantigo/work/work/`, the same name `s2_pair_20m_window`, and agree to replace |
| 3 | Finder (Windows – File Explorer, Linux – your file manager) | the folder `bustantigo/work/work/s2_pair_20m_window.data/` | it holds the files `NBR_pre.img`, `NBR_pre.hdr`, `NBR_post.img`, `NBR_post.hdr` |

If the files are not there, the `Virtual` box was ticked when the band was created. We right-click the band → `Convert Band` and `Save Product` again.

### Step 11. We write it in the log

We open `bustantigo/log.txt` and add at the end, putting in the date:

```
## Burn index NBR — <date>
- scene classification (SCL) checked against the images, window 250 x 300 pixels: no clouds, cloud shadows, water or snow on 3 or 10 April 2026
- SCL classes 2 (shadow), 5 (not vegetated), 7 (unclassified) on 10 April cover pixels that were bright on 3 April: the burn, not shadows; not masked
- mask: classes 0, 1, 3, 6, 8, 9, 10, 11 (empty on both dates); NBR computed in all 75000 pixels
- NBR = (B8A - B12) / (B8A + B12); bands NBR_pre, NBR_post in work/work/s2_pair_20m_window.dim
- check, burn pixel 688550, 4802050: NBR_pre 0.3301, NBR_post -0.4350 (calculator = SNAP)
```

## What we got and what it means

Each of the 75,000 pixels of the window now has two numbers: NBR before the fire and after it. In the burn scar NBR fell from +0.33 to −0.44; on the unburnt slope it hardly changed.

We checked the mask rather than trusting it. There are no clouds, cloud shadows or water in our window on either date, so there is nothing to hide. And most importantly, we found out that on our pair the SCL class map calls the burn scar shadow and bare ground. If out of habit we had masked the "shadows", we would have masked part of the burn scar – and later wondered why the burn scar map was smaller than the real one.

What this means for the study. NBR is the basis of both maps we will check: the difference in NBR before and after (dNBR) and its relative version (RBR). The principle "a burn scar is a fall in NBR between two dates" will later go into the fire calendar from Landsat images.

Limits. NBR is one number from two bands. It tells living from burnt, but it does not know why NBR fell: fire, felling and ploughing give a similar fall. The dates, the shape of the patch and our labels help to tell a fire from other changes.

## Three questions

1. Why divide the difference of the bands by their sum? Is the difference not enough?

   :::{dropdown} Answer
   The difference depends on illumination. On a north-facing slope both bands are darker and the difference is smaller, although the bush is the same. When we divide by the sum, the common illumination factor cancels out: we checked this with numbers, 0.330 and 0.330.
   :::

2. On 10 April SCL called part of the burn scar "topographic shadow". How did we know it was not a shadow?

   :::{dropdown} Answer
   A real shadow is dark on both dates – in a week the sun hardly moved. But these pixels were brighter than the vegetation on 3 April (0.2942) and became dark only on 10 April (0.1306). What changed was what is on the ground, not the illumination.
   :::

3. Why do we not mask classes 2, 5 and 7?

   :::{dropdown} Answer
   On our pair they cover the burn scar itself. If we masked them, we would lose exactly what we are looking for.
   :::

## Why we can trust it

- **The formula comes from the study plan and from the method of Key and Benson** [1, 2]; the bands are `B8A` and `B12` on one 20 m grid.
- **Checked on the calculator:** in two pixels SNAP gave the same numbers as we did by hand.
- **The normalization was checked with numbers:** an illumination factor of 0.59 did not change NBR.
- **The mask was checked in two ways:** by counting pixels per class (the total is 75,000 on each date) and by the mean reflectance before and after.
- **What has not been checked.** Whether our window has real shadows that SCL did not notice. The noise of the NBR difference on unburnt ground will tell us – we will measure it once we calculate dNBR.

## Worth knowing

NBR was invented for Landsat images, and in the method of Key and Benson it is written with Landsat band numbers: (R4 − R7) / (R4 + R7) – band 4 is near infrared, band 7 shortwave infrared [1, p. LA-27]. On Sentinel-2 the same parts of the spectrum are called `B8A` and `B12`. So one and the same principle works for both satellites: we test it on Sentinel-2 in 2026, and later carry it over to Landsat for past years. One more habit from that method: NBR is often multiplied by 1000, so that it runs not from −1 to +1 but from −1000 to +1000 [1, p. LA-34]. If you meet NBR = −435 in a paper, that is our burnt pixel on 10 April, −0.435.

## Programmer's tips

- **`Statistics` with masks** calculates for many masks at once: one click on `Refresh View`, and each mask gets its own pixel count and its own mean.
- **The mean within a mask is a quick check of a class.** There is no need to look at every pixel: if the "shadow" is on average no darker than the vegetation, it is not a shadow.
- **`Virtual` in `Band Maths`** is handy for trying things out: the formula is calculated on the fly and takes up no space. For a result that will be used further, we untick it.

## New terms

| Term | What it is |
|---|---|
| NBR (Normalized Burn Ratio) | (`NIR` − `SWIR`) / (`NIR` + `SWIR`); from −1 to +1; living vegetation is positive, a fresh burn scar around zero and below |
| normalized difference | the difference of two bands divided by their sum; a common illumination factor cancels out |
| SCL (scene classification) | the class map of pixels in the L2A product: cloud, shadow, vegetation, water and others, twelve classes |
| mask | the pixels hidden from a calculation because the number in them says nothing about the ground |
| `Band Maths` | the SNAP window in which a new band is calculated by a formula from other bands |

## Possible mistakes

- **`Band Maths` gives the error "expression not valid".** A typo in a band name. The names must be exactly as in `Product Explorer`: `B8A_pre`, not `B8a_pre`; the minus sign is an ordinary hyphen.
- **`NBR_pre` is negative in the burnt pixel.** The formula has `_post` instead of `_pre`. Delete the band – right-click → `Delete` – and create it again.
- **`Pixel Info` has no `NBR_pre`.** The band's image is not open. Double-click the band.
- **The `.data` folder has no `NBR_pre.img`.** The `Virtual` box was ticked when the band was created. Right-click the band → `Convert Band`, then `File` → `Save Product`.
- **A second product with an unrelated name has appeared next to ours** (for example, `aspect_class_2m_window.tiff.dim`). This means that when saving, SNAP opened a file selection window with a different name, and the pair product was written again under that name. Our product is `s2_pair_20m_window.dim`: check that its `.data` folder holds `NBR_pre.img` and `NBR_post.img`. Do not delete the extra copy; move it to the `archive/` folder, so that the project has no file whose name says something other than what is inside.
- **The list of masks in `Statistics` is empty.** A product or a folder is selected, not a band. Click a band in `Bands`.

## Exercise

For the pair of images of your own fire, check the SCL class map: how many pixels of each class there are on each date, and what the mean near-infrared reflectance is before and after in the pixels SCL called shadow. Decide what to mask, and calculate NBR before and after.

:::{dropdown} Answer
The sign that it worked is that the pixel count per class adds up to the number of pixels in the window on each date; the decision on the mask is recorded with its reason; in a burnt pixel NBR after the fire is noticeably lower than before, in an unburnt one it hardly changed, and SNAP gives the same as the calculator.
:::

## What we can do now

- Build an index from two bands in SNAP with the `Band Maths` window.
- Explain why a normalized difference is not afraid of slope illumination.
- Count pixels and the mean band value within masks with the `Statistics` window.
- Check the SCL class map with numbers: a real shadow is dark on both dates.
- Decide what to mask, and record the decision with its reason.

## What we saved

- `bustantigo/work/work/s2_pair_20m_window.dim` and `.data` – the pair product with the new bands `NBR_pre` and `NBR_post`;
- `bustantigo/log.txt` – an entry about checking the mask and calculating NBR.

## Sources

Background reading: ESA. SNAP Help: Band Maths, Statistics, Mask Manager (built-in help of SNAP 14, menu `Help`).

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> – accessed 22 December 2026.
2. Project repository: study plan, `research/analysis-plan.md`, section 8.1.
3. ESA. Sentinel-2 L2A, product metadata `MTD_MSIL2A.xml`, section on SCL classes (Scene_Classification_List), the products of 3 April 2026 and 10 April 2026, tile T29TPJ. Contains modified Copernicus Sentinel data (2026).
