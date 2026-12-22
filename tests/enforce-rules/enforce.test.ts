import { beforeAll, expect, test } from "bun:test";
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";

const skill = join(import.meta.dir, "../../skills/enforce-rules");
const starters = readdirSync(join(skill, "starters")).map((f) => f.replace(/\.\w+$/, ""));
const read = (path: string) => readFileSync(join(skill, path), "utf8").replaceAll("\r\n", "\n");

function run(cwd: string, ...args: string[]) {
  const { exitCode, stdout, stderr } = Bun.spawnSync(args, { cwd });
  return { exitCode, out: stdout.toString() + stderr.toString() };
}

function repo(files: Record<string, string>, ...names: string[]) {
  const root = mkdtempSync(join(tmpdir(), "enforce-"));
  run(root, "git", "init", "-q");
  const write = (path: string, text: string) => {
    mkdirSync(dirname(join(root, path)), { recursive: true });
    writeFileSync(join(root, path), text);
  };
  for (const [path, text] of Object.entries(files)) write(path, text);
  const made = run(root, "uv", "run", "-q", join(skill, "scripts/enforce.py"), "init", root, ...names);
  expect(made.exitCode).toBe(0);
  const check = (...rules: string[]) => run(root, "uv", "run", "-q", "tools/enforce/enforce.py", ...rules);
  /** Adds one file, checks, and removes it again. */
  const withFile = (path: string, text: string) => {
    write(path, text);
    const result = check();
    rmSync(join(root, path));
    return result;
  };
  return { root, write, check, withFile };
}

let all: ReturnType<typeof repo>;
beforeAll(() => {
  all = repo(
    {
      "src/http.ts": "export const request = (url: string) => fetch(url);",
      "src/clock.ts": "export const clock = { now: () => Date.now() };",
      "src/port.ts": "export const port = process.env.PORT;",
      "src/port.test.ts": "import './port';",
      "src/layers/conv.rs": "pub struct Conv { shape: Vec<usize> }",
      "tools/run.py": "import subprocess\nsubprocess.run([])",
      "docs/env.md": "| Name | Use |\n| --- | --- |\n| `PORT` | HTTP port |\n",
    },
    ...starters,
  );
});

test("every starter passes its own examples and a clean repo", () => {
  const { exitCode, out } = all.check();
  expect(out).toContain(`${starters.length} rules, 7 files, 0 problems`);
  expect(exitCode).toBe(0);
});

test.each([
  ["src/a.tsx", "export const a = () => window.fetch('/');", "ban-global-js"],
  ["src/a.mjs", "const D = Date;", "use-clock-js"],
  ["src/a.ts", "export const a = process.env.NEW;", "env-docs-js: Add `NEW` to docs/env.md"],
  ["src/a.ts", "export const a = process.env[key];", "static-env-js"],
  ["src/a.ts", "/* oxlint-disable */", "explain-suppression-js"],
  ["src/layers/a.rs", "pub struct A { bias: Option<Vec<f32>> }", "field-type-rust"],
  ["src/a.rs", "#[allow(dead_code)]\nfn a() {}", "explain-suppression-rust"],
  ["a.py", "from subprocess import run", "ban-call-python"],
  ["a.py", "x = 1  # noqa", "explain-suppression-python"],
  ["src/a.ts", "Date.now(); // enforce-ignore use-clock-js", "Add the reason"],
  ["src/a.ts", "// enforce-ignore use-clock-js: not needed", "Remove the comment"],
  ["src/a.ts", "// enforce-ignore nope: why", "There is no rule `nope`"],
])("%s with %s fails", (path, text, message) => {
  const { exitCode, out } = all.withFile(path, text);
  expect(out).toContain(message);
  expect(exitCode).toBe(1);
});

test.each([
  ["src/a.ts", "// enforce-ignore use-clock-js: measures real time\nexport const a = Date.now();"],
  ["src/a.ts", "export const a = 1; // not process.env.NOPE, fetch(url), or Date.now()"],
  ["docs/a.md", "Write `// enforce-ignore RULE: reason` to allow a line."],
])("%s with %s passes", (path, text) => {
  expect(all.withFile(path, text)).toMatchObject({ exitCode: 0 });
});

const rule = 'language: js\nmessage: m\nrule: { kind: identifier, regex: ^a$ }\nbad: ["a"]\ngood: ["b"]\n';
test.each([
  ["no good example", rule.replace(/good.*\n/, ""), "missing: good"],
  ["a bad example that passes", rule.replace('bad: ["a"]', 'bad: ["c"]'), "misses a `bad` example"],
  ["a good example that fails", rule.replace('good: ["b"]', 'good: ["a"]'), "flags a `good` example"],
  ["an example that does not parse", rule.replace('good: ["b"]', 'good: ["const = ;"]'), "does not parse"],
  ["a misspelled key", `${rule}file: src\n`, "unknown key: file"],
  ["a misspelled matcher", rule.replace("regex:", "regx:"), "unknown field `regx`"],
  ["a path that matches nothing", `${rule}files: srcc/**\n`, "`srcc/**` matches no file"],
  ["a path with ./", `${rule}files: ./src/**\n`, "relative to the repository"],
  ["an unknown language", rule.replace("js", "cobol"), "`language` must be one of"],
  ["invalid YAML", "rule: [", "while parsing"],
])("a rule with %s stops the run", (_, text, message) => {
  const { write, check } = repo({ "src/x.ts": "export {};" });
  write("tools/enforce/rules/r.yml", text);
  const { exitCode, out } = check();
  expect(out).toContain(message);
  expect(exitCode).toBe(2);
});

