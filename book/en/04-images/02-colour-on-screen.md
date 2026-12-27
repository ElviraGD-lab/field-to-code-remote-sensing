---
title: "4.2 Colour on the screen"
---

> **Research route.** Stage 4 of 8 – comparable images. The pair of images is chosen. Today we learn to see the burn scar by eye in different band combinations. We will need the eye for the check: we will label the truth for the burn scar map on the images ourselves.

## Where we are

We have a pair of images for the burn scar map: 3 April and 10 April 2026. For now it is provisional. Rule 4 asks us to look at the area twice: in true colour and in `SWIR`. We have done the first look and put off the second. We put it off for a reason: before looking in `SWIR`, we need to understand what we will see there. An L2A image holds the slope in twelve bands, but the screen has only three colours. Someone decides which band to show in which colour – and that decision determines whether we see the burn scar or miss it. The question of the lesson: how do the bands of an image become the colours on the screen – and how can we tell a burn scar from a shadow or a cloud by its colour?

## What we will have at the end

- A band composite of our own, built by hand, and the understanding that any ready-made layer is three bands and a brightness rule.
- The numbers behind the colour: why in `SWIR` the burn scar is red-brown and the living slope green.
- A way to tell a burn scar from a cloud shadow – by colour, not by darkness.
- Rule 4 fully checked: the pair 3 and 10 April is final, with an entry in `log.txt`.

## Before we start

- A browser and a Copernicus Data Space account.
- The frame of the area around the burn scar that we drew when we chose the images. If it is no longer on the map, we draw it again in the first step.
- The file `bustantigo/log.txt`.

## Research

**Why the project needs this.** Everything we calculate from here on – indices, differences, a threshold, the burn scar map – we will check by eye on these same images. The eye is only useful if we know what we are looking at. And rule 4 is waiting for the look in `SWIR`: without it, the pair is not final.

**What is known.**

*How the screen makes colour.* Every point on the screen is three tiny lights: red, green and blue. The brightness of each is set by a number from 0 to 255. All three at 0 – the point is black. All three at 255 – white. All three equal – grey. The red one brighter than the others – the point is reddish. Every colour on the screen is three numbers.

*How an image becomes colour.* A Sentinel-2 L2A product has twelve bands (band B10 is not in it); the screen has three lights. So we have to choose three bands and say which of them lights the red light, which the green and which the blue. This choice is called a **band composite** [CC]. If the red light gets the red band B4, the green light the green band B3 and the blue light the blue band B2, we get true colour: roughly what the eye would see. Any other choice is **false colour**: the colour on the screen no longer means the colour on the ground.

*How reflectance becomes brightness.* A band holds reflectance – a share from 0 to 1. A light needs a number from 0 to 255. The rule for converting one into the other is called a **stretch**. For the `SWIR` layer in Copernicus Browser the rule is this: reflectance 0 – the light is off; from there the brightness rises evenly, in proportion to reflectance, until reflectance reaches 0.37, which is already 92% brightness; anything brighter still, such as clouds and snow, is compressed so that it does not merge into solid white [1, 2]. For the slope this means something simple: light brightness = reflectance / 0.4 × 255. A reflectance of 0.2 gives half brightness, 128.

*What we know about the burn scar.* The reflectance curves showed that a leaf reflects a lot in `NIR` and little in `SWIR`, while a burn scar reflects little in `NIR` and more in `SWIR`. It is the only one of the six surfaces whose reflectance in `SWIR` is greater than in `NIR`. So if `SWIR` lights the red light and `NIR` the green one, a leaf will turn green and a burn scar red.

**The options: which layer to use.** In Copernicus Browser, the ready-made layers for Sentinel-2 L2A images are labelled with their bands. These are the ones that can show a burn scar:

1. **`True color`** – B4, B3, B2, true colour. The burn scar is dark. But so are cloud shadows, the shadow of the slope and wet ground: in visible light they all look alike.
2. **`False color`** – B8, B4, B3. The red light gets `NIR`, so living vegetation is red. The burn scar is dark – and so is a shadow: this layer has no `SWIR`, and that is exactly where shadow and burn scar differ.
3. **`False color (urban)`** – B12, B11, B4. Two `SWIR` bands, but no `NIR` – the place where a leaf and a burn scar differ most.
4. **`SWIR`** – B12, B8A, B4. The red light gets `SWIR` at 2.2 µm, the green light the narrow `NIR` at 0.865 µm, the blue light the red band. These are exactly the two places in the spectrum where a leaf and a burn scar go in opposite directions.
5. **`Custom`** – any three bands of our choice.

