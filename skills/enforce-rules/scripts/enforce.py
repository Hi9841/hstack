# /// script
# requires-python = ">=3.13"
# dependencies = ["ast-grep-py==0.51.4", "pyyaml==6.0.3"]
# ///
"""A small linter for the rules of one repository.

    uv run tools/enforce/enforce.py [RULE ...]    check every rule, or the ones named
    uv run enforce.py init REPO [STARTER ...]     copy the linter and starter rules into REPO
    uv run enforce.py tree LANGUAGE CODE          show how CODE parses, to write a rule

Each file in `rules/` next to this script is one rule. The examples of a rule run
before the rule does, so a rule that cannot fail stops the run. It reads the files
git does not ignore, changes nothing, and prints problems in a fixed order.

Exit codes: 0 clean, 1 the code breaks a rule, 2 a rule is broken.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path, PurePosixPath

import yaml
from ast_grep_py import SgRoot

HERE = Path(__file__).resolve().parent
JS = {
    ".ts": "typescript", ".mts": "typescript", ".cts": "typescript", ".tsx": "tsx",
    ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript", ".cjs": "javascript",
}  # fmt: skip
# One language name covers every extension, so a rule for `js` cannot miss `.tsx`.
LANGUAGES = {
    "js": JS,
    "rust": {".rs": "rust"},
    "python": {".py": "python", ".pyi": "python"},
    "go": {".go": "go"},
    "c": {".c": "c", ".h": "c"},
    "cpp": {".cpp": "cpp", ".cc": "cpp", ".cxx": "cpp", ".hpp": "cpp", ".hh": "cpp"},
    "csharp": {".cs": "csharp"},
    "java": {".java": "java"},
    "kotlin": {".kt": "kotlin", ".kts": "kotlin"},
    "swift": {".swift": "swift"},
    "bash": {".sh": "bash", ".bash": "bash"},
    "css": {".css": "css"},
}
CODE = {suffix for suffixes in LANGUAGES.values() for suffix in suffixes}
MATCHER = {"rule", "constraints", "utils"}
SCOPE = {"language", "files", "ignores"}
IGNORE = re.compile(r"enforce-ignore\s+([\w-]+)(?:\s*:\s*(.*?))?\s*(?:\*/|-->)?\s*$")


class BrokenRule(Exception):
    pass


def as_list(value):
    return value if isinstance(value, list) else [value]


def check_keys(data, allowed, required):
    if not isinstance(data, dict):
        raise BrokenRule("expected a mapping")
    if unknown := sorted(set(data) - allowed):
        raise BrokenRule(f"unknown key: {', '.join(unknown)}")
    if missing := sorted(key for key in required if not data.get(key)):
        raise BrokenRule(f"missing: {', '.join(missing)}")


def find(source, parser, matcher):
    try:
        return SgRoot(source, parser).root().find_all({k: matcher[k] for k in MATCHER if k in matcher})
    except Exception as error:  # ast-grep raises plain exceptions for a bad matcher
        raise BrokenRule("bad `rule`: " + " ".join(str(error).split())) from None


class Finder:
    """Finds syntax in the files of one language, or text in any file."""

    def __init__(self, data):
        self.data = data
        self.text = re.compile(data["text"], re.M) if "text" in data else None
        if self.text is None and data.get("language") not in LANGUAGES:
            raise BrokenRule(f"`language` must be one of: {', '.join(LANGUAGES)}")
        for glob in [*as_list(data.get("files", [])), *as_list(data.get("ignores", []))]:
            if glob.startswith(("./", "/")) or "\\" in glob:
                raise BrokenRule(f"write `{glob}` relative to the repository, with forward slashes")

    def parser(self, path):
        return "text" if self.text else LANGUAGES[self.data["language"]].get(PurePosixPath(path).suffix)

    def example_parser(self):
        return "text" if self.text else next(iter(LANGUAGES[self.data["language"]].values()))

    def paths(self, repo):
        def matches(path, key, default):
            return any(PurePosixPath(path).full_match(glob) for glob in as_list(self.data.get(key, default)))

        # An exempt file that is gone is stale. An exempt pattern may match nothing today.
        exempt = [glob for glob in as_list(self.data.get("ignores", [])) if "*" not in glob]
        for glob in [*as_list(self.data.get("files", [])), *exempt]:
            if not any(PurePosixPath(path).full_match(glob) for path in repo):
                raise BrokenRule(f"`{glob}` matches no file")
        found = [path for path in repo if self.parser(path) and matches(path, "files", ["**"])]
        if not found:
            raise BrokenRule("no file has this language and path")
        return [path for path in found if not matches(path, "ignores", [])]

    def matches(self, source, parser):
        """Yield (line, column, name) for each match."""
        if self.text:
            for match in self.text.finditer(source):
                start = source.rfind("\n", 0, match.start()) + 1
                yield source.count("\n", 0, match.start()) + 1, match.start() - start + 1, match[match.lastindex or 0]
            return
        for node in find(source, parser, self.data):
            captured = node.get_match(self.data["name"]) if "name" in self.data else None
            start = node.range().start
            yield start.line + 1, start.column + 1, (captured or node).text().strip("\"'`")


class SyntaxRule:
    """Code that must not appear."""

    def __init__(self, data):
        check_keys(data, MATCHER | SCOPE | {"message", "bad", "good"}, {"language", "rule", "message", "bad", "good"})
        self.message, self.data, self.finder = data["message"], data, Finder(data)

    def test(self):
        for kind, wanted in (("bad", True), ("good", False)):
            for source in as_list(self.data[kind]):
                parser = self.finder.example_parser()
                if SgRoot(source, parser).root().find({"rule": {"kind": "ERROR"}}):
                    raise BrokenRule(f"`{kind}` example does not parse: {source.strip()}")
                if any(self.finder.matches(source, parser)) != wanted:
                    raise BrokenRule(f"{'misses a `bad`' if wanted else 'flags a `good`'} example: {source.strip()}")

    def run(self, repo, read):
        for path in self.finder.paths(repo):
            for line, column, _ in self.finder.matches(read(path), self.finder.parser(path)):
                yield path, line, column, self.message


class CompareRule:
    """Two lists of names that must be equal, such as variables in code and in docs."""

    def __init__(self, data):
        check_keys(data, {"message", "compare"}, {"message", "compare"})
        if not isinstance(data["compare"], dict) or len(data["compare"]) != 2:
            raise BrokenRule("`compare` needs exactly two sides")
        self.message, self.sides = data["message"], {}
        for label, side in data["compare"].items():
            if isinstance(side, dict) and "text" in side:
                check_keys(side, {"text", "files", "ignores", "examples"}, {"text", "files", "examples"})
            else:
                check_keys(side, MATCHER | SCOPE | {"name", "examples"}, {"language", "rule", "examples"})
            self.sides[label] = Finder(side)

    def test(self):
        for label, finder in self.sides.items():
            for source, wanted in finder.data["examples"].items():
                names = sorted({name for *_, name in finder.matches(source, finder.example_parser())})
                if names != sorted(wanted):
                    raise BrokenRule(f"`{label}` finds {names}, not {sorted(wanted)}, in: {source.strip()}")

    def run(self, repo, read):
        found = {}
        for label, finder in self.sides.items():
            found[label] = {}
            for path in finder.paths(repo):
                for line, column, name in finder.matches(read(path), finder.parser(path)):
                    found[label].setdefault(name, (path, line, column))
        for here, there in (list(found), list(found)[::-1]):
            for name in found[here].keys() - found[there].keys():
                yield *found[here][name], f"`{name}` is in {here} but not in {there}. {self.message}"


def load(names):
    files = {path.stem: path for path in sorted((HERE / "rules").glob("*.y*ml"))}
    if not files:
        raise BrokenRule("no rules in " + str(HERE / "rules"))
    if unknown := [name for name in names if name not in files]:
        raise BrokenRule(f"no such rule: {', '.join(unknown)}")
    return {name: path for name, path in files.items() if not names or name in names}, set(files)


def check(names):
    git = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True, check=True)
    root = Path(git.stdout.strip())
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        capture_output=True,
        check=True,
    )
    # The rules quote bad code on purpose, so the linter's own folder is not checked.
    own = HERE.relative_to(root).as_posix() + "/"
    repo = sorted(
        {p for p in listed.stdout.decode().split("\0") if p and not p.startswith(own) and (root / p).is_file()}
    )
    cache = {}

    def read(path):
        if path not in cache:
            cache[path] = (root / path).read_text(encoding="utf-8", errors="replace")
        return cache[path]

    rules, known = load(names)
    problems, broken = [], []
    for name, file in rules.items():
        try:
            data = yaml.safe_load(file.read_text(encoding="utf-8"))
            rule = (CompareRule if isinstance(data, dict) and "compare" in data else SyntaxRule)(data)
            rule.test()
            problems += [(path, line, column, name, message) for path, line, column, message in rule.run(repo, read)]
        except (BrokenRule, yaml.YAMLError, re.error) as error:
            broken.append(f"{file.relative_to(root).as_posix()}: {error}")

    ignored = set()
    for path in repo:
        # Documents may mention the comment. Only code can use it.
        if PurePosixPath(path).suffix not in CODE or "enforce-ignore" not in (source := read(path)):
            continue
        for number, text in enumerate(source.splitlines(), 1):
            if not (comment := IGNORE.search(text)):
                continue
            name, reason = comment[1], comment[2]
            hits = {p for p in problems if p[0] == path and p[3] == name and p[1] in (number, number + 1)}
            if name not in known:
                problems.append((path, number, 1, "enforce-ignore", f"There is no rule `{name}`."))
            elif not reason:
                problems.append((path, number, 1, "enforce-ignore", f"Add the reason: `enforce-ignore {name}: why`."))
            elif name in rules and not hits and not broken:
                problems.append(
                    (path, number, 1, "enforce-ignore", f"Nothing here breaks `{name}`. Remove the comment.")
                )
            else:
                ignored |= hits

    for message in broken:
        print(f"broken rule {message}", file=sys.stderr)
    problems = sorted(set(problems) - ignored)
    for path, line, column, name, message in problems:
        print(f"{path}:{line}:{column}: {name}: {message}")
    print(f"enforce: {len(rules)} rules, {len(repo)} files, {len(problems)} problems, {len(ignored)} ignored")
    return 2 if broken else 1 if problems else 0


def tree(language, source):
    if language not in LANGUAGES:
        raise BrokenRule(f"language must be one of: {', '.join(LANGUAGES)}")

    def show(node, depth):
        print(f"{'  ' * depth}{node.kind()}  {' '.join(node.text().split())[:60]}")
        for child in node.children():
            if child.is_named():
                show(child, depth + 1)

    show(SgRoot(source, next(iter(LANGUAGES[language].values()))).root(), 0)
    return 0


def init(repo, starters):
    source, target = HERE.parent / "starters", Path(repo) / "tools" / "enforce"
    if unknown := [name for name in starters if not (source / f"{name}.yml").exists()]:
        available = ", ".join(sorted(path.stem for path in source.glob("*.yml")))
        raise BrokenRule(f"no such starter: {', '.join(unknown)}. Available: {available}")
    (target / "rules").mkdir(parents=True, exist_ok=True)
    shutil.copy(__file__, target / "enforce.py")
    for name in starters:
        if (rule := target / "rules" / f"{name}.yml").exists():
            print(f"kept {rule}")
        else:
            shutil.copy(source / f"{name}.yml", rule)
            print(f"added {rule}")
    print(f"Run: uv run {(target / 'enforce.py').relative_to(repo).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if sys.argv[1:2] == ["init"] and len(sys.argv) > 2:
            sys.exit(init(sys.argv[2], sys.argv[3:]))
        if sys.argv[1:2] == ["tree"] and len(sys.argv) == 4:
            sys.exit(tree(sys.argv[2], sys.argv[3]))
        sys.exit(check(sys.argv[1:]))
    except BrokenRule as error:
        print(f"enforce: {error}", file=sys.stderr)
        sys.exit(2)
