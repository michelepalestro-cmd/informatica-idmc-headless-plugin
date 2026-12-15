#!/usr/bin/env python3
"""build_toolkit_index.py - generate knowledge/index/toolkit.json (Python symbol and CLI map) and knowledge/index/manifest.json.

    python3 toolkit/tools/build_toolkit_index.py           # rewrite both files
    python3 toolkit/tools/build_toolkit_index.py --check   # exit 1 if either is stale (CI)

Reads Python with `ast`; nothing is imported or executed. Lists public functions and classes (signature, first docstring line,
line number) and statically visible CLI sub-commands (`add_parser("name")`). Navigation only: a symbol existing says nothing
about whether calling it is safe or supported. Output is deterministic (LF-normalised hashes, sorted, no timestamps).
"""
import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "knowledge" / "index"
SCHEMA = 1
SCAN = ["toolkit/check_login.py", "toolkit/lib", "toolkit/tools", "toolkit/setup", "toolkit/mapgen/mapgen.py"]
SKIP_PARTS = {"__pycache__", "git-hooks"}


def sha(p):
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def first_line(s):
    return " ".join((s or "").strip().splitlines()[:1])[:160]


def sig(fn):
    try:
        return ast.unparse(fn.args)
    except Exception:
        return "..."


def parse(p):
    tree = ast.parse(p.read_bytes().replace(b"\r\n", b"\n").decode("utf-8", "replace"))
    funcs, classes, cli = [], [], []
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
            funcs.append({"name": n.name, "line": n.lineno, "signature": sig(n), "doc": first_line(ast.get_docstring(n))})
        elif isinstance(n, ast.ClassDef) and not n.name.startswith("_"):
            methods = [m.name for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and not m.name.startswith("_")]
            classes.append({"name": n.name, "line": n.lineno, "doc": first_line(ast.get_docstring(n)), "methods": sorted(methods)})
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "add_parser" and n.args:
            a = n.args[0]
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                cli.append(a.value)
    return {"doc": first_line(ast.get_docstring(tree)), "functions": funcs, "classes": classes, "cli_subcommands": sorted(set(cli))}


def py_files():
    out = []
    for s in SCAN:
        p = ROOT / s
        found = [p] if p.is_file() else sorted(p.rglob("*.py")) if p.is_dir() else []
        out += [f for f in found if not (set(f.relative_to(ROOT).parts) & SKIP_PARTS)]
    return sorted(set(out))


def front(p):
    t = p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    d = {}
    if m:
        for k, v in re.findall(r"^([A-Za-z_-]+):\s*(.*)$", m.group(1), re.M):
            d[k] = v.strip().strip("\"'")
    return d


def build():
    modules = {}
    for f in py_files():
        rel = f.relative_to(ROOT).as_posix()
        modules[rel] = dict(parse(f), sha256=sha(f))
    toolkit = {"schema_version": SCHEMA, "generated_by": "toolkit/tools/build_toolkit_index.py", "modules": modules}
    plug = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    caps = ROOT / "capabilities" / "capabilities.json"
    ops = json.loads(caps.read_text(encoding="utf-8"))["operations"] if caps.exists() else []
    lessons = ROOT / "knowledge/lessons/lessons.jsonl"
    manifest = {
        "schema_version": SCHEMA,
        "generated_by": "toolkit/tools/build_toolkit_index.py",
        "plugin": {"name": plug.get("name"), "version": plug.get("version")},
        "skills": [{"name": p.parent.name, "path": p.relative_to(ROOT).as_posix(), "description": front(p).get("description", "")}
                   for p in sorted((ROOT / "skills").glob("*/SKILL.md"))],
        "commands": [{"name": p.stem, "path": p.relative_to(ROOT).as_posix(), "description": front(p).get("description", "")}
                     for p in sorted((ROOT / "commands").glob("*.md"))],
        "operations": [{"id": o["id"], "domain": o["domain"], "risk": o["risk"]} for o in ops],
        "hashes": {
            "capabilities.json": sha(caps) if caps.exists() else None,
            "toolkit.json": hashlib.sha256(json.dumps(toolkit, sort_keys=True).encode()).hexdigest()[:16],
            "lessons.jsonl": sha(lessons),
        },
        "lesson_count": sum(1 for l in lessons.read_text(encoding="utf-8").splitlines() if l.strip()),
    }
    return {"toolkit.json": toolkit, "manifest.json": manifest}


def render(d):
    return json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    outs = build()
    stale = []
    for name, data in outs.items():
        p = OUT_DIR / name
        text = render(data)
        if a.check:
            if not p.exists() or p.read_text(encoding="utf-8").replace("\r\n", "\n") != text:
                stale.append(f"knowledge/index/{name}")
        else:
            OUT_DIR.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote knowledge/index/{name} ({len(text):,} bytes)")
    if stale:
        print("stale: " + ", ".join(stale) + " -> run python3 toolkit/tools/build_toolkit_index.py")
        return 1
    if a.check:
        print("knowledge/index is current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
