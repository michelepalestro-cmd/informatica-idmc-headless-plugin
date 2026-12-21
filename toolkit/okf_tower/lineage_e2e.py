"""End-to-end lineage: which catalog assets sit on a full pipeline (source -> IDMC -> target [-> report]).

The catalog returns one hop per asset, so this crawls every dataset-level asset once (background thread,
cached to disk for a day) and walks the resulting graph.  Read-only.
"""
import json, os, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import catalog_view as CV

CACHE = Path(os.path.expanduser("~/.idmc_toolkit/tower/lineage_e2e.json"))
MAX_AGE_S = 24 * 3600
IDMC = {"Mappings", "Mapping tasks"}
REPORT = {"Tableau workbooks", "Tableau dashboards", "Tableau sheets", "Tableau data sources"}
DATA = {"Tables", "Views", "External tables", "Salesforce objects", "Files"}
CRAWL = DATA | IDMC | REPORT

_st = {"state": "idle", "data": None, "error": None, "done": 0, "total": 0}
_lock = threading.Lock()


def _stage(kind):
    return "idmc" if kind in IDMC else "report" if kind in REPORT else "data"


def _crawl():
    items = [i for i in CV._idx["items"] if i["kind"] in CRAWL and i["id"]]
    _st.update(total=len(items), done=0)
    nodes = {i["loc"]: {"id": i["id"], "name": i["name"], "kind": i["kind"], "path": i["path"],
                        "source": CV._src(i["loc"])} for i in items if i["loc"]}
    edges = set()

    failed = []

    def one(i):
        for wait in (0, 2, 5, 10):                     # the catalog throttles bursts; retry, never drop silently
            time.sleep(wait)
            a = CV.asset(i["id"])
            if "error" not in a:
                break
        _st["done"] += 1
        if "error" in a:
            failed.append(i["name"])
            return
        for u in a.get("upstream") or []:
            if u.get("loc") and u.get("distance") == 1:
                edges.add((u["loc"], i["loc"]))
                nodes.setdefault(u["loc"], {"id": u.get("id"), "name": u["name"], "kind": u["kind"],
                                            "path": u.get("path"), "source": u.get("source")})
        for d in a.get("downstream") or []:
            if d.get("loc") and d.get("distance") == 1:
                edges.add((i["loc"], d["loc"]))
                nodes.setdefault(d["loc"], {"id": d.get("id"), "name": d["name"], "kind": d["kind"],
                                            "path": d.get("path"), "source": d.get("source")})

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, items))
    retry = [i for i in items if i["name"] in set(failed)]
    failed.clear()
    _st["total"] += len(retry)
    for i in retry:                                    # second, one-at-a-time pass for the throttled ones
        time.sleep(1)
        one(i)
    _st["failed"] = failed
    return nodes, [e for e in edges if e[0] != e[1]]


def _graph(edges):
    out_, in_ = {}, {}
    for a, b in edges:
        out_.setdefault(a, set()).add(b)
        in_.setdefault(b, set()).add(a)
    return out_, in_


def _reach(start, nxt):
    seen, todo = set(), [start]
    while todo:
        for m in nxt.get(todo.pop(), ()):
            if m not in seen and m != start:
                seen.add(m)
                todo.append(m)
    return seen


def _analyse(nodes, edges):
    out_, in_ = _graph(edges)
    allx = set(out_) | set(in_)
    anc = {x: _reach(x, in_) for x in allx}
    desc = {x: _reach(x, out_) for x in allx}
    stg = lambda x: _stage(nodes.get(x, {}).get("kind"))
    roots = {x for x in allx if not in_.get(x) and stg(x) == "data"}
    # an end = a report (Tableau assets link to each other both ways, so they never look terminal), or data
    # nothing reads from
    sinks = {x for x in allx if stg(x) == "report" or (not out_.get(x) and stg(x) == "data")}
    good = {}                                          # IDMC step -> (roots before it, sinks after it)
    for m in allx:
        if stg(m) == "idmc":
            r, k = anc[m] & roots, desc[m] & sinks
            if r and k:
                good[m] = (r, k)
    rows = []
    for x in allx:
        if stg(x) == "idmc" and x not in good:
            continue
        ms = [m for m in (anc[x] | desc[x] | {x}) if m in good]
        if not ms:
            continue
        r = set().union(*(good[m][0] for m in ms)) & (anc[x] | {x})
        k = set().union(*(good[m][1] for m in ms)) & (desc[x] | {x})
        if not r or not k:
            continue
        rep = any(stg(z) == "report" for z in k)
        if rep:
            k = {z for z in k if stg(z) == "report"}
        rows.append({"loc": x, "level": "report" if rep else "target", "starts": sorted(r), "ends": sorted(k),
                     "idmc": sorted(m for m in ms if m in anc[x] or m in desc[x] or m == x),
                     "hops": len(anc[x]) + len(desc[x])})
    return rows


