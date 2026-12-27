---
title: "5.4 Second labelling round"
---

> **Research route.** Stage 5 of 8 – method check. The rule by which we will accept the burn scar map is written down, the 225 check points are laid out, and each has a round 1 label. Today we label the same points a second time, compare the two rounds and give each point its final label. All of this comes before any burn index.

## Where we are

Yesterday we labelled all 225 check points from the Sentinel-2 images of 3 and 10 April 2026: in random order, without seeing the EFFIS outline or the sample strata. We got 109 points `burnt`, 110 `unburnt` and 6 `unclear`.

This is the answer key against which we will check the burn scar map. But for now the answer key has a weak point: one person labelled it, once. We do not know whether we would set the same labels if we looked again.

The question of the lesson: **how consistent is our labelling, and what is the final label of each point?**

## What we will have at the end

- In the layer `ref_units`, the second round: a label `label_2` and a line `note_2` for all 225 points. Set on a different day, in a different random order, without looking at round 1.
- An agreement table of the two rounds and one number: the share of points where the rounds agreed.
- A final label `label_final` for each point. Where the rounds agree, their common answer. Where they differ, the answer of a third look.
- The file `bustantigo/work/reference_labels_<date>.csv` – the finished answer key for the check, saved before any index.

Skill: measuring the consistency of our own labelling, and settling disputed points by a rule.

## Before we start

- The project `bustantigo/project_qgis/bustantigo.qgz` is open.
- The layer `ref_units` (the file `bustantigo/work/ref_units.gpkg`) with the round 1 labels: the columns `order_1`, `label_1`, `note_1`, `comment_1`.
- The four image layers from the previous labelling: `s2_0403_10m` and `s2_0410_10m` in false colour with the same brightness limits, `s2_0403_tci` and `s2_0410_tci` in true colour.
- We start the second round no earlier than the day after the first, after a night's sleep.
- Time: about 20 minutes to prepare, about an hour and a half for the second round, and about 30 minutes for the comparison and the third look. A break every 30–40 minutes.

## Research

### What the second round measures

Recall the scales. We weigh a sack twice. If the scales showed 20 and 23 kg, neither number can be trusted. If 20 and 20, the scales are at least consistent. But whether they show the weight correctly, this cannot tell us: scales that are always 3 kg out will also show the same number twice.

Our labelling is the same kind of scales. The second round answers the question "are we consistent?", not "are we right?". If the rounds differ a lot, the answer key is unreliable, and a check of the map against it will tell us little. If they agree almost everywhere, the answer key is consistent. Being right is another question, and we know its limit: the truth comes from the same satellite as the map.

This is exactly what the protocol requires: label each point twice, on different days, in a different random order, and report the agreement between the rounds. Where the two answers differ, the point is looked at a third time; if it still cannot be decided, the label is "unclear" [1].

### Where to expect disagreements

Everyone who labels images disagrees sometimes. Powell and colleagues had five trained specialists label the same check sites in the Amazon. The specialists disagreed on almost 30% of the sites, and most of the disagreements fell on sites where two classes were mixed, and on classes that sit between others [2].

For us, a mixed site is a square at the edge of the burn scar, where some of the small pixels are dark and some alive. So we expect disagreements first of all at the edge of the burn scar and in "two of four" squares. A disagreement in the middle of a large black patch, or far out on the living slope, is something else. It is a sign that we slipped somewhere, or understood the rule differently on the two days.

### Three rules of the second round

**The rule is the same, word for word.** The same boundary, "more than half of the square", the same count of four small pixels, the same two answer lists, the same table of "what is visible – which label". If the rule changes between rounds, the rounds will measure different things, and comparing them will lose its meaning. If along the way the rule seems a poor one, we do not change it; we write a few words about it in the point's comment.

**We do not see round 1.** The round 1 columns stay in the file, but we hide them in the table. If the round 1 answer is in front of our eyes, our hand will reach to repeat it, and round 2 will become a copy of round 1. The eye will still recognise some points: for example, a square by a bright road. Recognising one is no disaster. We decide by what is visible in the square now, not by what we remember.

**We do not correct round 1.** Never, even if in round 2 it becomes clear that we made a mistake yesterday. A round 1 label is the record of a measurement. If after the second weighing we rewrite the first, we will no longer know how much the scales wobble. A round 1 mistake is corrected by the final label, not by a rewritten round 1.

### A new random order

We set the order of round 2, as in round 1, with a *seed* number: each point has its own *seed*, the function `rand` produces a random number from it, and we sort the points by these numbers.

For round 1 the *seed* was 20261220 + the point number. Why not take 20261221 + the point number now? Let us see what happens. Point 1 would get the *seed* 20261222. But that was the *seed* of point 2 in round 1: 20261220 + 2 = 20261222. Each point would get the random number of its neighbour from round 1, and the order would almost repeat, only shifted by one point.

So we take the *seed* 9100000 + 13 × the point number. The numbers start far from the first ones and go in steps of 13, so no round 2 *seed* matches a round 1 *seed*. The order comes out completely different. This *seed* was written in the project's decisions file before round 1 [1], so anyone who wants to check us will get the same order.