**Our choice and why.** We look in `SWIR`: in it the burn scar and the living slope get different colours, not just different darkness. NASA FIRMS chose this same set of bands, 12-8A-4, for watching burn scars; on such images severely burnt ground looks brick red, partly burnt ground pink and unburnt ground green [3, 4]. But first we build the composite ourselves, in `Custom`: then we will see that a ready-made layer is not magic but three bands and a stretch. `True color` remains the second look – it has its own job, described below.

**What could mislead us, and how we will notice.**

- **A cloud shadow is as dark as a burn scar.** The check is colour, not darkness. A shadow dims all three lights, and a green slope in shadow stays green, only dark. A burn scar changes the balance: the red light becomes brighter than the green one. And one more thing: a shadow lies next to its cloud, on the side away from the sun. On 10 April the sun stood in the south-south-east, at azimuth 155°, so shadows fall to the north-north-west of their clouds. Two days earlier or later, at the same hour of imaging, the sun stands almost in the same place.
- **Brightness on the screen is not reflectance.** Every layer has its own stretch: the same slope can be differently bright in two layers. We take numbers from `Spectral Explorer`, not from the picture.
- **Colours are a convention.** Red in `SWIR` is not red on the ground. The colour tells us which band is stronger, and nothing more.
- **Smoke and haze are almost transparent in `SWIR`.** Long wavelengths pass through smoke; that is precisely why `SWIR` is used during a fire – to see the ground through the smoke [3]. So the haze we are looking for under rule 4 is exactly what `SWIR` will not show. So we look for smoke and haze in true colour, where they show as a whitish veil. `SWIR` adds something else: clouds and their shadows, and in it a burn scar cannot be mistaken for a shadow. Two looks are two different checks, and rule 4 needs both.

## How to do it

### Step 1. We open the slope on 10 April

**Why.** We start with the image on which the burn scar is visible – 10 April.

1. We open <https://browser.dataspace.copernicus.eu> and sign in to our account.
2. In the `Go to Place` box at the top right we type `Bustantigo` and choose Bustantigo in Allande from the list. We zoom in with the mouse wheel until the scale bar in the bottom right corner shows `1 km`.
3. On the left, in the `VISUALISE` tab, in the `DATA COLLECTIONS` section, we choose `Sentinel-2`, and under it `Sentinel-2 L2A`.
4. In the `DATE` section we click the date. We drag the `Max. cloud coverage` slider above the calendar right to `100%`. In the calendar we choose April 2026 and click day `10`.
5. In the `LAYERS` section we choose `True color`.
6. If the yellow frame of the area is not on the map, we draw it again: in the column of buttons to the right of the map, the second from the top is `Draw a line`; to its left is the pencil button, also `Draw a line`; we click the four corners of the frame a kilometre from the edge of the burn scar and finish by clicking the first point.

**Check.** The date reads `2026-04-10`. The map shows the slope in true colour, with the burn scar as a dark brownish-grey patch inside the frame.

### Step 2. We build true colour ourselves

**Why.** To see that `True color` is simply three bands on three lights.

1. In the `LAYERS` section we scroll down the list to the last row – `Custom`, labelled `Create custom visualisation`. We click it.
2. A panel opens with three tabs: `Composite`, `Index`, `Custom`. `Composite` is selected. Under the words `Drag bands onto RGB fields` [5] there are twelve coloured circles with band names, from `B01` to `B12`, including `B8A`. Below them are three boxes, `R:`, `G:` and `B:` – the red, green and blue lights. Some bands are already in them.
3. We drag the `B04` circle onto the `R:` box with the mouse. We let go: the `R:` box now holds `B04`.
4. We drag `B03` onto the `G:` box.
5. We drag `B02` onto the `B:` box.

The map redraws by itself – there is no "apply" button here.

**Check.** The boxes read `R: B04`, `G: B03`, `B: B02`. The map is in true colour: the burn scar is dark, the meadows brownish green. If the colours are a little darker or paler than in the `True color` layer, that is not a mistake: the `True color` layer also boosts the contrast – you can see this in its rule if you click the `</>` icon next to the layer. The bands are the same.

