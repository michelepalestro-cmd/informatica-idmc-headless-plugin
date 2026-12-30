"""okf_lib: read the IDMC MP lessons as an Open Knowledge Format (OKF v0.3) bundle. Standard library only.

The plugin ships the bundle at <plugin>/knowledge/okf/ (lessons and guides). The user's own additions live OUTSIDE the plugin (its
folder is replaced on every update) in ~/.idmc_toolkit/okf-local/:
  lessons/local/<id>.md      lessons saved with /informatica-idmc-headless:save-lesson (okf.py save)
  verifications.jsonl        {"id", "by", "at", "evidence"} events from `okf.py verify` and the Control Tower
Both are merged at load time, so a re-verified lesson shows its new trust tier and freshness immediately.

Frontmatter written by build_okf.py is one `key: <JSON value>` per line. JSON is valid YAML 1.2, so any OKF tool
reads it; this module reads it with json alone (PyYAML is used only if present, for hand-written files).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
from pathlib import Path

HOME = Path(os.environ.get("IDMC_TOOLKIT_HOME", Path.home() / ".idmc_toolkit"))
LOCAL = HOME / "okf-local"
VERIF = LOCAL / "verifications.jsonl"
LEGACY_LOCAL = HOME / "lessons-local.jsonl"      # lessons saved before v2.8 (one JSON line each), still searched
HERE = Path(__file__).resolve().parent
LESSONS_JSONL = HERE.parents[1] / "knowledge" / "lessons" / "lessons.jsonl"     # <repo>/toolkit/okf_tower/ -> <repo>


def default_bundle() -> Path:
    """The plugin ships <skill>/okf next to <skill>/kb. In a bare KB checkout, build it once into ~/.idmc_toolkit."""
    env = os.environ.get("IDMC_OKF_BUNDLE")
    if env:
        return Path(env)
    for p in (HERE.parents[1] / "knowledge" / "okf",):
        if (p / "index.md").is_file():
            return p
    cache = HOME / "okf-cache"
    if LESSONS_JSONL.is_file() and (not (cache / "index.md").is_file()
                                    or cache.joinpath("index.md").stat().st_mtime < LESSONS_JSONL.stat().st_mtime):
        import build_okf
        build_okf.build(LESSONS_JSONL, cache)
    return cache
LESSON_RE = re.compile(r"\bL-[A-Z]+(?:-[A-Z]+)*-\d{3,4}\b")
STALE_DAYS = 120          # IDMC ships roughly quarterly: a field-probed lesson is re-checked after one release


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def iso(t: dt.datetime | None = None) -> str:
    return (t or now()).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_ts(v) -> dt.datetime | None:
    if not v:
        return None
    s = str(v).strip().strip('"')
    try:
        if len(s) == 10:
            return dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc)
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


# ------------------------------------------------------------------ frontmatter
def split_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text
    lines = text.splitlines()
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}, text
    raw = lines[1:end]
    body = "\n".join(lines[end + 1:]).lstrip("\n")
    fm: dict = {}
    ok = True
    for ln in raw:
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", ln)
        if not m:
            ok = False
            break
        k, v = m.group(1), m.group(2)
        try:
            fm[k] = json.loads(v) if v else None
        except json.JSONDecodeError:
            fm[k] = v.strip().strip('"')
            if v.strip()[:1] in "[{":
                ok = False
    if not ok:
        try:
            import yaml  # type: ignore
            fm = yaml.safe_load("\n".join(raw)) or {}
        except Exception:
            pass
    return fm, body


def dump_frontmatter(fm: dict) -> str:
    out = ["---"]
    for k, v in fm.items():
        if v is None or v == [] or v == "":
            continue
        out.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    out.append("---")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ trust + lifecycle (OKF §5.3-5.5)
def as_list(v):
    if not v:
        return []
    return v if isinstance(v, list) else [v]


def trust_tier(fm: dict) -> str:
    gen = parse_ts((fm.get("generated") or {}).get("at")) if isinstance(fm.get("generated"), dict) else None
    cur = []
    for e in as_list(fm.get("verified")):
        if not isinstance(e, dict) or not e.get("by") or not e.get("at"):
            continue
        at = parse_ts(e["at"])
        if at and (gen is None or at >= gen):
            cur.append(e)
    if not cur:
        return "unverified"
    if any(str(e["by"]).startswith("human:") for e in cur):
        return "human-reviewed"
    return "machine-confirmed"


def last_verified(fm: dict) -> str | None:
    ts = [parse_ts(e.get("at")) for e in as_list(fm.get("verified")) if isinstance(e, dict)]
    ts = [t for t in ts if t]
    return iso(max(ts)) if ts else None


def freshness(fm: dict) -> str:
    sa = fm.get("stale_after")
    if sa in (None, ""):
        return "no-review-date"
    t = parse_ts(sa)
    if t is None:
        return "malformed"
    return "stale" if now() >= t else "fresh"


# ------------------------------------------------------------------ bundle
class Bundle:
    def __init__(self, roots: list[Path] | None = None):
        self.roots = roots or [p for p in (default_bundle(), LOCAL) if p.is_dir()]
        self.concepts: dict[str, dict] = {}     # id -> {"fm", "body", "path", "root"}
        self.meta: dict = {}
        self._load()

    def _load(self):
        for root in self.roots:
            idx = root / "index.md"
            if idx.is_file() and not self.meta:
                self.meta, _ = split_frontmatter(idx.read_text(encoding="utf-8"))
            for p in root.rglob("*.md"):
                if p.name in ("index.md", "log.md") or any(x.startswith(".") for x in p.relative_to(root).parts):
                    continue
                fm, body = split_frontmatter(p.read_text(encoding="utf-8"))
                if not fm.get("type"):
                    continue
                cid = fm.get("x-idmc-id") or p.stem
                self.concepts[cid] = {"fm": fm, "body": body, "path": p, "root": root}
        self._load_legacy_local()
        if VERIF.is_file():
            for ln in VERIF.read_text(encoding="utf-8").splitlines():
                try:
                    e = json.loads(ln)
                except json.JSONDecodeError:
                    continue
                c = self.concepts.get(e.get("id"))
                if c and e.get("by") and e.get("at"):
                    v = as_list(c["fm"].get("verified"))
                    v.append({"by": e["by"], "at": e["at"]})
                    c["fm"]["verified"] = v
                    if e.get("evidence"):
                        c.setdefault("local_evidence", []).append(e)
                    sa = parse_ts(e["at"]) + dt.timedelta(days=STALE_DAYS)
                    old = parse_ts(c["fm"].get("stale_after"))
                    if old is None or sa > old:
                        c["fm"]["stale_after"] = iso(sa)

    def _load_legacy_local(self):
        """Lessons saved as JSON lines in ~/.idmc_toolkit/lessons-local.jsonl (before v2.8) load as OKF concepts."""
        if not LEGACY_LOCAL.is_file():
            return
        for ln in LEGACY_LOCAL.read_text(encoding="utf-8").splitlines():
            try:
                L = json.loads(ln)
            except json.JSONDecodeError:
                continue
            cid = L.get("id")
            if not cid or not L.get("title") or cid in self.concepts:
                continue
            text = (L.get("text") or "").strip()
            fm = {"type": "IDMC Lesson", "title": L["title"], "description": re.split(r"(?<=[.!?])\s", text)[0] if text else "",
                  "tags": [t for t in (L.get("domain"), (L.get("kind") or "").lower(), "local") if t], "x-idmc-id": cid,
                  "status": {"superseded": "deprecated", "disputed": "draft"}.get(L.get("status") or "", "stable"),
                  "generated": {"by": "idmc-mp/agent", "at": L.get("date") or ""}}
            body = f"# {L['title']}\n\n{text}\n" + (f"\n# Evidence\n\n{L['evidence']}\n" if L.get("evidence") else "")
            self.concepts[cid] = {"fm": fm, "body": body, "path": LEGACY_LOCAL, "root": LEGACY_LOCAL.parent}

    def get(self, cid: str) -> dict | None:
        return self.concepts.get(cid)

    def card(self, cid: str) -> dict | None:
        c = self.get(cid)
        if not c:
            return None
        fm = c["fm"]
        return {
            "id": cid, "title": fm.get("title"), "description": fm.get("description"), "type": fm.get("type"),
            "tags": fm.get("tags", []), "status": fm.get("status", "stable"),
            "superseded_by": fm.get("superseded_by"), "trust": trust_tier(fm), "freshness": freshness(fm),
            "stale_after": fm.get("stale_after"), "verified": as_list(fm.get("verified")),
            "last_verified": last_verified(fm), "generated": fm.get("generated"), "sources": fm.get("sources", []),
            "links": sorted(set(LESSON_RE.findall(c["body"])) - {cid}),
            "path": str(c["path"].relative_to(c["root"])).replace("\\", "/"),
            "body": c["body"], "local_evidence": c.get("local_evidence", []),
        }

    def search(self, q: str, limit: int = 10, current_only: bool = True, domains: list[str] | None = None) -> list[dict]:
        words = [w for w in re.split(r"\W+", q.lower()) if len(w) > 1]
        exact = set(LESSON_RE.findall(q))
        scored = []
        for cid, c in self.concepts.items():
            fm = c["fm"]
            if current_only and fm.get("status", "stable") != "stable" and cid not in exact:
                continue
            if domains and cid not in exact and not set(domains) & set(fm.get("tags", [])):
                continue
            title = (fm.get("title") or "").lower()
            if fm.get("type", "IDMC Lesson") == "IDMC Lesson":
                text = c["body"]
            else:   # a long guide would outscore every short lesson on word counts: match its headings and summary
                text = (fm.get("description") or "") + " " + " ".join(re.findall(r"^#+ (.+)$", c["body"], re.M))
            hay = title + " " + " ".join(fm.get("tags", [])).lower() + " " + text.lower()
            s = 100 if cid in exact else 0
            for w in words:
                if w in title:
                    s += 5
                s += min(hay.count(w), 5)
            if q.lower() in hay:
                s += 15
            if s:
                scored.append((s, cid))
        scored.sort(key=lambda x: -x[0])
        return [{k: v for k, v in self.card(cid).items() if k != "body"} | {"score": s} for s, cid in scored[:limit]]

    def stats(self) -> dict:
        tiers, fresh, status = {}, {}, {}
        for cid in self.concepts:
            fm = self.concepts[cid]["fm"]
            tiers[trust_tier(fm)] = tiers.get(trust_tier(fm), 0) + 1
            fresh[freshness(fm)] = fresh.get(freshness(fm), 0) + 1
            st = fm.get("status", "stable")
            status[st] = status.get(st, 0) + 1
        return {"concepts": len(self.concepts), "trust": tiers, "freshness": fresh, "status": status,
                "okf_version": self.meta.get("okf_version"), "roots": [str(r) for r in self.roots]}


def add_verification(cid: str, by: str, evidence: str = "", at: str | None = None) -> dict:
    LOCAL.mkdir(parents=True, exist_ok=True)
    e = {"id": cid, "by": by, "at": at or iso(), "evidence": evidence}
    with VERIF.open("a", encoding="utf-8") as f:
        f.write(json.dumps(e) + "\n")
    return e