### How to compare the two rounds

We put the answers into a three-by-three table. The rows are the round 1 answer, the columns the round 2 answer. In each cell we write how many points had that pair of answers.

```
                    round 2
round 1       burnt   unburnt   unclear
burnt           .        .         .
unburnt         .        .         .
unclear         .        .         .
```

The cells on the diagonal, from the top left corner to the bottom right, are the agreements: `burnt` and `burnt`, `unburnt` and `unburnt`, `unclear` and `unclear`. All the other cells are disagreements. The agreement between the rounds is the sum of the diagonal divided by 225.

The table says more than one number. The pair `burnt` – `unclear` means that on one day we committed ourselves, and on the other we did not. That is the edge of the burn scar, and it is to be expected. The pair `burnt` – `unburnt` is more serious: on one day the square looked burnt to us, on the other alive.

How do we get the nine numbers? We could count the points nine times with a filter in the field calculator. But QGIS has a tool that does it in one run: `Statistics by categories`. We give it two columns, `label_1` and `label_2`, and it returns a table in which each row is one pair of answers, with its count next to it. One run means fewer mistakes, and the counts must add up to 225 – that is our check.

### What to do with a disagreement

There are three options.

- **Take the round 2 answer, as the later one.** But round 2 is no better than round 1: the same person, the same rule, just a different day.
- **Make every disagreement "unclear".** Simple, but we would throw away points that can be settled with a careful look, and there would be more unclear points than necessary.
- **Look a third time.** This is what the protocol requires [1]. This is the option we take.

The third look is also blind: both rounds are hidden. Otherwise we would not be deciding but choosing which of the two answers we like better. The third look is a new decision by the same rule, only more careful: we also look at the surroundings of the square at a smaller scale, and at both dates in true colour. If even then we cannot decide – `unclear`.

![Figure 1. The plan of the lesson: round 1 and round 2 on a different day and in a different order; the comparison; where the rounds agree, the final label equals their answer; where they differ, a third look with the rounds hidden; the final labels for 225 points are saved to a CSV file before any burn index](../../images/ch05-04-two-rounds.svg)

*Figure 1. Two rounds and the final label.*

Figure 1 shows the whole path of the lesson. The blue boxes are the two labelling rounds, each with its own random order. The red ones are the places where we compare and argue with ourselves. The green ones are the result: where the rounds agree, the final label simply equals their answer; where they differ, the third look gives it. At the bottom is the main condition: all of this happens before a single burn index exists.

### Why we save the result as a separate file, and before the indices

The final labels are the answer key against which we will check the map. The answer key must not be touched once the map exists. So today we save it as a separate file with the date in its name. In the real study, this file goes into the project's version history on the same day, and the date of the record proves that the labels were there before the map.

### What could mislead us

- **Memory.** Answers from round 1 may come back by themselves. The new order and the hidden columns help, and beyond that, discipline: only what is visible decides.
- **Tiredness.** Round 2 is long. Towards the end the eye is worse at telling dark from alive. Breaks every 30–40 minutes.
- **Peeking.** The hidden columns are visible in the feature form and in the `Identify Features` tool window. We open neither of them in round 2.
- **Empty cells.** If even one round 2 label is missing, the comparison will not work for that point. So we first check that round 2 has 225 labels, and only then compare.

## How to do it

Each row of a table is one action. We go strictly from top to bottom, and check against the "What you should see" column before moving to the next row.

### Step 1. We check the workspace

**Why.** To make sure round 1 is in place and the selected square is drawn with a red outline, not filled in.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `Layers` panel | right-click `ref_units` → `Open Attribute Table` (if the table is already open at the bottom of the window, work in it) | the `ref_units` table |
| 2 | the table toolbar | click `Open Field Calculator` (the name pops up when you hover the mouse) | the field calculator window |
| 3 | the calculator window, at the top | **do not** tick `Create a new field` or `Update existing field` | we are only counting |
| 4 | the large expression box on the left | type `count("label_1")` | in the `Preview` line under the box: `225` |
| 5 | the calculator window | click `Cancel` | the window has closed |
| 6 | the table, the grey number of any row on the left | click | on the map, the square of this point has a red outline, and the image inside is visible |
| 7 | the table toolbar | click `Deselect all` | no row is highlighted |

Row 7 is essential. If even one row is selected in the table, the field calculator ticks `Only update 1 selected feature(s)` by itself and fills the new column only in that row.

If in row 6 the square was filled entirely in yellow, we restore the selection setting:

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 8 | the `Layers` panel | double-click `ref_units` | the window `Layer Properties - ref_units` |
| 9 | left column of the window | click `Rendering` | the display settings on the right |
| 10 | the `Selections` group | choose `Override symbol for selected features` | the button with a symbol sample next to it becomes available |
| 11 | the button with the symbol sample | click | the symbol selector window |
| 12 | the `Favorites` list | click `outline red` | the sample is a red outline |
| 13 | the `Simple Line` row | `Stroke width` – `0.8` | |
| 14 | the symbol window, then `Layer Properties` | `OK`, then `OK` | the windows have closed |
| 15 | the table | click a row number, then `Deselect all` | the outline was red; the selection is cleared |

