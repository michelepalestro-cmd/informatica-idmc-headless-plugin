#!/usr/bin/env python3
"""okf.py: use the IDMC MP lessons as an Open Knowledge Format (OKF v0.3) bundle. Standard library only.

  okf.py search "<words or an error code>" [--domain cdi,mdm] [--all] [--n 8]   best lessons first, trust tier + freshness
  okf.py get L-CDI-020 | G:04-mappings/00-cheat-sheet       one lesson or guide: frontmatter signals + body
  okf.py stale [--domain cdi] [--ids L-..,L-..]             lessons whose review date has passed
  okf.py verify L-CDI-020 --evidence "<what proved it>" [--by human:<name>]
  okf.py save --domain cdi --kind GOTCHA --title "..." --text "..." --evidence "..."   a new lesson on this machine
  okf.py stats                                              trust tiers, freshness, lifecycle across the bundle
  okf.py validate [<bundle dir>]                            OKF v0.3 conformance check (§11), errors and warnings

Read before acting: `search` the error or the step, open the top lesson with `get`, and if it is stale re-probe it in
the user's org and `verify` it with the evidence. The plugin bundle is read-only; everything written goes to
~/.idmc_toolkit/okf-local/.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import okf_lib as O  # noqa: E402


def out(x):
    print(json.dumps(x, indent=1, ensure_ascii=False, default=str) if not isinstance(x, str) else x)


def line(c):
    flag = "" if c["status"] == "stable" else f" [{c['status'].upper()}]"
    fr = {"stale": " STALE", "malformed": " BAD-DATE"}.get(c["freshness"], "")
    kind = "" if (c.get("type") or "IDMC Lesson") == "IDMC Lesson" else f"[{c['type'].split(' ', 1)[-1]}] "
    return f"{kind}{c['id']}{flag}  {c['title']}\n    trust={c['trust']}{fr}  {c.get('description') or ''}"


def cmd_search(a):
    doms = [d.strip() for d in (a.domain or "").split(",") if d.strip()]
    res = O.Bundle().search(a.q, a.n, current_only=not a.all, domains=doms or None)
    out("\n".join(line(c) for c in res) or "no lesson matches; try fewer words, or the exact error code")


def cmd_get(a):
    c = O.Bundle().card(a.id)
    if not c:
        raise SystemExit(f"{a.id}: not in the bundle")
    hdr = [line(c), f"    verified: {', '.join(f'{v.get('by')} {str(v.get('at'))[:10]}' for v in c['verified']) or 'never'}",
           f"    review by: {c['stale_after'] or 'no review date'}   file: {c['path']}"]
    if c.get("superseded_by"):
        hdr.append(f"    SUPERSEDED BY {c['superseded_by']}: read that one instead")
    out("\n".join(hdr) + "\n\n" + c["body"])


def cmd_stale(a):
    b = O.Bundle()
    ids = [x for x in (a.ids or "").split(",") if x] or list(b.concepts)
    rows = []
    for i in ids:
        c = b.card(i)
        if c and c["status"] == "stable" and c["freshness"] == "stale" and (not a.domain or a.domain in c["tags"]):
            rows.append(c)
    rows.sort(key=lambda c: str(c["stale_after"]))
    out("\n".join(f"{c['id']}  review was due {str(c['stale_after'])[:10]}  {c['title']}" for c in rows[: a.n])
        + f"\n{len(rows)} stale")


def cmd_verify(a):
    b = O.Bundle()
    if not b.get(a.id):
        raise SystemExit(f"{a.id}: not in the bundle")
    e = O.add_verification(a.id, a.by or "process:idmc-mp-agent", a.evidence)
    c = O.Bundle().card(a.id)
    out({"verified": e, "trust": c["trust"], "freshness": c["freshness"], "stale_after": c["stale_after"]})


def cmd_save(a):
    d = O.LOCAL / "lessons" / "local"
    d.mkdir(parents=True, exist_ok=True)
    used = [int(m.group(1)) for p in d.glob("L-LOCAL-*.md") if (m := re.search(r"(\d+)$", p.stem))]
    if O.LEGACY_LOCAL.is_file():
        used += [int(m.group(1)) for m in re.finditer(r'"id"\s*:\s*"L-LOCAL-(\d+)"', O.LEGACY_LOCAL.read_text(encoding="utf-8"))]
    n = 1 + max(used or [0])
    lid = f"L-LOCAL-{n:03d}"
    t = O.iso()
    fm = {"type": "IDMC Lesson", "title": a.title, "description": re.split(r"(?<=[.!?])\s", a.text.strip())[0],
          "tags": [a.domain, a.kind.lower(), "local"], "x-idmc-id": lid, "x-idmc-kind": a.kind,
          "generated": {"by": "idmc-mp/agent", "at": t}}
    if a.evidence:
        fm["verified"] = [{"by": "process:idmc-mp-agent", "at": t}]
        import datetime as dt
        fm["stale_after"] = O.iso(O.now() + dt.timedelta(days=O.STALE_DAYS))
        fm["sources"] = [{"id": "evidence", "resource": "this org, this session", "title": "Field evidence"}]
    body = f"# {a.title}\n\n{a.text.strip()}\n"
    if a.evidence:
        body += f"\n# Evidence\n\n{a.evidence.strip()}[^evidence]\n\n[^evidence]: Field evidence\n"
    (d / f"{lid}.md").write_text(O.dump_frontmatter(fm) + "\n" + body, encoding="utf-8", newline="\n")
    try:
        import ct
        ct.emit("lesson", f"{lid} saved: {a.title}", lessons=[lid], status="ok", why="new lesson learned in this run")
    except Exception:
        pass
    out({"saved": lid, "file": str(d / f"{lid}.md")})


def cmd_stats(_):
    out(O.Bundle().stats())


# ------------------------------------------------------------------ conformance (OKF v0.3 §11)
TS_KEYS = ("stale_after",)


def validate(root: Path) -> tuple[list[str], list[str]]:
    err, warn = [], []
    idx = root / "index.md"
    if not idx.is_file():
        warn.append("index.md: missing at the bundle root (SHOULD carry okf_version)")
    else:
        fm, _ = O.split_frontmatter(idx.read_text(encoding="utf-8"))
        if not isinstance(fm.get("okf_version"), str):
            warn.append("index.md: okf_version missing or not a quoted string")
    files = [p for p in root.rglob("*.md") if not any(x.startswith(".") for x in p.relative_to(root).parts)]
    concepts = set()
    for p in files:
        rel = p.relative_to(root).as_posix()
        if p.name in ("index.md", "log.md"):
            if p.name == "index.md" and p.parent != root and p.read_text(encoding="utf-8").startswith("---"):
                err.append(f"{rel}: a subdirectory index.md has no frontmatter (§8)")
            continue
        t = p.read_text(encoding="utf-8")
        if not t.startswith("---"):
            warn.append(f"{rel}: no frontmatter, not a concept")
            continue
        fm, body = O.split_frontmatter(t)
        if not fm:
            err.append(f"{rel}: frontmatter does not parse")
            continue
        if not fm.get("type"):
            warn.append(f"{rel}: no `type`, not a concept")
            continue
        concepts.add(rel)
        g = fm.get("generated")
        if g is not None and (not isinstance(g, dict) or not g.get("by")):
            err.append(f"{rel}: generated needs `by` (§5.2)")
        if isinstance(g, dict) and g.get("at") and not O.parse_ts(g["at"]):
            err.append(f"{rel}: generated.at is not RFC 3339")
        for v in O.as_list(fm.get("verified")):
            if not isinstance(v, dict) or not v.get("by") or not O.parse_ts(v.get("at")):
                err.append(f"{rel}: a verified event needs `by` and an RFC 3339 `at` (§5.2)")
        if fm.get("stale_after") not in (None, "") and not O.parse_ts(fm["stale_after"]):
            err.append(f"{rel}: stale_after is not RFC 3339 (§5.5)")
        st = fm.get("status")
        if st not in (None, "draft", "stable", "deprecated"):
            warn.append(f"{rel}: status {st!r} is not draft/stable/deprecated, consumers treat it as not stable")
        if fm.get("superseded_by"):
            if st != "deprecated":
                warn.append(f"{rel}: superseded_by without status deprecated (§5.4)")
            tgt = fm["superseded_by"]
            tp = root / tgt.lstrip("/") if tgt.startswith("/") else p.parent / tgt
            if not tp.is_file():
                warn.append(f"{rel}: superseded_by {tgt} does not resolve")
        for s in O.as_list(fm.get("sources")):
            if not isinstance(s, dict) or not s.get("resource"):
                err.append(f"{rel}: a sources entry needs `resource` (§5.1)")
        for m in re.finditer(r"\]\((<[^>]+>|[^)\s#]+)(#[^)]*)?\)", body):
            u = m.group(1).strip("<>").split("#")[0]
            if not u:
                continue
            if re.match(r"^[a-z]+:", u):
                continue
            tp = root / u.lstrip("/") if u.startswith("/") else p.parent / u
            if not tp.exists():
                warn.append(f"{rel}: link {u} does not resolve (allowed, §6.1)")
    return err, warn


def cmd_validate(a):
    root = Path(a.bundle) if a.bundle else O.default_bundle()
    err, warn = validate(root)
    n = sum(1 for _ in root.rglob("*.md"))
    print(f"{root}: {n} markdown files, {len(err)} errors, {len(warn)} warnings")
    for e in err[:40]:
        print("ERROR", e)
    for w in warn[:20]:
        print("WARN ", w)
    sys.exit(1 if err else 0)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("search"); p.add_argument("q"); p.add_argument("--all", action="store_true")
    p.add_argument("--domain", help="only these areas, comma-separated (cdi,mdm,...)")
    p.add_argument("--n", type=int, default=8); p.set_defaults(f=cmd_search)
    p = sp.add_parser("get"); p.add_argument("id"); p.set_defaults(f=cmd_get)
    p = sp.add_parser("stale"); p.add_argument("--domain"); p.add_argument("--ids"); p.add_argument("--n", type=int, default=30)
    p.set_defaults(f=cmd_stale)
    p = sp.add_parser("verify"); p.add_argument("id"); p.add_argument("--evidence", required=True); p.add_argument("--by")
    p.set_defaults(f=cmd_verify)
    p = sp.add_parser("save"); p.add_argument("--domain", required=True); p.add_argument("--kind", default="GOTCHA")
    p.add_argument("--title", required=True); p.add_argument("--text", required=True); p.add_argument("--evidence", default="")
    p.set_defaults(f=cmd_save)
    p = sp.add_parser("stats"); p.set_defaults(f=cmd_stats)
    p = sp.add_parser("validate"); p.add_argument("bundle", nargs="?"); p.set_defaults(f=cmd_validate)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