test("an exempt file must exist, but an exempt pattern may match nothing", () => {
  const { write, check } = repo({ "src/x.ts": "export {};" });
  write("tools/enforce/rules/r.yml", `${rule}ignores: ["**/*.test.ts"]\n`);
  expect(check()).toMatchObject({ exitCode: 0 });
  write("tools/enforce/rules/r.yml", `${rule}ignores: [src/gone.ts]\n`);
  expect(check()).toMatchObject({ exitCode: 2 });
});

const deep = `MESSAGE = "m"
BAD = [{"a.ts": "a()"}]
GOOD = [{"a.ts": "b()"}]


def check(repo):
    for path in repo.files("src/**", language="js"):
        for node in repo.tree(path).find_all(pattern="a()"):
            yield path, node
`.replace('"src/**", ', "");
test.each([
  ["no examples", deep.replace(/BAD.*\n/, ""), "missing: BAD"],
  ["a bad example that passes", deep.replace('"a()"}]', '"c()"}]'), "misses a `bad` example"],
  ["a good example that fails", deep.replace('"b()"', '"a()"'), "flags a `good` example"],
  ["a crash", deep.replace("yield path, node", "yield path, nope"), "NameError"],
  ["a syntax error", deep.replace("def check(repo):", "def check(repo)"), "SyntaxError"],
  ["a path that matches nothing", deep.replace('files(language', 'files("srcc/**", language').replace("a.ts", "srcc/a.ts"), "`srcc/**` matches no file"],
])("a Python rule with %s stops the run", (_, text, message) => {
  const { write, check } = repo({ "src/x.ts": "export {};" });
  write("tools/enforce/rules/r.py", text);
  const { exitCode, out } = check();
  expect(out).toContain(message);
  expect(exitCode).toBe(2);
});

test("a Python rule reports the place and can be ignored with a reason", () => {
  const { write, check } = repo({ "src/x.ts": "b();\n  a();" });
  write("tools/enforce/rules/r.py", deep);
  expect(check().out).toContain("src/x.ts:2:3: r: m");
  write("src/x.ts", "b();\n  a(); // enforce-ignore r: needed here");
  expect(check()).toMatchObject({ exitCode: 0 });
});

test("a repo without rules stops the run", () => {
  expect(repo({}).check()).toMatchObject({ exitCode: 2 });
});

test("init keeps rules that were edited", () => {
  const { root, write, check } = repo({ "src/x.ts": "export {};" });
  write("tools/enforce/rules/ban-global-js.yml", rule);
  run(root, "uv", "run", "-q", join(skill, "scripts/enforce.py"), "init", root, "ban-global-js");
  expect(check()).toMatchObject({ exitCode: 0 });
});

test("two runs print the same report", () => {
  const files = Object.fromEntries([..."edcba"].map((n) => [`src/${n}.ts`, "fetch(1); fetch(2);"]));
  const { check } = repo({ "src/http.ts": "", ...files }, "ban-global-js");
  const first = check();
  expect(first.out).toContain("10 problems");
  expect(check()).toEqual(first);
});

test("every listed language parses", () => {
  const listed = read("scripts/enforce.py").match(/^LANGUAGES = \{(.*?)^\}/ms)![1]!;
  const names = [...listed.matchAll(/^ {4}"(\w+)":/gm)].map((m) => m[1]!);
  expect(names.length).toBeGreaterThan(10);
  for (const name of names) {
    const { exitCode, out } = run(tmpdir(), "uv", "run", "-q", join(skill, "scripts/enforce.py"), "tree", name, "a");
    expect(`${name} ${exitCode} ${out.split("\n").length > 1}`).toBe(`${name} 0 true`);
  }
}, 30_000);

test("the rules in the skill work", () => {
  const block = (language: string) => read("SKILL.md").match(new RegExp("```" + language + "\\n(.*?)```", "s"))![1]!;
  const { write, check } = repo({ "src/x.ts": "await db.save(order);" });
  write("tools/enforce/rules/await-writes.yml", block("yaml"));
  write("tools/enforce/rules/listener-cleanup.py", block("python"));
  expect(check().out).toContain("2 rules, 1 files, 0 problems");
  write("src/x.ts", 'db.save(order);\nwindow.addEventListener("resize", draw);');
  expect(check().out).toContain("2 problems");
});