**Check.** `Preview` showed 225: round 1 is complete. The selected square has a red outline. No row is selected.

### Step 2. The round 2 columns

**Why.** We write the round 2 answers into new columns. We do not touch the round 1 columns.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | menu `Layer` | click `Toggle Editing` | the item is ticked: editing mode is on |
| 2 | the table | check that no row is highlighted; if one is – `Deselect all` | no rows selected |
| 3 | the table toolbar | `Open Field Calculator` | the calculator window |
| 4 | the window, top left | the box `Only update … selected feature(s)` is **unticked** (with no rows selected it is grey) | |
| 5 | the window | tick `Create a new field` | the boxes for the new column become available |
| 6 | `Output field name` | type `order_2` | |
| 7 | `Output field type` | choose `Integer (32 bit)` | |
| 8 | the large expression box | type `rand(1, 1000000, 9100000 + 13 * $id)` | `Preview`: a whole number |
| 9 | the window | `OK` | the column `order_2`, with numbers in **all** rows |
| 10 | the table toolbar | `Open Field Calculator` | the calculator window |
| 11 | the window | `Only update … selected feature(s)` unticked; tick `Create a new field` | |
| 12 | `Output field name` | `label_2` | |
| 13 | `Output field type` | `Text (string)`; leave `Output field length` as it is | |
| 14 | the expression box | `NULL` | |
| 15 | the window | `OK` | an empty column `label_2` |
| 16 | the table toolbar | `Open Field Calculator`; `Only update … selected feature(s)` unticked; `Create a new field` | |
| 17 | `Output field name` / `Output field type` / expression | `note_2` / `Text (string)` / `NULL` | |
| 18 | the window | `OK` | an empty column `note_2` |
| 19 | the table toolbar | `Open Field Calculator`; `Only update … selected feature(s)` unticked; `Create a new field` | |
| 20 | `Output field name` / `Output field type` / expression | `comment_2` / `Text (string)` / `NULL` | |
| 21 | the window | `OK` | an empty column `comment_2` |
| 22 | the table toolbar | `Save edits` | the edit is written to the file |

What does `rand(1, 1000000, 9100000 + 13 * $id)` do? `$id` is the number of the point, from 1 to 225. We multiply it by 13 and add 9100000: point 1 gets 9100013, point 2 gets 9100026, point 3 gets 9100039. This is the point's *seed*. From it, `rand` produces a random whole number from 1 to 1,000,000, always the same for the same *seed*.

**Check.**

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 23 | the table toolbar | `Open Field Calculator`, tick nothing | |
| 24 | the expression box | `count("order_2")` | `Preview`: `225` – all rows are filled |
| 25 | the expression box | clear it, type `count_distinct("order_2")` | `Preview`: `225` – all the numbers are different, so the order is unambiguous |
| 26 | the window | `Cancel` | |

### Step 3. The answer lists for round 2

**Why.** We choose the answer from a list rather than typing it: that way there are no typos, and the words of round 2 will be exactly the same as in round 1. To QGIS, `burnt` and `burnt ` with a space are different answers.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `Layers` panel | double-click `ref_units` | the window `Layer Properties - ref_units` |
| 2 | left column | click `Attributes Form` | in the middle, the `Available Widgets` list with the `Fields` folder in it |
| 3 | `Fields` | click `label_2` | the field settings on the right; under `Widget Type` it says `Text Edit` |
| 4 | the `Text Edit` list | choose `Value Map` | a `Value` / `Description` table with one empty row |
| 5 | the empty `Value` cell | double-click, type `burnt`, press `Tab` | the cursor is in `Description` of the same row |
| 6 | `Description` | type `burnt`, press `Enter` | a new empty row below |
| 7 | the new row | `Value` – `unburnt`, `Tab`, `Description` – `unburnt`, `Enter` | |
| 8 | the new row | `Value` – `unclear`, `Tab`, `Description` – `unclear`, `Enter` | three filled rows and one empty |
| 9 | the `Value Map` table | check the spelling; fix a typo with a double-click; remove an extra row with a click and `Remove Selected` | exactly `burnt`, `unburnt`, `unclear` |
| 10 | bottom of the window | `Apply` | the window stays open |
| 11 | `Fields` | click `note_2` | |
| 12 | `Widget Type` | choose `Value Map` | an empty table |
| 13 | the table | seven rows from the list below; in each, `Value` and `Description` are the same: double-click, the text, `Tab`, the same text, `Enter` | seven filled rows and one empty |
| 14 | bottom of the window | `Apply` | |
| 15 | `comment_2` | leave it: it stays `Text Edit` | |
| 16 | bottom of the window | `OK` | the window has closed |

The seven lines for `note_2`, one per row of the table:

```
charred on most of the unit
charred on half or less
no change between dates
rock or road
dark on both dates (shadow or old burn)
edge, cannot decide
other, see comment
```

**Check.**

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 17 | any `label_2` cell | click | a list arrow; the list holds three words |
| 18 | | press `Esc` | nothing is chosen |
| 19 | any `note_2` cell | click | the list holds seven lines |
| 20 | | press `Esc` | |

