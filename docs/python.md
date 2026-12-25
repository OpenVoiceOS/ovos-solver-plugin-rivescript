# Use from Python

<!-- agent-hint
covers: the two plugin classes, their entry points, and what each method reads
source: ovos_solver_rivescript_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/configuration.md, docs/server.md
-->

This page describes the two classes that the package registers.

| Entry point group | Entry point name | Class |
| :--- | :--- | :--- |
| `opm.agents.chat` | `ovos-solver-rivescript-plugin` | `RivescriptChatEngine` |
| `neon.plugin.solver` | `ovos-solver-rivescript-plugin` | `RivescriptSolver` |

The two entry points have one name. `ovos-persona` version `0.8.0a1` or later then loads
the chat engine.

## RivescriptChatEngine

Use this class in new code. The [README](../README.md#example) has an example.

`continue_chat(messages, session_id="default", lang=None, units=None, tools=None)`
returns an `AgentMessage` with the role `ASSISTANT`.

- The engine reads only the last message with the role `USER`.
- It does not use `session_id`, `lang`, `units` or `tools`.
- All callers of one engine share one conversation. A game that one user starts changes
  the replies to the other users.
- The reply is in the language of the brain. The bundled brain is English.
- When `messages` has no user text, the reply content is empty.
- `supports_tools` is `False`.

## RivescriptSolver

This class is for code that uses the question solver interface. `ovos-plugin-manager`
marks that interface as deprecated.

`get_spoken_answer(query)` returns the reply of the brain as a string.

`spoken_answer(query, lang=...)` comes from the base class. It translates a query in
another language to the language of the brain, and it translates the reply back.

The class turns translation on. When you create it, it loads a translation plugin and a
language detection plugin. Install and configure them first.

## The config argument

Each class takes one optional `config` dictionary. It holds the
[configuration keys](configuration.md#keys).

```python
engine = RivescriptChatEngine({"name": "Zorb"})
```

---
[← Prev](brain.md) · [Home](index.md) · [Next →](server.md)
