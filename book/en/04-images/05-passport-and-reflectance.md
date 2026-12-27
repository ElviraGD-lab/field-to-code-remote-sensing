---
title: "4.5 Image metadata: the sun and the number as reflectance"
---

> **Research route.** Stage 4 of 8 – comparable images. The metadata are read. Today we turn the number in the file into reflectance. All the indices that follow are calculated from reflectance.

## Where we are

We have opened both images of the pair in SNAP and read in their metadata how they were taken. They can be compared: the level, the processing, the orbit and the grid all match.

The metadata holds two more things that we will need in every lesson from now on.

- **Where the sun was.** The sun decides how much light each slope received. We made the hillshade with a "sun" that we placed ourselves, wherever suited the eye. Now we find out where the real sun stood.
- **How to read the numbers.** We say that a band holds reflectance – a share of light from 0 to 1. But if we open a band file, we find numbers like 3367. How one becomes the other is also recorded in the metadata.

The question of the lesson: **where was the sun when our slope was imaged, and how does a number in the file become reflectance?**

## What we will have at the end

- The sun's two angles on 3 and 10 April, read in the metadata, and an understanding of what they mean for our slopes.
- The rule by which a number from the file becomes reflectance. We will find it twice: in the metadata and in SNAP.
- The reflectance of one burn scar pixel before and after the fire, calculated with our own hands.

## Before we start

- SNAP with the products `[1]` (3 April) and `[2]` (10 April) open. If SNAP is closed, we open them again as last time: `File` → `Open Product...` → the file `MTD_MSIL2A.xml` in the product folder.
- The project `bustantigo.qgz` in QGIS.
- A calculator.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** From here on we will calculate indices from the images and the burn scar map, and later the greenness of grass on images of different years. All of this is calculated from reflectance. If a number is converted to reflectance wrongly, the error ends up in every pixel of every image.

The sun matters for a different reason. The satellite sees the same shrub differently on a slope facing the sun and on a slope turned away from it: the first lighter, the second darker. Our burn scar lies on a ridge, and the fire went over both sides of it. So we need to know which side was better lit on the day of the image.

### How the position of the sun is given

The position of the sun in the sky is given by two angles (figure 1).

**Sun height** – how far the sun has risen above the horizon. 0° – the sun is on the horizon; 90° – straight overhead. We have already set the height of a "sun" when we made the hillshade: there it was 45°.

**Zenith angle** – the same thing, only measured from the top: how far the sun is from the point straight overhead. The zenith angle and the height always add up to 90°. Sentinel-2 metadata records the zenith angle, so we need to know it.

**Azimuth** – in which direction on the horizon the sun is. It is measured from north, clockwise, exactly like the aspect of a slope: 90° is east, 180° south. So the sun's azimuth and the aspect of a slope can be compared directly.