### Step 4. We hide round 1 and set the new order

**Why.** In round 2 we must not see the answers of round 1.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the header of any column in the table, for example `fid` | **right**-click | a menu |
| 2 | the menu | `Organize Columns` | a window with the list of columns, each ticked |
| 3 | the list | untick `order_1`, `label_1`, `note_1`, `comment_1` | |
| 4 | the window | `OK` | these four columns are hidden; they remain in the file |
| 5 | the `order_2` header | click once | a small arrow by the header; the numbers in ascending order |
| 6 | the status bar at the bottom of the main window, the `Scale` box | delete the number, type `1:2500`, `Enter` | scale 1:2500 |
| 7 | the `Layers` panel | only these are switched on: `ref_units` (at the very top), `s2_0410_10m`, `s2_0403_10m`, `s2_0410_tci`, `s2_0403_tci`; of the images, `s2_0410_10m` is on top; EFFIS, the sample layers and `check_points` are switched off | |

**Check.** The table shows `fid`, `x_px`, `y_px`, `order_2`, `label_2`, `note_2`, `comment_2` – and not a single column with a 1 in its name.

### Step 5. We label one point

**Why.** This is round 2 itself. For each point, the same actions, in order, without skipping. We start from the top row of the table.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the table, the grey row number on the left | click | the row is highlighted; the square on the map has a red outline |
| 2 | the table toolbar | `Pan map to the selected rows` | the square in the middle of the map, scale 1:2500 |
| 3 | the map, with `s2_0410_10m` on top | count the dark, almost black small pixels inside the outline | a number from 0 to 4 |
| 4 | the `Layers` panel | untick `s2_0410_10m` | `s2_0403_10m` is visible: was what is dark also dark before the fire? |
| 5 | if the colour is doubtful: the `Layers` panel | untick `s2_0403_10m` | `s2_0410_tci` is visible; charcoal is black-brown |
| 6 | the `Layers` panel | untick `s2_0410_tci` | `s2_0403_tci` is visible |
| 7 | the `Layers` panel | tick `s2_0410_tci`, `s2_0403_10m`, `s2_0410_10m` again | `s2_0410_10m` is on top again |
| 8 | the `label_2` cell of this row | click, choose the answer from the table below | |
| 9 | the `note_2` cell of this row | click, choose a line | |
| 10 | the `comment_2` cell | only if you chose `other, see comment`: double-click, a few words in English, `Enter` | |
| 11 | the table | the number of the next row – and again from row 2 | |

How to choose the answer – the same table as in round 1, without a single change:

| What is visible | `label_2` | `note_2` |
|---|---|---|
| 3 or 4 small pixels dark on 10 April, and alive (red) on 3 April | `burnt` | `charred on most of the unit` |
| 1 of 4 dark, the rest alive on both dates; or 2 of 4, and the burnt part is clearly half of the unit or less | `unburnt` | `charred on half or less` |
| 2 of 4, and the burnt part is clearly more than half of the unit | `burnt` | `charred on most of the unit` |
| nothing changed between the dates | `unburnt` | `no change between dates` |
| light rock or a road on both dates | `unburnt` | `rock or road` |
| dark on both dates | `unburnt` | `dark on both dates (shadow or old burn)` |
| cannot be decided (2 of 4 at the edge of the burn; rock or shadow mixed with burnt ground) | `unclear` | the line that best describes the unit; at the edge of the burn, `edge, cannot decide` |

Every 25 points we click `Save edits` on the table toolbar. Every 30–40 minutes we take a break, even if we are not tired.

### Step 6. We check that round 2 is complete

**Why.** A missing label will spoil the comparison. We need to find it before comparing.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the table toolbar | `Save edits` | |
| 2 | menu `Layer` | `Toggle Editing` | the tick has gone: editing mode is off |
| 3 | the table toolbar | `Open Field Calculator`, tick nothing | |
| 4 | the expression box | `count("label_2")` | `Preview`: `225` |
| 5 | the expression box | `count("fid", filter:="label_2" = 'burnt')` | a number – write it down on paper |
| 6 | the expression box | `count("fid", filter:="label_2" = 'unburnt')` | a number – write it down |
| 7 | the expression box | `count("fid", filter:="label_2" = 'unclear')` | a number – write it down; the three numbers add up to 225 |
| 8 | the window | `Cancel` | |

If row 4 shows less than 225: we click the `label_2` header, and the empty rows gather at the top or bottom of the table; we switch on editing and label them as in step 5.

### Step 7. The agreement table

