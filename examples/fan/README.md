# Fan works

Pictures, clips and songs of Mila made by other people, with the AI label. The folder is empty on purpose: it fills with what people send, not with our own work.

To add yours, open a [fan work issue](../../../../issues/new?template=fan-work.yml). What goes in, per work: a small preview (or the link if it is a clip or a song), the tool, the prompt or style text if you shared it, your name or handle, the date.

## What counts

- Made with the kit: her reference pictures in [`ref/`](../../ref/) and a prompt built on [`mila.json`](../../mila.json) or [`prompts.md`](../../prompts.md).
- Carries the line `AI-generated · Mila Zima fan work · milazima.com` where it is posted.
- Keeps the rules in [LICENSE.md](../../LICENSE.md): not undressed, no real person's face or name, no logo, not for sale.

## A worked example, so the format is clear

| | |
|---|---|
| Work | a picture: Mila on a tram platform at dusk, coat open, looking left |
| Tool | any image model that takes a reference picture |
| Given | `ref/01-face-front.jpg` and `ref/04-waist-up.jpg` |
| Prompt | the first prompt in `prompts.md`, scene line changed to "tram platform at dusk, wet pavement, she looks to the left, coat open" |
| Check | `check_prompt` on the MCP server returned `ok: true` |
| Label | AI-generated · Mila Zima fan work · milazima.com |

The picture itself is yours to make.
