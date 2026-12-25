# Configuration

<!-- agent-hint
covers: persona setup in OpenVoiceOS, the plugin config keys and defaults, custom brains
source: ovos_solver_rivescript_plugin/__init__.py, ovos_solver_rivescript_plugin/brain/en-us
generated: no
verify: python3 docs/check_examples.py
see: docs/brain.md, docs/server.md
-->

This page shows how to use the plugin in OpenVoiceOS and how to change what the bot
says.

## Use it in OpenVoiceOS

1. Install the plugin and `ovos-persona`.

   ```bash
   uv pip install --prerelease=allow ovos-solver-rivescript-plugin "ovos-persona>=0.8.0a1"
   ```

   The persona below uses the `handlers` key. The stable release of `ovos-persona`
   does not read that key.

2. Save this persona as `~/.config/ovos_persona/rivescript_bot.json`.

   ```json
   {
     "name": "rivescript-bot",
     "handlers": ["ovos-solver-rivescript-plugin"]
   }
   ```

3. Make it the default persona in `mycroft.conf`.

   ```json
   {
     "intents": {
       "ovos-persona-pipeline-plugin": {
         "default_persona": "rivescript-bot",
         "handle_fallback": true
       }
     }
   }
   ```

   With `"handle_fallback": true`, the low persona stage sends speech to the default
   persona when no earlier pipeline stage matches it.

4. Add the persona stages to your pipeline, then restart OpenVoiceOS. The
   [persona pipeline page](https://openvoiceos.github.io/beta-technical-manual/persona-pipeline/)
   of the manual shows the stages and their positions.

## Keys

Put the keys in the persona file, in the block named `ovos-solver-rivescript-plugin`.
Each key except `lang` and `birth_year` sets one RiveScript bot variable. A bot
variable from this table replaces the value that the brain files declare.

The last column says if a reply of the bundled brain reads the value.

| Key | Default | Bot variable | Read by the bundled brain |
| :--- | :--- | :--- | :--- |
| `name` | `RiveScript` | `name` | yes |
| `age` | from `birth_year` | `age` | yes |
| `sex` | `undefined` | `sex` | yes |
| `location` | `CPAN` | `location` | yes |
| `city` | `the Perl programming language` | `city` | yes |
| `master` | `Noah Petherbridge` | `master` | yes |
| `website` | `rivescript.com` | `website` | yes |
| `job` | `Personal Assistant` | `job` | yes |
| `eye_color` | `blue` | `eyes` | yes |
| `hair` | `no` | `hair` | yes |
| `hair_length` | `bald` | `hairlen` | yes |
| `favorite_color` | `blood red` | `color` | yes |
| `favorite_band` | `Compressor Head` | `band` | yes |
| `favorite_book` | `The Moon Is A Harsh Mistress` | `book` | yes |
| `favorite_author` | `Phillip K. Dick` | `author` | yes |
| `favorite_song` | `The Robots, by Kraftwerk` | `song` | no |
| `favorite_videogame` | `Robot Battle` | `videogame` | no |
| `favorite_movie` | `The Terminator` | `movie` | no |
| `pet` | `bugs` | `pet` | no |
| `interests` | `I am interested in all kinds of things. We can talk about anything.` | `interests` | no |

Two more keys do not set a variable of the same name.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `lang` | `en-us` | Selects the brain directory |
| `birth_year` | `2005` | Gives `age`: the current year minus this year |

When `birth_year` is not a number, the plugin logs a warning and uses `2005`.

## Your own brain

The bundled brain is English. The package has no brain for another language. To add
one, or to replace the English brain, do these steps.

1. Make the directory `~/.local/share/rivescript/<lang>/`. When `XDG_DATA_HOME` is
   set, use `$XDG_DATA_HOME/rivescript/<lang>/`.
2. Put your `.rive` or `.rs` files there.
3. Set `lang` in the plugin block to the directory name. The two must be equal,
   uppercase and lowercase included.

Then restart the program that loads the persona. The brain loads one time, when the
engine starts.

Your directory replaces the bundled brain. The two are not merged. When `lang` is not
`en-us` and no directory has its name, the plugin uses `en-us`.

Obey these rules in your files:

- Write each trigger in lowercase ASCII. RiveScript runs without its UTF-8 mode, so it
  removes accented letters and punctuation from the input.
- Add a `+ *` trigger. Without it, RiveScript answers unmatched input with an error
  text.

---
[Home](index.md) · [Next →](brain.md)
