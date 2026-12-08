# Mila DNA · Gate — Mila Zima

> Mila Zima is an AI-generated character. Where the line is, and the public check.

Page: https://milazima.com/dna/gate/ · Site index for machines: https://milazima.com/llms.txt

---

Character sheet

Where the line is, and the public check.

1 section · 0 pictures · 1 table

[Sheet](https://milazima.com/dna/) · [Face](https://milazima.com/dna/face/) · [Body](https://milazima.com/dna/body/) · [Measures](https://milazima.com/dna/measures/) · [Hips](https://milazima.com/dna/hips/) · [3D](https://milazima.com/dna/3d/) · [Tests](https://milazima.com/dna/tests/)

[Sheet](https://milazima.com/dna/) · [Set](https://milazima.com/dna/set/) · [Gate](https://milazima.com/dna/gate/)

01 · Gate

## Where the line is.

| Check | Frame | Line |
|---|---|---|
| Face | Calm, from the front | ≥ 0.60 |
| Face | Small in the frame | ≥ 0.55 |
| Face | With an expression | ≥ 0.47 |
| Face | In profile | ≥ 0.45 |
| Colour | Skin · hair · iris, as colour difference ΔE | ≤ 6 · 8 · 9 |
| Body | Each ratio, against the card of that view | within 7 % |

A face score is similarity to the locked face, from 0 to 1, on our own tool. Photographs of 34 other women score 0.17 at most. The kit pictures score 0.51 to 0.75.

Another tool will give other numbers, and they do not carry over to this line. A picture that has not been through a check is fan work: label it as such, and do not call it checked.

- **Below the line.** Do not use the picture. Make another. Do not move the line.
- **Expression and profile.** At 0.47 and 0.45 a score cannot tell her from a look-alike. Look at those frames as well.

### The public check

Our own tool cannot be opened to others: its face model is not licensed for that. There is a second, free measure that anyone may call. It checks her face and nothing else.

- **Where.** The tool check_picture on the MCP server at https://milazima.com/mcp. No key.
- **What to send.** Crop the full-size picture to her head and shoulders. Scale the crop to about 512 pixels. Save it as JPEG, under 150 kB, and send the file in base64.
- **Pass.** 0.68 or more.
- **Unsure.** 0.60 to 0.68. Put the picture beside the locked face and look. Do not call it checked.
- **Fail.** Below 0.60.
- **Turned face.** Measured, but it never passes: unsure at 0.40 or more, fail below. On a turned face the check cannot tell her from a look-alike.
- **Not measured.** The face is under 120 pixels tall, or not found. It says which.

curl -s https://milazima.com/mcp -H 'content-type: application/json' -d '{ "jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": { "name": "check_picture", "arguments": { "image_base64": "'"$(base64 -w0 crop.jpg)"'" } } }'

The two lines were set on crops made that way. Of 72 pictures of her that face the camera, 62 passed, 10 were unsure and none failed. 20 pictures of her with the face turned were all unsure, at 0.47 to 0.80. 7 calm pictures of a look-alike we turned down, facing the camera, all failed, at 0.59 at most. Of 8 pictures of the same look-alike that sing, talk or laugh, 7 failed and 1 came out unsure, at 0.64 at most; none passed. 8 pictures of the look-alike with the face turned were all unsure, at 0.46 to 0.67, which overlaps her own turned pictures. 30 other people all failed, at 0.27 at most.

- **It is not the gate.** It uses another face model, and its numbers are not the numbers in the table above. Our own pictures still go through the gate.
- **One look-alike.** The lines were tried against one look-alike face: calm, with an expression, and turned. Another may come closer. A pass is a reason to look, not a reason to stop looking.
- **Expression.** The check does not know a calm face from one that sings, talks or laughs, and keeps the same lines. Of 5 such pictures of her that face the camera: 4 pass, 1 unsure, none fail.
- **Not checked.** Her body, her hair, the ring, clothes. Check those against this sheet by eye.
- **Nothing is kept.** The picture is measured and dropped.

Mila DNA · next

[Face](https://milazima.com/dna/face/)

---

Mila Zima is an AI pop star: her face, her voice and her films are generated, and people make the decisions. An experiment run in the open, flaws included.
Contact: mila@milazima.com · https://www.instagram.com/milazimacom/ · https://www.youtube.com/@milazimacom
