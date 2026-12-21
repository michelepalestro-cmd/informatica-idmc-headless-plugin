"""catalog_view: read-only CDGC (catalog, glossary, lineage, data quality) for the Control Tower.

Standard library only. Search POSTs and asset GETs only; nothing is written to the catalog.
  summary()        asset counts by kind, catalog sources + last scan, glossary domains/terms, DQ scores (cached 5 min)
  index()          name/type/location of the main asset kinds, built once in the background, for search + links
  asset(identity)  one asset: details, lineage hops in and out, linked business terms, DQ score
  resolve(loc)     catalog location -> identity (lineage hops name locations, not ids)
Lineage over REST: L-CDGC-156 / L-CDGC-181 (asset read, lineage + neighborhood segments).
"""
from __future__ import annotations

import collections
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))

SUMMARY_S = 300
TERM = "com.infa.ccgf.models.governance.BusinessTerm"
DOMAIN = "com.infa.ccgf.models.governance.Domain"
DQ = "com.infa.ccgf.models.governance.DQResult"
# kinds people look for, in the order the Catalog page shows them (label, group)
KINDS = {
    "core.Resource": ("Catalog sources", "Sources"),
    "com.infa.odin.models.relational.Table": ("Tables", "Data"),
    "com.infa.odin.models.relational.View": ("Views", "Data"),
    "com.infa.odin.models.relational.ExternalTable": ("External tables", "Data"),
    "com.infa.odin.models.Salesforce.Object": ("Salesforce objects", "Data"),
    "com.infa.odin.models.file.flat.FlatFile": ("Files", "Data"),
    "com.infa.odin.models.relational.Column": ("Columns", "Fields"),
    "com.infa.odin.models.relational.ViewColumn": ("View columns", "Fields"),
    "com.infa.odin.models.Salesforce.Field": ("Salesforce fields", "Fields"),
    "com.infa.odin.models.IICS.V3.Mapping": ("Mappings", "Pipelines"),
    "com.infa.odin.models.IICS.V3.MappingTaskInstance": ("Mapping tasks", "Pipelines"),
    "com.infa.odin.models.Tableau.Workbook": ("Tableau workbooks", "Reports"),
    "com.infa.odin.models.Tableau.Dashboard": ("Tableau dashboards", "Reports"),
    "com.infa.odin.models.Tableau.Worksheet": ("Tableau sheets", "Reports"),
    "com.infa.odin.models.Tableau.DataSource": ("Tableau data sources", "Reports"),
    DOMAIN: ("Glossary domains", "Governance"),
    TERM: ("Business terms", "Governance"),
    DQ: ("Data quality scores", "Governance"),
    "core.Classification": ("Classifications", "Governance"),
}
INDEXED = [k for k in KINDS if k not in ("core.Classification",)]

_lock = threading.Lock()
_ses = None
_sum = {"t": 0.0, "data": None}
_idx = {"state": "idle", "items": [], "by_loc": {}, "by_id": {}, "error": None, "t": 0.0}
_dead = None


def _session():
    global _ses
    if _ses is None:
        import idmc_session as S
        _ses = S.Session()
    return _ses


def _C():
    import idmc_cdgc as C
    return C


def _search(cls, size=200, all_pages=True, extra=None):
    must = [{"term": {"core.classType": cls}}] + (extra or [])
    rows, total = _C().search(_session(), {"query": {"bool": {"must": must}}}, size=size, all_pages=all_pages)
    return rows, total


def _short(t):
    return KINDS.get(t, (str(t or "").split(".")[-1], ""))[0]


def _ms(v):
    try:
        v = int(float(v))
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(v / 1000)) if v > 10 ** 11 else None
    except (TypeError, ValueError):
        return None


def _path(loc):
    """'<uuid>://<uuid>/A/B/C' -> 'A/B/C' (readable)."""
    s = str(loc or "")
    if "://" in s:
        s = s.split("://", 1)[1]
        s = s.split("/", 1)[1] if "/" in s else ""
    return s


def _parent(loc):
    s = str(loc or "")
    return s.rsplit("/", 1)[0] if s.count("/") > 2 else ""


def _src(loc):
    pre = str(loc or "").split("://", 1)[0]
    for s in (_sum["data"] or {}).get("sources") or []:
        if str(s.get("loc") or "").split("://", 1)[0] == pre:
            return s["name"]
    return ""


