---
title: "3.3 The atmosphere and processing levels"
---

> **Research route.** Stage 3 of 8 – what a satellite measures. The sensors are chosen. Today we see what stands between the pixel and the surface: the atmosphere and the processing levels. Without this two images cannot be compared, and the whole study is a comparison.

## Where we are

We know how differently a leaf, grass, bare ground and a burn scar reflect light. We know that a Sentinel-2 pixel is a 10 or 20 m square and that the satellite measures the slope once every few days. But between the slope and the satellite lie almost 800 km, and part of that path is air. Light crosses it twice: from the sun to the slope, and from the slope to the satellite. The question of the lesson: what stands between the pixel and the surface, and how do we get the reflectance of the slope itself, not of the slope together with the air?

## What we will have at the end

- A Copernicus Data Space account and our first image in Copernicus Browser: the burn scar near Bustantigo on 10 April 2026, four days after the fire.
- The same image at two processing levels, L1C and L2A, side by side on one screen.
- The reflectance of a patch of the burn scar at both levels, in every Sentinel-2 band.
- The image comparability rule: the rule by which, from now on, we will choose images for the burn scar map and for the history of the slope. We write it in `log.txt`.

## Before we start

- A browser (Chrome, Firefox, Safari or Edge) and an internet connection.
- An email address for a free account.
- A calculator.

## Research

**Why the project needs this.** To find out whether the shrubs have come back, we will compare the slope on images from different years. The difference between two images must tell us about the slope, not about the weather above it. If the air was clear on one day and hazy on another, the numbers will change even if nothing changed on the slope. So before we compare, we have to remove the air.

**What is known: what the air does.**

- Water vapour, oxygen, carbon dioxide and ozone **absorb** light at their own wavelengths [CC]. Where the absorption is strong, almost no light reaches the ground. These are the widest gaps in the USGS curves, around 1.4 and 1.9 µm, and this is also where Sentinel-2 band B10 is placed.
- The molecules of the air and the particles in it – dust, smoke, salt, droplets – **scatter** part of the sunlight. A leaf or the ground reflects light; the air scatters it in all directions, including towards the satellite, before the light has even reached the ground. Short wavelengths are scattered most: that is why the sky is blue and distant mountains sit in a blue haze [CC]. So in `blue` the satellite receives both the light of the slope and the light of the air itself.
- A slope turned away from the sun receives less light than level ground. This is not the air, but it also changes the number in the pixel: the same surface gives less on a north-facing slope than on a south-facing one.

**What is known: the two processing levels of Sentinel-2** [S2].

| Level | What is in the pixel | What has been done |
|---|---|---|
| L1C | top-of-atmosphere reflectance (TOA): all the light that reached the satellite – from the slope and from the air – divided by the sunlight above the atmosphere | the image is fitted to the map (UTM, tiles of 110 × 110 km) |
| L2A | surface reflectance | haze (particles in the air), water vapour and cirrus clouds removed from L1C; slope illumination corrected with the Copernicus DEM 30 m terrain model; a map of pixel classes added, SCL (cloud, shadow, vegetation, water…) |

The step from L1C to L2A is done by ESA's program Sen2Cor [S2, 1]. It estimates the thickness of the haze from the image itself – from dark areas, dense vegetation and water; if there are none, it takes the CAMS atmospheric forecast [S2]. Water vapour comes from bands B8A and B9 [S2].

**The options.**

1. **Compare L1C images.** Simple and fast, but the difference between dates will mix the slope with the weather.
2. **Remove the air ourselves** with our own atmospheric correction program. That is a science of its own: it needs models of the air and of the terrain, and data on the haze. For our question it is an unnecessary risk of error.
3. **Take the ready-made L2A**, which ESA produces for every image with the same program, Sen2Cor.

**Our choice and why.** The third. The same correction method for every date, open and documented [S2, 1]. This is what the research plan says: Sentinel-2 L2A. But L2A is a calculation from a model, not a direct measurement of the ground. So today we see for ourselves how much Sen2Cor changes on our slope, and where.

