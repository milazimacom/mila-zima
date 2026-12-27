# Mila Zima MCP server

Read-only. The public one runs at `https://milazima.com/mcp` (streamable HTTP, no key); you do not need to run your own.

```json
{ "mcpServers": { "mila-zima": { "type": "http", "url": "https://milazima.com/mcp" } } }
```

The server is here too: [`server.py`](server.py), one Python file, Python 3.8+, no dependencies. It reads this kit's `mila.json`:

```bash
git clone https://github.com/milazimacom/mila-zima
cd mila-zima
python3 mcp/server.py mila.json
```

That is stdio, for desktop clients:

```json
{ "mcpServers": { "mila-zima": { "command": "python3", "args": ["/path/to/mila-zima/mcp/server.py", "/path/to/mila-zima/mila.json"] } } }
```

The local server has every tool except `check_picture`, which runs only on the public one.

`server.py` is MIT ([LICENSE](LICENSE)); the pictures and the character are under the [fan licence](../LICENSE.md). The same file works for any character: [virtual-artist-mcp](https://github.com/milazimacom/virtual-artist-mcp).

Registry entry: [`server.json`](../server.json) (`com.milazima/mila-zima`).
