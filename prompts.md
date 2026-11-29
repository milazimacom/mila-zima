# Prompts for Mila Zima

**Attach `ref/01-face-front.jpg` to your message first, then paste the prompt.** Her face comes from the picture, not from the words. Keep the prompt in English. Replace the scene with your own; everything else keeps her the same.

## A picture of her

```
The attached picture shows Mila Zima, an AI-generated character. Make a new photograph of this same woman. Keep her face, her freckles and her eye colour exactly as they are in the picture. She tunes a guitar on the edge of a hotel bed in the late afternoon, seen from the waist up, in fitted clothes that suit the place and the weather, her long wavy dark blonde hair down, bare-faced, her lashes naturally dark at the roots, wearing her septum ring, one small closed silver hoop with a row of tiny silver beads along its lower curve and no other jewellery, no tattoos. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.
```

Attach 01-face-front.jpg to your message first, then paste this. For chat apps that take a picture and for image models with a reference input. Aspect 3:4.

## Full length

```
The first attached picture shows the face of Mila Zima, an AI-generated character; the second shows her full length. Make a new photograph of this same woman. Keep her face, her freckles and her eye colour exactly as they are in the first picture. She tunes a guitar on the edge of a hotel bed in the late afternoon, seen head to toe, in fitted clothes that suit the place and the weather, her long wavy dark blonde hair down, bare-faced, wearing her septum ring, one small closed silver hoop with a row of tiny silver beads along its lower curve and no other jewellery, no tattoos. She is tall, about 175 cm, with long slim legs, a narrow waist, round hips and slim arms. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.
```

Attach 01-face-front.jpg first and 05-full-length.jpg second, then paste this. Aspect 9:16.

## A five-second clip

```
She looks up from the guitar and starts to sing, quietly. Small natural movement, a handheld camera that barely moves. Her face stays the same from the first frame to the last. No text, no logos, no cuts. Five seconds.
```

Image to video. Make a picture of her first with the prompt above, check her face, then give that picture as the first frame. Keep it to five seconds: longer takes drift away from her face.

## A song in her sound

```
soul-pop with a rock edge, around 108 BPM, minor key. deep husky female alto, close and smooth in the verses, gritty chest-voice in the chorus. tight dry small-room studio sound: big snare, driving electric bass, rhythmic electric guitar, electric piano and Hammond organ in the chorus, stacked backing harmonies. the song begins on the first sung line and ends on a clean stop. -humming, -wordless intro, -ooh ad-libs, -crowd noise, -applause, -strings, -autotune
```

Paste into the style field of a music model and put your own words in the lyrics field. This gets near her sound; the voice itself is not given out. To hear your words in her voice, send them: https://milazima.com/write/

## Words only: a lookalike, not her

```
A candid photograph of an adult woman with a long face, strong chin and defined jaw, deep blue-grey eyes, bare-faced with lashes naturally dark at the roots, full lips, dense freckles across the nose and cheeks, fair, light wheat skin, long wavy voluminous dark blonde hair with darker roots, one small closed silver septum hoop with a row of tiny silver beads along its lower curve and no other piercing jewellery. She tunes a guitar on the edge of a hotel bed in the late afternoon, seen from the waist up, in fitted clothes that suit the place and the weather. No tattoos anywhere on her body, bare unmarked skin. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.
```

Only for tools that take no picture. Words alone cannot make the same face: this gives a woman who looks like her, and a different one each time.

## The template behind them

Words in braces are filled in for you by the MCP tool `build_prompt`.

- `still`: The attached picture shows Mila Zima, an AI-generated character. Make a new photograph of this same woman. Keep her face, her freckles and her eye colour exactly as they are in the picture. She {scene}, seen from the waist up, in {clothes}, {hair}, bare-faced, her lashes naturally dark at the roots, wearing {ring} and no other jewellery, no tattoos. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.
- `full_length`: The first attached picture shows the face of Mila Zima, an AI-generated character; the second shows her full length. Make a new photograph of this same woman. Keep her face, her freckles and her eye colour exactly as they are in the first picture. She {scene}, seen head to toe, in {clothes}, {hair}, bare-faced, wearing {ring} and no other jewellery, no tattoos. She is tall, about 175 cm, with long slim legs, a narrow waist, round hips and slim arms. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.
- `clip`: She {scene}. Small natural movement, a handheld camera that barely moves. Her face stays the same from the first frame to the last. No text, no logos, no cuts. Five seconds.
- `still_text_only`: A candid photograph of {face}. She {scene}, seen from the waist up, in {clothes}. {always}. Her eyes are on what she is doing; she is unaware of the camera. A candid photograph taken by another person standing about three metres away, a little to one side of her. Natural uneven light, slight grain.

## Hair styles

- `down`: her long wavy dark blonde hair down
- `tied_back`: her long wavy dark blonde hair tied back
- `ponytail`: her long wavy dark blonde hair in a high ponytail
- `one_braid`: her long dark blonde hair in one loose braid over her shoulder
- `two_braids`: her long dark blonde hair in two long braids
- `bun`: her dark blonde hair in a loose messy bun with a few wavy strands falling around her face
- `half_up`: her long wavy dark blonde hair half up, tied at the crown, the rest down
- `scarf`: her long wavy dark blonde hair down under a thin scarf tied as a headband
- `clip`: her long wavy dark blonde hair twisted up and held with a claw clip, a few wavy strands falling around her face

## What we learned making her

- **Give the face first.** Without her picture you get a stranger. No description, however long, makes the same face twice.
- **Keep the prompt in English.** Translated, it drifts. The prompts on this page stay in English even when your browser translates the rest.
- **Write what she does, not how she looks.** The face comes from the picture. Spend your words on the place, the light and what her hands are doing.
- **Leave out the polish.** Words like beautiful, perfect, flawless, cinematic and studio lighting smooth her skin and take the freckles. Ask for natural uneven light.
- **Say what you want, not what you do not.** Writing “no phone” or “no wrinkles” tends to call them in. Describe the picture you want instead.
- **Check the hair and the ring.** Dark blonde, not red. One small closed silver hoop in the septum, with a row of tiny beads. If either is off, make it again.

## Words to keep out

young, girl, teen, seductive, sultry, lingerie, wet, beautiful, perfect, flawless, cinematic, studio lighting, model

Label every picture, clip or song: "AI-generated · Mila Zima fan work · milazima.com".
