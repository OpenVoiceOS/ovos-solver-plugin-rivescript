# RiveScript chat plugin

<!-- agent-hint
covers: what the plugin does, the install line, the persona file, one Python example
source: ovos_solver_rivescript_plugin/__init__.py, pyproject.toml, persona/rivescript_bot.json
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin is a chat engine for
personas. It answers with [RiveScript](https://www.rivescript.com/), a rule-based
chatbot language. The package bundles an English RiveScript brain. It does not use a
language model.

## Install

```bash
uv pip install --prerelease=allow ovos-solver-rivescript-plugin
```

The flag is necessary. The stable release `0.0.1` has no chat engine, and it requires
an `ovos-plugin-manager` version below 2.

Install the plugin in the environment that loads your persona.

## Configuration

A persona selects the plugin. A persona is a JSON file that
[ovos-persona](https://github.com/OpenVoiceOS/ovos-persona) and
[ovos-persona-server](https://github.com/OpenVoiceOS/ovos-persona-server) read.
For OpenVoiceOS, put the file in `~/.config/ovos_persona/`.
The `handlers` key needs a prerelease of `ovos-persona`, version `0.8.0a1` or later. The
stable release reads only the `solvers` key.

```json
{
  "name": "rivescript-bot",
  "handlers": ["ovos-solver-rivescript-plugin"],
  "ovos-solver-rivescript-plugin": {
    "name": "Zorb"
  }
}
```

The block with the plugin name is optional. Its `name` key sets the name that the bot
gives. [Configuration](docs/configuration.md) lists all the keys.

## Example

```python
from ovos_plugin_manager.templates.agents import AgentMessage, MessageRole
from ovos_solver_rivescript_plugin import RivescriptChatEngine

engine = RivescriptChatEngine()
reply = engine.continue_chat(
    [AgentMessage(role=MessageRole.USER, content="knock knock")]
)
print(reply.content)
# Who's there?
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | All pages in reading order |
| [Configuration](docs/configuration.md) | Persona setup, bot variables, your own brain |
| [The bundled brain](docs/brain.md) | What you can say, and what fails |
| [Use from Python](docs/python.md) | The two classes and their entry points |
| [Run a server](docs/server.md) | A chat server with `ovos-persona-server` or Docker |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/agent-plugins-reference/) | This plugin among the other agent plugins |

## Credits

- JarbasAi wrote the plugin.
- Noah Petherbridge created [RiveScript](https://www.rivescript.com/).

The brain files name these sources:

- Many brain files carry the notice "(C) Noah Petherbridge 2015", under a Creative
  Commons Attribution-ShareAlike International License.
- The knock-knock jokes are by Square Bear (www.square-bear.co.uk).
- The code that writes the poems comes from the
  [haiku generator of 101 Computing](http://www.101computing.net/haiku-generator-in-python/).

## License

The [LICENSE](LICENSE) file holds the Apache License 2.0. `pyproject.toml` declares MIT.
The brain files keep their own notices.