### Step 3. We change the bands – and get `SWIR`

**Why.** To give the red light `SWIR` and the green light `NIR`, and see what happens to the burn scar.

1. We drag the `B12` circle onto the `R:` box.
2. We drag `B8A` onto the `G:` box.
3. We drag `B04` onto the `B:` box.

![Our own composite in Custom → Composite: the boxes read R: B12, G: B8A, B: B04; the slope is bright green, the burn scar red-brown, and the yellow frame is the area. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-02-custom-swir.jpg)

The slope has turned bright green, and the burn scar dark red-brown. Further east, near La Cebedal, the old burn scar has appeared – also red-brown; we saw it in this colour on an image at the very beginning of the book.

4. Above the tabs we click the green `Back` button. The list of layers comes back.
5. We find `SWIR` in the list, labelled `Based on bands B12, B8A, B4`, and click it.

![The slope on 10 April 2026, SWIR layer (B12, B8A, B4), the yellow frame is the area: the slope is green, the burn scar red-brown, no clouds or shadows. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-02-swir-april-10.jpg)

**Check.** The picture is the same as the one we built ourselves. The ready-made `SWIR` layer is the same three bands on the same lights.

### Step 4. The numbers behind the colour

**Why.** To check that the colour on the screen really is reflectance in three bands, and not decoration. We take two places: the middle of the burn scar and the unburnt slope next to it.

1. On the right-hand panel we click the pentagon. A toolbar appears next to it; in it we click the square.
2. We click one corner of a rectangle on the map in the middle of the burn scar – in a dark red-brown place, with no green patches. Then we click the opposite corner. There is no need to drag: the rectangle is placed with two clicks. Its area is shown in the toolbar; ours is 0.15 km².
3. In the toolbar we click the `Spectral Explorer` icon – a jagged line (the name appears when we hover over it). In the `Spectral explorer` window we open the `Values` tab and write down three numbers: `B04`, `B8A`, `B12`. We close the window with the cross.
4. We remove the rectangle: in the toolbar we click the green pentagon on the right, `Remove area of interest`. If we do not, the next rectangle is added to the first, and the mean is taken over both.
5. In the same way we place a rectangle on the green slope east of the burn scar, near the old burn scar at La Cebedal but without touching it; ours is 0.21 km². We write down the same three bands. We remove the rectangle.

**Check.** We got this [6] (means over the rectangles; your numbers will be slightly different – your rectangle is not the same to the pixel):

| | `B04`, red band – blue light | `B8A`, `NIR` – green light | `B12`, `SWIR` – red light |
|---|---|---|---|
| Burn scar | 0.044 | 0.067 | 0.139 |
| Unburnt slope | 0.082 | 0.341 | 0.141 |

Now we convert reflectance into light brightness: reflectance / 0.4 × 255.

1. Burn scar, red light: 0.139 / 0.4 × 255 ≈ 89. Green: 0.067 / 0.4 × 255 ≈ 43. Blue: 0.044 / 0.4 × 255 ≈ 28. The red light is twice as bright as the green one, and there is little blue: a dark red-brown.
2. Slope: red ≈ 90, green ≈ 217, blue ≈ 52. The green light is the brightest: green.

That is where the colours come from. In the burn scar `SWIR` is greater than `NIR`: 0.139 / 0.067 ≈ 2.1. On the slope it is the other way round: 0.141 / 0.341 ≈ 0.41. Exactly what the reflectance curves of the leaf and the burnt surface showed – only now on our own slope and from our own image. Notice that in `SWIR` the burn scar and the slope are almost equal, 0.139 and 0.141. All the colour comes from `NIR`: the slope has five times as much.

And we see why the burn scar is harder to see in true colour. There the green light takes `B03` and the blue light `B02`. In `Spectral Explorer`, for the same rectangles: `B04` is 0.044 for the burn scar and 0.082 for the slope, `B03` 0.038 and 0.076, `B02` 0.031 and 0.048. A difference of a few hundredths. But in `B8A` it is 0.067 and 0.341: five times. The eye sees the burn scar, but the satellite sees it far more sharply in `NIR`.

