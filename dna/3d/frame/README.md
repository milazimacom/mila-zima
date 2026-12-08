# Mila DNA · Frame — Mila Zima

> Mila Zima is an AI-generated character. The tool that measures a finished picture against the 3D body: the open points, and the first two tests.

Page: https://milazima.com/dna/3d/frame/ · Site index for machines: https://milazima.com/llms.txt

---

Mila DNA · the notebook

The tool that measures a finished picture against the 3D body: the open points, and the first two tests.

1 section · 1 picture · 4 tables

[Sheet](https://milazima.com/dna/) · [Face](https://milazima.com/dna/face/) · [Body](https://milazima.com/dna/body/) · [Measures](https://milazima.com/dna/measures/) · [Hips](https://milazima.com/dna/hips/) · [3D](https://milazima.com/dna/3d/) · [Tests](https://milazima.com/dna/tests/)

[3D body](https://milazima.com/dna/3d/) · [Frame](https://milazima.com/dna/3d/frame/) · [Shots](https://milazima.com/dna/3d/shots/)

01 · Frame

## B · Measuring a frame against the body

second version · 5 Dec 14:24

The tool finds the pose in a frame, works out the scale and the viewing angle, measures the widths of the torso and legs and compares them with the width the 3D body would show from that angle. Margin: angle ±20°, width ±8%. It gives no verdict; it shows a row that falls outside in red, and the frame is looked at by eye.

### Open points and where they stand

| Open point | What was done | Where it stands |
|---|---|---|
| Scale from the side | the place of the pose points was measured separately from the front, the side and behind (it was one constant before) | on the side cards -1.3% (before -8.1%) and +1.3% (before -5.7%) · over 41 side frames that are not locked cards the median is 1.1%, the largest 4.2% |
| Angle of the back card | the angle was tied to the locked cards: front 0°, side 90°, back 180° | front card 0° (before 5°) · back card 180° (before 160°) · side, facing right 90° (before 83°) · side, facing left 86° (before 76°) |
| Knee | a factor from the locked card for every row: measured on the card ÷ expected on the 3D body | front card, deviation from the line at the knee 0.1% (before 1.9%) · back card, deviation from the line at the knee 0.0% (before 4.0%). Rows outside the line among the 32 rows measured on the locked cards: 0 |
| When an arm covers the body | if the end of a measure line is closer than 5.5 cm to an arm, or the width jumps suddenly, that side counts as covered. If only one side is covered and the frame is exactly from the front or from behind, the measure is read from the open half | error of reading from the open half (95%): from the front bust 2.2%, waist 5.1%, hips 3.1% · from behind bust 2.4%, waist 3.0%, hips 3.6%. If both arms touch the body, or the frame is three-quarter, the row is not measured |
| Skirt, boots, jacket | could not be closed | the tool cannot tell cloth from skin: what it measures is the cloth, and the output picture has to be looked at |
| Camera tilt | could not be measured from one frame. Instead the common shift of the widths is measured: if it is over 5% the tool says “look by eye” and compares the rows by their ratio to each other | it cannot tell tilt from a body that is thicker everywhere; tested with drawings below |

### Test 1: locked cards with a known angle

![Lime: width measured and inside the line · red: outside the line · grey: not measured · white notch: the width expected from the 3D body](https://milazima.com/dna/nb/frame-measure-six-cards-1f6d2c.jpg)

*Lime: width measured and inside the line · red: outside the line · grey: not measured · white notch: the width expected from the 3D body 3D measuring body · the face is not Mila*

| Locked card, cm | Front card | Back card | Three-quarter, right | Three-quarter, left | Side, facing right | Side, facing left |
|---|---|---|---|---|---|---|
| Angle found | 0° (true 0°) | 180° (true 180°) | 52° | 44° | 90° (true 90°) | 86° (true 90°) |
| Scale found, pixels/cm | 9.37 (true 9.37) | 9.39 (true 9.39) | 9.32 | 9.07 | 9.38 (true 9.50) | 9.76 (true 9.63) |
| Bust (at the apex) | 28.7 -0.2% | 27.6 inside the line | arm against the body | arm against the body | 24.6 inside the line | 22.8 -7.0% |
| Waist (narrowest place) | 21.2 inside the line | 21.3 inside the line | arm against the body (a one-sided measure only exactly from the front / from behind) | arm against the body (a one-sided measure only exactly from the front / from behind) | 16.6 inside the line | 15.2 -6.3% |
| Hips (widest place) | 36.9 inside the line | 36.7 inside the line | arm against the body | arm against the body (a one-sided measure only exactly from the front / from behind) | 22.8 inside the line | 22.0 -4.2% |
| Top of the thigh | 16.6 inside the line | 16.8 +0.7% | arm in front | legs together | legs together | legs together |
| Mid-thigh | 12.8 -0.1% | 13.1 -0.1% | legs together | legs together | legs together | legs together |
| Knee | 11.4 +0.1% | 11.6 inside the line | legs together | 11.9 +6.2% | legs together | legs together |
| Calf (thickest place) | 11.1 inside the line | 11.2 inside the line | 10.6 -3.6% | 11.2 inside the line | legs together | legs together |
| Ankle (thinnest place) | 6.0 -0.5% | 6.0 -1.6% | 7.1 inside the line | 7.2 inside the line | legs together | legs together |
| Seen on the cards | Result |
|---|---|
| The two side cards | do not agree with each other: at the true scale the card facing right is deeper by +5.1% at the bust, +6.4% at the waist and +0.9% at the hips. The tool is set to the middle of the two and its scale errs in opposite directions on the two cards (-1.3% and +1.3%); that is why the rows read negative on the card facing left |
| Three-quarter cards | angle found 52° and 44° (the true value was not measured). The arms and the upper legs touch, so those rows were not measured. Rows outside the line among the 10 measured: 0 |

### Test 2: the same cards, shrunk to the size she has in a stage frame

In a stage shot Mila is small in the frame (1 pixel is about 0.4 cm). The cards were shrunk to that size and measured again; the numbers moved by 0.5 cm at most from those at full size.

| Shrunk card, cm | Front card | Back card |
|---|---|---|
| Angle found | 3° | 178° |
| Scale found, pixels/cm | 2.72 | 2.71 |
| Bust (at the apex) | 28.7 -0.2% | 28.1 inside the line |
| Waist (narrowest place) | 21.4 +0.2% | 21.5 +0.7% |
| Hips (widest place) | 36.7 inside the line | 36.9 +0.6% |
| Top of the thigh | 16.5 inside the line | 17.2 +2.8% |
| Mid-thigh | 12.7 -0.4% | 13.5 +1.3% |
| Knee | 11.4 +0.6% | 11.9 +2.9% |
| Calf (thickest place) | 11.1 inside the line | 11.3 inside the line |
| Ankle (thinnest place) | 6.0 inside the line | 6.4 inside the line |

Mila DNA · next

[Shots](https://milazima.com/dna/3d/shots/)

---

Mila Zima is an AI pop star: her face, her voice and her films are generated, and people make the decisions. An experiment run in the open, flaws included.
Contact: mila@milazima.com · https://www.instagram.com/milazimacom/ · https://www.youtube.com/@milazimacom
