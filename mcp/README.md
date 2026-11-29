# Mila Zima MCP server

Read-only. The public one runs at `https://milazima.com/mcp` (streamable HTTP, no key); you do not need to run your own.

```json
{ "mcpServers": { "mila-zima": { "type": "http", "url": "https://milazima.com/mcp" } } }
```

The code is a separate, character-independent repository: [virtual-artist-mcp](https://github.com/milazimacom/virtual-artist-mcp). To run it with this kit:

```bash
git clone https://github.com/milazimacom/virtual-artist-mcp
python3 virtual-artist-mcp/server.py virtual-artist-mcp/examples/mila-zima/character.json
```

Registry entry: [`server.json`](../server.json) (`com.milazima/mila-zima`).
