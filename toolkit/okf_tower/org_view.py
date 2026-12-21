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
RUNNABLE = {"Mapping tasks", "Taskflows", "CAI processes"}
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

    agents, names = [], {}
    for a in _json(ses, "v2", "/api/v2/agent", []) or []:
        names[a.get("id")] = a.get("name")
        agents.append({"name": a.get("name"), "active": a.get("active"), "ready": a.get("readyToRun"),
                       "platform": a.get("platform"), "version": a.get("agentVersion"),
                       "since": a.get("lastStatusChange")})
    res = []
    for r in _json(ses, "v2", "/api/v2/runtimeEnvironment", []) or []:
        names[r.get("id")] = r.get("name")
        res.append({"name": r.get("name"), "shared": r.get("isShared"), "agents": len(r.get("agents") or [])})

    conns = collections.Counter()
    conn_rows = []
    for c in _json(ses, "v2", "/api/v2/connection", []) or []:
        kind = c.get("instanceDisplayName") or c.get("instanceName") or c.get("type")
        conns[kind] += 1
        conn_rows.append({"name": c.get("name"), "type": kind, "updated": c.get("updateTime")})

    projects = {p.get("path"): {"name": p.get("path"), "updated": p.get("updateTime")}
                for p in _objects(ses, "PROJECT")}
    totals = {}
    assets = []
    for typ, label in ASSET_TYPES.items():
        objs = _objects(ses, typ)
        if label in RUNNABLE:
            for o in objs:
                parts = (o.get("path") or "").split("/")
                assets.append({"project": parts[0], "folder": "/".join(parts[1:-1]), "name": parts[-1],
                               "kind": label[:-2] if label.endswith("sses") else label[:-1] if label.endswith("s") else label, "updated": o.get("updateTime")})
        totals[label] = totals.get(label, 0) + len(objs)
        for o in objs:
            proj = (o.get("path") or "").split("/")[0]
            row = projects.setdefault(proj, {"name": proj, "updated": None})
            row[label] = row.get(label, 0) + 1
            if (o.get("updateTime") or "") > (row.get("updated") or ""):
                row["updated"] = o.get("updateTime")
    proj_rows = sorted(projects.values(), key=lambda r: r.get("updated") or "", reverse=True)

    runs = []
    for x in _json(ses, "v2", "/api/v2/activity/activityLog?rowLimit=200", []) or []:
        runs.append({"name": x.get("objectName"), "type": x.get("type"),
                     "status": RUN_STATE.get(x.get("state"), "run"), "start": x.get("startTimeUtc") or x.get("startTime"),
                     "end": x.get("endTimeUtc") or x.get("endTime"), "ok_rows": x.get("successTargetRows"),
                     "failed_rows": x.get("failedTargetRows"), "error": (x.get("errorMsg") or "")[:300],
                     "steps": [{"name": e.get("objectName"), "status": RUN_STATE.get(e.get("state"), "run"),
                                "rows": e.get("successTargetRows"), "failed_rows": e.get("failedTargetRows")}
                               for e in (x.get("entries") or []) if e.get("objectName")]})
    st = collections.Counter(r["status"] for r in runs)
    by = collections.defaultdict(list)
    for r in runs:
        by[r["name"]].append(r)
    for a in assets:
        rr = by.get(a["name"], [])
        a["runs"] = len(rr)
        a["failed"] = sum(1 for r in rr if r["status"] == "fail")
        if rr:
            a.update(last=rr[0]["start"], status=rr[0]["status"], rows=rr[0]["ok_rows"])
    assets.sort(key=lambda a: (a["project"].lower(), a["folder"].lower(), -(a["runs"]), a["name"].lower()))
    per_day = collections.Counter((r["start"] or "")[:10] for r in runs)

    return {"org": org, "agents": agents, "runtimes": res, "connections": conn_rows,
            "connection_types": conns.most_common(), "projects": proj_rows, "asset_totals": totals,
            "pipelines": assets, "runs": runs, "run_counts": dict(st), "runs_per_day": sorted(per_day.items()),
            "running": running(ses, names), "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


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


def get_all(force: bool = False) -> dict:
    d = dict(get(force))
    if "error" not in d:
        d["ipu"] = metering(force)
    return d


# ---------- IPU metering (background: the export job takes ~3 min) ----------
import csv, datetime as _dt, io, json, os, zipfile
METER_FILE = Path(os.path.expanduser("~/.idmc_toolkit/ct_metering.json"))
METER_EVERY_S = 6 * 3600
_meter = {"state": "idle", "data": None, "error": None}


def _meter_rows(ses, start, end):
    sys.path.insert(0, str(LIB))
    import idmc_metering as M
    base = M.BASE
    r = ses.call("v3", "POST", f"{base}/ExportMeteringData",
                 body={"jobType": "SUMMARY", "startDate": start + "T00:00:00Z", "endDate": end + "T00:00:00Z"})
    jid = (r.json({}) or {}).get("jobId") if r.ok else None
    if not jid:
        raise RuntimeError(f"metering export start HTTP {r.status}")
    t0 = time.time()
    while time.time() - t0 < 900:
        time.sleep(20)
        rr, j, state, path = M.job_status(ses, jid)
        if state.upper() in ("SUCCESS", "PARTIAL_SUCCESS"):
            d = ses.get("v3", f"{path}/download", headers={"Accept": "*/*"}, timeout=600)
            z = zipfile.ZipFile(io.BytesIO(d.raw))
            rows = []
            for n in z.namelist():
                rows += list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig", "replace"))))
            return rows
        if state.upper() in ("FAILED", "ERROR", "CANCELLED"):
            raise RuntimeError(f"metering export ended {state}")
    raise RuntimeError("metering export still running after 15 min")


def _meter_summary(rows):
    today = _dt.date.today()
    daily, meters, mtd = collections.Counter(), collections.Counter(), 0.0
    for r in rows:
        try:
            v = float(r.get("IPU") or 0)
        except ValueError:
            continue
        d = (r.get("Date") or "")[:10]
        daily[d] += v
        meters[r.get("MeterName") or "?"] += v
        if d[:7] == today.strftime("%Y-%m"):
            mtd += v
    days = [(today - _dt.timedelta(days=i)).isoformat() for i in range(29, -1, -1)]
    series = [[d, round(daily.get(d, 0.0), 3)] for d in days]
    last14 = sum(v for _, v in series[-14:]) / 14
    nxt = (today.replace(day=28) + _dt.timedelta(days=4)).replace(day=1)
    left = (nxt - today).days - 1
    return {"last30": round(sum(v for _, v in series), 2), "mtd": round(mtd, 2), "per_day": round(last14, 3),
            "forecast_month": round(mtd + last14 * left, 2), "forecast_30d": round(last14 * 30, 2),
            "month": today.strftime("%B %Y"), "days_left": left,
            "meters": [[m, round(v, 2)] for m, v in meters.most_common() if v >= 0.005],
            "daily": series, "rows": len(rows), "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def _meter_job():
    try:
        import idmc_session as S
        today = _dt.date.today()
        rows = _meter_rows(S.Session(), (today - _dt.timedelta(days=30)).isoformat(),
                           (today + _dt.timedelta(days=1)).isoformat())
        data = _meter_summary(rows)
        METER_FILE.parent.mkdir(parents=True, exist_ok=True)
        METER_FILE.write_text(json.dumps(data), encoding="utf-8")
        _meter.update(state="idle", data=data, error=None)
    except Exception as e:      # noqa: BLE001 - shown on the page
        _meter.update(state="idle", error=f"{type(e).__name__}: {e}")


def metering(force=False):
    if _meter["data"] is None and METER_FILE.exists():
        try:
            _meter["data"] = json.loads(METER_FILE.read_text(encoding="utf-8"))
        except ValueError:
            pass
    d = _meter["data"]
    stale = not d or time.time() - METER_FILE.stat().st_mtime > METER_EVERY_S
    if (stale or force) and _meter["state"] != "running" and not _dead:
        _meter["state"] = "running"
        threading.Thread(target=_meter_job, daemon=True).start()
    return {"data": d, "state": _meter["state"], "error": _meter["error"]}


def running(ses, names=None):
    names = names or {}
    out = []
    for x in _json(ses, "v2", "/api/v2/activity/activityMonitor?details=true", []) or []:
        out.append({"name": x.get("taskName") or x.get("objectName"), "type": x.get("type") or x.get("taskType"),
                    "start": x.get("startTime"), "agent": x.get("agentName") or names.get(x.get("agentId"))
                    or x.get("runtimeEnvironmentName") or names.get(x.get("runtimeEnvironmentId")),
                    "rows": x.get("rowsProcessed") or x.get("successTargetRows"),
                    "state": x.get("executionState") or x.get("state")})
    return out
