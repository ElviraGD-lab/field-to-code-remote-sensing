---
title: "4.1 Selection rules and the search"
---

> **Research route.** Stage 4 of 8 – comparable images. We know what a satellite measures. Today we write down the rules for choosing images and find the "before and after" pair for the 2026 fire. On this pair we will learn to see the burn scar and check the method.

## Where we are

We know what the satellite measures and that there is air between it and the slope. We know the image comparability rule: we may compare only L2A images from the same season, and we judge clouds over the slope, not by the percentage for the scene. We know the hours of the fire: satellites with the VIIRS sensor saw fire from 01:29 UTC on 6 April to 02:51 UTC on 7 April 2026, and there was no other fire near the burn scar in 2026. Now we need two Sentinel-2 images from which the burn scar map will come: one before the fire, one after it. There are dozens of images over the slope. The question of the lesson: which two of them will do – and how do we choose them so that the choice can be defended?

## What we will have at the end

- Image selection rules, written in `log.txt` before the search.
- A list of the Sentinel-2 L2A images over the slope from 3 to 20 April 2026.
- A pair of images for the burn scar map, with a record for each and an explanation of why these two – still provisional for now: we will do one of the checks the rules ask for later.
- The skill of finding images with the Copernicus Browser calendar, getting from an image to its product, reading the product name, and telling the cloud cover of the scene from the cloud cover of our own area.

## Before we start

- A browser and a Copernicus Data Space account.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** We will get the burn scar map by comparing the slope before and after the fire. Everything that differs between the two images will end up on the map: the burn scar, but also a cloud, a cloud shadow, smoke, snow, and grass that has had time to grow in the month between the images. We need a pair in which only one thing differs – the burn scar. The better the pair, the less we will have to explain later.

**Why rules are written before the search.** Suppose we looked at the images first and only then decided which ones "fit". Then it would be easy to bend the rules to suit the ones we liked: this image is beautiful, so the thin haze "does not count". This is the same researcher's freedom we talked about when we sorted the slope into classes: a choice made after the result is already visible can be turned any way we like. So the order is: first the rules, with a date, then the search. If no pair passes every rule, we take the best one, name the broken rule and check how it affected the result. We do not relax the rules silently.

The rules of our project were written in the open repository on 10 November 2026, before any images were chosen [1]. There are seven. We refined rule 7 on 4 December: the first version said “no earlier burn on the area”, but our slope had burnt before; that is how the study is built. The date and the reason are recorded in the same file, under Changes [1]. Here they are in plain words, each with its reason.

| No. | Rule | Why |
|---|---|---|
| 1 | Processing level L2A | we compare surface reflectance, without the air |
| 2 | The post-fire image is the first clear image after the fire is out: no smoke and no active fire | smoke hides the burn scar; the longer we wait, the more ash is washed away and the more grass grows |
| 3 | The pre-fire image is the closest clear image before the fire started. Up to 2 weeks between the images is good; up to 6 weeks is acceptable; for more, we take the closest one, record it as a weakness and check what it changes | the slope changes over weeks even without fire: in spring grass grows fast |
| 4 | No clouds, cloud shadows or haze over the area; we look by eye in true colour and in `SWIR` | a cloud or a shadow changes the numbers more than fire does |
| 5 | No snow over the area | snow is not a burn scar, but it is also a sharp change |
| 6 | Both images from the same orbit if possible; if not, record it | from the same orbit the satellite looks at the slope at the same angle |
| 7 | No other fire on the area between the pre-fire image and our fire | otherwise the two fires merge into one on the map |

**The area of interest.** The rules are checked not on the whole scene but on the area of interest: the burn scar and a 1 km strip around it [1]. A scene is a 110 × 110 km square; a cloud over the sea a hundred kilometres from the slope does not concern us. The cloud percentage for the scene is good only for narrowing the search. We have already seen this: the image of 10 April has 43.2% cloud in its record, and not a single cloud over the burn scar.

