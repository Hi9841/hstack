import { expect, test } from "bun:test";
import { mkdtempSync, readdirSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const scripts = join(import.meta.dir, "../../skills/port-this/scripts");
const fixtures = join(import.meta.dir, "fixtures");
const mapper: Record<string, string[]> = {
  c: ["uv", "run", "--no-project", join(scripts, "depmap_c.py")],
  python: ["uv", "run", "--no-project", join(scripts, "depmap_python.py")],
  ts: ["bun", join(scripts, "depmap_ts.mjs")],
};
const read = (path: string) => readFileSync(path, "utf8").replaceAll("\r\n", "\n");

function map(name: string) {
  const root = join(fixtures, name);
  const out = mkdtempSync(join(tmpdir(), "depmap-"));
  const run = Bun.spawnSync([...mapper[name.split("-")[0]!]!, "--root", root, "--out", out]);
  expect(run.exitCode).toBe(0);
  return { root, out, stderr: run.stderr.toString() };
}

for (const name of readdirSync(fixtures)) {
  test(name, () => {
    const { root, out } = map(name);
    for (const file of readdirSync(root).filter((f) => f.startsWith("expected_"))) {
      expect(read(join(out, file.replace("expected_", "")))).toBe(read(join(root, file)));
    }
  }, 30_000);
}

test("an alias that does not resolve is reported", () => {
  expect(map("ts-aliases").stderr).toContain("src/a.ts: @/missing");
});
