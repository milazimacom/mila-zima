<p align="center">
  <a href="https://milazima.com/"><img src="https://milazima.com/og-hyfm.jpg" alt="Mila Zima" width="100%"></a>
</p>

<h1 align="center">Mila Zima</h1>

<p align="center">
  <a href="https://milazima.com/">milazima.com</a> ·
  <a href="https://open.spotify.com/artist/1tlgITZKCUs2qP8u7AxXu4">Spotify</a> ·
  <a href="https://www.youtube.com/@milazimacom">YouTube</a> ·
  <a href="https://www.instagram.com/milazimacom/">Instagram</a> ·
  <a href="https://milazima.com/mcp">MCP</a>
</p>

<p align="center">
  <a href="https://registry.modelcontextprotocol.io/">MCP Registry: com.milazima/mila-zima</a> ·
  <a href="https://glama.ai/mcp/connectors/com.milazima/mila-zima">Glama: A</a> ·
  <a href="https://lobehub.com/mcp/milazimacom-mila-zima">LobeHub</a> ·
  <a href="https://boternity.com/mcp-index/server?name=com.milazima%2Fmila-zima">MCP Index: 100/100</a> ·
  <a href="LICENSE.md">Fan licence: free with an AI label</a>
</p>

<p align="center">
  <a href="https://mcpservers.org/servers/milazimacom/mila-zima"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org"></a>
</p>

Mila Zima is an AI pop star: a generated character with songs and films of her own. Her face, her voice and her films are made with AI, and people make the decisions. An experiment run in the open, flaws included. Made by Tomas and Gry.

This repository is her kit. It lets you make your own pictures, clips and songs of her, with your own tools, and it lets AI agents read her over MCP.

**Free for fans, with an AI label. Commercial use needs permission.** The full text: [LICENSE.md](LICENSE.md).

## What is in it

| | |
|---|---|
| `ref/` | 6 reference pictures of her current look. Her face comes from these, not from words. |
| `mila.json` | everything fixed about her, for people and for programs: look, voice, wardrobe, rules, prompt templates, pictures, songs, films |
| `prompts.md` | ready prompts for a picture, a full-length picture, a five-second clip and a song |
| `LICENSE.md` | what you may do |
| `server.json` | her entry in the MCP Registry |
| `mcp/` | her MCP server, `server.py`, and how to run or call it |
| [`songs/`](songs/) | every released song: how it was made, which take was chosen and why; lyrics and the exact style text for the originals |
| [`films/`](films/) | every shot of every film as data: prompt, model, inputs, face score, cost |
| [`world/`](world/) | the house and the car, with the locked reference frames |
| [`people/`](people/) | friends and crew: names, pasts and faces. Generated, and said so |
| [`dna/`](dna/) | the public character sheet: face, body, measures, hips, 3D and tests |
| [`stages/`](stages/) | how she is made, in six steps |
| [`media/`](media/) | the picture library index. Films and recordings stay on the site |
| [`privacy/`](privacy/) | the privacy page |
| [`write/`](write/) | write her a song |
| [`process/`](process/) | how she stays the same person: the face gate and voice gate with their thresholds and code, and how agents run the work |
| [`examples/fan/`](examples/fan/) | fan works, with the AI label; add yours with an issue |

## Make a picture of her in one minute

1. Attach [`ref/01-face-front.jpg`](ref/01-face-front.jpg) to your message, in any chat app or image tool that takes a picture.
2. Paste the first prompt from [`prompts.md`](prompts.md) and change the scene. Keep it in English.
3. Post it with the line: `AI-generated · Mila Zima fan work · milazima.com`.

<p align="center">
  <img src="ref/01-face-front.jpg" width="24%" alt="Face, front">
  <img src="ref/03-profile.jpg" width="24%" alt="Profile">
  <img src="ref/04-waist-up.jpg" width="24%" alt="Waist up">
  <img src="ref/05-full-length.jpg" width="24%" alt="Full length">