**Where we look.** The same 300 × 300 m window inside the burn scar as last time: X 688,600–688,900, Y 4,801,800–4,802,100 (EPSG:32629). In degrees, that is from 43.3453 to 43.3481 north latitude and from −6.6731 to −6.6693 longitude. The image: Sentinel-2A, 10 April 2026, 11:29 UTC, tile T29TPJ.

**What could mislead us, and how we will notice.**

- **Cloud cover of the scene is not cloud cover of the slope.** For the image of 10 April, the L1C product gives 65.7% cloud and the L2A product 43.2% [2]. This is the share of cloud over the whole 110 × 110 km tile. Check: we look at the slope itself.
- **The cloud filter hides images.** By default, Copernicus Browser shows only images with up to 30% cloud cover [3]. Our image would not be among them. Check: we set the limit to 100% and look with our own eyes.
- **L2A corrects more than the air.** It also corrects slope illumination. The difference L1C − L2A is the sum of two corrections. Check: we see in which bands the difference is largest and compare this with what we know about the air.
- **We draw the burn scar patch on screen by eye.** The means in Copernicus Browser will be slightly different from our numbers for the exact window. Check: we compare the shape and sign of the difference, not the third decimal place.

## How to do it

### Step 1. A Copernicus Data Space account

**Why.** Copernicus Browser works only with a free account [3]. We will need the same account when we download images.

1. We open <https://browser.dataspace.copernicus.eu>.
2. At the top of the left panel we click `Login`. On the sign-in page we choose `Register` and fill in the form: name, email, password, country, field of work. We confirm the address from the email we receive.
3. We go back to <https://browser.dataspace.copernicus.eu> and sign in: `Login`, email and password.

**Check.** At the top of the left panel, next to the language selector `EN`, our name now stands in place of `Login`. Below it are the tabs `VISUALISE` and `SEARCH`.

### Step 2. We find the slope and the date

**Why.** To open the image four days after the fire: 10 April 2026.

**Data**

- Copernicus Sentinel-2A, 10 April 2026, 11:29 UTC, tile T29TPJ. Copernicus Sentinel data: free use, with the credit "Contains modified Copernicus Sentinel data (2026)" [4].

1. In the place search box at the top right we type `Bustantigo` and choose Bustantigo in Allande from the list. The burn scar is the large dark patch just east of the village.
2. We zoom in with the mouse wheel until the burn scar fills almost the whole screen.
3. On the left, in the `VISUALISE` tab, next to the date there is a cloud icon with a percentage: this is the cloud cover limit. We set it to `100%`.
4. In the date calendar we choose `2026-04-10`.

![Copernicus Browser: the burn scar near Bustantigo, 10 April 2026, cloud cover limit 100%, layer Sentinel-2 L1C, True color. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch03-03-browser-date.jpg)

**Check.** The map shows the image of 10 April. The burn scar is a dark patch; there are clouds over part of the tile, but none over the burn scar.

### Step 3. Level L1C – top-of-atmosphere reflectance

**Why.** To see what the satellite sees before the air is removed.

1. In the `DATA COLLECTIONS` section we choose `Sentinel-2`, and under it `Sentinel-2 L1C`.
2. In the `LAYERS` section we choose `True color`: `red`, `green` and `blue` as the three colours of the screen (under the name it says `Based on bands B4, B3, B2`).
3. On the `True color` layer we click `Add to` → `Add to Compare`. The compare icon in the `DATA COLLECTIONS` row now shows the number 1.

![Layer Sentinel-2 L1C, True color: the Add to button has opened Add to Compare, Add to Pins, Add to Timelapse. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch03-03-add-to-compare.jpg)

**Check.** The image is in natural colours, but grey and muted, with a bluish veil: the light of the air has been added to the light of the slope.

### Step 4. Level L2A – surface reflectance, alongside

**Why.** To put the same image, after Sen2Cor, next to L1C.

1. In `DATA COLLECTIONS` we choose `Sentinel-2 L2A`; the date stays the same, `2026-04-10`.
2. Layer `True color`, `Add to` → `Add to Compare`. The compare icon now shows 2.

   ![The same image at level L2A, True color: the colours are warmer, the burn scar is brown, the meadow green. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch03-03-l2a.jpg)