### Step 5. Burn scar or shadow

**Why.** To learn to tell a burn scar from a cloud shadow – by colour and by the numbers. There are shadows on the image of 8 April: the very day we rejected for clouds.

1. In the `DATE` section we click the date, and in the calendar, day `8`. The layer stays `SWIR`.
2. We run our eyes over the area. To the south-west of the burn scar there are dense clouds – white in `SWIR`. Next to each one, to the north of it, lies an almost black patch of the same shape: its shadow on the green slope. There are shadows on the burn scar itself as well. We zoom in on the southern part of the burn scar, to the label Teixedo: there is a small bluish-white cloud there, and to the north of it, on the red-brown slope, a black patch. This is a cloud shadow on the burn scar.

![The slope on 8 April 2026, SWIR layer, the southern part of the burn scar near Teixedo: a small bluish-white cloud and, to the north of it, the black patch of its shadow on the red-brown slope; the markers are the rectangle in the shadow. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-02-swir-april-8.jpg)

We compare the two shadows. The shadow on the green slope is blackish green: beneath it is the same slope, it just got little light. The shadow on the burn scar is darker than the burn scar, almost black, with a brown tinge. Neither shadow changed the colour of what lies beneath it: green stayed green, brown stayed brown.

3. We place a rectangle inside the shadow on the burn scar – pentagon, square, two clicks. The shadow is small, so the rectangle is small too, entirely inside the black patch; ours is 5,734.93 m², about 0.006 km².
4. `Spectral Explorer` → `Values`: we write down `B04`, `B8A`, `B12`. We close the window.
5. We leave the rectangle in place. In the `DATE` section we go to day `10`: there is no cloud, and the same rectangle lies on the sunlit burn scar.
6. Again `Spectral Explorer` → `Values`: the same three bands. We close the window and remove the rectangle.

**Check.** We got this:

| The same place on the burn scar | `B04` | `B8A` | `B12` | `B12` / `B8A` |
|---|---|---|---|---|
| 8 April, in shadow | 0.021 | 0.028 | 0.043 | 1.5 |
| 10 April, in sunlight | 0.035 | 0.054 | 0.131 | 2.4 |
| For comparison: unburnt slope, 10 April | 0.082 | 0.341 | 0.141 | 0.41 |

In the shadow the burn scar got less light in every band: half as much in `B8A` (0.028 instead of 0.054), a third as much in `B12` (0.043 instead of 0.131). The bands dropped unevenly, so the ratio shifted too: 1.5 instead of 2.4. But the main thing held: `SWIR` is greater than `NIR`. The shadow on the burn scar is darker than the burn scar, but it stays red-brown; it does not turn green. We made the same check on a shadow on the green slope south-west of the burn scar: there the ratio in shadow and in sunlight is 0.56 and 0.52. It can be repeated in the same way. The slope in shadow stayed "green" by the numbers too.

A rule for the eye: **a shadow does not change the colour, it only darkens it**. Dark and green – a shadow on the slope. Dark and brown – a burn scar, in shadow or not. And a check: a shadow has a cloud, on the side towards the sun.

And an important consequence for the work ahead. A shadow on the burn scar changes the numbers: the ratio fell from 2.4 to 1.5. If such a shadow fell on an image we use to calculate the burn scar map, the place beneath it would come out "burnt differently" from its neighbour. That is why rule 4 keeps cloud shadows off the images of the pair.

While we are here, we look at the north-east of the area on 8 April. Where in true colour we saw whitish streaks, in `SWIR` there is a dull grey-blue veil: the slope beneath it is less green. Thin clouds show in `SWIR` too.

### Step 6. Rule 4 for our pair

**Why.** To finish the check we left unfinished: to look at the area in `SWIR` on 3 and 10 April.

1. In the `DATE` section we choose day `10`. The layer is `SWIR`.
2. We run our eyes over everything inside the frame: white patches of cloud, blackish-green patches of shadow, a grey veil.
3. We choose day `3` and look in the same way.

![The slope on 3 April 2026, SWIR layer: the slope is green, the 2026 burn scar is not there yet; the old burn scar near La Cebedal is red-brown; no clouds, shadows or veil. Contains modified Copernicus Sentinel data (2026); map labels © OpenStreetMap contributors](../../images/ch04-02-swir-april-3.jpg)