**What is known about Sentinel-2 images.** Each image is distributed in squares – tiles; our slope lies in tile `T29TPJ`. Every product has a long name, and it holds almost everything we need for the choice [2]. The satellite passes over the same place along the same track; this track is called the relative orbit, and it has a number.

**The options: how to search.**

1. **The calendar in the `VISUALISE` tab.** It marks by itself the days on which there are images over the place on the map. Clicking a day shows the image at once.
2. **The `SEARCH` tab with filters.** The satellite, level, cloud cover and dates are set by hand, and the service returns a list of products. This is the way to search a large territory or many years.
3. **The catalogue, from a program.** Copernicus Data Space has access for programs; that is the way for code, not for this book.

**Our choice and why.** The calendar. We need one slope and a few weeks: the calendar shows all the dates at once, with no filters at all, and each one can be checked by eye straight away – and rule 4 can only be checked by eye, and only on the slope itself. We get the image record from the same place: under the date there is a link, `Find products for current view`, that opens the list of products for exactly that day. We keep the `SEARCH` tab with filters for when there are hundreds of dates.

**What could mislead us, and how we will notice.**

- **The cloud limit in the calendar.** The calendar has a slider, `Max. cloud coverage`. Days with more cloud than the limit are shown faded, and the date arrows skip them. Check: the slider at 100%.
- **Several tiles.** Over one place on one day there are several products, one per tile. Our slope lies near the southern edge of tile `T29TPJ`. Check: we look at the product footprints on the map and take the one that covers the slope completely.
- **A burn scar looks like a shadow.** A dark patch on the post-fire image may be the burn scar, or it may be a cloud shadow. Check: we look for the cloud itself nearby, and compare with the burn scar outline we know.
- **Haze, clouds and shadows.** We look for haze in true colour, where it shows as a whitish veil. Clouds and their shadows show better in `SWIR`, and there a burn scar cannot be mistaken for a shadow. That is why rule 4 asks for two looks. We will do that once we have worked out how bands become the colours on the screen; until then the pair is provisional.

## How to do it

### Step 1. We write down the rules

**Why.** So that the rules carry an earlier date than the choice. Our rules are already in the repository, dated 10 November. In your project, this is their first entry.

We open `bustantigo/log.txt` and add at the end:

```
## Image selection rules — <today's date>, written before the search
- area of interest: the burn plus 1 km; scene cloud cover only narrows the search
- 1 level L2A
- 2 post-fire: first clear image after the fire is out, no smoke, no active fire
- 3 pre-fire: closest clear image before the fire; up to 2 weeks good, up to 6 weeks acceptable, more = weakness to record and test
- 4 no clouds, cloud shadows or haze over the area: true colour and SWIR, by eye
- 5 no snow over the area
- 6 same relative orbit if possible, otherwise record it
- 7 no other fire on the area between the pre-fire image and the fire
- if no pair passes: best pair, broken rule recorded and tested; rules are not relaxed silently
```

We save `log.txt`.

**Check.** The rules are written down, and not a single image has been opened yet.

### Step 2. We open the slope

**Why.** The calendar shows the dates for the place currently on the map and for the dataset currently chosen. So we set both first.

1. We open <https://browser.dataspace.copernicus.eu> and sign in to our account.
2. In the `Go to Place` box at the top right we type `Bustantigo` and choose Bustantigo in Allande from the list.
3. We zoom in with the mouse wheel until the scale bar in the bottom right corner shows `1 km`: the screen shows the slope east of the village and a few kilometres around it.
4. The `VISUALISE` tab is open on the left. In the `DATA COLLECTIONS` section we choose `Sentinel-2`, and under it `Sentinel-2 L2A`. In the `LAYERS` section, `True color`.

**Check.** The map shows an image of the slope in true colour; at the top left, in the `DATE` section, there is some date.

### Step 3. We read the calendar

**Why.** To find out on which days there are images over the slope at all – before we look at them.

