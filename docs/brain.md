# The bundled brain

<!-- agent-hint
covers: sample input and replies of the English brain, its games, its known failures
source: ovos_solver_rivescript_plugin/brain/en-us
generated: no
verify: python3 docs/check_examples.py
see: docs/configuration.md
-->

This page shows what you can say to the English brain and what fails.

The brain has a catch-all trigger. Input that no other trigger matches gets a general
reply, for example a request to tell more.

## Small talk

The replies use the default [bot variables](configuration.md#keys).

| You send | Reply | File |
| :--- | :--- | :--- |
| `knock knock` | `Who's there?` | `knock_knock.rive` |
| `what is your name` | `I am RiveScript.` or `You can call me RiveScript.` | `myself.rive` |
| `who is your master` | `Noah Petherbridge.` | `myself.rive` |
| `where are you from` | `I'm from CPAN.` | `myself.rive` |
| `what is your favorite band` | `I like Compressor Head the most.` | `myself.rive` |
| `what is your favorite color` | `Definitely blood red.` | `myself.rive` |

## Games and poems

A game continues over the next messages.

| You send | What you get | File |
| :--- | :--- | :--- |
| `play game` | A text adventure. `look` describes the room, and words such as `north` move you | `games.rive` |
| `memory game` | A game in which you repeat words | `games.rive` |
| `madlib` | A word game | `games.rive` |
| `my checklist` | A list of checks before you go out | `checklist.rive` |
| `poem` | A short verse of random words | `thoughts.rive` |

## What fails

Do not rely on proverb replies. `give me a proverb` selects a Python macro in
`thoughts.rive` that imports `urllib2`. That module does not exist in Python 3.
RiveScript then answers with `[ERR: Error when executing Python object]`. Some replies
to `what do you know` use the same macro.
Issue [#30](https://github.com/OpenVoiceOS/ovos-solver-plugin-rivescript/issues/30) tracks this defect.

Do not use `math game`. Its reply in `games.rive` uses a `<rnd>` tag that the RiveScript
library does not have. The reply shows `undefined` in place of each number. The bot then
accepts only the commands of the math game. Send `no` to leave it.
Issue [#31](https://github.com/OpenVoiceOS/ovos-solver-plugin-rivescript/issues/31) tracks this defect.

The text adventure has no way out. Its first reply names `help`, but `help` and `exit` do
not work in the rooms. Each later message goes to the game until you restart the program
that runs the bot. You also cannot finish the game, because its puzzle on Mars does not
accept the correct directions.
Issue [#32](https://github.com/OpenVoiceOS/ovos-solver-plugin-rivescript/issues/32) tracks the missing way out. Issue
[#33](https://github.com/OpenVoiceOS/ovos-solver-plugin-rivescript/issues/33) tracks the puzzle.

---
[← Prev](configuration.md) · [Home](index.md) · [Next →](python.md)