**Check.** On 10 April there are no clouds, shadows or veil inside the frame: a green slope and a red-brown burn scar. On 3 April, a green slope, no 2026 burn scar yet, and only the old burn scar near La Cebedal is red-brown. There are no white patches on either day – so there are no clouds either that could cast a shadow.

Rule 4 is met for both images: in true colour there is no smoke or haze, in `SWIR` no clouds or cloud shadows. The pair 3 and 10 April is final.

### Step 7. We write it down

We open `bustantigo/log.txt` and add at the end:

```
## Colour on the screen — <today's date>
- composite: three bands on the red, green and blue of the screen; Custom > Composite: B04/B03/B02 = true colour, B12/B8A/B04 = layer SWIR
- SWIR layer stretch: reflectance / 0.4 * 255 (linear up to about 0.37, brighter values compressed)
- Spectral Explorer, 10 April 2026, L2A, B04 / B8A / B12: burn ... / ... / ...; unburnt slope ... / ... / ...
- cloud shadow on the burn, 8 April vs same place 10 April, B04 / B8A / B12: ... / ... / ... vs ... / ... / ...; B12/B8A shadow ..., light ...
- burn vs shadow: a shadow darkens and keeps the colour (dark green on the slope, dark brown on the burn); the burn makes B12 > B8A (red-brown); a shadow on the burn shifts the numbers -> no cloud shadows on the pair (rule 4)
- rule 4, SWIR view: 2026-04-03 clear, 2026-04-10 clear (no clouds, cloud shadows or veil over the area)
- pair 2026-04-03 / 2026-04-10 is final
```

In place of `...` we write our own numbers. We save `log.txt`.

## What we got and what it means

The pair 3 and 10 April 2026 has passed all seven rules. We looked at the area twice, and each time we were looking for something different: in true colour, smoke and haze; in `SWIR`, clouds and shadows. There is neither. The pair is final, and from here on we will make the burn scar map from it.

And we have learned what colour on the screen is. It is three bands on three lights, plus a rule for how reflectance becomes brightness. The ready-made layers are simply well-chosen threes. In `SWIR` the burn scar is red because its `SWIR` is greater than its `NIR`, and the living slope is green because for it the opposite is true. We checked this with numbers on our own slope.

The most useful thing for the work ahead is the way to tell a burn scar from a shadow. A shadow darkens, but does not change the main thing: where `SWIR` is greater than `NIR`, it stays greater. A burn scar changes the balance between the bands itself. This same signature, the ratio of `NIR` to `SWIR`, will be the basis of the index with which we will find the burn scar by number rather than by eye.

**The limits of the result.** The numbers are means over rectangles we placed by eye; another rectangle would give slightly different numbers. We measured shadow in two places, on the burn scar and on the slope; the shadow on the burn scar shifted the band ratio noticeably, the shadow on the slope hardly at all. And the colour on the screen depends on the layer's stretch: we cannot measure from the picture, only from `Spectral Explorer`.

## Three questions

1. What is a band composite, and why can a satellite have many bands while a screen has three colours?

   :::{dropdown} Answer
   A screen makes colour with three lights – red, green and blue. A composite is the choice of three bands of the image for these three lights. An L2A product has twelve bands, so there are many possible threes; each shows something different.
   :::

2. Why is the burn scar red-brown and the living slope green in the `SWIR` layer?

   :::{dropdown} Answer
   The red light gets `SWIR` (B12) and the green light `NIR` (B8A). The burn scar reflects more in `SWIR` than in `NIR` (0.139 and 0.067 for us), so the red light shines. For the living slope it is the other way round (0.141 and 0.341), so the green light shines.
   :::

3. A cloud shadow and a burn scar are both dark. How can we tell them apart by colour – and why does this work?

   :::{dropdown} Answer
   A shadow reduces the light in every band but does not change the main balance: on the green slope `NIR` stays greater than `SWIR`, and the shadow is dark green; on the burn scar `SWIR` stays greater than `NIR`, and the shadow is dark brown. A burn scar, on the other hand, changes the balance itself: `SWIR` becomes greater than `NIR`, and in `SWIR` it is red-brown. The second check is the cloud nearby, on the side towards the sun.
   :::

## Why we can trust it