**Why.** Round 2 is finished and saved. Now we can open round 1 and compare.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the header of any column | right-click → `Organize Columns` | a window with the list of columns |
| 2 | the list | tick `label_1`, `note_1`, `comment_1` → `OK` | both rounds are visible side by side |
| 3 | menu `Processing` | `Toolbox` | the `Processing Toolbox` panel on the right |
| 4 | the search box at the top of the panel | type `statistics by categories` | |
| 5 | the `Vector analysis` group | double-click `Statistics by categories` | the tool window |
| 6 | `Input layer` | choose `ref_units` | |
| 7 | `Field to calculate statistics on` | leave empty | the tool only counts points |
| 8 | `Field(s) with categories` | the `…` button on the right | a list of fields with tick boxes |
| 9 | the list of fields | tick `label_1` and `label_2` → `OK` | two fields selected |
| 10 | `Statistics by category` | leave `[Create temporary layer]` | |
| 11 | the window | `Run`; when the bar at the bottom reaches the end – `Close` | a new layer `Statistics by category` in `Layers` |
| 12 | the `Layers` panel | right-click `Statistics by category` → `Open Attribute Table` | a table with the columns `label_1`, `label_2`, `count` |
| 13 | this table, its toolbar | `Open Field Calculator`, tick nothing | |
| 14 | the expression box | `sum("count")` | `Preview`: `225` |
| 15 | the window | `Cancel` | |

**We copy it onto paper.** We draw the empty three-by-three table from the section "How to compare the two rounds". We move each row of `Statistics by category` into its cell: the row of the paper table by `label_1`, the column by `label_2`. Pairs that are not in the output never occurred: we write 0 in their cells.

| No. | What to calculate | How |
|---|---|---|
| 16 | the number of points that agreed | add up the three diagonal cells |
| 17 | agreement between the rounds, % | agreed / 225 × 100 on the calculator; for example, 210 / 225 × 100 = 93.3% |
| 18 | the number of disagreements | 225 − agreed |

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 19 | the `Statistics by category` table window | close it | |
| 20 | the `Layers` panel | right-click `Statistics by category` → `Remove Layer…` → `OK` | the layer is gone |

**Check.** The nine cells add up to 225. The sum of each row of the paper table equals the number of points with that answer in round 1 (ours: 109, 110 and 6), and the sum of each column equals the number from step 6.

Our tool returned four rows (figure 2): `burnt` – `burnt` 109, `unburnt` – `unburnt` 110, `unclear` – `burnt` 1, `unclear` – `unclear` 5. The other five pairs never occurred. The diagonal: 109 + 110 + 5 = 224. Agreement: 224 / 225 × 100 = 99.6%. There is one disagreement.

![Figure 2. The Statistics by category table: four rows – burnt/burnt 109, unburnt/unburnt 110, unclear/burnt 1, unclear/unclear 5](../../images/ch05-04-agreement-table.jpg)

*Figure 2. The pairs of answers of the two rounds and their counts. Screenshot by the author, QGIS.*

### Step 8. The final label where the rounds agree

**Why.** Where both rounds gave the same answer, that answer is the result. Where they differ, we leave the final cell empty: the third look will fill it.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | menu `Layer` | `Toggle Editing` | editing mode is on |
| 2 | the `ref_units` table, its toolbar | `Deselect all` | no rows selected |
| 3 | the toolbar | `Open Field Calculator` | |
| 4 | the window | `Only update … selected feature(s)` unticked; tick `Create a new field` | |
| 5 | `Output field name` / `Output field type` | `label_final` / `Text (string)` | |
| 6 | the expression box | `if("label_1" = "label_2", "label_1", NULL)` | `Preview`: a word or `NULL` |
| 7 | the window | `OK` | the column `label_final` |
| 8 | the toolbar | `Open Field Calculator`; `Only update … selected feature(s)` unticked; `Create a new field` | |
| 9 | `Output field name` / `Output field type` | `note_final` / `Text (string)` | |
| 10 | the expression box | `if("label_1" = "label_2", "note_2", NULL)` | |
| 11 | the window | `OK` | the column `note_final` |
| 12 | the toolbar | `Open Field Calculator`; `Only update … selected feature(s)` unticked; `Create a new field` | |
| 13 | `Output field name` / `Output field type` / expression | `comment_final` / `Text (string)` / `NULL` | |
| 14 | the window | `OK` | an empty column `comment_final` |
| 15 | the toolbar | `Save edits` | |

![Figure 3. The Field Calculator window of the layer ref_units: the box Only update 0 selected feature(s) is grey, Create a new field is selected, Output field name note_final, type Text (string), expression if("label_1" = "label_2", "note_2", NULL); Preview: 'charred on most of the unit'](../../images/ch05-04-final-expression.jpg)

*Figure 3. The final "what is visible" line by condition: no rows are selected, so the column is filled in all 225 rows. Screenshot by the author, QGIS.*

How do we read `if("label_1" = "label_2", "label_1", NULL)`? The function `if` has three parts separated by commas: the condition, what to put if the condition is true, and what to put if it is not. The condition is that the labels of the two rounds are equal. If they are, the cell gets the value of the column `label_1` (which equals `label_2`). If they are not – `NULL`, an empty cell.

Column names go in **double** quotes. In single quotes QGIS sees plain text: `'label_1'` is just the word label_1, not the contents of the column.

We take the `note_final` line from round 2: where the labels agreed, it is the most recent description of what is visible.

We check one row by hand: we find a row where `label_1` and `label_2` are the same – `label_final` has the same word; and a row where they differ – `label_final` is empty.

