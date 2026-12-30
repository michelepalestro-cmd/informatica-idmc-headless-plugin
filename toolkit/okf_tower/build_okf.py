#!/usr/bin/env python3
"""build_okf.py: turn knowledge/lessons/lessons.jsonl into an OKF v0.3 bundle (standard library only).

    python build_okf.py <lessons.jsonl> <out_bundle_dir> [--kb <kb_dir>]

Output layout (OKF §3, §8, §9):
  index.md                       bundle metadata (okf_version "0.3") + one entry per lesson area and guide group
  log.md                         build history
  lessons/<domain>/index.md      progressive disclosure: one line per lesson with its description
  lessons/<domain>/<id>.md       one concept per lesson
  guides/<group>/index.md        one line per guide, cheat sheet, rule set, reference section or blueprint
  guides/<group>/<stem>.md       one concept per knowledge document (GUIDE_SOURCES), its body copied from the source
                                 with relative links re-pointed at the source's own targets

Mapping knowledge document -> concept (all derived from the document, nothing invented):
  type         IDMC Guide / IDMC Cheat Sheet (a job folder's README) / IDMC Rules / IDMC Reference / IDMC Blueprint
  title        the document's first heading;  description  its **Answers:** line, else its first paragraph
  tags         [area domain(s), kind]: the job folder's lesson domain, else the domains of the lessons it cites most
  x-idmc-id    "G:<group>/<stem>"          x-idmc-source  the source path in the repo (edit that file, never the concept)
  generated    {by: "idmc-mp/kb", at: the newest date the document mentions (none: no date, no review date)}
  stale_after  generated + 120 days: a guide with no newer evidence after one IDMC release is re-checked like a lesson
  links        the lessons it cites, as a "Lessons cited" list (the bundle graph)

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


JOB_DOMAIN = {"00-start-here": "start-here", "01-login-and-orgs": "auth", "02-secure-agent": "agent",
              "03-connections": "connections", "04-mappings": "cdi", "05-taskflows-schedules": "cdi",
              "06-cdc-ingestion": "dbmi-cdc", "07-app-integration": "cai", "08-data-quality": "dq-profiling",
              "09-catalog-lineage": "cdgc", "10-mdm": "mdm", "11-mcp-claire": "claire-mcp",
              "12-deploy-migrate": "migration", "13-ipu-cost": "ipu-licensing", "14-working-with-claude": "claude-method"}
GROUP_TITLE = {"rules": "Rules every session follows", "reference-ipu": "Reference: IICS to IPUs",
               "reference-api": "Reference: IDMC API and MCP how-to", "blueprints": "Demo blueprints"}
PREFIX = {"lessons": "L-", "guides": "G:"}


def guide_sources(repo: Path) -> list[tuple[Path, str, str, str]]:
    """(source file, group, concept stem, type) for every knowledge document that belongs in the bundle.
    Left out on purpose: generated views of the lessons (lessons*.md, error-index, overturned-beliefs, INDEX.md),
    changelogs, AGENTS.md, ENV_KEYS and state notes."""
    out = []
    k = repo / "knowledge"
    for d in sorted(k.glob("[0-9][0-9]-*")):
        for f in sorted(d.glob("*.md")):
            if f.name.startswith("lessons"):
                continue
            out.append((f, d.name, "00-cheat-sheet" if f.name == "README.md" else f.stem,
                        "IDMC Cheat Sheet" if f.name == "README.md" else "IDMC Guide"))
    if (k / "RULES.md").is_file():
        out.append((k / "RULES.md", "rules", "rules", "IDMC Rules"))
    ipu = k / "reference" / "iics-to-ipus-kb"
    for f in [ipu / "start-here.md"] + sorted((ipu / "sections").glob("*.md")):
        if f.is_file():
            out.append((f, "reference-ipu", f.stem, "IDMC Reference"))
    for f in sorted((k / "reference" / "idmc-api-mcp-reference" / "claude-idmc-how-to").glob("*.md")):
        out.append((f, "reference-api", f.stem, "IDMC Reference"))
    demos = repo / "toolkit" / "demos"
    for f in (demos / "README.md", demos / "BLUEPRINT_CONVENTIONS.md"):
        if f.is_file():
            out.append((f, "blueprints", f.stem.lower(), "IDMC Blueprint"))
    for d in sorted(x for x in demos.glob("*") if x.is_dir()):
        for name in ("README.md", "BUILD.md"):
            if (d / name).is_file():
                out.append((d / name, "blueprints", f"{d.name}-{name[:-3].lower()}", "IDMC Blueprint"))
    return out


def source_date(text: str) -> str | None:
    """The newest date the document itself mentions (a proof, a check, a release): content-derived, so a rebuild on
    any machine, in git or from a zip, gives the same bundle."""
    today = dt.date.today().isoformat()
    ds = [d for d in DATE_RE.findall(text) if d <= today]
    return max(ds) if ds else None


LINK_RE = re.compile(r"(\[[^\]]*\]\()(<[^>]+>|[^)\s]+)(\))")


def guide_concept(f: Path, group: str, stem: str, typ: str, repo: Path, out: Path, dom_of: dict) -> tuple[dict, str]:
    import os
    text = f.read_text(encoding="utf-8")
    if text.startswith("---"):
        end = text.find("\n---", 3)
        text = text[end + 4:].lstrip("\n") if end > 0 else text
    m = re.search(r"^# (.+)$", text, re.M)
    title = m.group(1).strip() if m else stem
    a = re.search(r"^\*\*Answers:\*\*\s*(.+?)(?:\n\s*\n|\Z)", text, re.S | re.M)
    if a:
        desc = a.group(1)
    else:
        paras = [b.strip() for b in re.split(r"\n\s*\n", text[m.end():] if m else text)]
        desc = next((b for b in paras if b and not b.startswith(("#", "|", "```", ">", "-", "*", "!["))), title)
    desc = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", desc)
    desc = re.sub(r"\s+", " ", re.sub(r"[*`]", "", desc)).strip()
    desc = desc if len(desc) <= 300 else desc[:299].rstrip() + "…"
    dest_dir = repo / "knowledge" / "okf" / "guides" / group     # links are written for the bundle's home in the repo,
                                                                   # so a rebuild anywhere gives the same files

    def relink(mm):
        t = mm.group(2).strip("<>")
        if re.match(r"^[a-z]+:", t) or t.startswith("#"):
            return mm.group(0)
        path, _, frag = t.partition("#")
        tgt = (f.parent / path).resolve()
        new = os.path.relpath(tgt, dest_dir.resolve()).replace("\\", "/") + (f"#{frag}" if frag else "")
        return f"{mm.group(1)}<{new}>{mm.group(3)}" if re.search(r"[\s()]", new) else f"{mm.group(1)}{new}{mm.group(3)}"

    body = LINK_RE.sub(relink, text)
    cited = sorted(set(LESSON_RE.findall(text)) & set(dom_of))
    dom = JOB_DOMAIN.get(group)
    if dom:
        doms = [dom]
    else:
        cnt = collections.Counter(dom_of[c] for c in cited)
        doms = [d for d, _ in cnt.most_common(3)] or (["ipu-licensing"] if group == "reference-ipu" else [])
    kind = typ.split(" ", 1)[1].lower().replace(" ", "-")
    at = source_date(text)
    rel = f.relative_to(repo).as_posix()
    fm = {"type": typ, "title": title, "description": desc, "tags": doms + [kind], "x-idmc-id": f"G:{group}/{stem}",
          "x-idmc-source": rel, "generated": {"by": "idmc-mp/kb"},
          "sources": [{"id": "source", "resource": rel, "title": "Source document (edit this, then rebuild)"}]}
    if at:
        fm["generated"]["at"] = at
        fm["stale_after"] = (dt.date.fromisoformat(at) + dt.timedelta(days=STALE_DAYS)).isoformat()
    body = body.rstrip() + "\n"
    if cited:
        body += "\n# Lessons cited\n\n" + "\n".join(f"* [{c}](../../lessons/{dom_of[c]}/{c}.md)" for c in cited) + "\n"
    return fm, body


def build(lessons_path: Path, out: Path, extra: list[dict] | None = None, repo: Path | None = None) -> dict:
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
    repo = repo or lessons_path.resolve().parents[2]
    by_group = collections.defaultdict(list)
    for f, group, stem, typ in guide_sources(repo):
        fm, body = guide_concept(f, group, stem, typ, repo, out, dom_of)
        p = out / "guides" / group / f"{stem}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(dump_frontmatter(fm) + "\n" + body, encoding="utf-8", newline="\n")
        by_group[group].append((stem, fm))
    for group, items in by_group.items():
        txt = [f"# {GROUP_TITLE.get(group, group)}", ""] + [
            f"* [{fm['title']}]({stem}.md) ({fm['type'].split(' ', 1)[1]}) - {fm['description']}" for stem, fm in items]
        (out / "guides" / group / "index.md").write_text("\n".join(txt) + "\n", encoding="utf-8", newline="\n")
    n_guides = sum(len(v) for v in by_group.values())
    lines = ["# Lessons by area", ""]
    for dom in sorted(by_dom, key=lambda d: -len(by_dom[d])):
        cur = sum(1 for _, fm in by_dom[dom] if fm.get("status", "stable") == "stable")
        lines.append(f"* [{DOMAIN_TITLE.get(dom, dom)}](lessons/{dom}/) - {len(by_dom[dom])} lessons, {cur} current")
    if by_group:
        lines += ["", "# Guides, cheat sheets, rules, reference and blueprints", ""]
        for group in by_group:
            t = GROUP_TITLE.get(group) or DOMAIN_TITLE.get(JOB_DOMAIN.get(group, ""), group)
            lines.append(f"* [{group}: {t}](guides/{group}/) - {len(by_group[group])} documents")
    meta = {"okf_version": "0.3", "title": "IDMC MP knowledge: field lessons and guides",
            "description": "Field-proven lessons for running Informatica IDMC headless with Claude (routes, gotchas, "
                           "walls and fixes, each with its evidence, trust and review date) and the guides, cheat "
                           "sheets, rules, reference and blueprints built on them. Use it before any IDMC call.",
            "license": "MIT"}
    (out / "index.md").write_text(dump_frontmatter(meta) + "\n" + "\n".join(lines) + "\n", encoding="utf-8",
                                  newline="\n")
    today = dt.date.today().isoformat()
    (out / "log.md").write_text(f"# Directory Update Log\n\n## {today}\n* **Update**: Built {len(L)} lessons "
                                f"from lessons.jsonl into {len(by_dom)} areas, and {n_guides} knowledge documents into "
                                f"{len(by_group)} guide groups.\n", encoding="utf-8", newline="\n")
    return {"lessons": len(L), "areas": len(by_dom), "guides": n_guides, "guide_groups": len(by_group)}


if __name__ == "__main__":
    print(build(Path(sys.argv[1]), Path(sys.argv[2])))