1. In the `DATE` section we click the date. A calendar opens below it.
2. Above the calendar there is a slider, `Max. cloud coverage`. We drag it right to `100%`.
3. In the lists above the grid of days we choose the month `April` and the year `2026`.

![The calendar in the VISUALISE tab, April 2026, Max. cloud coverage 100%: the framed days are the days with an image over the slope. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-calendar.jpg)

Some days are in grey boxes with a blue frame. These are the days with an image over the place on the map. The other days are empty: on those days the satellite did not pass over the slope, or its swath passed the slope by.

We have nine such days in April: 3, 8, 10, 13, 18, 20, 23, 28 and 30. The fire burned on 6 and 7 April – between the 3rd and the 8th. So there is no image of the fire itself: the closest one before it is 3 April, the first one after it is 8 April. Those are our first two candidates, and we have not searched for anything yet.

**What the slider does.** We look at this once, so that it does not catch us out later. We go back to April and drag `Max. cloud coverage` left, to `50%`.

![The same calendar with Max. cloud coverage at 50%: 8, 13 and 23 April have lost their frames. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-calendar-50.jpg)

8, 13 and 23 April have lost their frames: the boxes are still grey, but faded. There are images on those days; they simply have more cloud than the limit, and the calendar has pushed them aside. With an even lower limit, the image of 10 April would disappear too – the very one with not a single cloud over the burn scar. We put the slider back to `100%`.

**Check.** At `100%`, nine days in April are framed. The same percentage appears next to the date, by the cloud icon.

### Step 4. We mark the area of interest

**Why.** The rules are checked on the area of interest: the burn scar and a kilometre around it. "A kilometre around" by eye is different for everyone, and over three images in a row it will drift. We draw a frame once – and on every image we will look at the same place. We draw it as a line, not a polygon: Copernicus Browser also has a polygon button, the top one in the same column, but a polygon is filled and hides the slope beneath it. To draw the frame we need to see the burn scar, so for a minute we open the first day after the fire. We are not judging it yet: we only need it as a background.

1. In the calendar we click day `8`. The map shows the image of 8 April; the dark patch of the burn scar is visible on the slope.
2. To the right of the map there is a column of buttons. We click the second from the top – a segment with a dot at each end, `Draw a line`. Two buttons open to its left.
3. We click the button with the pencil – it is also called `Draw a line`.
4. We click the four corners of a frame around the burn scar on the map. We leave about a kilometre between the edge of the burn scar and the frame: the scale bar, `1 km`, in the bottom right corner of the map is our measure.
5. With a fifth click we place a point next to the first one and click it again. The tip next to the cursor says `Click any existing marker to finish`: the line is finished by clicking any point already placed.

There is a yellow frame on the map. To the left of the pencil button the length of the line has appeared; ours is `18.58 km`. The frame stays in place when we change the day in the calendar and when we go to the `SEARCH` tab: it disappears only when we remove it ourselves.

**Check.** The burn scar lies entirely inside the frame, with about a kilometre between its edge and the frame all round. If the frame came out wrong, we click the green button `Remove line` – the same second button from the top of the column – and draw it again.

### Step 5. The pre-fire image

**Why.** Rule 3: the closest clear image before the fire started. We go back from the fire and stop at the first image that passes.

1. In the calendar we click day `3`. The date above the calendar becomes `2026-04-03`, and the map shows the image for that day.
2. We run our eyes over everything inside the frame: we look for white patches of cloud, dark patches of shadow next to them, a whitish veil, snow on the summits.

![The slope on 3 April 2026, True color; the yellow frame is the area of interest: no burn scar yet, no clouds and no snow. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-april-3.jpg)

**Check.** The slope is brownish green, with no clouds, shadows or snow. The 2026 burn scar is not there yet. The dark patch further east, near La Cebedal, is an old burn scar; we saw it on an image at the very beginning of the book. We have already checked rule 7 with the VIIRS points: between 3 April and the first fire point, at 01:29 UTC on 6 April, there was no other fire near the burn scar.

