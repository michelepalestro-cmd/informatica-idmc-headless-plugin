#!/usr/bin/env python3
"""build_index.py - rebuild knowledge/INDEX.md, the index of every file in this repository.

    python3 toolkit/tools/build_index.py           # rewrite knowledge/INDEX.md
    python3 toolkit/tools/build_index.py --check   # exit 1 if INDEX.md is stale (used by CI)

Every file is listed with a one-line description taken from the file itself (its `**Answers:**` line, front-matter
`description`, first paragraph, module docstring or first comment). Big generated or blueprint folders (toolkit/demos,
toolkit/mapgen, knowledge/reference) are listed per sub-folder with an entry file. Edit a description at its source, never
in INDEX.md. Standard library only, offline.
"""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "knowledge" / "INDEX.md"
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".pytest_cache"}
SKIP_FILES = {"INDEX.md"}
# folders summarised per sub-folder instead of per file
COMPACT = ["toolkit/demos", "toolkit/mapgen", "knowledge/reference"]
ENTRY_NAMES = ["README.md", "BLUEPRINT_CONVENTIONS.md", "mapgen.py", "00-index.md"]


def read(p, n=8000):
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")[:n]
    except OSError:
        return ""


def clean(s, lim=190):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*`]", "", s)
    s = re.sub(r"\s+", " ", s).strip().replace("|", "/")
    return s if len(s) <= lim else s[: lim - 1].rstrip() + "…"


def describe(p):
    ext = p.suffix.lower()
    t = read(p)
    if ext == ".md":
        m = re.search(r"^\*\*Answers:\*\*\s*(.+?)(?:\n\s*\n|\Z)", t, re.S | re.M)
        if m:
            return clean(m.group(1))
        d = re.match(r"---\n.*?^description:\s*(.+?)$", t, re.S | re.M)
        if d:
            return clean(d.group(1).strip("\"'"))
        for blk in re.split(r"\n\s*\n", t):
            b = blk.strip()
            if len(b) > 40 and not b.startswith(("#", "---", "|", "```", ">", "!", "[!")):
                return clean(b)
        h = re.search(r"^#\s+(.+)$", t, re.M)
        return clean(h.group(1)) if h else "Markdown file"
    if ext == ".py":
        m = re.match(r'(?:#[^\n]*\n)*\s*(?:"""|\'\'\')((?s:.+?))(?:"""|\'\'\')', t)
        if m:
            first = m.group(1).strip().split("\n\n")[0]
            return clean(re.sub(r"^[\w.]+\.py\s*[-:\u2013\u2014]\s*", "", first.strip()))
        c = re.search(r"^#\s*(.+)$", t, re.M)
        return clean(c.group(1)) if c else "Python script"
    if ext == ".jsonl":
        n = sum(1 for line in t.splitlines() if line.strip()) if len(t) < 8000 else None
        return "One JSON record per line"
    if ext == ".csv":
        return "CSV: " + clean(t.split("\n")[0], 120)
    if ext in (".json", ".yml", ".yaml"):
        d = re.search(r'"description":\s*"([^"]+)"', t) or re.search(r"^name:\s*(.+)$", t, re.M)
        return clean(d.group(1)) if d else "Configuration"
    c = re.search(r"^[#;]+\s*(.+)$", t, re.M)
    return clean(c.group(1)) if c else (ext[1:] + " file" if ext else "File")


def walk():
    tree = {}
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        rel = Path(dp).relative_to(ROOT).as_posix()
        tree[rel] = sorted(f for f in fn if f not in SKIP_FILES)
    return tree


def sub_note(tree, sub):
    kids = sorted(k[len(sub) + 1:] for k in tree if k.startswith(sub + "/") and "/" not in k[len(sub) + 1:])
    return "sub-folders: " + ", ".join(f"`{k}`" for k in kids) if kids else ""


def link(rel):
    return f"[{Path(rel).name}](<{rel}>)" if False else f"[`{rel}`](<../{rel}>)"


def under(tree, prefix):
    return sorted(k for k in tree if k == prefix or k.startswith(prefix + "/"))


def file_table(tree, folders, lines):
    lines += ["| File | What it is |", "|---|---|"]
    for k in folders:
        for f in tree[k]:
            rel = f if k == "." else f"{k}/{f}"
            lines.append(f"| {link(rel)} | {describe(ROOT / rel)} |")
    lines.append("")


def build():
    tree = walk()
    total = sum(len(v) for v in tree.values())
    L = []
    L += ["# Index of everything in this repository", ""]
    L += [
        f"**Answers:** What is in this plugin ({total} files), where does each thing live, and which file do I open for a "
        "given question? One line per file or blueprint folder, taken from the files themselves.",
        "",
        "**Read when:** you are new to the repo, you cannot find where something is documented, or you are about to add a "
        "file and want to know where it belongs.",
        "",
        "**Key rules:**",
        "- This file is generated: `python3 toolkit/tools/build_index.py` rewrites it and CI runs it with `--check`. Fix a "
        "description in the file it describes (its `**Answers:**` line), never here.",
        "- Search the lessons before anything else: `grep -i \"<error or thing>\" knowledge/lessons/lessons.jsonl`.",
        "- Paths below are from the plugin root; links work from this file.",
        "",
        "**Related:** [KB README](README.md) · [Start here](00-start-here/README.md) · [Rules](RULES.md) · "
        "[Lessons](lessons/README.md)",
        "",
    ]
    L += ["## 1. The layers", "", "| Layer | Path | What it is | Open it when |", "|---|---|---|---|"]
    L += [
        "| Plugin metadata | `.claude-plugin/`, `README.md`, `LICENSE`, `.github/` | install manifest, public README, CI, changelog | installing, releasing, reading what changed |",
        "| Slash commands | `commands/` | guided workflows (connect, connect-mcp, new-pipeline, fix-error, ...) | you want a guided run |",
        "| Skills | `skills/` | the routing skill `informatica-idmc-headless` plus one skill per area | Claude loads them on its own; read one to see its rules |",
        "| Knowledge base | `knowledge/` | job folders `00`-`14`, rules, lessons, reference library | you need the how, the why or the evidence |",
        "| Toolkit | `toolkit/` | Python library, mapping generator, demo blueprints, tests, setup | you need code to run |",
        "",
    ]
    L += ["## 2. Find it by question", "", "| Question | Open |", "|---|---|"]
    qa = [
        ("Does it support **OAuth 2.1**? Which MCP credential do I use?", "knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md", "§1 table, §6.1 (OAuth 2.1 public client); short answer in `knowledge/11-mcp-claire/README.md`"),
        ("I want to do X: which command, guide and tool?", "knowledge/00-start-here/README.md", ""),
        ("First hour with IDMC and Claude", "knowledge/00-start-here/10-quick-start-your-first-hour-with-idmc-and-claude.md", ""),
        ("Can IDMC do X without the UI?", "knowledge/00-start-here/03-capability-map.md", ""),
        ("A call failed (401, 403, 404, 405, 500, zero-byte 200)", "knowledge/00-start-here/04-error-triage.md", "and `knowledge/lessons/error-index.md`"),
        ("What does this term mean?", "knowledge/00-start-here/05-glossary.md", ""),
        ("Every endpoint and verb", "knowledge/reference/", "start at its README"),
        ("What a lesson id means / the full list", "knowledge/lessons/README.md", "and `knowledge/lessons/lessons.jsonl`"),
        ("What belief was overturned", "knowledge/lessons/overturned-beliefs.md", ""),
        ("Rules every session follows", "knowledge/RULES.md", ""),
        ("Install, connect, fix a login", "knowledge/00-start-here/11-setup-and-login.md", ""),
        ("Rebuild a demo (CDC, CDI, CAI, DQ, catalog)", "toolkit/demos/", "start at `BLUEPRINT_CONVENTIONS.md`"),
        ("Save a lesson", "commands/save-lesson.md", ""),
    ]
    for q, path, extra in qa:
        shown = f"`{path}`" if path.endswith("/") else link(path)
        L.append(f"| {q} | {shown} {extra}".rstrip() + " |")
    L.append("")

    L += ["## 3. Plugin metadata and commands", ""]
    meta = [f for f in ["README.md", "LICENSE", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".github/CHANGELOG.md"]
            if (ROOT / f).exists()]
    L += ["| File | What it is |", "|---|---|"]
    for rel in meta + [f"commands/{f}" for f in tree.get("commands", [])]:
        L.append(f"| {link(rel)} | {describe(ROOT / rel)} |")
    L.append("")
    other_gh = [f".github/{sub}/{f}" if sub else f".github/{f}" for sub in ("workflows", "ISSUE_TEMPLATE") for f in tree.get(f".github/{sub}", [])]
    if other_gh:
        L += ["CI and templates: " + ", ".join(f"`{p}`" for p in other_gh) + ".", ""]

    L += ["## 4. Skills", ""]
    L += ["| Skill | What it is |", "|---|---|"]
    for k in sorted(k for k in tree if re.fullmatch(r"skills/[^/]+", k)):
        for f in tree[k]:
            rel = f"{k}/{f}"
            L.append(f"| {link(rel)} | {describe(ROOT / rel)} |")
    L.append("")

    L += ["## 5. Knowledge base", "", "Entry files:", ""]
    L += ["| File | What it is |", "|---|---|"]
    for f in tree.get("knowledge", []):
        L.append(f"| {link('knowledge/' + f)} | {describe(ROOT / 'knowledge' / f)} |")
    L.append("")
    jobs = sorted(k for k in tree if re.fullmatch(r"knowledge/\d\d-[^/]+", k))
    for k in jobs:
        L += [f"### `{k.split('/')[-1]}`", ""]
        file_table(tree, [k], L)
    k = "knowledge/lessons"
    L += ["### `lessons`", ""]
    file_table(tree, [k], L)

    L += ["### `reference` (generated endpoint and vendor reference)", ""]
    L += ["| Path | Files | Entry file / what it is |", "|---|---|---|"]
    base = "knowledge/reference"
    top = tree.get(base, [])
    for f in top:
        L.append(f"| `{f}` | 1 | {describe(ROOT / base / f)} |")
    for sub in sorted(k for k in tree if re.fullmatch(re.escape(base) + r"/[^/]+", k)):
        n = len([1 for q in under(tree, sub) for _ in tree[q]])
        entry = next((e for e in ENTRY_NAMES if e in tree[sub]), (tree[sub] or [None])[0])
        d = describe(ROOT / sub / entry) if entry else sub_note(tree, sub)
        L.append(f"| `{sub[len(base)+1:]}/` | {n} | {('`' + entry + '`: ') if entry else ''}{d} |")
    L.append("")

    L += ["## 6. Toolkit", ""]
    for name, folders in [("`toolkit` (root)", ["toolkit"]), ("`toolkit/lib` (the Python library)", ["toolkit/lib"]),
                          ("`toolkit/tools`", ["toolkit/tools"]), ("`toolkit/setup`", ["toolkit/setup"]),
                          ("`toolkit/tests`", ["toolkit/tests"])]:
        if all(f in tree for f in folders) and any(tree[f] for f in folders):
            L += [f"### {name}", ""]
            file_table(tree, folders, L)
    for pre, title in [("toolkit/mapgen", "`toolkit/mapgen` (mapping generator)"), ("toolkit/demos", "`toolkit/demos` (rebuildable blueprints)")]:
        subs = sorted(k for k in tree if re.fullmatch(re.escape(pre) + r"/[^/]+", k))
        L += [f"### {title}", "", "| Path | Files | Entry file / what it is |", "|---|---|---|"]
        for f in tree.get(pre, []):
            L.append(f"| `{f}` | 1 | {describe(ROOT / pre / f)} |")
        for sub in subs:
            n = len([1 for q in under(tree, sub) for _ in tree[q]])
            entry = next((e for e in ENTRY_NAMES if e in tree[sub]), (tree[sub] or [None])[0])
            d = describe(ROOT / sub / entry) if entry else sub_note(tree, sub)
            L.append(f"| `{sub[len(pre)+1:]}/` | {n} | {('`' + entry + '`: ') if entry else ''}{d} |")
        L.append("")
    L += ["## 7. Adding a file", "",
          "Put it where its job lives (a guide in the job folder, a lesson in `knowledge/lessons/lessons.jsonl` and the job's "
          "`lessons.md`, code in `toolkit/lib`), give it an `**Answers:**` line, then run `python3 toolkit/tools/build_index.py` "
          "and `python3 toolkit/tools/sync_lesson_counts.py`.", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = build()
    if a.check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if cur.replace("\r\n", "\n") != text:
            print("knowledge/INDEX.md is stale: run python3 toolkit/tools/build_index.py")
            return 1
        print("INDEX.md is current")
        return 0
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
