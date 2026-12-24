# Run a server

<!-- agent-hint
covers: the plugin behind ovos-persona-server, and the Docker image of this repository
source: Dockerfile, persona/rivescript_bot.json
generated: no
verify: python3 docs/check_examples.py
see: docs/configuration.md
-->

This page shows how to put the bot behind a chat server.

## With ovos-persona-server

1. Install the server and the plugin.

   ```bash
   uv pip install --prerelease=allow ovos-persona-server ovos-solver-rivescript-plugin
   ```

2. Save this persona as `rivescript_bot.json`. The repository has the same file in
   `persona/`.

   ```json
   {
     "name": "rivescript-bot",
     "solvers": [
       "ovos-solver-rivescript-plugin"
     ]
   }
   ```

   `solvers` is an alias of `handlers`.

3. Start the server.

   ```bash
   ovos-persona-server --persona rivescript_bot.json
   ```

4. Send a message to the OpenAI-compatible endpoint.

   ```bash
   curl http://localhost:8337/openai/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model": "rivescript-bot", "messages": [{"role": "user", "content": "knock knock"}]}'
   ```

The server listens on port 8337, on all network interfaces, unless you set `--port` or
`--host`.

All clients of the server share one conversation with the bot.

## With Docker

The `Dockerfile` installs `ovos-persona-server` from PyPI. It installs the plugin from
the local copy of the repository. Build and start the image from the repository root.

```bash
docker build -t rivescript-bot .
docker run -p 8337:8337 rivescript-bot
```

The container starts the server with `persona/rivescript_bot.json` and with the MCP
endpoint at `/mcp`. To change the bot variables, edit that file before you build.

---
[← Prev](python.md) · [Home](index.md)