The pre-fire image is 3 April. There is no need to go further back, into March: rule 3 stops at the closest clear image.

### Step 6. The post-fire image

**Why.** Rule 2: the first clear image after the fire is out. We go forward from the fire.

1. In the calendar we click day `8`.
2. We look at the area inside the frame the same way as at the image of 3 April.

![The slope on 8 April 2026, True color; the yellow frame is the area of interest: the burn scar is already visible, but there are semi-transparent clouds over its north-eastern part. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-april-8.jpg)

The burn scar is visible: a dark patch where we expect it. But whitish, semi-transparent streaks – thin clouds – are creeping over it from the north-east, and to the south-west of the burn scar there are dense clouds with shadows. The slope shows through the thin veil, and the eye is ready to forgive it. The satellite will not: under the veil the reflectance is different, and on the map that place would come out "less burnt" than its neighbour. Rule 4 is broken. We do not take the image of 8 April.

3. In the calendar we click day `10`.
4. We look at the area inside the frame just as carefully.

![The slope on 10 April 2026, True color; the yellow frame is the area of interest: clear over the burn scar and around it. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-april-10.jpg)

**Check.** On 10 April it is clear over the burn scar and around it: no clouds, no shadows, no smoke. This is the very image on which we compared levels L1C and L2A. The last fire point is at 02:51 UTC on 7 April; more than three days have passed by 10 April.

The post-fire image is 10 April.

### Step 7. Which product is behind the picture

**Why.** So far we have been looking at a picture. But what we download and record in the log is a product – a file with a name and a record. We find the products for our two days and make sure they cover the slope completely.

1. Day `10` is selected in the calendar. Under the green button `Show latest date` we click the link `Find products for current view`.

The left panel switches to the `SEARCH` tab and shows a list: `Showing … results`. These are all the products of the chosen day over what is on the map. We set no filters: the service took the day, the satellite and the level from what was open.

2. We zoom out with the mouse wheel until the product footprints – large squares – come into view.

Each row of the list has a small picture of the scene, the product name, `Sensing time` (the time of acquisition in UTC), the size and a `Visualise` button. There are several products because an image is distributed in tiles, and several tiles are visible on the map. The rows differ in one piece of the name: `T29TPJ`, `T29TPH`, `T29TQJ` and so on. For 10 April we have six; how many you have depends on how much of the map is on the screen.

3. We move the mouse over the rows of the list one by one: the footprint of the product under the mouse is highlighted on the map with a green dashed line. We stop at the row with `T29TPJ` in its name.

![The list of products for 10 April 2026 and their footprints on the map: the T29TPJ footprint is highlighted with a green dashed line, and the slope lies near its southern edge. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-01-footprints.jpg)

Our slope lies inside the `T29TPJ` footprint, right by its southern edge. The neighbour to the south, `T29TPH`, reaches over the same edge in a narrow strip: neighbouring tiles overlap a little. Our product is `T29TPJ`: we have seen this name since the start of the book, and now we see why – it holds the whole slope.

We read the name piece by piece:

```
S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE
```

| Part | What it is |
|---|---|
| `S2A` | the satellite: Sentinel-2A |
| `MSIL2A` | the MSI sensor, level L2A |
| `20260410T112131` | start of acquisition: 10 April 2026, 11:21:31 UTC |
| `N0512` | the version of the processing software: 05.12 |
| `R037` | relative orbit 37 |
| `T29TPJ` | the tile |
| `20260410T195511` | when the product was processed |

4. In the row of the `T29TPJ` product we click the round icon with the letter "i". The `PRODUCT INFO` window opens.
5. On the left, in the `ATTRIBUTES` section, the `Summary` row is open: name, size, acquisition time. On the right are `PREVIEW`, a picture of the whole scene, and `FOOTPRINT`, its place on the map.
6. Below `Summary` we click the arrow at the end of the `Product` row. We find the `Cloud cover` row.