def chain(loc):
    """The full lineage of one asset, laid out in columns from its sources to its ends."""
    d = _st["data"]
    if not d:
        return {"error": "the end-to-end scan is not ready yet"}
    out_, in_ = _graph(d["edge_list"])
    keep = _reach(loc, in_) | _reach(loc, out_) | {loc}
    E = [(a, b) for a, b in d["edge_list"] if a in keep and b in keep]
    o2, i2 = _graph(E)
    depth, todo = {}, [x for x in keep if not i2.get(x)] or [loc]
    for x in todo:
        depth[x] = 0
    while todo:                                        # shortest distance from a root; safe with loops
        nxt = []
        for x in todo:
            for m in o2.get(x, ()):
                if m not in depth:
                    depth[m] = depth[x] + 1
                    nxt.append(m)
        todo = nxt
    n = d["nodes"]
    sheets = loc not in n or n[loc].get("kind") != "Tableau sheets"
    keep = {x for x in keep if not (sheets and (n.get(x) or {}).get("kind") == "Tableau sheets")}
    return {"focus": loc, "edges": [e for e in E if e[0] in keep and e[1] in keep],
            "nodes": [dict(n.get(x, {"name": x}), loc=x, stage=_stage(n.get(x, {}).get("kind")), col=depth.get(x, 0))
                      for x in keep]}


def _build():
    if CV._idx["state"] != "ready":
        CV.summary()
        CV._index_job()
    nodes, edges = _crawl()
    return {"nodes": nodes, "edge_list": edges, "assets": _analyse(nodes, edges), "edges": len(edges), "failed": _st.get("failed", []),
            "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def _job():
    try:
        d = _build()
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(d), encoding="utf-8")
        _st.update(state="ready", data=d, error=None)
    except BaseException as e:  # noqa: BLE001 - shown on the page
        _st.update(state="error", error=f"{type(e).__name__}: {e}")


def _top_ends(ends, n):
    """Name a report by its workbook (else dashboard, else data source) instead of every sheet."""
    for k in ("Tableau workbooks", "Tableau dashboards", "Tableau data sources"):
        hit = [x for x in ends if (n.get(x) or {}).get("kind") == k]
        if hit:
            return hit
    return ends


def get(force=False):
    with _lock:
        if _st["data"] is None and not force and CACHE.exists() and time.time() - CACHE.stat().st_mtime < MAX_AGE_S:
            try:
                _st.update(state="ready", data=json.loads(CACHE.read_text(encoding="utf-8")))
            except ValueError:
                pass
        if (force or _st["data"] is None) and _st["state"] != "building":
            _st.update(state="building", error=None)
            threading.Thread(target=_job, daemon=True).start()
    d = _st["data"]
    if not d:
        return {"state": _st["state"], "error": _st["error"], "done": _st["done"], "total": _st["total"]}
    n = d["nodes"]
    nm = lambda x: (n.get(x) or {}).get("name") or x
    rows = [dict(n.get(r["loc"], {}), loc=r["loc"], level=r["level"], hops=r["hops"],
                 stage=_stage((n.get(r["loc"]) or {}).get("kind")),
                 starts=[nm(x) for x in r["starts"]], ends=[nm(x) for x in _top_ends(r["ends"], n)], idmc=[nm(x) for x in r["idmc"]],
                 systems=sorted({(n.get(x) or {}).get("source") or "" for x in r["starts"] + r["ends"]} - {""}))
            for r in d["assets"]]
    rows.sort(key=lambda r: (r["level"] != "report", -r["hops"], (r.get("name") or "").lower()))
    return {"state": _st["state"], "error": _st["error"], "done": _st["done"], "total": _st["total"],
            "read_at": d["read_at"], "edges": d["edges"], "failed": d.get("failed", []), "crawled": len(n), "assets": rows}
