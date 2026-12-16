"""org_view: a read-only snapshot of the signed-in user's IDMC org for the Control Tower /org page.

Standard library only. GET calls only, one cached session (no retry on a login failure, to avoid a lockout),
results cached for CACHE_S seconds so a page refresh never hammers the org.
"""
from __future__ import annotations

import collections
import sys
import threading
import time
import urllib.parse
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "lib"
CACHE_S = 60
ASSET_TYPES = {"DTEMPLATE": "Mappings", "MTT": "Mapping tasks", "WORKFLOW": "Taskflows", "TASKFLOW": "Taskflows",
               "RULE_SPECIFICATION": "DQ rules", "PROCESS": "CAI processes"}
RUN_STATE = {1: "ok", 2: "warn", 3: "fail"}

_lock = threading.Lock()
_ses = None
_cache: dict = {"t": 0.0, "data": None}
_dead: str | None = None          # login failed once: stop calling IDMC until the tower restarts


def _session():
    global _ses
    if _ses is None:
        sys.path.insert(0, str(LIB))
        import idmc_session as S
        _ses = S.Session()
    return _ses


def _json(ses, plane, path, default):
    r = ses.get(plane, path)
    return r.json(default) if r.ok else default


def _objects(ses, typ, cap=1000):
    out, skip = [], 0
    q = urllib.parse.quote(f"type=='{typ}'")
    while skip < cap:
        page = (_json(ses, "v3", f"/public/core/v3/objects?q={q}&limit=200&skip={skip}", {}) or {}).get("objects", [])
        out += page
        if len(page) < 200:
            break
        skip += 200
    return out


def snapshot(ses) -> dict:
    w = ses.whoami(with_v3=False)
    org = {"name": w.get("orgName"), "user": w.get("user"), "pod": w.get("login_host"),
           "orgIdV2": w.get("orgIdV2"), "orgIdV3": w.get("orgIdV3")}

    agents = []
    for a in _json(ses, "v2", "/api/v2/agent", []) or []:
        agents.append({"name": a.get("name"), "active": a.get("active"), "ready": a.get("readyToRun"),
                       "platform": a.get("platform"), "version": a.get("agentVersion"),
                       "since": a.get("lastStatusChange")})
    res = [{"name": r.get("name"), "shared": r.get("isShared"), "agents": len(r.get("agents") or [])}
           for r in _json(ses, "v2", "/api/v2/runtimeEnvironment", []) or []]

    conns = collections.Counter()
    conn_rows = []
    for c in _json(ses, "v2", "/api/v2/connection", []) or []:
        kind = c.get("instanceDisplayName") or c.get("instanceName") or c.get("type")
        conns[kind] += 1
        conn_rows.append({"name": c.get("name"), "type": kind, "updated": c.get("updateTime")})

    projects = {p.get("path"): {"name": p.get("path"), "updated": p.get("updateTime")}
                for p in _objects(ses, "PROJECT")}
    totals = {}
    for typ, label in ASSET_TYPES.items():
        objs = _objects(ses, typ)
        totals[label] = totals.get(label, 0) + len(objs)
        for o in objs:
            proj = (o.get("path") or "").split("/")[0]
            row = projects.setdefault(proj, {"name": proj, "updated": None})
            row[label] = row.get(label, 0) + 1
            if (o.get("updateTime") or "") > (row.get("updated") or ""):
                row["updated"] = o.get("updateTime")
    proj_rows = sorted(projects.values(), key=lambda r: r.get("updated") or "", reverse=True)

    runs = []
    for x in _json(ses, "v2", "/api/v2/activity/activityLog?rowLimit=40", []) or []:
        runs.append({"name": x.get("objectName"), "type": x.get("type"),
                     "status": RUN_STATE.get(x.get("state"), "run"), "start": x.get("startTime"),
                     "end": x.get("endTime"), "ok_rows": x.get("successTargetRows"),
                     "failed_rows": x.get("failedTargetRows"), "error": (x.get("errorMsg") or "")[:300]})
    st = collections.Counter(r["status"] for r in runs)

    return {"org": org, "agents": agents, "runtimes": res, "connections": conn_rows,
            "connection_types": conns.most_common(), "projects": proj_rows, "asset_totals": totals,
            "runs": runs, "run_counts": dict(st), "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def get(force: bool = False) -> dict:
    global _dead
    with _lock:
        if _dead:
            return {"error": _dead}
        if not force and _cache["data"] and time.time() - _cache["t"] < CACHE_S:
            return _cache["data"]
        try:
            data = snapshot(_session())
        except SystemExit:
            _dead = "IDMC login failed; not retrying (lockout guard). Fix the login file, then restart the tower."
            return {"error": _dead}
        except Exception as e:      # noqa: BLE001 - shown on the page, never retried in a loop
            if type(e).__name__ == "LoginError":
                _dead = f"IDMC login problem: {e}. Not retrying (lockout guard)."
                return {"error": _dead}
            return {"error": f"{type(e).__name__}: {e}"}
        _cache.update(t=time.time(), data=data)
        return data
