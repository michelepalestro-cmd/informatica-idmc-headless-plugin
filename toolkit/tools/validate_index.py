#!/usr/bin/env python3
"""validate_index.py - validate the plugin's metadata, capability registry, generated indexes and routing scenarios.

    python3 toolkit/tools/validate_index.py

Exit 1 on any problem. Checks: every SKILL.md and command frontmatter parses as strict YAML scalars (a plain value with
': ' or ' #' is invalid YAML); skill name equals its folder; plugin.json and marketplace.json are valid and agree on the
version; capabilities/capabilities.json follows its schema (unique ids, allowed enums, every referenced path, skill, command
and lesson id exists, mutations need approval); knowledge/index/*.json and knowledge/INDEX.md are not stale; every routing
scenario in evals/scenarios.json finds its expected operation in the top 2. Standard library only, offline.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERR = []


def err(msg):
    ERR.append(msg)


def text(p):
    return p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def check_frontmatter():
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted((ROOT / "commands").glob("*.md")):
        rel = p.relative_to(ROOT).as_posix()
        m = re.match(r"---\n(.*?)\n---\n", text(p), re.S)
        if not m:
            err(f"{rel}: no frontmatter")
            continue
        fm = {}
        for line in m.group(1).split("\n"):
            if not line.strip() or line.startswith((" ", "\t", "#")):
                continue
            k, sep, v = line.partition(":")
            if not sep:
                err(f"{rel}: frontmatter line is not 'key: value': {line[:50]!r}")
                continue
            v = v.strip()
            fm[k.strip()] = v
            if v and v[0] not in "\"'" and (": " in v or " #" in v or v.endswith(":")):
                err(f"{rel}: '{k}' is an unquoted YAML scalar containing ': ' or ' #' (invalid YAML): quote it")
            if v[:1] in "\"'" and (len(v) < 2 or v[-1] != v[0]):
                err(f"{rel}: '{k}' has an unterminated quote")
        if not fm.get("description"):
            err(f"{rel}: missing description")
        if rel.startswith("skills/") and fm.get("name", "").strip("\"'") != p.parent.name:
            err(f"{rel}: name {fm.get('name')!r} != folder {p.parent.name!r}")


def check_plugin():
    vs = {}
    for f in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            d = json.loads(text(ROOT / f))
        except ValueError as e:
            err(f"{f}: invalid JSON: {e}")
            continue
        vs[f] = {d.get("version")} if "version" in d else set()
        if "plugins" in d:
            vs[f] |= {p.get("version") for p in d["plugins"] if "version" in p}
        if "metadata" in d and "version" in d["metadata"]:
            vs[f].add(d["metadata"]["version"])
    allv = set().union(*vs.values()) if vs else set()
    if len(allv) > 1:
        err(f"version mismatch across plugin.json / marketplace.json: {sorted(map(str, allv))}")
    readme = text(ROOT / "README.md")
    m = re.search(r"version-([0-9.]+)-blue", readme)
    if m and allv and m.group(1) not in allv:
        err(f"README badge version {m.group(1)} != manifest {sorted(map(str, allv))}")


ENUM_RISK = {"read", "write", "spend", "destructive"}
ENUM_ROUTE_STATUS = {"proven", "documented", "documented_not_exercised", "unverified"}
ENUM_EVIDENCE = {"repo_reported", "verified", "unverified"}
REQ = ["id", "domain", "summary", "intents", "skill", "command", "routes", "toolkit_refs", "knowledge_refs", "lesson_tags",
       "requires", "risk", "approval", "verification", "evidence"]


def check_registry():
    p = ROOT / "capabilities" / "capabilities.json"
    try:
        d = json.loads(text(p))
    except (OSError, ValueError) as e:
        err(f"capabilities.json: {e}")
        return []
    if d.get("schema_version") != 1:
        err("capabilities.json: schema_version must be 1")
    lesson_ids = {json.loads(l)["id"] for l in text(ROOT / "knowledge/lessons/lessons.jsonl").splitlines() if l.strip()}
    cmds = {c.stem for c in (ROOT / "commands").glob("*.md")}
    seen = set()
    for o in d.get("operations", []):
        oid = o.get("id", "?")
        for k in REQ:
            if k not in o:
                err(f"{oid}: missing field {k}")
        if oid in seen:
            err(f"{oid}: duplicate id")
        seen.add(oid)
        if o.get("risk") not in ENUM_RISK:
            err(f"{oid}: risk {o.get('risk')!r} not in {sorted(ENUM_RISK)}")
        if o.get("risk") != "read" and o.get("approval") in (None, "none"):
            err(f"{oid}: risk {o.get('risk')} requires an approval other than 'none'")
        if o.get("risk") == "read" and o.get("approval") not in ("none", None):
            err(f"{oid}: read-only operation should have approval 'none'")
        if sum(1 for r in o.get("routes", []) if r.get("preferred")) != 1:
            err(f"{oid}: exactly one route must be preferred")
        for r in o.get("routes", []):
            if r.get("status") not in ENUM_ROUTE_STATUS:
                err(f"{oid}: route status {r.get('status')!r} invalid")
        if (o.get("evidence") or {}).get("status") not in ENUM_EVIDENCE:
            err(f"{oid}: evidence.status invalid")
        if o.get("risk") != "read" and "org_verified" not in o.get("requires", []):
            err(f"{oid}: a mutating operation must require org_verified")
        for ref in [o.get("skill")] + o.get("toolkit_refs", []) + o.get("knowledge_refs", []):
            if ref and not (ROOT / ref).exists():
                err(f"{oid}: path does not exist: {ref}")
        if o.get("command") and o["command"] not in cmds:
            err(f"{oid}: command {o['command']!r} has no commands/{o['command']}.md")
        src = (o.get("evidence") or {}).get("source") or ""
        for lid in re.findall(r"L-[A-Z]+-\d+", src):
            if lid not in lesson_ids:
                err(f"{oid}: evidence cites unknown lesson {lid}")
    return d.get("operations", [])


def check_generated():
    for script, label in (("build_toolkit_index.py", "knowledge/index"), ("build_index.py", "knowledge/INDEX.md")):
        r = subprocess.run([sys.executable, "-I", str(ROOT / "toolkit/tools" / script), "--check"], capture_output=True, text=True)
        if r.returncode != 0:
            err(f"{label} is stale: {(r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else script}")


def check_scenarios():
    spec = importlib.util.spec_from_file_location("lookup_capability", ROOT / "toolkit/tools/lookup_capability.py")
    lk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lk)
    sc = json.loads(text(ROOT / "evals" / "scenarios.json"))
    ok = 0
    for s in sc["routing"]:
        top = [o["id"] for _, o in lk.search(s["query"], limit=2)]
        if s["expect"] in top:
            ok += 1
        else:
            err(f"routing: {s['query']!r} expected {s['expect']} in top 2, got {top}")
    return ok, len(sc["routing"])


def main():
    check_frontmatter()
    check_plugin()
    ops = check_registry()
    check_generated()
    ok, n = check_scenarios()
    if ERR:
        print(f"validate_index: {len(ERR)} problem(s)")
        for e in ERR:
            print("  -", e)
        return 1
    print(f"validate_index: OK ({len(ops)} operations, {ok}/{n} routing scenarios, frontmatter, versions, generated files current)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