3. We click the compare icon (two arrows with the number 2) in the `DATA COLLECTIONS` row. The `COMPARE` panel opens with two layers: `Sentinel-2 L2A: True color` and `Sentinel-2 L1C: True color`.
4. The `Effect` box shows `Split`. Each layer has a `Split position` slider with two handles: they set the strip of the map the layer takes up. On `Sentinel-2 L2A` we drag the left handle to the middle: L1C stays on the left of the map, L2A is on the right. We move the handle back and forth and watch the border cross the burn scar.
5. In the `Effect` box we choose `Opacity` and move the slider: one image shows through the other.

![Comparing L1C and L2A in Split mode: on the left L1C, grey with a bluish veil; on the right L2A, the burn scar brown, the meadow green. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch03-03-compare-split.jpg)

**Check.** On the L2A side the colours are warmer and have more contrast: the burn scar is brown, the green of the meadow is richer, and the bluish veil is gone. This is what Sen2Cor removed.

### Step 5. The spectrum of a burn scar patch at both levels

**Why.** To move from the picture to numbers: how much the air changes in each band.

1. On the right-hand panel we click the area icon, a pentagon. A toolbar appears next to it; in it we choose the square, a rectangular area.
2. We draw a rectangle on a patch in the middle of the burn scar – dark, with no green spots and no roads. The area of the rectangle is shown in the same toolbar: our 300 × 300 m window is 0.09 km². It can be larger if the whole patch is dark; ours came to 0.58 km².
3. In the toolbar we click the `Spectral Explorer` icon (the name appears when we hover over it). The `Spectral explorer` window opens with a graph: the mean reflectance of the area in each Sentinel-2 band [3]. The wavelengths here are in nanometres: 1600 nm = 1.6 µm. The `Values` tab shows the same values as numbers.
4. We look at the spectrum first for `Sentinel-2 L2A`, then for `Sentinel-2 L1C` (we choose the dataset on the left; the area stays on the map). For each level we write down three numbers: the reflectance in B02 (`blue`), B08 (`NIR`) and B12 (`SWIR`). We also look at B01 and B09 by eye.

![Spectral Explorer: the mean spectrum of the burn scar patch at level L2A; wavelengths in nanometres. Contains modified Copernicus Sentinel data (2026)](../../images/ch03-03-spectral-l2a.jpg)

![Spectral Explorer: the same patch at level L1C; the dip around 1375 nm is band B10. Contains modified Copernicus Sentinel data (2026)](../../images/ch03-03-spectral-l1c.jpg)

**Check.** In B01 and B02 the L1C reflectance is higher than L2A, about twice as high or more. In B09 and B12 it is the other way round: L1C is lower. Ours, read from the graphs by eye, L1C and L2A: B02 0.09 and 0.04, B08 0.09 and 0.10, B12 0.12 and 0.17.

### Step 6. We work out what Sen2Cor removed

**Why.** To compare our numbers with the exact calculation for the window and understand where the difference comes from.

For comparison, here are the means over all pixels of the same window: 900 pixels of 10 m, 225 of 20 m and 25 of 60 m. These are ready-made numbers, for explanation; we will learn to read the product files pixel by pixel ourselves when we open the downloaded images. The means:

| Band | Where | L1C | L2A | L1C − L2A |
|---|---|---|---|---|
| B01 | `visible`, 0.443 µm | 0.118 | 0.038 | +0.080 |
| B02 | `blue`, 0.493 µm | 0.090 | 0.039 | +0.051 |
| B04 | `red`, 0.665 µm | 0.062 | 0.054 | +0.008 |
| B08 | `NIR`, 0.833 µm | 0.080 | 0.091 | −0.011 |
| B09 | `NIR`, 0.945 µm | 0.039 | 0.104 | −0.065 |
| B10 | `SWIR`, 1.374 µm | 0.004 | — | — |
| B12 | `SWIR`, 2.202 µm | 0.125 | 0.168 | −0.043 |

