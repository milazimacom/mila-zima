# Process

How a generated character stays the same person across hundreds of pictures, five songs and three films, run by two people and AI agents. This is the part people ask about. Everything below is in use; nothing is a plan.

## 1. One record, read by every tool

`mila.json` is the single source. Her face, body, hair, ring, colours, voice, wardrobe, the things she will not do, the words to keep out of prompts. Nobody describes her from memory: a prompt is built from the record (`build_prompt` on the MCP server does exactly that) and the reference pictures in `ref/` go with it. A generated picture of her is never used as a reference for the next one; only the seven locked reference frames are.

## 2. The face gate

Every frame that will be used, posted or cut into a film goes through `tools/face_gate.py` first. It detects the face, compares its embedding to the locked face, measures skin, hair and iris colour in CIELAB, texture, and face and body proportions. A frame that fails is not used, not shown, not argued about. Thresholds, as set on 13 Nov 2026 and still in force:

| Check | Threshold | Means |
|---|---|---|
| Face similarity, calm face from the front | 0.6 | embedding cosine similarity to the locked face; 34 photos of other women scored at most 0.17, a look-alike that was rejected scored 0.50 |
| Face similarity, small face | 0.55 | same, when the face is small in frame |
| Face similarity, expression | 0.47 | laughing, singing; below this the frame is out, above it a person still looks |
| Face similarity, profile | 0.45 | side view |
| Skin colour | ΔE ≤ 6 | CIEDE2000 distance to the record |
| Hair colour | ΔE ≤ 8 |  |
| Iris colour | ΔE ≤ 9 |  |
| Texture | ≥ 0.7 | skin detail relative to the locked face at the same size; catches the waxy look |
| Face proportions | ± 6 % | eye distance, nose and mouth placement against the record |
| Body proportions | ± 7 % | shoulder, waist, hip against the record |

The gate does not prove identity: a look-alike can pass the expression and profile thresholds. So after the gate a person looks at the tattoo, the ring, the freckles and the hands, every time. Films are gated again after the cut, at the film's frame size (the per-shot "Face" line in `films/*/shots.json` is that measurement).

## 3. The voice gate

`tools/voice_gate.py` measures a vocal against the reference recording (Porcelain, acoustic): speaker-identity similarity with an ECAPA model, median pitch in semitones, brightness. It does not prove identity either; a foreign voice once scored 0.87. Its job is to rank takes of the same song and throw out the one that drifted. Selection is still done by ear, by two people.

## 4. Songs

Suno v6, one fixed Voice ("Mila"), one style text per direction, two takes per direction, lyric written and rewritten before any audio is made. The chosen take is downloaded with its stems and mixed and mastered again, with the numbers written down. Every round is in [songs/](../songs/).

## 5. Films

Shot plan hung on the measured seconds of the song. Five-second takes, 720p, Wan 3.0 for most shots; the face sheet and the reference stills go with every shot that shows her. Lip timing is measured against the word times of the recording; a 5-frame rhythm in the provider's output was found by measuring frame differences and is documented, not hidden. Every shot, with prompt, inputs, cost and face score: [films/](../films/).

## 6. Agents

The work is done by AI agents in an editor, with two people deciding. The agents keep a numbered rule list (800+ entries so far) where every decision, every mistake and every number is written with the date and the words the people used. A director's page of lessons from failed shots is read before every new film job. Those two documents are in Turkish and live on the site: [the record](https://milazima.com/wiki3/) and [the director's notes](https://milazima.com/yonetmen/). The MCP server exists so that other agents can read her without reading all of that.

## What is deliberately not here

Cover-song lyrics and audio. Account details and paid-service internals (model names and prices are given; accounts are not). Takes that were not chosen. Work still in progress.
