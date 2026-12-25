# ovos-solver-plugin-rivescript

An OpenVoiceOS agent plugin that answers with a RiveScript brain. The package name is
`ovos-solver-rivescript-plugin`, with the words in another order than the repository
name.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_solver_rivescript_plugin/__init__.py` | `RivescriptBot`, `RivescriptChatEngine`, `RivescriptSolver` |
| `ovos_solver_rivescript_plugin/brain/en-us/` | the bundled `.rive` files |
| `ovos_solver_rivescript_plugin/version.py` | the version, which the release workflows write |
| `persona/rivescript_bot.json` | the persona that the Docker image serves |
| `Dockerfile` | `ovos-persona-server` with this plugin, port 8337 |
| `test/test_plugin.py` | answers and entry points |
| `test/test_bot_identity.py` | bot variables and their defaults |
| `docs/` | user documentation. `docs/check_examples.py` checks it against the source |

## Commands

`build-tests.yml` builds a wheel, installs it with the `test` extra and runs the tests
in `test/`. Locally:

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test
```

`lint.yml` runs ruff and actionlint. A ruff finding does not fail the job. An
actionlint finding does.

```bash
ruff check .
```

`license_check.yml` checks the licenses of the dependencies.

After a docs, brain or default change, run:

```bash
python3 docs/check_examples.py
```

## Rules that the tests enforce

- Both entry points keep the name `ovos-solver-rivescript-plugin`.
- `continue_chat` accepts `tools`, and `supports_tools` is `False`.
- `RivescriptBot` has no `DEFAULT_BIRTHDAY`.

For the bot variables:

- The default bot name is `RiveScript`. The default master is `Noah Petherbridge`.
  Neither is Mycroft.
- The default `location` and `city` are `CPAN` and `the Perl programming language`, not
  the values of `begin.rive`.
- `name`, `location` and `city` from the config reach the replies.
- A `birth_year` that is not a number gives the default age and raises no error.
