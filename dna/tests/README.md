# Mila DNA · Plan — Mila Zima

> Mila Zima is an AI-generated character. The plan: the findings, the three routes, and the body card by view.

Page: https://milazima.com/dna/tests/ · Site index for machines: https://milazima.com/llms.txt

---

Mila DNA · the notebook

The plan: the findings, the three routes, and the body card by view.

1 section · 0 pictures · 5 tables

[Sheet](https://milazima.com/dna/) · [Face](https://milazima.com/dna/face/) · [Body](https://milazima.com/dna/body/) · [Measures](https://milazima.com/dna/measures/) · [Hips](https://milazima.com/dna/hips/) · [3D](https://milazima.com/dna/3d/) · [Tests](https://milazima.com/dna/tests/)

[Plan](https://milazima.com/dna/tests/) · [Measure](https://milazima.com/dna/tests/measure/) · [Waist](https://milazima.com/dna/tests/waist/) · [Video](https://milazima.com/dna/tests/video/) · [Decision](https://milazima.com/dna/tests/decision/)

The badges: locked does not change · measured measured from a locked card · proposal waits for a decision · missing no card or no number · undefined no method.

Her private life is not in the notebook. The test pictures and the test shot are shown as tests: they are not references and are not used anywhere else.

01 · Plan

## C · A body-aware identity model: the plan

closed · 6 Dec 16:22

The five steps of Route 1 were done. The aim: Mila's body should come out at the measures of the locked cards in every picture and every shot, from behind as well.

### The findings that shaped the plan

| Finding | What it means | Source |
|---|---|---|
| The video tool (Wan 3.0) cannot be trained | Its weights are closed and fine-tuning is not supported. Identity is carried by reference pictures only: at most 10 pictures a request. | [iimagined.ai](https://iimagined.ai/blog/wan-3-0-release-open-weights) |
| The picture tool (Seedream 5.5) cannot be trained | A closed endpoint; at most 10 references. Until 5 Dec 14:41 the picture maker gave 5 faces + the front card + the side card facing right for every picture; the back card and the three-quarter cards were given for none. | the production tool |
| In the test shots from behind the body cards had been given incompletely | The side card was given to no shot, the back card was left out of two shots from behind; a phrase about the body that is not in the record had been added to the prompt by hand. | project record |
| The old trained identity model was not enough | Four rounds (FLUX.1-dev): in the best round the face match stayed at 0.64–0.74 from the front with a calm face, and training was stopped. The licence of that base is closed to commercial use. | project record |
| There is a trainable picture base with a commercial licence | FLUX.2 klein 4B (Apache 2.0); 1,500–3,000 steps are suggested for a character. | [docs.bfl.ml](https://docs.bfl.ml/flux_2/flux2_klein_training) |
| The trainable video base is an older version | Wan 2.2 (Apache 2.0) can be trained; 720p, it runs on a rented GPU. Whether it can take the place of Wan 3.0 is not known. | [github.com](https://github.com/Wan-Video/Wan2.2) |

### Three routes

| Route | What is done | Cost | GPU credit | Risk | Advice |
|---|---|---|---|---|---|
| 1 · A reference set (no training) | The identity “model” becomes a fixed set: the face sheet + the body cards chosen by view (from the front: front + side · from behind: back + side · three-quarter: three-quarter + side) + the body sentence from the record + a measure check on every picture. It works in both of the tools in use. | 3.09–3.60 $ | — | The tool may shift the body in spite of the references; the test shows it in numbers. | ADVISED: this first |
| 2 · Training a picture model (FLUX.2 klein 4B) | A set is built from the locked cards (body, detail, face) and trained on a rented GPU. The resulting model cannot be plugged into Seedream or into Wan 3.0: it only makes its own pictures. | 0 $ from the account; it spends GPU credit | 96–144 (estimate: 2–3 hours on an RTX 4090) | In the old four rounds the face ceiling was not passed; if the same happens the pictures will not pass the gate. The decision to train had been stopped: it is reopened only on the owner's word. | If Route 1 is not enough |
| 3 · Training a video model (Wan 2.2) | The only trained route that could carry the body through motion. Every shot would be made on a rented GPU; Wan 3.0 would be dropped. | 0 $ from the account; it spends GPU credit | not measured | Its cost and quality were not measured; the way shots are made from stock motion would have to be rebuilt. A free reading is needed first. | Not advised for now |

### The steps of Route 1 step 5 done (6 Dec 16:22): the set went on record as the “identity set”, with the waist note · C closed

| Step | Work | Cost | Start |
|---|---|---|---|
| 1 | Choice by view was added to the picture tool: for a picture from behind the back card goes into the references, for three-quarter the three-quarter card, for a side picture the card facing that side. The body sentence and the card paths are read from the record. For a picture from the front the prompt and the references are exactly as before (compared over 1,152 combinations). No picture was made: the other views were not tested. | free | DONE · 5 Dec 14:43 |
| 2 | Measure test: 4 views (front, back, side, three-quarter) × 8 candidates = 32 pictures. A place and light different from the cards; tight leggings and a tight top so that it can be measured. Every picture goes through the measuring tool. | 3.65 $ | DONE · 6 Dec 15:02 · second round (waist) 6 Dec 15:28, 1.22 $ |
| 3 | The result is written on the page: in how many of the 8 candidates of each view all rows are inside the line. The choice among the passing pictures is the owner's. | free | DONE · the result is below; these are test pictures, so nothing is chosen |
| 4 | Video test: 3 shots of walking away (Wan 3.0, 720p, 5 s). Face, back card and side card on one reference sheet; the same tight outfit. Frames are measured and put beside the old shots from behind. | 0.90 $ | DONE · 6 Dec 16:03 · no motion video was given as a reference, 0.30 $ a shot |
| 5 | Decision: if the set holds, it is written to the record as the “identity set” and the measure check runs on every body picture. If it does not, a separate plan for Route 2 is brought. | free | DONE · 6 Dec 16:22 · the answer was “the waist is fine as it is”; the set went into the record with a note on the waist |
| Costs, 6 Dec 16:22 | Number |
|---|---|
| Per picture (the last body card candidates, 398 pictures) | median 0.059 $ · highest 0.075 $ |
| Video shot (Wan 3.0, 720p, 5 s) | 0.60 $ |

In a stage outfit (skirt, boots) the measuring tool cannot read the body; in those frames only a comparison by eye is made. The measuring tool cannot separate camera tilt; test pictures are asked for with a level camera.

### Step 1: the body card by view

In every picture the first five references are the face pictures; the sixth and seventh are the two body cards below. Recorded on 5 Dec 2026 14:41.

| View | 6th reference | 7th reference | Status |
|---|---|---|---|
| From the front | front card | side card (facing right) | the way in use, unchanged · [test of 6 Dec](https://milazima.com/dna/tests/measure/#idset-test) |
| From behind | back card | side card (facing right) | not tested · [test of 6 Dec](https://milazima.com/dna/tests/measure/#idset-test) |
| Three-quarter, turned right | three-quarter card (right) | side card (facing right) | not tested · [test of 6 Dec](https://milazima.com/dna/tests/measure/#idset-test) |
| Three-quarter, turned left | three-quarter card (left) | side card (facing left) | not tested |
| From the side, facing right | side card (facing right) | front card | not tested · [test of 6 Dec](https://milazima.com/dna/tests/measure/#idset-test) |
| From the side, facing left | side card (facing left) | front card | not tested |

The body sentence (unchanged, moved from the code into the record): “tall, about 175 cm, with a full bust, a very narrow waist, round hips clearly wider than her waist, and long slim legs”. For a picture from behind the sentences about the face, the lashes and the ring are not written into the prompt; the picture goes to the gate as faceless, and the face, eye and ring passes do not run. The five face files are given in slots 1–5 for a picture from behind as well: what is left out is the sentence, not the file.

Mila DNA · next

[Measure](https://milazima.com/dna/tests/measure/)

---

Mila Zima is an AI pop star: her face, her voice and her films are generated, and people make the decisions. An experiment run in the open, flaws included.
Contact: mila@milazima.com · https://www.instagram.com/milazimacom/ · https://www.youtube.com/@milazimacom
