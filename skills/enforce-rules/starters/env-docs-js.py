"""Keep docs/env.md equal to the variables the code reads. Pair it with static-env-js, so no name can hide."""

import re

DOC = "docs/env.md"
MESSAGE = f"Keep {DOC} in step with the code."
BAD = [
    {"a.ts": "process.env.A", DOC: ""},
    {"a.ts": 'process.env["A"]', DOC: "| `B` | x |"},
    {"a.ts": 'const { A, B: b, C = "x" } = process.env', DOC: "| `A` | x |\n| `B` | x |"},
    {"a.ts": "", DOC: "| `A` | nothing reads it |"},
]
GOOD = [
    {"a.ts": 'const { A, B: b, C = "x" } = process.env', DOC: "| `A` | x |\n| `B` | x |\n| `C` | x |"},
    {"a.ts": "// process.env.A", DOC: "| Name | Use |"},
]


def reads(root):
    """Yield (name, node) for each variable the code reads."""
    for node in root.find_all(pattern="process.env.$NAME"):
        yield node["NAME"].text(), node
    for node in root.find_all(pattern="process.env[$NAME]"):
        if node["NAME"].kind() == "string":
            yield node["NAME"].text().strip("\"'"), node
    for node in root.find_all(pattern="process.env"):
        declaration = node.parent()
        if declaration.kind() == "variable_declarator" and declaration.field("name").kind() == "object_pattern":
            for field in declaration.field("name").children():
                if field.is_named():
                    yield re.match(r"[\w$]*", field.text())[0], field


def check(repo):
    documented = {}
    for number, line in enumerate(repo.read(DOC).splitlines(), 1):
        if row := re.match(r"\| *`(\w+)` *\|", line):
            documented[row[1]] = number
    used = set()
    for path in repo.files(ignores="**/*.test.ts", language="js"):
        for name, node in reads(repo.tree(path)):
            used.add(name)
            if name not in documented:
                yield path, node, f"Add `{name}` to {DOC}."
    for name in documented.keys() - used:
        yield DOC, documented[name], f"Nothing reads `{name}`. Remove the row."