![Spectrum of the window inside the burn scar, 10 April 2026: at the top of the atmosphere (L1C, red) and at the surface (L2A, blue). Data: Copernicus Sentinel-2 (2026), means over the window's pixels](../../images/ch03-03-toa-surface.svg)

1. We divide on the calculator: B02 L1C / L2A = 0.090 / 0.039 ≈ 2.3. In `blue` the air contributed more light than the slope itself.
2. We divide our own Spectral Explorer numbers the same way. The ratio should be of the same order – about 2.
3. We look at B09 (0.945 µm): L1C 0.039, L2A 0.104. Water vapour absorbs here, and less than half the light reaches the satellite.
4. We look at B10 (1.374 µm): 0.004, almost zero. Light from the slope does not reach this band, and there are no cirrus clouds over the burn scar.
5. On 10 April the sun stood 52° above the horizon (38° from the vertical), in the south-south-east (azimuth 155°). Our slope faces west (explanation, calculated from the 2 m terrain model: mean aspect of the window 262°, slope 23°). Level ground receives a share cos 38° = 0.788 of the sunlight; our slope receives 0.653 on average (also an explanation, calculated from the 2 m terrain model). 0.653 / 0.788 = 0.83: the slope received 17% less light. Sen2Cor corrected this too, and that accounts for part of the gain in B08 and B12.

**Check.** At L2A the reflectance in `SWIR`, 2.202 µm (0.168), is higher than in `NIR`, 0.833 µm (0.091), almost twice as high. This is how a burn scar behaves on the USGS curve. At L1C the difference is smaller (0.125 and 0.080): the air blurs the signature of the burn scar.

### Step 7. We write down the image comparability rule

We open `bustantigo/log.txt` and add at the end:

```
## Atmosphere and processing levels — <today's date>
- Copernicus Data Space account; Copernicus Browser
- Sentinel-2A, 2026-04-10 11:29 UTC, tile T29TPJ; scene clouds L1C 65.7 %, L2A 43.2 %; over the burn: none
- window mean, L1C / L2A: B01 0.118/0.038, B02 0.090/0.039, B04 0.062/0.054, B08 0.080/0.091,
  B09 0.039/0.104, B10 0.004/-, B12 0.125/0.168
- my Spectral Explorer, L1C / L2A: B02 ... / ..., B08 ... / ..., B12 ... / ...
- comparability rule: compare dates only in L2A (surface reflectance), same processing (Sen2Cor),
  same season and similar sun; clouds judged over the slope, not over the scene
```

In place of `...` we write our own numbers from Spectral Explorer. We save `log.txt`.

## What we got and what it means

The air changes the numbers in every band, and in different ways.

- **At short wavelengths the air adds light.** In `blue` there is 0.090 at the top of the atmosphere and 0.039 at the surface: more than half the light that reached the satellite was scattered by the air itself. That is why L1C looks grey-blue.
- **Where water vapour absorbs, the air takes light away.** In B09, 0.039 reached the satellite instead of 0.104.
- **In `NIR` and `SWIR`, L1C is darker than L2A.** Part of the light is absorbed by the air, and part never reached the slope, which is turned away from the sun; Sen2Cor corrected both.
- **The burn scar signature is sharper on L2A.** The ratio `SWIR` / `NIR` is 0.168 / 0.091 ≈ 1.9 for L2A and 0.125 / 0.080 ≈ 1.6 for L1C. It is precisely on this difference that we will build the burn scar map.

**The image comparability rule** – the result of the lesson for the project:

1. We compare dates only at level L2A, surface reflectance.
2. All images are processed by the same program, Sen2Cor.
3. The same season and a similar sun: April with April. Sen2Cor corrects slope illumination with a terrain model, but the correction is not perfect.
4. We judge clouds over the slope, not by the percentage for the scene.

**The limits of the result.** One image and one window. We have not checked how wrong Sen2Cor is on our steep slopes: for that we would need measurements on the ground on the day of acquisition. Sen2Cor's terrain model is 30 m, ours is 2 m, so on the small folds of the slope its illumination correction will be coarser.

## Three questions

1. Why can we not use L1C to compare two dates, even when there are no clouds over the slope?

   :::{dropdown} Answer
   In L1C every pixel holds both the slope and the air. The air differs from day to day: haze, water vapour. The difference between two L1C images mixes a change on the slope with a change in the weather.
   :::

2. Why is the difference L1C − L2A largest in `blue` and not in `red`?

   :::{dropdown} Answer
   The air scatters short wavelengths most. In `blue` a lot of the air's own light reaches the satellite – in our case more than the light of the slope.
   :::

3. Why is the L1C reflectance in `NIR` and `SWIR` lower than L2A, when the air seems only to add light?

   :::{dropdown} Answer
   At long wavelengths the air scatters little, but it absorbs – water vapour, especially around 0.94 µm. And our slope is turned away from the sun: it received 17% less light than level ground. Sen2Cor corrected both the absorption and the illumination.
   :::

## Why we can trust it

- **The numbers come from ESA's products themselves.** Both levels are the same image; the file values are converted to reflectance as the product metadata prescribes (an offset of −1000, then division by 10,000) [2].
- **You checked it yourself** in Spectral Explorer: in `blue` L1C is higher than L2A, in B09 and `SWIR` it is lower. The direction of the difference matches our calculation.
- **The physics fits.** The air scatters short wavelengths most [CC], and our difference is largest in B01 and B02. Water vapour absorbs around 0.94 µm, and B09 drops on L1C. B10 is almost zero: that is how the cirrus band is designed.
- **The arithmetic, on the calculator:** 0.090 / 0.039 ≈ 2.3; cos 38° ≈ 0.788; 0.653 / 0.788 ≈ 0.83.
- **What has not been checked.** How accurate Sen2Cor itself is on our slope. That is checked against ground measurements, and we have none.

## Worth knowing

The same image has two different cloud percentages: L1C 65.7%, L2A 43.2% [2]. Clouds in these products are detected by different algorithms, and each writes its own percentage for the whole tile. Yet over our burn scar the L2A class map did not find a single cloud pixel: it put the burn in the classes `NOT_VEGETATED` (no vegetation) and `CAST_SHADOWS`, terrain shadows; in the product metadata these classes are called `SC_NOT_VEGETATED` and `SC_CAST_SHADOW` [S2]. There is no shadow in the window: the slope is lit, the burn scar is simply dark. To Sen2Cor a dark burn scar looks like a shadow; we will come back to this when we make cloud masks and learn to read this class map ourselves.

## Programmer's tips

- **First look, then download.** Copernicus Browser shows an image and its spectrum without downloading gigabytes.
- **The cloud cover limit is a filter, not an assessment.** It hides images by the percentage for the whole scene. For a single slope we set it to 100% and look with our own eyes.
- **`Add to Compare` and `Split`** are a quick way to see the difference between two images, two levels or two dates.
- **The ratio of two numbers tells more than their difference.** "Twice as much" is clear at once and does not depend on whether the surface is bright or dark.

## New terms

| Term | What it is |
|---|---|
| Atmospheric correction | a calculation that removes the contribution of the air from an image |
| Top-of-atmosphere reflectance (TOA) | the light that reached the satellite from the slope and from the air, divided by the sunlight above the atmosphere |
| Surface reflectance | the reflectance of the surface itself, without the air; it used to be called bottom-of-atmosphere, BOA |
| Processing level | what has already been done to an image: L1C is fitted to the map, L2A is also free of the air |
| Sen2Cor | ESA's program that makes L2A from L1C |
| Haze | particles in the air – dust, smoke, salt, droplets – that scatter light, including towards the satellite |
| Scattering | what the air does with light: gas molecules and particles send it in all directions. A surface – a leaf, the ground, a burn scar – reflects light |
| AOT (aerosol optical thickness) | the thickness of the haze as estimated by Sen2Cor |
| SCL (scene classification) | the map of pixel classes in L2A: cloud, shadow, vegetation, water, snow… |
| Copernicus Data Space Ecosystem | the EU service that holds all Sentinel images; Copernicus Browser is its viewing window |

## Possible mistakes

**10 April is missing from the calendar.** The cloud cover limit is still at 30%. Set it to `100%`.

**Both halves in `Split` mode look the same.** The same dataset has been added to the comparison twice. Check the layer names in the compare panel: they should be `L1C` and `L2A`.

**Spectral Explorer shows the spectrum of green grass, not of a burn scar.** The area has caught the meadow beyond the edge of the burn scar. Draw a smaller, darker patch.

**Spectral Explorer does not open.** It works only for Sentinel-2 images and only with a drawn area [3].

## Try it on your own data

Find your own slope, field or forest in Copernicus Browser on a clear day and compare L1C and L2A in `Split` mode. Draw an area for Spectral Explorer. How many times higher is L1C than L2A in `blue`? Try a day with haze in the mountains, or with smoke after a forest fire: the difference will be larger.

## Three exercises

1. Open the same slope in Copernicus Browser on 3 April 2026, three days before the fire, at level L2A. Draw the same area and write down the reflectance in B08 and B12 from Spectral Explorer. What changed after the fire?

   :::{dropdown} Answer
   On 3 April (a Sentinel-2B image) B08 is higher than B12: more in `NIR` than in `SWIR`, which is how living vegetation reflects. On 10 April it is the other way round; from the window means in the table of step 6, B08 0.09, B12 0.17. The fire removed the green: `NIR` dropped, `SWIR` rose. Your numbers from Spectral Explorer will be close, but not the same: the area was drawn by eye.
   :::

2. Using the table in step 6: how many times more does a fresh oak leaf from the USGS library reflect in `NIR`, 0.833 µm, than our burn scar at level L2A?

   :::{dropdown} Answer
   0.85 / 0.091 ≈ 9.3 times. The burn scar near Bustantigo reflects more in `NIR` than the USGS burn sample (0.04): a 10 m pixel also holds stems that did not burn completely, rock and bare ground.
   :::

3. A south-facing slope, under the same sun, receives more light than level ground. What sign will the illumination correction in L2A have for such a slope?

   :::{dropdown} Answer
   The opposite one: on a sunny slope L1C is brighter than it would be on level ground, and Sen2Cor lowers the reflectance. That is why north- and south-facing slopes cannot be compared on L1C, and on L2A only with care: the correction from the terrain model is not perfect.
   :::

## What we can do now

- Open Sentinel-2 images in Copernicus Browser by place and date, and remove the cloud filter.
- Tell L1C from L2A: top-of-atmosphere reflectance and surface reflectance.
- Compare two images in `Split` mode and read the mean spectrum of an area in Spectral Explorer.
- Explain where the air adds light, where it takes light away, and why.
- State the condition under which images from different dates can be compared.

## What we saved

| File | Where |
|---|---|
| Copernicus Data Space account | email and password – kept by you |
| the entry for this lesson and the image comparability rule | `bustantigo/log.txt` |

## Sources

Background reading [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.4 Interactions with the Atmosphere. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/interactions-atmosphere> – accessed 11 December 2026.

[S2] ESA, Copernicus SentiWiki. Sentinel-2 Processing: Level-1C (top-of-atmosphere reflectance) and Level-2A (surface reflectance; Sen2Cor: haze from dark areas or CAMS, water vapour from B8A and B9, cirrus clouds from B10, terrain from Copernicus DEM 30 m, SCL). <https://sentiwiki.copernicus.eu/web/s2-processing> – accessed 11 December 2026.

1. Main-Knorn, M., Pflug, B., Louis, J., Debaecker, V., Müller-Wilm, U., Gascon, F. (2017). Sen2Cor for Sentinel-2. *Proceedings of SPIE* 10427, Image and Signal Processing for Remote Sensing XXIII, 1042704. DOI 10.1117/12.2278218. Open manuscript: <https://elib.dlr.de/117678/>
2. Copernicus Sentinel-2A, 10 April 2026, tile T29TPJ: `S2A_MSIL1C_20260410T112131_N0512_R037_T29TPJ_20260410T181507` and `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511`, metadata files `MTD_MSIL1C.xml` and `MTD_MSIL2A.xml` (processing baseline 05.12; cloud cover 65.7% and 43.2%). Copy in the open Google Cloud storage: <https://console.cloud.google.com/storage/browser/gcp-public-data-sentinel-2> – accessed 11 December 2026.
3. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (account, `VISUALISE`, `Add to Compare`, `Split`, `Opacity`, area of interest, `Spectral Explorer`; default cloud cover limit 30%). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> – accessed 11 December 2026.
4. European Commission. Legal notice on the use of Copernicus Sentinel Data and Service Information. <https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice> – accessed 11 December 2026.