![The PRODUCT INFO window for the product of 10 April 2026: the Product section, Cloud cover row, 43.175372. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-01-product-info.jpg)

The image of 10 April has `Cloud cover` 43.175372, that is 43.2%: the very number we already know. We look at `PREVIEW`: the whole northern half of the scene is sea under cloud. That is where the 43% comes from. Our slope is in the south of the scene, where it is clear.

7. We close the window with the cross at the top right.
8. We go back to the `VISUALISE` tab, click day `3` in the calendar and click `Find products for current view` again. In the row of the product `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_…` we open the `PRODUCT INFO` window with the "i" icon and read `Cloud cover`.
9. The same for day `8`.

**Check.** We have:

| Day | Product | `Cloud cover` | Over the slope |
|---|---|---|---|
| 3 April | `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_…` | 0.022804 – 0.0% | clear |
| 8 April | `S2C_MSIL2A_20260408T112111_N0512_R037_T29TPJ_…` | 52.9% | thin clouds over the burn scar |
| 10 April | `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_…` | 43.2% | clear |

Three things in this table are worth noticing.

**The scene percentage says nothing about the slope.** For 8 and 10 April it is almost the same, 53 and 43, yet over the slope one image will not do and the other is clear.

**There is one orbit.** All three products have `R037`, and the strip starts at the same time, 11:21 UTC. This is as it should be: only this track passes over the slope. The neighbouring one, `R080`, also touches tile `T29TPJ`, but another part of it, and its days do not appear in the calendar. Rule 6 is met by itself.

**There are three satellites.** `S2B`, `S2C`, `S2A` – three different satellites with the same MSI sensor. That is why the days in the calendar are not evenly spaced: 3, 8, 10, 13 – 5, 2 and 3 days apart. Normally Sentinel-2 works with two satellites, now 2B and 2C, which pass over the same place every 5 days. Sentinel-2A has been kept in service through 2025–2026, beyond its planned life, and takes additional images [4].

### Step 8. All the candidates in one table

**Why.** To record what we chose from. A month from now, this list answers the question "why not another image?". We take the days from 3 to 20 April: one before the fire and five after it. The days after 10 April are a reserve: if the look in `SWIR` rejects the image of 10 April, the next candidate is already on record.

The days come from the calendar. The satellite and the scene cloud cover come from the name and record of the `T29TPJ` product for each day [3]; you have checked three rows yourself, and the rest are checked the same way.

| Date | Satellite | Scene cloud, % | Relative to the fire |
|---|---|---|---|
| 3 April | 2B | 0.0 | before |
| 8 April | 2C | 52.9 | after |
| 10 April | 2A | 43.2 | after |
| 13 April | 2B | 84.6 | after |
| 18 April | 2C | 69.4 | after |
| 20 April | 2A | 77.9 | after |

**Check.** Six dates from 3 to 20 April; all `T29TPJ`, `R037`, processing version 05.12.

### Step 9. We check the pair against every rule

**Why.** To make sure we have not forgotten a single rule, and to write down the record of each image.

| No. | Rule | 3 April and 10 April 2026 |
|---|---|---|
| 1 | L2A | yes, both |
| 2 | post-fire: the first clear image, no smoke and no fire | yes: 8 April rejected for clouds, 10 April clear; no fire since 7 April |
| 3 | pre-fire: the closest clear image; up to 2 weeks is good | yes: 7 days between the images |
| 4 | no clouds, shadows or haze | in true colour, yes; the look in `SWIR` is still to come |
| 5 | no snow | yes |
| 6 | one orbit | yes: `R037`; the satellites differ – 2B and 2A |
| 7 | no other fire between the pre-fire image and the fire | yes: by the VIIRS points |

Image records:

| | Pre-fire image | Post-fire image |
|---|---|---|
| Date and start of the strip, UTC | 3 April 2026, 11:21 | 10 April 2026, 11:21 |
| Satellite | Sentinel-2B | Sentinel-2A |
| Relative orbit | R037 | R037 |
| Tile | T29TPJ | T29TPJ |
| Scene cloud | 0.0% | 43.2% |
| Cloud over the area | none | none |
| Processing version | 05.12 | 05.12 |