**Lists for the final columns.**

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 16 | the `Layers` panel | double-click `ref_units` → `Attributes Form` | |
| 17 | `Fields` | click `label_final`; `Widget Type` – `Value Map` | an empty `Value` / `Description` table |
| 18 | the table | three rows: `burnt`, `unburnt`, `unclear`; in each, `Value` and `Description` are the same (double-click, the word, `Tab`, the word, `Enter`) | three filled rows |
| 19 | bottom of the window | `Apply` | |
| 20 | `Fields` | click `note_final`; `Widget Type` – `Value Map` | |
| 21 | the table | the seven rows from the list in step 3, with `Value` and `Description` the same | seven filled rows |
| 22 | bottom of the window | `Apply`, then `OK` | the window has closed |

**Check.**

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 23 | the table toolbar | `Open Field Calculator`, tick nothing | |
| 24 | the expression box | `count("label_final")` | exactly the number of agreeing points from step 7 |
| 25 | the window | `Cancel` | |

Two different routes – the agreement table and the `if` expression – gave the same number.

### Step 9. The third look

**Why.** We settle the disputed points afresh, by the same rule, without seeing any of the earlier answers.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the header of any column | right-click → `Organize Columns` | |
| 2 | the list | untick `label_1`, `note_1`, `comment_1`, `label_2`, `note_2`, `comment_2` → `OK` | the answers of both rounds are hidden |
| 3 | the `label_final` header | click | the empty cells – the disputed points – gather at the top or bottom |
| 4 | the grey number of the first row with an empty `label_final` | click | the square has a red outline |
| 5 | the table toolbar | `Pan map to the selected rows` | the square in the middle of the map |
| 6 | the `Scale` box | `1:10000`, `Enter` | the surroundings are visible: the edge of the burn scar, roads, rock, shadow |
| 7 | the `Scale` box | `1:2500`, `Enter` | close up again |
| 8 | the map, with `s2_0410_10m` on top | count the dark small pixels inside the outline | a number from 0 to 4 |
| 9 | the `Layers` panel | untick `s2_0410_10m` | `s2_0403_10m` is visible |
| 10 | the `Layers` panel | untick `s2_0403_10m` | `s2_0410_tci` is visible |
| 11 | the `Layers` panel | untick `s2_0410_tci` | `s2_0403_tci` is visible |
| 12 | the `Layers` panel | tick `s2_0410_tci`, `s2_0403_10m`, `s2_0410_10m` again | `s2_0410_10m` is on top |
| 13 | the `label_final` cell | choose the answer from the table in step 5; if it cannot be decided – `unclear` | |
| 14 | the `note_final` cell | choose the line that best describes what is visible | |
| 15 | the `comment_final` cell | only if `other, see comment`: a few words, `Enter` | |
| 16 | the table | the next row with an empty `label_final` – and again from row 4 | |
| 17 | the toolbar | when the disputed points are done – `Save edits` | |

### Step 10. We check the result

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the table toolbar | `Open Field Calculator`, tick nothing | |
| 2 | the expression box | `count("label_final")` | `225` |
| 3 | the expression box | `count("fid", filter:="label_final" = 'burnt')` | a number – write it down |
| 4 | the expression box | `count("fid", filter:="label_final" = 'unburnt')` | a number – write it down |
| 5 | the expression box | `count("fid", filter:="label_final" = 'unclear')` | a number – write it down; the three numbers add up to 225 |
| 6 | the expression box | `count("fid", filter:="label_1" <> "label_2" and "label_final" = 'unclear')` | how many disputed points stayed unclear – write it down |
| 7 | the window | `Cancel` | |
| 8 | the header of any column | right-click → `Organize Columns` → the `Show All` button → `OK` | all columns are visible |
| 9 | the toolbar | `Save edits` | |
| 10 | menu `Layer` | `Toggle Editing` | editing mode is off |

**Check.** 225 final labels. We close the table and open it again: everything is there.

Figure 4 shows the whole table before the third look, sorted by `order_2` in descending order. The first row is the only disputed point: in round 1 `unclear` and `rock or road`, in round 2 `burnt`. The screenshot was taken before the third look, so its `label_final` is still empty; after the third look it stayed `unclear`.

![Figure 4. The ref_units table with all its columns: order_1, label_1, note_1, comment_1, order_2, label_2, note_2, comment_2, label_final, note_final, comment_final; in the first row label_1 is unclear, label_2 burnt, label_final empty](../../images/ch05-04-two-rounds-table.jpg)

*Figure 4. The two rounds and the final labels in one table. Screenshot by the author, QGIS.*

### Step 11. We save the answer key for the check

**Why.** The final labels are an answer key that must not change once the map exists. We save it as a separate file with the date.