def _counts():
    S, C = _session(), _C()
    body = {"query": {"match_all": {}}, "aggs": {"c": {"terms": {"field": "core.classType", "size": 200}}}, "size": 0}
    r = S.call("d360", "POST", "/data360/search/api/v1/search?knowledgeQuery=*&segments=all", body=body, headers=C.ES)
    b = ((r.json({}) or {}).get("aggregations") or {}).get("c", {}).get("buckets", []) if r.ok else []
    return {x.get("key"): x.get("docCount", x.get("doc_count", 0)) for x in b}


def _guard(fn):
    global _dead
    if _dead:
        return {"error": _dead}
    try:
        return fn()
    except SystemExit:
        _dead = "IDMC login failed; not retrying (lockout guard). Fix the login file, then restart the tower."
    except Exception as e:  # noqa: BLE001
        if type(e).__name__ == "LoginError":
            _dead = f"IDMC login problem: {e}. Not retrying (lockout guard)."
        else:
            return {"error": f"{type(e).__name__}: {e}"}
    return {"error": _dead}


def _build_summary():
    c = _counts()
    kinds = [{"cls": k, "label": v[0], "group": v[1], "count": c.get(k, 0)} for k, v in KINDS.items()]
    srcs = []
    for x in _search("core.Resource")[0]:
        if x.get("core.resourceType") == "Reference Catalog Source":   # auto-made lineage stubs, not real sources
            continue
        srcs.append({"name": x.get("core.name"), "type": x.get("core.resourceType"),
                     "scanned": x.get("core.lastScannedOn") or _ms(x.get("core.lastFullScanOn")),
                     "by": x.get("core.lastScannedBy"), "desc": (x.get("core.description") or "")[:240],
                     "id": x.get("core.identity"), "loc": x.get("core.location")})
    srcs.sort(key=lambda s: s.get("scanned") or "", reverse=True)
    doms = {x.get("core.location"): {"name": x.get("core.name"), "id": x.get("core.identity"),
                                     "desc": (x.get("core.description") or "")[:300], "terms": 0}
            for x in _search(DOMAIN)[0]}
    terms = []
    for x in _search(TERM)[0]:
        d = doms.get(x.get("__meta.parentLocation") or _parent(x.get("core.location")))
        if d:
            d["terms"] += 1
        terms.append({"name": x.get("core.name"), "id": x.get("core.identity"), "ext": x.get("core.externalId"),
                      "desc": x.get("core.description") or "", "domain": d["name"] if d else "",
                      "status": x.get("core.assetLifecycle"), "cde": bool(x.get("com.infa.ccgf.models.governance.isCDE")),
                      "modified": _ms(x.get("core.modifiedOn"))})
    terms.sort(key=lambda t: (t["domain"], (t["name"] or "").lower()))
    dq = []
    for x in _search(DQ)[0]:
        loc = x.get("core.location") or ""
        asset_loc = _parent(loc)
        b = (x.get("com.infa.ccgf.models.governance.ScoreAggregationBuckets") or [{}])[0]
        dq.append({"id": x.get("core.identity"), "rule": x.get("com.infa.ccgf.models.governance.RuleType") or "",
                   "score": x.get("core.score"), "old": x.get("com.infa.ccgf.models.governance.oldScore"),
                   "result": b.get("com.infa.ccgf.models.governance.thresholdResult") or "",
                   "rules": x.get("com.infa.ccgf.models.governance.ruleCount"), "asset_loc": asset_loc,
                   "asset": _path(asset_loc), "modified": _ms(x.get("core.modifiedOn"))})
    dq.sort(key=lambda d: (d["score"] if d["score"] is not None else 999))
    for k in kinds:
        if k["cls"] == "core.Resource":
            k["count"] = len(srcs)
    return {"kinds": kinds, "sources": srcs, "domains": sorted(doms.values(), key=lambda d: d["name"] or ""),
            "terms": terms, "dq": dq, "total_assets": sum(c.values()),
            "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def summary(force=False):
    with _lock:
        if not force and _sum["data"] and time.time() - _sum["t"] < SUMMARY_S:
            d = _sum["data"]
        else:
            d = _guard(_build_summary)
            if "error" in d:
                return d
            _sum.update(t=time.time(), data=d)
            _start_index()
    for x in d["dq"]:                                   # link DQ rows to their asset once the index is ready
        x["asset_id"] = (_idx["by_loc"].get(x["asset_loc"]) or {}).get("id")
    return dict(d, index={"state": _idx["state"], "count": len(_idx["items"])})


def _index_job():
    try:
        items = []
        for cls in INDEXED:
            for x in _search(cls)[0]:
                items.append({"id": x.get("core.identity"), "name": x.get("core.name"), "cls": cls,
                              "kind": _short(cls), "loc": x.get("core.location"), "path": _path(x.get("core.location"))})
        _idx.update(items=items, by_loc={i["loc"]: i for i in items if i["loc"]},
                    by_id={i["id"]: i for i in items}, state="ready", t=time.time(), error=None)
    except BaseException as e:  # noqa: BLE001 - shown on the page
        _idx.update(state="error", error=f"{type(e).__name__}: {e}")


def _start_index():
    if _idx["state"] == "building" or (_idx["state"] == "ready" and time.time() - _idx["t"] < 3600):
        return
    _idx["state"] = "building"
    threading.Thread(target=_index_job, daemon=True).start()


def search(q, kind=None, n=60):
    if _idx["state"] != "ready":
        _start_index() if _sum["data"] else None
        return {"state": _idx["state"], "error": _idx["error"], "items": []}
    words = [w for w in (q or "").lower().split() if w]
    out = []
    for i in _idx["items"]:
        if kind and i["kind"] != kind:
            continue
        hay = f"{i['name']} {i['path']}".lower()
        if all(w in hay for w in words):
            out.append(i)
    nm = (q or "").lower()
    out.sort(key=lambda i: (0 if (i["name"] or "").lower() == nm else 1 if (i["name"] or "").lower().startswith(nm) else 2,
                            len(i["path"] or "")))
    return {"state": "ready", "total": len(out), "items": [dict(i, source=_src(i["loc"])) for i in out[:n]]}


def resolve(loc):
    i = _idx["by_loc"].get(loc)
    if i:
        return {"id": i["id"]}

    def f():
        rows, _ = _C().search(_session(), {"query": {"bool": {"must": [{"term": {"core.location": loc}}]}}}, size=1)
        return {"id": rows[0].get("core.identity")} if rows else {"error": "not in the catalog"}
    return _guard(f)


def asset(identity):
    if not identity:
        return {"error": "no asset id given"}
    def f():
        r = _session().get("d360", f"/data360/search/v1/assets/{identity}?scheme=internal&segments=all")
        a = r.json({}) if r.ok else None
        if not a:
            return {"error": f"asset read HTTP {r.status}"}
        sa = a.get("selfAttributes") or {}
        sy = a.get("systemAttributes") or {}
        su = a.get("summary") or {}
        cls = sy.get("core.classType") or su.get("core.classType") or ""
        loc = sy.get("core.location") or su.get("core.location") or ""
        hops = {"inbound": [], "outbound": []}
        for d in a.get("lineage") or []:
            for h in d.get("hops") or []:
                for it in h.get("items") or []:
                    far = "from" if d.get("direction") == "inbound" else "to"
                    floc = it.get(far + "Location")
                    hops.setdefault(d.get("direction"), []).append({
                        "name": it.get(far), "kind": _short(it.get(far + "Type")), "loc": floc, "path": _path(floc),
                        "distance": h.get("distance"), "source": _src(floc),
                        "id": (_idx["by_loc"].get(floc) or {}).get("id")})
        terms, related = [], collections.defaultdict(list)
        for n in a.get("neighborhood") or []:
            t = n.get("type") or ""
            for nb in n.get("neighbors") or []:
                det = nb.get("details") or ""
                nid = det.split("/assets/", 1)[1].split("?", 1)[0] if "/assets/" in det else None
                row = {"name": nb.get("neighbor"), "id": nid, "kind": _short(t)}
                (terms if t == TERM else related[_short(t)]).append(row)
        dq = [d for d in ((_sum["data"] or {}).get("dq") or []) if d["asset_loc"] == loc]
        return {"id": identity, "name": sy.get("core.name") or su.get("core.name") or sa.get("core.name"),
                "kind": _short(cls), "cls": cls, "path": _path(loc), "loc": loc,
                "desc": sa.get("core.description") or su.get("core.description") or "",
                "source": sy.get("core.resourceName") or _src(loc), "modified": _ms(sy.get("core.modifiedOn")),
                "upstream": hops.get("inbound", []), "downstream": hops.get("outbound", []),
                "terms": terms, "related": dict(related), "dq": dq,
                "parent": (_idx["by_loc"].get(_parent(loc)) or {}).get("id")}
    return _guard(f)


def term_assets(identity):
    if not identity:
        return {"error": "no term id given"}
    """Assets a business term is linked to (its neighborhood minus the domain)."""
    d = asset(identity)
    if "error" in d:
        return d
    rel = [r for k, rows in d["related"].items() if k != "Glossary domains" for r in rows]
    return {"id": identity, "assets": rel, "domain": [r["name"] for r in d["related"].get("Glossary domains", [])]}
