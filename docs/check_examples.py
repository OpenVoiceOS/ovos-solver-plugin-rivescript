#!/usr/bin/env python3
"""Compare the tables and examples of the pages with the source files. Standard library only."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "ovos_solver_rivescript_plugin"
BRAIN = PACKAGE / "brain" / "en-us"
PLUGIN = "ovos-solver-rivescript-plugin"
errors = []


def check(label, documented, source):
    if documented != source:
        errors.append(f"{label}: page has {documented!r}, source has {source!r}")


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name, header):
    """Cells of the table of a page whose header line starts with `header`."""
    lines = iter(page(name).splitlines())
    for line in lines:
        if line.strip().startswith(header):
            break
    else:
        errors.append(f"{name}: no table {header!r}")
        return []
    next(lines)
    table = []
    for line in lines:
        if not line.startswith("|"):
            break
        table.append([cell.strip() for cell in line.strip("|").split("|")])
    return table


def code(cell):
    return cell.strip("`")


def json_blocks(name):
    return [json.loads(block) for block in
            re.findall(r"^ *```json\n(.*?)^ *```", page(name), re.S | re.M)]


def bot_defaults():
    """Config key -> default, and config key -> bot variable, from RivescriptBot."""
    tree = ast.parse((PACKAGE / "__init__.py").read_text(encoding="utf-8"))
    bot = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "RivescriptBot")
    constants = {n.targets[0].id: n.value.value for n in bot.body
                 if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)}

    def value(node):
        return constants[node.attr] if isinstance(node, ast.Attribute) else node.value

    defaults, variables = {}, {}
    for node in ast.walk(bot):
        if (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript)
                and ast.unparse(node.targets[0].value) == "self.settings"):
            defaults[node.targets[0].slice.value] = value(node.value)
        if not isinstance(node, ast.Call):
            continue
        func = ast.unparse(node.func)
        if func == "self.settings.get" and node.args[0].value != "age":
            defaults[node.args[0].value] = value(node.args[1])
        if func == "self.rs.set_variable":
            variable, argument = node.args[0].value, node.args[1]
            if isinstance(argument, ast.Subscript):
                variables[argument.slice.value] = variable
            elif variable == "name":
                variables["name"] = variable
            elif variable == "age":
                variables["age"] = variable
    return defaults, variables


def brain_files():
    return sorted(BRAIN.glob("*.rive"))


def pattern(trigger):
    """Regular expression of a plain RiveScript trigger."""
    out = trigger.replace("(", "(?:")
    out = re.sub(r"\s*\[\*\]\s*", "\0", out)
    out = re.sub(r"\[([^\]]+)\]\s*", r"(?:(?:\1) )?", out)
    return re.compile(out.replace("*", ".+").replace("\0", ".*"))


def replies(sentence, filename, variables, values):
    """Replies of the first trigger of `filename` that matches `sentence`."""
    lines = (BRAIN / filename).read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("+ "):
            continue
        trigger = re.sub(r"\{weight=\d+\}", "", line[2:]).strip()
        if "<" in trigger or "@" in trigger or trigger == "*" or not pattern(trigger).fullmatch(sentence):
            continue
        found = []
        for reply in lines[index + 1:]:
            if not reply.startswith("- "):
                break
            text = reply[2:].strip()
            for key, variable in variables.items():
                text = text.replace(f"<bot {variable}>", str(values.get(key, "")))
            found.append(text)
        return found
    return None


defaults, variables = bot_defaults()
used = {name for path in brain_files()
        for name in re.findall(r"<bot (\w+)>", path.read_text(encoding="utf-8"))}

table = rows("docs/configuration.md", "| Key | Default | Bot variable")
check("config keys", sorted(code(r[0]) for r in table), sorted(variables))
for key, default, variable, read in table:
    key = code(key)
    if key not in variables:
        continue
    check(f"default of {key}", code(default),
          "from `birth_year" if key == "age" else str(defaults[key]))
    check(f"variable of {key}", code(variable), variables[key])
    check(f"{key} read by the brain", read, "yes" if variables[key] in used else "no")

extra = {code(r[0]): code(r[1]) for r in rows("docs/configuration.md", "| Key | Default | Effect")}
check("lang default", extra.get("lang"), "en-us")
check("birth_year default", extra.get("birth_year"), str(defaults["birth_year"]))

with open(ROOT / "pyproject.toml", "rb") as handle:
    project = tomllib.load(handle)["project"]
source_points = sorted((group, name, target.split(":")[1])
                       for group, points in project["entry-points"].items()
                       for name, target in points.items())
check("entry points",
      sorted(tuple(map(code, r)) for r in rows("docs/python.md", "| Entry point group")),
      source_points)

small_talk = rows("docs/brain.md", "| You send | Reply | File")
for sentence, reply, filename in small_talk:
    check(f"replies to {code(sentence)}", re.findall(r"`([^`]*)`", reply),
          replies(code(sentence), code(filename), variables, defaults))
games = rows("docs/brain.md", "| You send | What you get | File")
for sentence, _, filename in games:
    if replies(code(sentence), code(filename), variables, defaults) is None:
        errors.append(f"{code(filename)}: no trigger matches {code(sentence)!r}")

example = re.search(r'content="([^"]+)".*?print\(reply\.content\)\n# (.*?)\n', page("README.md"), re.S)
check("README example output", [example[2]],
      replies(example[1], "knock_knock.rive", variables, defaults))

persona = json.loads(page("persona/rivescript_bot.json"))
check("persona file in docs/server.md", json_blocks("docs/server.md")[0], persona)
for name in ("README.md", "docs/configuration.md"):
    shown = json_blocks(name)[0]
    check(f"handlers in {name}", shown["handlers"], [PLUGIN])
    for key in shown.get(PLUGIN, {}):
        check(f"key {key} in {name}", key in variables, True)

check("urllib2 import of the proverbs macro", "imports `urllib2`" in page("docs/brain.md"),
      "import urllib2" in (BRAIN / "thoughts.rive").read_text(encoding="utf-8"))

check("rnd tag of the math game", "`<rnd>` tag" in page("docs/brain.md"),
      "<rnd " in (BRAIN / "games.rive").read_text(encoding="utf-8"))

port = re.search(r"^EXPOSE (\d+)", page("Dockerfile"), re.M)[1]
documented = set(re.findall(r"(?:localhost:|port |-p )(\d+)", page("docs/server.md")))
check("port in docs/server.md", documented, {port})

count = int(re.search(r"one English brain of (\d+) RiveScript files", page("docs/index.md"))[1])
check("brain file count", count, len(brain_files()))

print(f"compared: {len(table)} config keys, {len(source_points)} entry points, "
      f"{len(small_talk)} replies, {len(games)} game triggers, {count} brain files, "
      f"2 persona blocks, 1 persona file, 1 example output, 1 port")
for error in errors:
    print(error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