- **The bands and the layer rule come from the program itself.** The `SWIR` layer is labelled `Based on bands B12, B8A, B4` in the list; its rule, which opens with the `</>` icon, has the same bands and a stretch from 0 to 0.4. Our own composite from the same bands gave the same picture.
- **The colours match the calculation.** By the numbers from `Spectral Explorer`, the burn scar should be dark red-brown (89, 43, 28) and the slope green (90, 217, 52). That is how they look.
- **The shadow was checked on one and the same place.** In shadow and in sunlight it is the same rectangle. On the burn scar the ratio `B12` / `B8A` is 1.5 in shadow and 2.4 in sunlight – both above 1; on the green slope, 0.56 and 0.52 – both below 1. The shadow moved neither place to the other side.
- **It fits the physics of reflectance.** The burn scar is the only one of the six surfaces with `SWIR` greater than `NIR`; on our slope this held again.
- **What has not been checked.** We tested our signature on two shadows and two places on the burn scar. The map we will build with numbers will test it on the whole burn scar and on all the shadows.

## Worth knowing

A cloud shadow does not black out the slope completely: the sky lights it. But the sky does not shine like the sun: the blue sky is scattered short-wavelength light, and its share differs from band to band. So a shadow is not simply "darker". In our two shadows this shows in the numbers. On the green slope `B8A` and `B12` dropped almost equally, to roughly a quarter (for us `B8A` 0.052 against 0.236, `B12` 0.029 against 0.123). On the burn scar `B8A` fell by half and `B12` to a third. Why the two shadows behave differently we cannot tell from two rectangles: the shadows are of different thickness, and the surfaces beneath them differ. One thing is clear: a shadow cannot be "subtracted" with a single number. So we simply do not use images with cloud shadows.

## Programmer's tips

- **We read the layer label first.** `Based on bands B12, B8A, B4` tells you in a second what is on which light.
- **The `</>` icon opens the layer's rule.** It shows which bands and which stretch. Layers that look alike may stretch brightness differently.
- **Numbers come from `Spectral Explorer`, not from the picture.** Brightness on the screen is the result of a stretch, not reflectance.
- **A rectangle is placed with two clicks**, and removed with the green pentagon, `Remove area of interest`. If you do not remove it, the next one is added to the first.
- **A shadow is checked against the sun.** If we know the sun's azimuth, we know on which side of a cloud to look for its shadow.

## New terms

| Term | What it is |
|---|---|
| Band composite | three bands of an image shown in the red, green and blue of the screen |
| True colour | the composite B4, B3, B2: the red, green and blue bands in their own colours |
| False colour | any other composite; the colour on the screen is not the colour on the ground |
| Stretch | the rule by which reflectance becomes screen brightness from 0 to 255 |
| `SWIR` (layer) | the composite B12, B8A, B4; the burn scar is red-brown, living vegetation green |
| `Custom` → `Composite` | a composite of our own: bands are dragged onto the boxes `R:`, `G:`, `B:` |
| `</>` | an icon next to a layer: opens its rule – the bands and the stretch |
| Cloud shadow | a place where a cloud has blocked direct sunlight; it lies on the side of the cloud away from the sun |

## Possible mistakes

**The band circle does not drop into the box.** Release the mouse button right over the `R:`, `G:` or `B:` box, not beside it.

**The picture is almost black.** The lights have bands with low reflectance – for example `B01`, `B02`, `B03` – or the boxes are filled differently from the step. Check what is in the boxes.

**The rectangle does not appear, and a line trails after the mouse.** It is placed with two clicks, not by dragging. Click the opposite corner.

**The numbers in `Spectral Explorer` look odd – the burn scar is green by the numbers.** The rectangle has caught a green edge of the burn scar, or the old rectangle was still there and a new one was added to it. Remove the area with the green pentagon and place a smaller rectangle again.

**8 April is missing from the calendar.** The `Max. cloud coverage` slider is below 100%. Drag it all the way to the right.

**`Statistical Info` instead of a spectrum chart.** That is the neighbouring icon. `Spectral Explorer` is the jagged line; `Statistical Info` is not available for the `SWIR` layer, and the program says so.

## Try it on your own data