**Check.** Six rules out of seven are fully met, and the fourth halfway. We also record one circumstance that the rules do not forbid: the images were taken by different satellites. The sun's height and azimuth are also in the tile metadata: we will read them when we open the products.

### Step 10. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Rules and search — <today's date>
- Copernicus Browser, VISUALISE, Sentinel-2 L2A, calendar with Max. cloud coverage 100 %: days with images over the slope, 3 to 20 April 2026: 6; products by Find products for current view; tile T29TPJ, all R037
- area of interest marked by eye with Draw a line: a frame about 1 km around the burn
- T29TPJ dates and scene clouds: 04-03 0.0 | 04-08 52.9 | 04-10 43.2 | 04-13 84.6 | 04-18 69.4 | 04-20 77.9
- pre-fire: S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ, clear over the area; 2 days 14 h before the first VIIRS fire point
- 2026-04-08 rejected: thin clouds over the north-east of the burn (rule 4)
- post-fire: S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ, clear over the area; more than 3 days after the last VIIRS fire point
- 7 days between the images; same orbit R037; satellites differ (2B, 2A)
- rule 4: true colour checked; SWIR view still to do -> the pair is provisional
```

We save `log.txt`.

## What we got and what it means

We have a pair of images for the burn scar map: 3 April and 10 April 2026. It was chosen not because the images are beautiful, but because it is the only pair the rules give: the closest clear image before the fire and the first clear one after it.

The pair turned out strong. There are only seven days between the images. In a week at the beginning of April grass grows little, and the difference between the images is almost nothing but the fire. Both images are from the same orbit and processed with the same software version.

What to keep in mind.

- **The satellites are different.** Sentinel-2B and Sentinel-2A carry sensors identical by design, but they are two instruments. The rules do not forbid this; we have put it in the record. When we measure on unburnt ground how much the images differ on their own, this difference will be part of the measured noise.
- **The pair is provisional.** Rule 4 also requires a look in `SWIR`: in true colour, a cloud shadow on the dark burn scar can be mistaken for the burn scar itself. If the look in `SWIR` finds a cloud or a shadow on one of the images, we will go back to the list and take the next candidate.
- **The list of candidates is on record.** The six days from 3 to 20 April are in the log. Anyone can open the same six images and check whether they agree with our choice.
- **We did not go into March.** We will need it in only one case: if the look in `SWIR` rejects the image of 3 April. Then we will open March and go back from the fire in the same way.

And an observation about the search itself: the scene cloud percentage would have misled us twice. A low limit in the calendar would have hidden the image of 10 April. And "the less cloudy of the two" by this percentage means nothing: 8 and 10 April differ by ten percent over the scene and completely over the slope.

**The limits of the result.** We looked at the slope by eye, in true colour and on a screen. The eye misses thin haze and shadows on a dark burn scar. We drew the frame of the area by eye, with the scale bar: it is not an exact kilometre from the burn scar outline. So two more checks will follow: the look in `SWIR` and the scene classification map that comes with every L2A image.

## Three questions

1. Why are selection rules written before the search and not after?

   :::{dropdown} Answer
   After the search we have already seen the images, and it is easy to bend the rules to suit the ones we liked. Written in advance, with a date, the rules prevent this: anyone can check that the choice follows from the rules, and not the rules from the choice.
   :::

2. The image of 8 April is closer to the fire, and the burn scar shows on it. Why did we take 10 April?

   :::{dropdown} Answer
   On 8 April there are thin clouds over the north-eastern part of the burn scar. Under them the reflectance is different, and the burn scar map would be wrong in that place. Rule 2 asks for the first clear image, not just the first one.
   :::

3. Why can we not choose images by the cloud percentage in the record?

   :::{dropdown} Answer
   It is the share of cloud over the whole 110 × 110 km tile. 10 April has 43.2%, 20 April has 77.9% – over our slope 10 April is clear, while on 20 April there is one small cloud. 8 April has 52.9% – and the clouds are right over the burn scar. This percentage says nothing about the slope.
   :::

## Why we can trust it

- **The rules were written before the choice.** In the project repository, on 10 November 2026 [1]; in yours, in `log.txt`, as the first step of the lesson.
- **No day was skipped.** The calendar's cloud limit is 100%. Between the image of 3 April and the fire there are no other days with images; between the fire and the image of 10 April there is one, 8 April, and it is named together with the reason it was rejected.
- **The scene cloud cover comes from the product record**, not from the picture; the 43.2% for the image of 10 April matches what we read before.
- **The hours of the fire come from an independent source.** That the slope was not yet burning on 3 April and was no longer burning on 10 April is shown not by the images but by the VIIRS points.
- **What the eye sees we will check with numbers.** Every L2A product carries a scene classification map, clouds included. We will learn to read it once we have downloaded the images, and then we will check what we saw by eye against it.
- **What has not been checked.** Clouds and shadows in `SWIR`. How much the sensors of the two satellites differ on our slope.

## Worth knowing

We look again at the last row of the table: 20 April, 77.9% cloud over the scene. Almost four fifths of the tile under cloud. Over our slope it is almost clear: a single small cloud in the middle of the burn scar – and rule 4 already rejects it. The cloud percentage speaks about the scene; only a look at the slope itself speaks about the slope.

## Programmer's tips

- **The product name is a record in one line.** Satellite, level, acquisition time, processing version, orbit, tile. Once you can read the name, half the questions need no opening.
- **The cloud limit is always 100% if the area is small.** We filter with our eyes, not with a slider.
- **The calendar is the shortest way to the dates.** It shows every day with an image over what is on the map, without a single filter. The `SEARCH` tab with filters is for when the place is large or the years are many.
- **We record what we reject, too.** "8 April – thin clouds over the north-east of the burn scar" is worth as much in the log as the name of the chosen image: a month from now, it answers the question "why not the 8th?".
- **`Find products for current view` is the bridge from picture to file.** We look at the image, click the link – and see the names and footprints of the products for exactly that day.

## New terms

| Term | What it is |
|---|---|
| Area of interest (AOI) | the place where the rules are checked: for us, the burn scar and 1 km around it |
| Scene | the whole image of one tile; the cloud percentage in the record refers to it |
| Tile | a 110 × 110 km square in which Sentinel-2 images are distributed; ours is `T29TPJ` |
| Product | one image of one tile at one processing level; it has its own name and its own record |
| Relative orbit | the number of the track along which the satellite passes over a place; ours is `R037` |
| Pre-fire image, post-fire image | the pair of images from which the burn scar map is made |
| Image record | date and time, satellite, orbit, tile, cloud over the scene and over the area, processing version |
| `Max. cloud coverage` | the calendar slider: days with more cloud than the limit are shown faded, without a frame |
| `Find products for current view` | the link under the date: the list of products for the chosen day over what is on the map |
| `Draw a line` | a button to the right of the map: a line through points; we use it to draw the frame of the area |
| Product footprint | the place on the ground that a product covers |
| `PRODUCT INFO` | the window with the product record; the scene cloud cover is in the `Product` section, `Cloud cover` row |

## Possible mistakes

**8 or 10 April has no frame in the calendar.** The `Max. cloud coverage` slider is below 100%. Drag it all the way to the right.

**There are no framed days in the calendar at all.** Something other than `Sentinel-2 L2A` is chosen in `DATA COLLECTIONS`, or the map is not on the slope.

**The line does not finish, and a segment trails after the cursor.** Click any point of the line already placed.

**There is no row with `T29TPJ` in the list of products.** Before you clicked the link, the map was off to one side of the slope. Go back to the `VISUALISE` tab, put the map on the slope and click `Find products for current view` again.

**The product footprints are not visible on the map.** The map is zoomed in on the slope, while a tile footprint is a hundred kilometres wide. Zoom out with the mouse wheel.

**After the `Visualise` button, the image shows only as a narrow strip at the southern edge of the burn scar.** You have opened the product of the neighbouring tile, `T29TPH`. Open the product with `T29TPJ` in its name.

## Try it on your own data

Take your own fire. Write the rules in your log before the search – the same seven, or your own if your task is different. Find in the calendar all the days with L2A images for three weeks before the fire and two weeks after. Open the products of two or three days: how many tiles and how many orbits are there over your place? Which pre-fire and post-fire images do the rules give – and how many days apart are they? If more than two weeks, record it as a weakness.

## Three exercises

1. Imagine that the look in `SWIR` found a cloud shadow on the image of 10 April. Which post-fire image do the rules give then? Open the following days in the calendar one by one and check the area inside the frame. How many days would there be between the images of the pair, and what does rule 3 call that?

   :::{dropdown} Answer
   The next day is 13 April, then 18 April: on both days the area is under cloud. On 20 April the scene has 77.9% cloud, and one small cloud sits right over the middle of the burn scar. Rule 4 is not met. The next days in the calendar are 23 and 28 April, and they have to be checked in the same way. If the image of 23 April passed, there would be 20 days between the images: by rule 3 that is no longer "good" (up to 2 weeks) but "acceptable" (up to 6 weeks). And any such pair would be weaker than ours: the more days between the images, the more the grass grows and the more ash the rain washes away.
   :::

2. (On universal time.) For all the images on our list, the strip starts at about 11:21 UTC. What local time is that on 10 April? And what would it have been on 24 March?

   :::{dropdown} Answer
   On 10 April summer time is in force, UTC + 2: 13:21. On 24 March summer time had not yet begun (it began on 29 March), UTC + 1: 12:21. By the clock on the wall the acquisition time changed by an hour, but at 11:21 UTC the sun stands where it always did.
   :::

3. (On UTM zones.) Read from the tile name `T29TPJ` which UTM zone the image lies in. Will we need to reproject it into our project's coordinate reference system?

   :::{dropdown} Answer
   The first two digits after `T` are the zone number: 29. The image's system is WGS 84 / UTM zone 29N, `EPSG:32629`: the very one we chose for the project for exactly this reason. No reprojection is needed.
   :::

## What we can do now

- Write selection rules before the search and explain why each is needed.
- Find the days with images using the calendar in the `VISUALISE` tab, and get from an image to its products with the link `Find products for current view`.
- Read a product name: satellite, level, time, processing version, orbit, tile.
- Find the scene cloud cover in the product record, and check the clouds over our own area by eye.
- Choose a pre-fire and post-fire pair by the rules, and record what was rejected and why.

## What we saved

| File | Where |
|---|---|
| the selection rules, the list of six dates, the pair and the image records | `bustantigo/log.txt` |

## Sources

Background reading [S2]: ESA, Copernicus SentiWiki. Sentinel-2 Products: tiles, levels, product names. <https://sentiwiki.copernicus.eu/web/s2-products> – accessed 12 December 2026.

1. Project repository: the image selection rules for the 2026 burn scar map, written on 10 November 2026 (`research/image-selection-criteria.md`). <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/tree/main/research>
2. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (the buttons to the right of the map, `Find products for current view`, the list of products). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> – accessed 12 December 2026.
3. Copernicus Data Space Ecosystem, product catalogue: Sentinel-2 L2A, tile T29TPJ, 3–20 April 2026 (names, acquisition times, scene cloud cover). <https://browser.dataspace.copernicus.eu> – retrieved 12 December 2026. Contains modified Copernicus Sentinel data (2026).
4. ESA, Copernicus SentiWiki. Sentinel-2 Mission: two operational satellites (2B and 2C) and the extended service of Sentinel-2A. <https://sentiwiki.copernicus.eu/web/s2-mission> – accessed 13 December 2026.
