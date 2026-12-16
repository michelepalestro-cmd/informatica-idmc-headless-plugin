#!/usr/bin/env python3
"""build_okf.py: turn knowledge/lessons/lessons.jsonl into an OKF v0.3 bundle (standard library only).

    python build_okf.py <lessons.jsonl> <out_bundle_dir> [--kb <kb_dir>]

Output layout (OKF §3, §8, §9):
  index.md                       bundle metadata (okf_version "0.3") + one entry per domain
  log.md                         build history
  lessons/<domain>/index.md      progressive disclosure: one line per lesson with its description
  lessons/<domain>/<id>.md       one concept per lesson

Mapping lesson -> concept (all derived from the lesson, nothing invented):
  type         "IDMC Lesson"
  title        lesson title
  description  first sentence of the lesson text
  tags         [domain, kind, error codes found in the text]
  generated    {by: "idmc-mp/kb", at: lesson date}
  verified     {by: "process:idmc-field-probe", at: latest date in the evidence}, only when the evidence is dated
  stale_after  that verification + 120 days (one IDMC release), only when verified; otherwise omitted (OKF §5.5)
  status       current -> stable; superseded -> deprecated (+ superseded_by); disputed -> draft + x-idmc-status: disputed
  sources      the lesson's evidence as a scope descriptor
  links        every lesson id named in the text becomes a markdown link (the bundle graph, OKF §6.4)
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from okf_lib import LESSON_RE, STALE_DAYS, dump_frontmatter  # noqa: E402

DOMAIN_ALIAS = {"conn": "connections", "ui": "ui-automation", "dq": "dq-profiling", "data-quality": "dq-profiling",
                "env": "environment-ops", "mig": "migration", "method": "claude-method"}
DOMAIN_TITLE = {
    "auth": "Access, auth & orgs", "agent": "Secure Agent & runtime", "connections": "Connections",
    "cdi": "Data Integration (CDI)", "dbmi-cdc": "Mass Ingestion & CDC", "cai": "Application Integration (CAI)",
    "dq-profiling": "Data Quality & profiling", "cdgc": "Catalog & governance (CDGC)", "mdm": "MDM",
    "claire-mcp": "CLAIRE & MCP", "migration": "Migration & org management", "ipu-licensing": "IPU & licensing",
    "claude-method": "Claude working methods", "environment-ops": "Environment & ops", "ui-automation": "UI automation",
    "org-cleanup": "Org cleanup", "local": "Your lessons (this machine)",
}
CODE_RE = re.compile(r"\b(?:[A-Z]{2,}[A-Z0-9]*_\d{3,6}|HTTP \d{3}|\b[45]\d\d\b(?= ))")
DATE_RE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")


def first_sentence(t: str, n=220) -> str:
    t = re.sub(r"\s+", " ", t).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", t)
    s = m.group(1) if m else t
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def concept(L: dict, dom_of: dict, superseded_by: dict) -> tuple[dict, str]:
    lid, dom = L["id"], dom_of[L["id"]]
    codes = sorted(set(CODE_RE.findall(L.get("text", "") + " " + L.get("title", ""))))[:6]
    fm = {
        "type": "IDMC Lesson",
        "title": L["title"],
        "description": first_sentence(L.get("text") or L["title"]),
        "tags": [dom, L.get("kind", "").lower()] + codes,
        "x-idmc-id": lid,
        "x-idmc-kind": L.get("kind"),
        "generated": {"by": "idmc-mp/kb", "at": L.get("date") or None},
    }
    if not fm["generated"]["at"]:
        fm.pop("generated")
    dates = sorted(set(DATE_RE.findall(L.get("evidence", ""))))
    if dates:
        last = max(dates + ([L["date"]] if L.get("date") else []))
        fm["verified"] = [{"by": "process:idmc-field-probe", "at": last}]
        fm["stale_after"] = (dt.date.fromisoformat(last) + dt.timedelta(days=STALE_DAYS)).isoformat()
    st = L.get("status", "current")
    if st == "superseded":
        fm["status"] = "deprecated"
        if lid in superseded_by:
            n = superseded_by[lid]
            fm["superseded_by"] = f"/lessons/{dom_of[n]}/{n}.md"
    elif st == "disputed":
        fm["status"] = "draft"                  # OKF has no "disputed": draft = not yet reviewed, not current
        fm["x-idmc-status"] = "disputed"
    if L.get("evidence"):
        fm["sources"] = [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)",
                          "title": "Field evidence", "author": "process:idmc-field-probe"}]

    def link(m):
        t = m.group(0)
        return f"[{t}](../{dom_of[t]}/{t}.md)" if t in dom_of and t != lid else t

    text = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]*\)", r"\1", L.get("text", ""))  # old KB doc links do not resolve in a bundle
    text = LESSON_RE.sub(link, text)
    body = [f"# {L['title']}", "", text, ""]
    if L.get("evidence"):
        body += ["# Evidence", "", f"{L['evidence']}[^evidence]", "", "[^evidence]: Field evidence", ""]
    if L.get("supersedes_id"):
        olds = [s.strip() for s in re.split(r"[,; ]+", L["supersedes_id"]) if s.strip() in dom_of]
        if olds:
            body += ["# Replaces", ""] + [f"* [{o}](../{dom_of[o]}/{o}.md)" for o in olds] + [""]
    return fm, "\n".join(body)


def build(lessons_path: Path, out: Path, extra: list[dict] | None = None) -> dict:
    L = [json.loads(x) for x in lessons_path.read_text(encoding="utf-8").splitlines() if x.strip()]
    L += extra or []
    dom_of = {x["id"]: DOMAIN_ALIAS.get(x.get("domain", ""), x.get("domain") or "general") for x in L}
    sup = {}
    for x in L:
        for o in re.split(r"[,; ]+", x.get("supersedes_id") or ""):
            if o.strip():
                sup[o.strip()] = x["id"]
    if out.exists():
        shutil.rmtree(out)
    by_dom = collections.defaultdict(list)
    for x in L:
        fm, body = concept(x, dom_of, sup)
        p = out / "lessons" / dom_of[x["id"]] / f"{x['id']}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(dump_frontmatter(fm) + "\n" + body, encoding="utf-8", newline="\n")
        by_dom[dom_of[x["id"]]].append((x, fm))
    for dom, items in by_dom.items():
        groups = collections.defaultdict(list)
        for x, fm in sorted(items, key=lambda t: t[0]["id"]):
            label = "Current" if fm.get("status", "stable") == "stable" else "Retired or disputed"
            groups[label].append(f"* [{x['id']} {x['title']}]({x['id']}.md) - {fm['description']}")
        txt = []
        for label in ("Current", "Retired or disputed"):
            if groups[label]:
                txt += [f"# {label}", ""] + groups[label] + [""]
        (out / "lessons" / dom / "index.md").write_text("\n".join(txt), encoding="utf-8", newline="\n")
    lines = ["# Lessons by area", ""]
    for dom in sorted(by_dom, key=lambda d: -len(by_dom[d])):
        cur = sum(1 for _, fm in by_dom[dom] if fm.get("status", "stable") == "stable")
        lines.append(f"* [{DOMAIN_TITLE.get(dom, dom)}](lessons/{dom}/) - {len(by_dom[dom])} lessons, {cur} current")
    meta = {"okf_version": "0.3", "title": "IDMC MP field lessons",
            "description": "Field-proven lessons for running Informatica IDMC headless with Claude: routes, gotchas, "
                           "walls and fixes, each with its evidence, trust and review date. Use it before any IDMC call.",
            "license": "MIT"}
    (out / "index.md").write_text(dump_frontmatter(meta) + "\n" + "\n".join(lines) + "\n", encoding="utf-8",
                                  newline="\n")
    today = dt.date.today().isoformat()
    (out / "log.md").write_text(f"# Directory Update Log\n\n## {today}\n* **Update**: Built {len(L)} lessons "
                                f"from lessons.jsonl into {len(by_dom)} areas.\n", encoding="utf-8", newline="\n")
    return {"lessons": len(L), "areas": len(by_dom)}


if __name__ == "__main__":
    print(build(Path(sys.argv[1]), Path(sys.argv[2])))