| No. | Where | What to do | What you should see |
|---|---|---|---|
| 1 | the `ref_units` table toolbar | `Deselect all` | no rows selected |
| 2 | the `Layers` panel | right-click `ref_units` → `Export` → `Save Features As…` | the save window |
| 3 | `Format` | `Comma Separated Value [CSV]` | |
| 4 | `File name` | the `…` button → folder `bustantigo/work/` → name `reference_labels_<date>` (in place of `<date>`, the date you started round 2, for example `2026-12-21`) → `Save` | the path in the `File name` box |
| 5 | `Encoding` | `UTF-8` | |
| 6 | `Save only selected features` | **unticked** | |
| 7 | `Select fields to export and their export options` | expand it; all fields are ticked | |
| 8 | `Replace all selected raw field values by displayed values` | unticked | |
| 9 | `Add saved file to map` | ticked | |
| 10 | the window | `OK` | a new layer `reference_labels_<date>` in `Layers` |
| 11 | the `Layers` panel | right-click `reference_labels_<date>` → `Open Attribute Table` | the title shows `Features Total: 225`; the columns from `fid` to `comment_final` |
| 12 | the table window | close it | |
| 13 | the `Layers` panel | right-click `reference_labels_<date>` → `Remove Layer…` → `OK` | the layer is removed; the file stays in the `work/` folder |

In the real study, this file goes into the project's version history on the same day, before the first lesson with indices. The date of the record proves that the answer key was there before the map.

### Step 12. We write it in the log

We open `bustantigo/log.txt` and add under the round 1 entry, putting in the date and the numbers from steps 6, 7, 9 and 10:

```
- round 2 (<date>): 225 of 225 units labelled; new random order, seed 9100000 + 13 x unit id; round 1 hidden; same rule and lists; burnt …, unburnt …, unclear …
- agreement of rounds 1 and 2: … of 225 (… %); disagreements …
- third look (<date>): … units, both rounds hidden; still unclear …
- final labels: burnt …, unburnt …, unclear …
- source of every label: as in the entry above; dates: round 1 <date>, round 2 <date>
- file: work/reference_labels_<date>.csv (225 rows); no burn index or burn map of 2026 exists
```

## What we got and what it means

Each of the 225 check points now has two labels and one final label. Round 2 gave 110 `burnt`, 110 `unburnt` and 5 `unclear`. The rounds agreed on 224 points out of 225: an agreement of 99.6%.

The only disagreement is a point we called unclear on the first day (a light patch of rock or road in the square) and burnt on the second. It is a mixed square, but not the one we expected: not the edge of the burn but a light patch of rock or road, where the decision depends on how the light pixels are counted. The third look, with the answers hidden, could not settle it, and it stayed `unclear`. The final labels: 109 `burnt`, 110 `unburnt`, 6 `unclear`.

Why is the agreement so high? Because everything is clearly visible on these images. The difference between "before" and "after" is easy to see: on 3 April the place of the burn scar is a red-brown living slope, on 10 April a dark, almost black patch. And it is just as clear where it burnt and where it did not: the edge of the burn scar is sharp, and most points lie either inside the patch or on the living slope. There is almost nothing for the eye to argue about, so the two rounds hardly differ. The only disputed point is one where the square holds rock or a road, not the boundary between burn scar and living slope.

It matters what kind of number this is. It is the agreement of one person with themselves (*intra-rater agreement*): the same eyes, the same image, a day later. It speaks of consistency, not of correctness, and it cannot be set beside the 30% disagreement of Powell and colleagues: there, five different people disagreed, and even the two who agreed most matched on fewer than 90% of the samples [2]. Agreement between different people (*inter-rater agreement*) is usually lower, but in our study one person labels, and we say so next to the number.

What this means for the study. The answer key for the check is ready and saved before any map. When the dNBR and RBR maps appear, we will compare them with `label_final` and calculate user's accuracy and producer's accuracy for the burn class. We will count the unclear points twice – once as burnt, once as not burnt – and publish both results.

We will also publish the agreement between the rounds next to the accuracy of the map. It shows anyone reading how much our answer key wobbles: the accuracy of a map cannot be known more precisely than the answer key itself is consistent.

Limits. Two rounds measure consistency, not correctness. And the truth still comes from the same satellite as the map: we will measure the agreement of the map with a careful eye on the same images, not independent accuracy.

## Three questions

1. In round 2 it became clear that a point was labelled wrongly in round 1. Should we correct `label_1`?

   :::{dropdown} Answer
   No. The round 1 label is the record of a measurement of consistency. If we rewrite it, the agreement between the rounds will look higher than it really is. The mistake is corrected by the final label: the rounds differ, and the third look decides afresh.
   :::

2. The rounds agreed on all 225 points. Does that mean the labels are right?

   :::{dropdown} Answer
   No. It means we are consistent. If both times we take a shadow for a burn scar, the rounds will agree and both will be wrong. Only a more accurate source can check correctness, and ours comes from the same satellite.
   :::

3. Why do we hide both earlier answers during the third look?

   :::{dropdown} Answer
   So that the third look is a new decision by the rule, not a choice between two ready-made answers. Seeing both, we tend to choose the one that feels more familiar, not the one that is visible in the square.
   :::

## Why we can trust it

- **One rule for both rounds.** The same words, the same lists, the same table of "what is visible – which label".
- **Round 2 is blind.** The round 1 columns are hidden, the order is new, the day is different.
- **The order is repeatable.** The round 2 *seed* was recorded in advance; `count_distinct("order_2")` showed 225 different numbers.
- **The counts add up.** Each round has 225 labels; the agreement table adds up to 225; the number of final labels where the rounds agreed equals the diagonal of the agreement table – two different routes, one number.
- **The disputed points were settled blind**, by the same rule, not by choosing between earlier answers.
- **The answer key was saved before the map**, as a separate file with the date.
- **What has not been checked.** Whether the labels are right: the truth comes from the same satellite as the map.

