"""Live pipeline walkthrough: pick an IDMC pipeline run, see its steps and the Salesforce records it changed (before -> after).

Nothing is stored. The steps come from the IDMC activity log (org_view). The before/after comes from Salesforce
Field History Tracking: every field the pipeline overwrote leaves a history row (OldValue -> NewValue) in Salesforce,
so the data stays where it lives. Salesforce access uses your own Salesforce CLI login: set TOWER_SF_ORG to an
`sf` org alias (or username). No credentials are read from or written to the plugin.

Prerequisite (one time, in your Salesforce org): turn on Field History Tracking for the objects and fields the
pipeline cleans. History only exists for runs after it was switched on.
"""
import datetime as dt
import json
import os
import subprocess
import time
import urllib.parse
import urllib.request

# object -> (history object, parent id field, label field)
HIST = {"Contact": ("ContactHistory", "ContactId", "Name"),
        "Account": ("AccountHistory", "AccountId", "Name"),
        "Opportunity": ("OpportunityFieldHistory", "OpportunityId", "Name")}
API = "v62.0"
import re
_ID = re.compile(r"^[a-zA-Z0-9]{3}[a-zA-Z0-9]{12}([a-zA-Z0-9]{3})?$")
_sf = {"at": 0, "h": None, "t": None, "err": None}


def _session():
    alias = os.environ.get("TOWER_SF_ORG", "")
    if not alias:
        raise RuntimeError("No Salesforce org set. Sign in with the Salesforce CLI (sf org login web --alias <name>), "
                           "set TOWER_SF_ORG=<name> and restart the Control Tower.")
    if _sf["h"] and time.time() - _sf["at"] < 900:
        return _sf["h"], _sf["t"]
    r = subprocess.run(["sf", "org", "display", "--target-org", alias, "--json"], capture_output=True, text=True,
                       shell=os.name == "nt", timeout=120)
    try:
        res = json.loads(r.stdout[r.stdout.find("{"):])["result"]
        _sf.update(at=time.time(), h=res["instanceUrl"], t=res["accessToken"])
    except Exception:
        raise RuntimeError(f"Could not read the Salesforce CLI login for '{alias}'. Run: sf org login web --alias {alias}")
    return _sf["h"], _sf["t"]


def _q(soql):
    h, t = _session()
    url = f"{h}/services/data/{API}/query?q=" + urllib.parse.quote(soql)
    out = []
    while url:
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + t})
        with urllib.request.urlopen(req, timeout=60) as resp:
            d = json.loads(resp.read())
        out += d.get("records", [])
        url = h + d["nextRecordsUrl"] if d.get("nextRecordsUrl") else None
    return out


def _iso(s):
    if not s:
        return None
    s = s.strip().replace("Z", "+00:00")
    if "." in s:                                  # drop fractional seconds: 01:44:54.000+00:00 -> 01:44:54+00:00
        head, tail = s.split(".", 1)
        tz = next((tail[i:] for i, c in enumerate(tail) if c in "+-"), "")
        s = head + tz
    if len(s) >= 5 and s[-5] in "+-" and s[-3] != ":":   # +0000 -> +00:00
        s = s[:-2] + ":" + s[-2:]
    d = dt.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def _soql_time(d):
    return d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def pipelines():
    """Pipelines that have runs, newest first, each with its recent runs and steps (from the IDMC activity log)."""
    import org_view
    data = org_view.get_all()
    by = {}
    for r in data.get("runs", []):
        by.setdefault(r["name"], []).append(r)
    rows = [{"name": n, "type": rr[0].get("type"), "runs": rr[:10]} for n, rr in by.items()]
    rows.sort(key=lambda x: x["runs"][0].get("start") or "", reverse=True)
    return {"pipelines": rows, "sf_org_set": bool(os.environ.get("TOWER_SF_ORG"))}


def walk(name, start, end, pad_s=120):
    """Records the pipeline changed in Salesforce between start and end (+pad), grouped by object, before -> after."""
    s, e = _iso(start), _iso(end) or dt.datetime.now(dt.timezone.utc)
    if not s:
        return {"error": "This run has no start time."}
    # start exactly at the run start (an upload just before the run must not count as "before"); pad only the end
    lo, hi = _soql_time(s - dt.timedelta(seconds=2)), _soql_time(e + dt.timedelta(seconds=pad_s))
    out = {"pipeline": name, "start": start, "end": end, "window": [lo, hi], "objects": []}
    for obj, (hobj, pid, label) in HIST.items():
        try:
            rows = _q(f"SELECT {pid}, Field, OldValue, NewValue, CreatedDate FROM {hobj} "
                      f"WHERE CreatedDate >= {lo} AND CreatedDate <= {hi} ORDER BY CreatedDate ASC LIMIT 5000")
        except urllib.error.HTTPError as ex:
            out["objects"].append({"object": obj, "error": f"Salesforce {ex.code}: {ex.read()[:200].decode(errors='replace')}"})
            continue
        recs = {}
        for r in rows:
            f = r["Field"]
            if f in ("created", "locked", "unlocked"):
                continue
            # a standard lookup change (Account, Owner...) is logged twice: once with names, once with record ids; keep the names
            if not f.endswith("__c") and any(_ID.match(str(v or "")) for v in (r["OldValue"], r["NewValue"])):
                continue
            rec = recs.setdefault(r[pid], {"id": r[pid], "fields": {}})
            cell = rec["fields"].setdefault(f, {"before": r["OldValue"], "after": r["NewValue"]})
            cell["after"] = r["NewValue"]
        for rec in recs.values():
            rec["fields"] = {k: v for k, v in rec["fields"].items() if v["before"] != v["after"]}
        recs = {k: v for k, v in recs.items() if v["fields"]}
        if recs:
            ids = list(recs)
            for i in range(0, len(ids), 200):
                chunk = "','".join(ids[i:i + 200])
                for x in _q(f"SELECT Id, {label} FROM {obj} WHERE Id IN ('{chunk}')"):
                    recs[x["Id"]]["label"] = x.get(label)
        fields = sorted({f for r in recs.values() for f in r["fields"]})
        out["objects"].append({"object": obj, "records": sorted(recs.values(), key=lambda r: r.get("label") or ""),
                               "fields": fields, "changed_cells": sum(len(r["fields"]) for r in recs.values())})
    return out
