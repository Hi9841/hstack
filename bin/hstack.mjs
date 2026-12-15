#!/usr/bin/env node
// Installs hstack on this machine with <home>/AGENTS.md as the single source of truth:
//   AGENTS.md         -> <home>/AGENTS.md
//   CLAUDE.md         -> <home>/.claude/CLAUDE.md, <home>/.gemini/GEMINI.md
//   pointer           -> <home>/.codex/AGENTS.md, <home>/.config/opencode/AGENTS.md
//   skills/*, agents/ -> <home>/Desktop/skills/
// Files with the same name are overwritten. Other files in the target are kept.

import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const home = homedir();
const agentsDest = join(home, "AGENTS.md");
const claudeDest = join(home, ".claude", "CLAUDE.md");
const geminiDest = join(home, ".gemini", "GEMINI.md");
const codexDest = join(home, ".codex", "AGENTS.md");
const opencodeDest = join(home, ".config", "opencode", "AGENTS.md");
const skillsDest = join(home, "Desktop", "skills");
const dryRun = args.includes("--dry-run");

if (args.includes("--help") || args.includes("-h")) {
  console.log(`hstack - install Hi's skills and global AGENTS.md source of truth

usage: hstack [--list] [--dry-run]

  (no flag)   copy AGENTS.md to ${agentsDest}
              point Claude Code (${claudeDest}), Gemini CLI (${geminiDest}),
              Codex (${codexDest}), and OpenCode (${opencodeDest}) to ${agentsDest}
              copy the skills to ${skillsDest}
  --list      show the skills in this package
  --dry-run   show what would be copied, copy nothing`);
  process.exit(0);
}

const skills = readdirSync(join(root, "skills"), { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name)
  .sort();

if (args.includes("--list")) {
  for (const name of skills) console.log(name);
  process.exit(0);
}

// A git checkout on Windows can turn LF into CRLF, so compare and write with LF only.
const readLf = (path) => readFileSync(path, "utf8").replaceAll("\r\n", "\n");

const installTextFile = (label, content, dest) => {
  if (existsSync(dest) && readLf(dest) !== content) {
    console.log(`backup  ${dest}.bak`);
    if (!dryRun) cpSync(dest, `${dest}.bak`);
  }
  console.log(`copy    ${label} -> ${dest}`);
  if (!dryRun) {
    mkdirSync(dirname(dest), { recursive: true });
    writeFileSync(dest, content);
  }
};

// The source AGENTS.md may link to C:/Users/hi/... Point any such links at this machine's home.
const agentsMd = readLf(join(root, "AGENTS.md")).replaceAll(
  "C:/Users/hi/",
  `${home.replaceAll("\\", "/")}/`,
);
const importPointer = readLf(join(root, "CLAUDE.md"));
const textPointer = `# Global agent instructions\n\nThe rules live in ${agentsDest}. Read that file and follow it. This file is only a pointer.\n`;

installTextFile("AGENTS.md", agentsMd, agentsDest);
installTextFile("CLAUDE.md", importPointer, claudeDest);
installTextFile("GEMINI.md", importPointer, geminiDest);
installTextFile("codex pointer", textPointer, codexDest);
installTextFile("opencode pointer", textPointer, opencodeDest);

if (!dryRun) mkdirSync(skillsDest, { recursive: true });
for (const name of [...skills.map((skill) => join("skills", skill)), "agents"]) {
  const target = join(skillsDest, name.replace(/^skills[\\/]/, ""));
  if (!dryRun) cpSync(join(root, name), target, { recursive: true, force: true });
}
console.log(`copy    ${skills.length} skills + agents/ -> ${skillsDest}`);
console.log(dryRun ? "dry run: nothing copied" : "done");