Open your own fire on the first clear image after the fire. Look at it in `True color`, `False color` and `SWIR`. In which layer does the burn scar show most sharply? On any cloudy image nearby, find a cloud shadow – on the slope and, if you are lucky, on the burn scar – and place a rectangle in it. Take the same place on a clear day. Does `B12` / `B8A` stay on the same side of 1?

## Three exercises

1. Build the composite B08, B04, B03 in `Custom` and compare it with the `False color` layer. What colour is the living slope, and why? Can you see the burn scar?

   :::{dropdown} Answer
   The picture is the same as `False color`: these are its bands. The living slope is red – the red light gets `NIR`, and a leaf reflects a lot in `NIR`. The burn scar is dark, brownish: it has little `NIR` (`B8` is 0.064 for us, against 0.319 for the slope), and both have only a little red and green. The burn scar is visible, but a cloud shadow is dark in this layer too, and telling them apart by colour is harder than in `SWIR`.
   :::

2. (On the stretch.) For the `SWIR` layer, light brightness = reflectance / 0.4 × 255. What reflectance gives half brightness? Why is the cloud on the image of 8 April white, and not just light?

   :::{dropdown} Answer
   Half brightness, 128, comes at a reflectance of 0.2. A cloud reflects a lot in all three bands – usually more than 0.37, where the stretch is already compressing the brightest values. All three lights shine at almost full strength, and when all three are bright and equal, the point is white.
   :::

3. (On the sun.) On 10 April at 11:29 UTC, when our tile was imaged, the sun stood at azimuth 155°. On which side of a cloud should we look for its shadow? And if the image had been taken in the morning, with the sun in the east?

   :::{dropdown} Answer
   A shadow falls on the side away from the sun: 155° + 180° = 335°, that is, to the north-north-west. In the morning, with the sun in the east, the shadow would fall to the west of the cloud.
   :::

## What we can do now

- Explain how three bands of an image become a colour on the screen, and read the label of any layer.
- Build our own composite in `Custom` and open the rule of a ready-made layer with the `</>` icon.
- Convert reflectance from `Spectral Explorer` into screen brightness using the layer's stretch.
- Tell a burn scar from a cloud shadow: a shadow darkens but does not change the colour in `SWIR`; a burn scar makes `B12` greater than `B8A`; a shadow has a cloud on the side towards the sun.
- Check rule 4 with two looks: smoke and haze in true colour, clouds and shadows in `SWIR`.

## What we saved

| File | Where |
|---|---|
| the composites, the numbers for the burn scar, the slope and the shadow, the rule 4 check, the final pair | `bustantigo/log.txt` |

## Sources

Background reading [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.7 Characteristics of Images (digital image, pixel brightness, a composite of three bands on the three primary colours). <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/characteristics-images> – accessed 13 December 2026.

1. Sentinel Hub. Custom scripts: Sentinel-2 SWIR RGB composite (bands B12, B8A, B04; vegetation green, soils brown, water black). <https://custom-scripts.sentinel-hub.com/sentinel-2/swir-rgb/> – accessed 13 December 2026.
2. Sentinel Hub. Evalscript utility functions: `HighlightCompressVisualizer` (a linear stretch between a minimum and a maximum, with the brightest values compressed). <https://docs.sentinel-hub.com/api/latest/evalscript/functions> – accessed 13 December 2026. The rule of the `SWIR` layer in Copernicus Browser (the `</>` icon): `HighlightCompressVisualizer(0.0, 0.4)`, bands B12, B8A, B04.
3. NASA Earthdata. New HLS false color composite layer added to FIRMS: bands 12-8A-4 make it possible to see the surface through smoke and the edges of burn scars. <https://www.earthdata.nasa.gov/learn/articles/hls-false-color-composite> – accessed 13 December 2026.
4. NASA Earth Observatory. Seeing Through Smoke (2012): on a composite of visible, near and shortwave infrared, severely burnt ground is brick red, partly burnt ground pink and unburnt ground green. <https://science.nasa.gov/earth/earth-observatory/seeing-through-smoke-79233> – accessed 13 December 2026.
5. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (`Custom`, dragging bands onto the R, G, B boxes). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> – accessed 13 December 2026.
6. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ, 3, 8 and 10 April 2026: layers, `Spectral Explorer` values. <https://browser.dataspace.copernicus.eu> – retrieved 13 December 2026. Contains modified Copernicus Sentinel data (2026).