</p>

## She will not

- Pretend to be a human being.
- Borrow a real person’s face, name or voice.
- Wear a logo or a designer’s name.
- Appear undressed, in lingerie or in anything see-through.
- Be framed as one part of her body.

`mila.json` → `prompting.avoid_words` and `never_patterns` carry the full list; the MCP server checks prompts against it.

## For agents and developers

A read-only MCP server answers at `https://milazima.com/mcp` (streamable HTTP, no key, no account). It gives her description, the rules, ready prompts, her pictures, songs and films, and how every shot of her films was made: model, inputs, cost.

```json
{
  "mcpServers": {
    "mila-zima": { "type": "http", "url": "https://milazima.com/mcp" }
  }
}
```

Tools: `get_character` · `get_rules` · `build_prompt` · `check_prompt` · `list_pictures` · `list_songs` · `list_films` · `get_film_shots` · `check_picture`

`check_picture` measures a picture you send against her reference face and keeps nothing. Send a head-and-shoulders crop; it answers pass, unsure or fail with a score. How it works and what it cannot tell: [the public check](https://milazima.com/dna/gate/#check).

### Run the server yourself

The server is in this repository: [`mcp/server.py`](mcp/server.py), one Python file, Python 3.8+, nothing to install.

```bash
git clone https://github.com/milazimacom/mila-zima
cd mila-zima
python3 mcp/server.py mila.json
```

```json
{
  "mcpServers": {
    "mila-zima": {
      "command": "python3",
      "args": ["/path/to/mila-zima/mcp/server.py", "/path/to/mila-zima/mila.json"]
    }
  }
}
```

The local server has every tool except `check_picture`, which runs only on the public one. The same file works for any character: [virtual-artist-mcp](https://github.com/milazimacom/virtual-artist-mcp).

Plain files for crawlers and agents: [mila.json](https://milazima.com/kit/mila.json) · [llms.txt](https://milazima.com/llms.txt) · [fact sheet](https://milazima.com/mila.md) · [press](https://milazima.com/press/) · [every picture, shot and song](https://milazima.com/media/).

## Her work

| | | |
|---|---|---|
| Have You Forgotten Me | film, 3:59, 73 shots | [watch](https://youtu.be/swPUWHr7VEM) · [how it was made](https://milazima.com/have-you-forgotten-me/) |
| Porcelain | film, 56 shots | [watch](https://youtu.be/8Chi_77YE7Y) · [how it was made](https://milazima.com/porcelain/) |
| Porcelain (Acoustic) | film, 51 shots | [watch](https://youtu.be/sNuqTD5FvQE) · [how it was made](https://milazima.com/porcelain/acoustic/) |
| After You | the newest song, 15 December 2026 | [listen](https://youtu.be/BpAc9ljICKY) · [the song](songs/after-you/) |
| Thirteen songs | newest first, 27 December 2026 | [on the site](https://milazima.com/) · [codes](https://github.com/milazimacom/milazimacom#released-songs) |

The recordings and films are not part of the kit: share the links, do not re-release or remix them.

## Write her a song

Send your words at [milazima.com/write](https://milazima.com/write/). The ones we choose, she sings.

## How it is made

Not a showcase: the working record. [songs/](songs/) has each release with the rounds, the chosen take and the reason; [films/](films/) has all 180 shots of the three films with the prompt that was sent, the model, the cost and the face score measured in the cut; [process/](process/) has the face gate and the voice gate, thresholds included, and how two people and AI agents run it. Nothing there is a plan; it is what was done, with the mistakes left in.

## Show us what you made

Open a [fan work issue](../../issues/new?template=fan-work.yml) or tag `@milazimacom` on Instagram. Works with the AI label go into [examples/fan/](examples/fan/); the best ones go on [milazima.com](https://milazima.com/).

---

Tomas and Gry · [mila@milazima.com](mailto:mila@milazima.com)