## Worth knowing

In the study by Powell and colleagues in the Amazon, two specialists agreed on labels of primary forest in more than 90% of cases, but on labels of secondary forest in fewer than half on average [2]. Primary forest cannot be mistaken for anything else. Secondary forest stands between pasture and old forest, and everyone sees for themselves where it begins. It is the same with a burn scar: the middle of a burn scar is beyond dispute, but its edge is a transition zone where people disagree even with themselves.

## Programmer's tips

- **`Organize Columns`** hides columns in the table without deleting them from the file. The `Show All` button in the same window brings everything back in one move.
- **`Statistics by categories`** with no field for statistics simply counts how many times each combination of values occurs in the chosen columns. That is an agreement table in one run.
- **`if(condition, value_if_true, value_if_false)`** in the field calculator fills a column by a condition: one line of expression instead of editing hundreds of cells.

## New terms

| Term | What it is |
|---|---|
| agreement between rounds | the share of points whose labels in the two rounds were the same |
| intra-rater agreement | how often one person's labels match on two different days; it speaks of consistency, not correctness, and is usually higher than agreement between different people (inter-rater agreement) |
| agreement table (cross-tabulation) | a table whose rows are the round 1 answers and columns the round 2 answers, with the number of points with that pair in each cell; the agreements lie on the diagonal |
| third look (adjudication) | a new decision on a disputed point, by the same rule, with the earlier answers hidden |
| final label | the label of a point against which the map is checked: the common answer of the two rounds, or the answer of the third look |

## Possible mistakes

- **`Open Field Calculator` will not let you create a column.** Editing mode is not on: menu `Layer` → `Toggle Editing`.
- **The new column is filled in only one row, with `NULL` in the others.** A row was selected when the calculator was started, and `Only update 1 selected feature(s)` was ticked. Click `Deselect all`, open `Open Field Calculator` again, tick `Update existing field`, choose this column, the same expression, `OK`. With the same *seed*, `rand` gives the same numbers, so the row already filled will not change.
- **There is no list in a `label_2` cell.** `Value Map` was set for a different field, or `Apply` was not clicked. Open `Attributes Form` and check `label_2`.
- **`Statistics by category` has rows with an empty `label_2`.** Points were missed in round 2. Go back to step 6.
- **`label_final` is empty everywhere, or the single word `label_1` everywhere.** The column names in the `if` expression are in single quotes. They need double quotes: `"label_1"`, `"label_2"`.
- **The CSV file has one row.** `Save only selected features` was ticked, and one row was selected in the table. Click `Deselect all`, untick the box and save again.
- **The round 1 columns are visible during round 2.** Open `Organize Columns` and untick the columns with a 1 in their name.

## Exercise

A day after first labelling the points around your own fire, label them a second time: in a new random order, with round 1 hidden. Make an agreement table, set the final labels, and settle the disputed points with a third look.

:::{dropdown} Answer
The sign that it worked is that each point has three labels (two rounds and the final one), the agreement table adds up to the number of points, and the number of final labels where the rounds agreed equals the sum of the diagonal. Look at where the disagreements lie: if mostly at the edge of the burn scar, your labelling works as it should; if in the middle of the burn scar or far from it, reread your rule.
:::

## What we can do now

- Label a second time blind: a new repeatable order and the round 1 answers hidden.
- Build an agreement table of two rounds in one run of `Statistics by categories`, and calculate the share of agreements.
- Fill a column by a condition with the `if` function in the field calculator.
- Settle disputed points with a third look, by the same rule.
- Save the answer key for the check as a separate file before any map.

## What we saved

- `bustantigo/work/ref_units.gpkg` – 225 squares: the labels of rounds 1 and 2 and the final label;
- `bustantigo/work/reference_labels_<date>.csv` – the answer key for checking the burn scar map, 225 rows;
- `bustantigo/log.txt` – entries about round 2, the agreement, the third look and the result.

## Sources

Background reading: QGIS Documentation. User Manual: Working with the Attribute Table; Vector analysis → Statistics by categories. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoranalysis.html> – accessed 21 December 2026.

1. Project repository: burn scar map validation protocol, `research/validation-protocol.md`, sections 4 and 5; decisions file `research/decisions.md`, entry of 20 December 2026 (evening).
2. Powell R.L., Matzke N., de Souza C. Jr., Clark M., Numata I., Hess L.L., Roberts D.A. 2004. Sources of error in accuracy assessment of thematic land-cover maps in the Brazilian Amazon. *Remote Sensing of Environment* 90(2): 221–234. DOI 10.1016/j.rse.2003.12.007. Open copy: <https://phylo.wdfiles.com/local--files/nicholas-j-matzke/Powell_etal_2004_RSE_error_land-cover_maps_Amazonia.pdf>
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tile T29TPJ: the products of 3 April 2026 (Sentinel-2B) and 10 April 2026 (Sentinel-2A). Contains modified Copernicus Sentinel data (2026).