![Figure 1. The sun's two angles on 10 April 2026 at 11:29 UTC. Left, side view: the height of 52° is measured from the horizon, the zenith angle of 38° from the vertical; together they make 90°. Right, view from above: the azimuth of 155° is measured from north, clockwise – the sun is in the south-south-east](../../images/ch04-05-sun-angles.svg)

### How the number is stored in the file

Reflectance is a fraction, for example 0.2367. Storing fractions is expensive: 4 bytes per pixel. A whole number fits in 2 bytes. So ESA does what a shop does with prices: instead of 23.67 euros it writes 2367 cents. Reflectance is multiplied by 10,000 and stored as a whole number: 0.2367 becomes 2367. This number in the file is called the **DN** (digital number).

There is one complication. Whole numbers in the file cannot be negative, but reflectance sometimes is. Over very dark surfaces, such as water or deep shadow, it sometimes comes out slightly below zero after the atmospheric correction. This is instrument noise and the imprecision of the correction. So as not to lose such values, since 25 January 2022 ESA has shifted the start of the scale: zero reflectance is now stored not as 0 but as 1000. This shift is called the **offset** [1, 2]. The number 0 in the file was kept for "no data".

Hence the conversion rule (figure 2):

```
reflectance = (DN - 1000) / 10000
```

First we subtract 1000 – removing the shift. Then we divide by 10,000 – removing the "cents".

![Figure 2. Two scales: the number in the file above, reflectance below. Zero reflectance corresponds to the number 1000; the numbers from 1 to 999 are the negative reflectance of very dark surfaces; 0 is no data. Our burn scar pixel: 3367 → 0.237 (3 April) and 1461 → 0.046 (10 April)](../../images/ch04-05-number-ruler.svg)

### What could mislead us

- **A bare number instead of reflectance.** QGIS knows nothing about the rules of Sentinel-2 and shows the number from the file as it is: 3367, not 0.237. This is easy to notice: reflectance is never greater than 1, while the numbers in the file run into thousands.
- **A forgotten offset.** If we only divide by 10,000 and do not subtract 1000, every reflectance comes out 0.1 higher than the true value. We will see what that leads to on our own pixel.
- **Old images.** Images processed before 25 January 2022 have no offset, and for them the rule is different: simply divide by 10,000 [3]. Later ESA reprocessed the archive with newer software versions [4], so images from past years come in both forms. This matters to us: for the history of the slope we will take images from many years. So for every image we read the rule in its own metadata, every time.

## How to do it

### Step 1. Where the sun was

**Why.** To read the sun's two angles in the metadata of our tile.

The angles are in the tile metadata, next to the coordinate reference system we read last time.

1. In `Product Explorer` we open `[1]` → `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` → `Geometric_Info`.
2. Inside are two branches: `Tile_Geocoding` (we have opened it already) and `Tile_Angles` – "the tile angles". We open `Tile_Angles` by clicking the triangle to its left.
3. Inside `Tile_Angles` the first row is `Sun_Angles_Grid`, the second `Mean_Sun_Angle`, "the mean sun angle". Below comes a long list, `Viewing_Incidence_Angles_Grids`: these are the angles at which the instrument itself was looking. We do not need them today.
4. We double-click `Mean_Sun_Angle`. A tab `[1] Mean_Sun_Angle` opens on the right.
5. The same for the second image: `[2]` → `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` → `Geometric_Info` → `Tile_Angles` → double-click `Mean_Sun_Angle`.

**Check.** Each tab has two rows:

| Row | 3 April | 10 April | What it is |
|---|---|---|---|
| `ZENITH_ANGLE` | `40.71…` | `38.02…` | zenith angle, degrees |
| `AZIMUTH_ANGLE` | `155.78…` | `155.40…` | azimuth, degrees |

![The Mean_Sun_Angle tab of the 3 April product in SNAP: ZENITH_ANGLE 40.7100722089447, AZIMUTH_ANGLE 155.789627347366](../../images/ch04-05-mean-sun-angle.jpg)

We convert the zenith angle into height: 90° − 40.7° = 49.3° on 3 April and 90° − 38.0° = 52.0° on 10 April. The sun stood roughly halfway between the horizon and the zenith. In a week, at the same hour, it rose by 2.7°: it is spring, and the days are getting longer.

An azimuth of 155° is south-south-east. That is the direction in which we looked for the sun when we told a cloud shadow from the burn scar.

Why is the angle called the mean? The tile is a 110 × 110 km square, and the sun stands slightly differently over its different edges. The metadata records the mean over the whole tile. Over our slope the angle may differ from the mean by a fraction of a degree; for precise work the metadata also holds the grid of angles `Sun_Angles_Grid`, with a step of 5 km. The mean is enough for us.

### Step 2. What the sun means for our slopes

**Why.** To understand which slopes were better lit on the day of the image, and which worse.

There is nothing to click here: we calculate on a calculator.

When we made the hillshade, we learned what the illumination of a slope depends on: how squarely the rays strike it. A slope turned towards the sun takes the rays almost head-on. A slope turned away from the sun gets them at a glancing angle. We work this out for the real sun of 10 April and for a slope as steep as our terrain cell, 26°. We compare each direction with level ground nearby: we take its illumination as 100%.

We already know the formula from the hillshade: cos(i) = sin(h) · cos(s) + cos(h) · sin(s) · cos(a − e). Here h is the sun's height, a its azimuth, s the steepness of the slope and e its aspect. In the hillshade we used a conventional sun; now we use the real one: h = 52.0°, a = 155.4° (tile metadata, 10 April). The steepness is s = 26°.

1. Two numbers that do not depend on the direction: sin(52.0°) · cos(26°) = 0.788 · 0.899 = 0.708 and cos(52.0°) · sin(26°) = 0.616 · 0.438 = 0.270.
2. Level ground: steepness 0, and cos(i) = sin(52.0°) = 0.788. That is our 100%.
3. A slope facing south, e = 180°: cos(155.4° − 180°) = cos(−24.6°) = 0.909. cos(i) = 0.708 + 0.270 · 0.909 = 0.954. Compared with level ground: 0.954 / 0.788 = 1.21, that is, 121%.
4. A slope facing north, e = 0°: cos(155.4°) = −0.909. cos(i) = 0.708 − 0.270 · 0.909 = 0.463; 0.463 / 0.788 = 0.59, that is, 59%.
5. Our cell, e = 230°: cos(155.4° − 230°) = cos(−74.6°) = 0.266. cos(i) = 0.708 + 0.270 · 0.266 = 0.780; 0.780 / 0.788 = 0.99, that is, 99%.

The other directions are worked out the same way; all eight are gathered in figure 3.

![Figure 3 (the same formula for all eight directions). How much sunlight a 26° slope receives depending on which way it faces; 10 April 2026, 11:29 UTC; 100% is level ground nearby. Slopes facing south and south-east receive about 120%, east 104%, south-west 102%, west 76%, north and north-west 58–59%](../../images/ch04-05-sun-on-slopes.svg)

What the figure shows:

- **A slope facing the sun** (south, south-east) receives more light than level ground: about 120%.
- **A slope side-on to the sun** (east, south-west) receives about the same as level ground.
- **A slope with its back to the sun** (north, north-west) receives a little over half.

Our cell faces south-west, 230°. It received 99% – almost the same as level ground.

And one observation that is easy to miss. In the hillshade we put the "sun" in the north-west, and the western side of our ridge came out light and the eastern side dark. The real sun stood in the south-south-east, and everything was the other way round: the eastern side of the ridge received 104%, the western 76% (the same formula with e = 90° and e = 270°). A hillshade is for seeing the shape of the terrain. To find out how much light a slope received on the day of the image, we need the real sun.

Why does this matter for the study? The same heather on a north-facing slope received almost half as much direct sunlight as on a south-facing one, and in the image it will be darker. Level L2A partly corrects for this: the Sen2Cor program takes the terrain into account using the Copernicus DEM elevation model with a 30 m grid: that is what the metadata of our products record, field `PRODUCTION_DEM_TYPE` = `CopernicusDEM30` [5, 6]. But a 30 m model cannot see the small steps that our 2 m model sees, and the difference is not fully removed. That is why we compare burnt with unburnt within the same aspect classes: north with north, south with south. This is written in our study plan.

### Step 3. The conversion rule in the product metadata

**Why.** To find the two numbers of the rule in the metadata: what to divide by and how much to subtract.

1. In `Product Explorer` we open `[2]` → `Metadata` → `Level-2A_User_Product` → `General_Info`.
2. We double-click `Product_Image_Characteristics`, "the image characteristics". A tab `[2] Product_Image_Characteristics` opens.
3. At the top there are many `PHYSICAL_GAINS` rows. They are for a different conversion; we do not need them. We scroll down to the row `QUANTIFICATION_VALUES_LIST` and open it with its triangle.

**Check.** The first row inside is `BOA_QUANTIFICATION_VALUE`, with the value `10000`. This is the number we divide by. `BOA` (bottom of atmosphere) means "at the surface, beneath the atmosphere", that is, L2A reflectance.

4. We open the row `BOA_ADD_OFFSET_VALUES_LIST`.

**Check.** Inside are the rows `BOA_ADD_OFFSET`, each with `-1000`. This is the offset, one row for each band of the instrument. So the offset is the same in every band.

5. In the same way we open `Product_Image_Characteristics` for `[1]`.

**Check.** 3 April has the same numbers: `10000` and `-1000`.

![Product_Image_Characteristics in SNAP: in QUANTIFICATION_VALUES_LIST, BOA_QUANTIFICATION_VALUE 10000; in BOA_ADD_OFFSET_VALUES_LIST, thirteen BOA_ADD_OFFSET rows with the value -1000](../../images/ch04-05-product-image-characteristics.jpg)

In the metadata the rule is written like this: add the offset and divide by the scale. The offset is negative, so "add −1000" is the same as "subtract 1000". We get our rule: (DN − 1000) / 10,000.

### Step 4. The same rule inside SNAP

**Why.** To check that SNAP, which will convert the numbers for us, uses the same rule.

1. In `Product Explorer` we open `[2]` → `Bands` and click once on the band `B8A`.
2. Menu `Analysis` → `Information`.

**Check.** The `Information` window shows information about the band. We are interested in four rows:

| Row | Ours | What it is |
|---|---|---|
| `Raw data type:` | `uint16` | how the number is stored in the file: a whole number, 2 bytes |
| `Geophysical data type:` | `float32` | what SNAP shows: a fraction |
| `Scaling factor:` | `1.0E-4` | what SNAP multiplies the number from the file by: 0.0001 |
| `Scaling offset:` | `-0.1` | what SNAP adds after multiplying |

The notation `1.0E-4` means 1.0 × 10⁻⁴, that is, 0.0001.

![The Information window for band B8A of the 10 April product in SNAP: Raw data type uint16, Geophysical data type float32, Scaling factor 1.0E-4, Scaling offset -0.1](../../images/ch04-05-b8a-information.jpg)

SNAP calculates: number × 0.0001 − 0.1. It looks like a different rule, but it is the same one. Multiplying by 0.0001 is the same as dividing by 10,000. And 0.1 is our 1000, also divided by 10,000. We check it on the number 3367 – we will soon see it in the file ourselves:

```
metadata: (3367 - 1000) / 10000 = 0.2367
SNAP:      3367 * 0.0001 - 0.1  = 0.3367 - 0.1 = 0.2367
```

The answer is the same. So when SNAP shows a band, it shows true reflectance, with the offset applied.

### Step 5. The number in the file

**Why.** To see with our own eyes the number that is stored in the file. QGIS will show it: it reads the file as it is.

**Data**

- Band `B8A`, 3 April: in the product folder `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE` → `GRANULE` → `L2A_T29TPJ_A047396_20260403T112705` → `IMG_DATA` → `R20m` → `T29TPJ_20260403T112109_B8A_20m.jp2`.
- Band `B8A`, 10 April: in the product folder `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE` → `GRANULE` → `L2A_T29TPJ_A056405_20260410T112408` → `IMG_DATA` → `R20m` → `T29TPJ_20260410T112131_B8A_20m.jp2`.
- Both product folders are in `bustantigo/data/s2_<date>/`.

1. We open `bustantigo.qgz` in QGIS.
2. Menu `Layer` → `Add Layer` → `Add Raster Layer…` Keyboard: macOS – `Cmd+Shift+R`; Windows and Linux – `Ctrl+Shift+R`. The `Data Source Manager` window opens on the `Raster` tab.
3. `Source Type`: `File` is selected. We leave it.
4. In the `Raster dataset(s)` box we click `…` and follow the path of the first file from the `Data` list. We choose `T29TPJ_20260403T112109_B8A_20m.jp2`, click `Open`, then `Add`.
5. We click `…` again, follow the path of the second file, choose `T29TPJ_20260410T112131_B8A_20m.jp2`, and click `Open`, `Add` and `Close`.

Two layers have appeared in the `Layers` panel: `T29TPJ_20260403T112109_B8A_20m` and `T29TPJ_20260410T112131_B8A_20m`. Each is the whole tile in shades of grey.

6. Right-click the layer `T29TPJ_20260410T112131_B8A_20m` → `Properties…` → the `Information` tab. We look at the `Data type` row in the `Information from provider` section.

**Check.** `Data type` is `UInt16 - Sixteen bit unsigned integer`: an unsigned whole number, 16 bits, that is, 2 bytes. This is what SNAP called `uint16`. We close the window.

7. We move the map to a point in the middle of the burn scar. At the bottom of the QGIS window, in the `Coordinate` box, we delete what is there, type `688550,4802050` and press Enter. In the `Scale` box we type `1:2000` and press Enter again. This point is the centre of one pixel of band `B8A`; the fire burned hard here.
8. We switch on the `Identify Features` tool. At the bottom of the `Identify Results` panel, the `Mode` list should show `Top Down`.
9. We click exactly in the centre of the map.

**Check.** In the `Identify Results` panel we open the blocks of the two new layers. The names in the panel are cut short: `T29TPJ_2…`. On top is the layer we added last – 10 April; below it, 3 April. We read the `Band 1` row:

| Layer | `Band 1` |
|---|---|
| `T29TPJ_20260410T112131_B8A_20m` (top) | `1461` |
| `T29TPJ_20260403T112109_B8A_20m` (bottom) | `3367` |

Further down, in the `(Derived)` section, both show `Column` 4427 and `Row` 4898: this is the same pixel in the two images.

![QGIS: band B8A close up, 20 m pixels; in the Identify Results panel, the top layer (10 April) shows Band 1 1461, the bottom one (3 April) 3367, Column 4427, Row 4898. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-05-identify.jpg)

Here it is, the number from the file. Thousands, not fractions of one: this is not reflectance yet.

### Step 6. We convert the number into reflectance

**Why.** To get the reflectance with our own hands, and understand what it tells us.

We calculate by the rule:

```
3 April:  (3367 - 1000) / 10000 = 2367 / 10000 = 0.2367
10 April: (1461 - 1000) / 10000 =  461 / 10000 = 0.0461
```

**Check.** The pixel's reflectance in `B8A` (`NIR`): 0.237 before the fire and 0.046 after it. We would get the same numbers if we read this pixel in SNAP (figure 4, left).

What these numbers tell us. After the fire the reflectance in `NIR` fell fivefold: of 0.237, only 0.046 is left, that is, 19% of what it was. That is how it should be: a living leaf reflects `NIR` well, a burn scar poorly. We compare this with what we measured in Copernicus Browser on 10 April: the middle of the burn scar had 0.067 in `B8A`, the unburnt slope 0.341. After the fire, our pixel is like the burn scar.

Now we see what would happen if we forgot the offset and only divided by 10,000:

```
3 April:  3367 / 10000 = 0.3367   (instead of 0.2367)
10 April: 1461 / 10000 = 0.1461   (instead of 0.0461)
```

Both numbers grew by 0.1. But something worse happened: the share changed. With the correct rule, 19% of the reflectance was left after the fire; with the offset forgotten, 43% (figure 4, right). The fire would look half as strong as it really was. And the burn indices we are heading towards are calculated precisely from such ratios between bands.

![Figure 4. Left: one and the same pixel – 3367 in the file; the metadata rule (−1000, ÷ 10,000) and the SNAP rule (× 0.0001 − 0.1) give the same reflectance, 0.2367. Right: the reflectance of a burn scar pixel before and after the fire; with the offset, 19% is left after the fire, without it 43%, and the fire looks half as strong](../../images/ch04-05-one-pixel.svg)

### Step 7. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Image metadata: sun and reflectance — <today's date>
- sun (Mean_Sun_Angle, tile metadata): 3 April zenith 40.71, azimuth 155.79; 10 April zenith 38.02, azimuth 155.41
- sun height = 90 - zenith: 49.3 (3 April), 52.0 (10 April); sun in the south-south-east
- light on a 26 deg slope, 10 April, flat ground = 100%: facing S or SE about 120%, E 104%, SW 102%, W 76%, N 59%; our cell (SW) 99%
- rule (both metadata files): BOA_QUANTIFICATION_VALUE 10000, BOA_ADD_OFFSET -1000 in all bands
- reflectance = (DN - 1000) / 10000; SNAP B8A: scaling factor 1.0E-4, offset -0.1 -> the same rule
- B8A at the burn point 688550, 4802050 (QGIS Identify, column 4427, row 4898): DN 3367 -> 0.2367 (3 April), DN 1461 -> 0.0461 (10 April); 19% left after the fire
- offset forgotten: 0.3367 and 0.1461 -> 43% left instead of 19%; read the rule in the metadata of every image
```

We keep the two `B8A` layers in QGIS: we will need them again.

## What we got and what it means

We read two things in the metadata that we will rely on from now on.

**The sun.** On both days it stood in the south-south-east, about 50° above the horizon. Slopes facing south and south-east received more light than level ground. North-facing ones, a little over half. The eastern side of our ridge was better lit than the western. That is why we compare burnt with unburnt within the same aspect.

**The numbers.** A number in the file is not yet reflectance. Reflectance comes from the rule (DN − 1000) / 10,000. This rule is recorded in the metadata, and SNAP calculates by it too. From here on we will take reflectance from SNAP – we have checked it. But for images from past years we read the rule in the metadata each time: not every image has an offset.

**The limits of the result.** We calculated the light on each side for a slope of one steepness, 26°, and for one moment – 10 April at 11:29. The reflectance was calculated for one pixel in one band. What this pixel tells us about the vegetation, we do not know yet.

## Three questions

1. The sun height is 52°. What is the zenith angle?

   :::{dropdown} Answer
   90° − 52° = 38°. The height is measured from the horizon, the zenith angle from the point overhead; together they make 90°.
   :::

2. Why does the file hold 3367 and not 0.2367?

   :::{dropdown} Answer
   A whole number takes 2 bytes in the file, a fraction 4. So reflectance is stored as a whole number: multiplied by 10,000 and shifted by 1000 on the scale, so that negative values fit too. The reverse rule is in the metadata.
   :::

3. Why is a north-facing slope darker in the image than a south-facing one, even if the same thing grows on both?

   :::{dropdown} Answer
   At the moment of acquisition the sun stood in the south. The south-facing slope took the rays almost head-on and was better lit; the north-facing one got them at a glancing angle. On 10 April a 26° slope facing south received about 120% of the light of level ground, one facing north about 59%.
   :::

## Why we can trust it

- **The rule was found in two places.** The metadata (−1000, ÷ 10,000) and SNAP (× 0.0001 − 0.1) give the same result on the number 3367: 0.2367.
- **The illumination of the slopes comes from the same formula as the hillshade.** We worked out south, north and our cell on a calculator; the other directions in the figure come from the same formula. We checked the formula itself when we made the hillshade: for our cell and the hillshade "sun", the calculation gave 170, and QGIS showed 170.
- **The reflectance is reasonable.** It lies between 0 and 1, and after the fire it fell in `NIR`, as it should for a burn scar.

## Worth knowing

The satellite on orbit 37 passes over our slope at the same time every time, around 11:29 UTC. But at that moment the sun stands very differently in different months. On 21 June it rises to 67°, on 10 April to 52°, on 21 December to only 22° [7].

We take a north-facing slope of 26° (figure 5). In June and April the rays fall on it from above. In December the sun stands at 22°, lower than the slope is inclined. The rays pass over it, and the whole slope is in its own shadow. The rule is simple: **if the sun is lower than the steepness of the slope, a slope turned away from the sun receives no direct light at all.**

![Figure 5 (sun heights from the NOAA Solar Calculator [7]). Sun height at 11:29 UTC and a north-facing slope of 26°: on 21 June (67°) and 10 April (52°) the rays fall on the slope; on 21 December (22°) the ray passes over the slope, and the slope is in its own shadow. The figure is approximate: on 21 December the sun's azimuth is 166°](../../images/ch04-05-sun-seasons.svg)

So for the history of the slope we will compare images from the same time of year. A winter image of a north-facing slope will tell us more about shadow than about vegetation.

## Programmer's tips

- **Metadata first.** Before calculating anything from an image, find the scale and the offset in its metadata. It takes a minute, and a mistake in the rule spoils everything calculated after it.
- **SNAP shows reflectance, QGIS the number from the file.** If one program shows 0.237 and the other 3367, it may be the same pixel.
- **`Analysis` → `Information` on a band** shows the rule by which SNAP converts the numbers.
- **The sun's azimuth and a slope's aspect are measured the same way**, from north, clockwise. If they are close, the slope faces the sun. If they differ by 180°, the slope is turned away.

## New terms

| Term | Plain explanation |
|---|---|
| Sun height | how many degrees the sun has risen above the horizon |
| Sun zenith angle | how many degrees the sun is from the point straight overhead; height + zenith angle = 90° |
| Sun azimuth | in which direction on the horizon the sun is; from north, clockwise, like aspect |
| `Mean_Sun_Angle` | the mean sun angle over the tile, in the tile metadata |
| Number in the file, DN | the whole number in which a band is stored in the file; it is not yet reflectance |
| Scale (`BOA_QUANTIFICATION_VALUE`) | what to divide the number from the file by; for Sentinel-2 L2A it is 10,000 |
| Offset (`BOA_ADD_OFFSET`) | a shift of the scale so that negative reflectance can be stored; −1000 since 25 January 2022 |
| `uint16`, `UInt16` | an unsigned whole number, 2 bytes, from 0 to 65,535 |
| `Scaling factor`, `Scaling offset` | SNAP's conversion rule: multiply, then add |

## Possible mistakes

**`Mean_Sun_Angle` is not visible in `Tile_Angles`.** It is the second row, just below `Sun_Angles_Grid`. Below it starts the long list `Viewing_Incidence_Angles_Grids`; if you have scrolled down, go back to the top.

**There is no `Scaling factor` row in the `Information` window.** A product is selected, not a band. Click once on `B8A` in the `Bands` branch and open `Analysis` → `Information` again.

**Your `Scaling offset` is `0.0`, while the metadata gives an offset of −1000.** Conversion with the offset is switched off in the SNAP settings. Open the SNAP settings (Windows and Linux – `Tools` → `Options`; macOS – the settings item in the `snap` menu), the `OptTbx` tab → `Sentinel-2 Reader`, tick `Add negative radiometric offset` and open the product again [3].

**`Band 1` in QGIS is slightly different from our numbers.** The map is shown at a small scale, and QGIS reads a reduced copy of the raster. Type `1:2000` in the `Scale` box and click exactly in the centre of the map.

**You cannot find the `B8A` file.** It is in the `R20m` folder. There is no `B8A` band in the `R10m` folder.

## Try it on your own data

Open the product metadata for your own fire. Find the sun angle and see which slopes of your burn scar faced the sun on that day and which faced away from it. In `Product_Image_Characteristics`, find the row `BOA_ADD_OFFSET_VALUES_LIST`. If it is not there, the image was processed with an old baseline, and there is no offset to subtract.

## Three exercises

1. Using figure 3: which side of the ridge was better lit on 10 April – the eastern or the western? Why did it come out the other way round in the hillshade?

   :::{dropdown} Answer
   The eastern, 104% against 76%: the sun stood in the south-south-east, that is, a little east of south. In the hillshade the "sun" stood in the north-west, so the western side came out light.
   :::

2. In the same way, open band `B12` for both dates in QGIS: `IMG_DATA` → `R20m` → `T29TPJ_20260403T112109_B12_20m.jp2` and `T29TPJ_20260410T112131_B12_20m.jp2`. Read `Band 1` at the same point, `688550,4802050`, and convert it into reflectance. Which became greater after the fire – `B12` or `B8A`?

   :::{dropdown} Answer
   On 3 April `Band 1` is 2192, reflectance (2192 − 1000) / 10,000 = 0.119; on 10 April it is 2171, reflectance 0.117. `B12` hardly changed, while `B8A` fell from 0.237 to 0.046. Before the fire `B8A` was greater than `B12`; after it, the other way round: `SWIR` greater than `NIR`, as for the burn scar in the `SWIR` layer.
   :::

3. The point `688390,4801970` also lies inside the EFFIS burn scar outline. Read `B8A` there for both dates and convert it into reflectance. What do you see?

   :::{dropdown} Answer
   On 3 April it is 2599, reflectance 0.160; on 10 April 2670, reflectance 0.167. The reflectance in `NIR` did not fall – it even rose slightly: no fire shows in this pixel, although it is inside the outline. The EFFIS outline is drawn coarsely, from images with large pixels, and inside it there may be places the fire missed. That is why we will build our own burn scar map, pixel by pixel.
   :::

## What we can do now

- Find the position of the sun in the tile metadata, and convert the zenith angle into height.
- Understand which slopes were better lit on the day of the image, and which worse.
- Find the conversion rule in the product metadata: the scale and the offset.
- See in SNAP which rule it uses to convert a band.
- Read the number from the file in QGIS and convert it into reflectance with our own hands.

## What we saved

| File | Where |
|---|---|
| the sun angles, the light on each side of a slope, the conversion rule, `B8A` reflectance before and after | `bustantigo/log.txt` |
| the `B8A` layers of 3 and 10 April | the project `bustantigo.qgz` |

## Sources

Background reading [SN]: ESA. SNAP Help: the sections on product metadata and the `Information` window (built-in help of SNAP 14, menu `Help`).

1. ESA, Sentinel Online. Sentinel-2 MSI: Level-2A Algorithms and Products: since processing baseline 04.00 (25 January 2022) the L2A scale has been shifted by `BOA_ADD_OFFSET` so that negative reflectance over very dark surfaces can be stored; initially −1000 for all bands; DN = 0 remains "no data". The page is no longer at its former address; Web Archive copy of 23 February 2024: <https://web.archive.org/web/20240223141216/https://sentinel.esa.int/web/sentinel/technical-guides/sentinel-2-msi/level-2a-algorithms-products> – accessed 16 December 2026.
2. ESA, Copernicus. Copernicus Sentinel-2: Major Products Upgrade Upcoming (2021): the `BOA_ADD_OFFSET` offset in L2A products. <https://sentinels.copernicus.eu/-/copernicus-sentinel-2-major-products-upgrade-upcoming> – accessed 14 December 2026.
3. ESA STEP Forum. [INFO] Introduction of additional Radiometric Offset in PB04.00 products: L2A offset of −1000; before baseline 04.00, negative values were clipped; in SNAP, conversion with the offset is switched on by the `Add negative radiometric offset` setting of `Sentinel-2 Reader`. <https://forum.step.esa.int/t/info-introduction-of-additional-radiometric-offset-in-pb04-00-products/35431> – accessed 14 December 2026. The name of the setting checked in SNAP 14.0.0.
4. ESA, Copernicus SentiWiki. S2 Processing: the improvements of processing baselines up to 04.00 carried over to the historical archive. <https://sentiwiki.copernicus.eu/web/s2-processing> – accessed 14 December 2026.
5. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 and 10 April 2026, metadata `MTD_MSIL2A.xml` (`Product_Image_Characteristics`) and `MTD_TL.xml` (`Mean_Sun_Angle`, `Sun_Angles_Grid`); bands `B8A` and `B12`, 20 m, points 688550, 4802050 and 688390, 4801970. Contains modified Copernicus Sentinel data (2026).
6. Copernicus Data Space Ecosystem. Imminent deployment of Copernicus DEM at 30m resolution for Sentinel-2 products, 6 December 2023: from processing baseline 05.10, L1C and L2A products are made with the 30 m Copernicus DEM. <https://dataspace.copernicus.eu/node/909> – accessed 17 December 2026.
7. NOAA Global Monitoring Laboratory. Solar Calculator: sun height and azimuth for 43.35° N, 6.67° W, 11:29 UTC – 21 June 2026, 67°; 10 April, 52°; 21 December, 22° (azimuth 166°). <https://gml.noaa.gov/grad/solcalc/> – accessed 20 December 2026.
