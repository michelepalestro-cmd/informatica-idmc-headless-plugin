#!/usr/bin/env python3
"""idmc_mdm.py - MDM SaaS (Business 360) headless: read and save model objects, see which entities a taskflow
loads, start an MDM job and follow it step by step.

  python idmc_mdm.py get <type> <guid> [--save f.json]      (businessEntity, sourceSystem, matchConfig, jobDefinition,
                                                             enrichmentProviderMapping, enrichmentScenarioGroup ...)
  python idmc_mdm.py save <type> <f.json>                   create, or update when the guid exists (dry-run default)
  python idmc_mdm.py targets <taskflowId> [...]             the entities MDM sees behind a published taskflow
  python idmc_mdm.py run <Ingress|MatchMerge|...> <jobDefinitionId>    start a job (dry-run default)
  python idmc_mdm.py status <jobInstanceId> [--wait 1800]   state and steps, with metrics

PROVEN 2026-12-23/24 (live org): GET, POST, PUT <pod>-mdm/metadata/api/v2/objects/<type>[/<guid>];
  POST /dq-rule-integration/api/v1/fetchTaskflowEntities; POST /job/public/api/v1/jobInstance/<process type>
  {"jobDefinitionId"}; GET /ui-config-app/api/services/job/api/v2/jobInstance/<id>?details=true.
  The metadata and job-detail routes are the console's own: undocumented, so they can change with a release.
Rules encoded: an update carries the live _meta (the version check); a save is read back; a job is started once and
  never retried, because a load that is sent twice can create second masters (L-MDM-022).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idmc_http as H  # noqa: E402
from idmc_session import LoginError, Session  # noqa: E402

OBJECTS = "/metadata/api/v2/objects/"
RUNNING = ("RUNNING", "CREATED", "QUEUED")


class Mdm:
    def __init__(self, session=None):
        self.s = session or Session()
        self.host = self.s.hosts()["mdm"]

    def call(self, method, path, body=None, timeout=60):
        v2 = self.s.v2()
        head = {"Authorization": "Bearer " + self.s.jwt(), "IDS-SESSION-ID": v2["sid"],
                "X-INFA-ORG-ID": v2.get("orgUuid") or "", "Accept": "application/json"}
        return H.request(method, self.host + path, head, body=body,
                         ctype="application/json" if body is not None else None, timeout=timeout)

    def get(self, kind, guid):
        return self.call("GET", OBJECTS + q(kind) + "/" + q(guid))


def q(text):
    return urllib.parse.quote(str(text), safe="")


def problems(resp):
    """The refusals MDM lists, else the start of the answer."""
    detail = (resp.json({}) or {}).get("errorDetail") or {}
    return [d.get("message", "")[:300] for d in detail.get("details") or []] or [resp.head(400)]


def cmd_get(m, a):
    r = m.get(a.type, a.guid)
    if not r.ok:
        H.die(f"HTTP {r.status} {problems(r)}", 1)
    obj = r.json({})
    if a.save:
        H.save_json(a.save, obj)
        print("saved", a.save)
    else:
        print(json.dumps(H.redact(obj), indent=1)[:a.max])


def cmd_save(m, a):
    with open(a.file, encoding="utf-8") as f:
        obj = json.load(f)
    guid = obj.get("guid") or H.die("the object has no guid")
    old = m.get(a.type, guid)
    if old.ok:
        obj["_meta"] = (old.json({}) or {}).get("_meta")
        method, path = "PUT", OBJECTS + q(a.type) + "/" + q(guid)
    elif old.status == 404:
        obj.pop("_meta", None)
        method, path = "POST", OBJECTS + q(a.type)
    else:
        H.die(f"cannot tell whether {guid} exists: HTTP {old.status} {old.head(200)}", 1)
    gate = H.WriteGate(a, m.s)
    print(f"[{'EXECUTE' if gate.execute else 'DRY-RUN'}] {method} {path}")
    if not gate.execute:
        return
    gate.guard()
    r = m.call(method, path, obj)
    H.jlog(a.log, label="save " + a.type, method=method, path=path, status=r.status, answer=r.head(600))
    if not r.ok:
        H.die(f"HTTP {r.status} {problems(r)}", 1)
    back = m.get(a.type, guid)
    print("saved", guid, "| read back", back.status, "version", (back.json({}) or {}).get("version"))


def cmd_targets(m, a):
    r = m.call("POST", "/dq-rule-integration/api/v1/fetchTaskflowEntities",
               {"connectionType": "TARGET_CONNECTION", "taskflows": a.taskflow})
    if not r.ok:
        H.die(f"HTTP {r.status} {problems(r)}", 1)
    for d in (r.json({}) or {}).get("data") or []:
        names = [o.get("guid") for o in d.get("mappedObjects") or []]
        print(d.get("taskflowId"), names or "NO ENTITY: unpublished, wrong connector, or a namespaced model")


def cmd_run(m, a):
    path = "/job/public/api/v1/jobInstance/" + q(a.process)
    gate = H.WriteGate(a, m.s)
    print(f"[{'EXECUTE' if gate.execute else 'DRY-RUN'}] POST {path} jobDefinitionId={a.definition}")
    if not gate.execute:
        return
    gate.guard()
    r = m.call("POST", path, {"jobDefinitionId": a.definition})
    H.jlog(a.log, label="run " + a.process, method="POST", path=path, status=r.status, answer=r.head(600))
    job = (r.json({}) or {}).get("id")
    if not r.ok or not job:
        H.die(f"HTTP {r.status} {problems(r)}. Look in My Jobs before starting it again.", 1)
    print("started", job)


def cmd_status(m, a):
    end = time.time() + a.wait
    while True:
        r = m.call("GET", f"/ui-config-app/api/services/job/api/v2/jobInstance/{q(a.job)}?details=true")
        if not r.ok:
            H.die(f"HTTP {r.status} {r.head(300)}", 1)
        job = r.json({}) or {}
        state = (job.get("_meta") or {}).get("state")
        if state not in RUNNING or time.time() >= end:
            break
        time.sleep(30)
    print(a.job, state, (job.get("errorMsg") or "")[:600])
    for step in job.get("steps") or []:
        meta = step.get("_meta") or {}
        found = {x.get("id"): x.get("value") for x in step.get("metrics") or step.get("stepMetrics") or [] if x.get("value")}
        ms = (meta.get("completedAt") or 0) - (meta.get("startedAt") or 0)
        print(f"  {step.get('name')}: {meta.get('state')}", f"{ms / 1000:.0f} s" if ms > 0 else "", found or "")
    if state in RUNNING:
        sys.exit(3)
    if state != "SUCCESS":
        sys.exit(1)


def parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("get", help="read one model object")
    p.add_argument("type")
    p.add_argument("guid")
    p.add_argument("--save", metavar="FILE")
    p.add_argument("--max", type=int, default=6000, help="characters to print (default 6000)")
    p.set_defaults(fn=cmd_get)
    p = sub.add_parser("save", help="create or update one model object from a file")
    p.add_argument("type")
    p.add_argument("file")
    H.add_gate_args(p)
    p.set_defaults(fn=cmd_save)
    p = sub.add_parser("targets", help="entities MDM sees behind taskflows")
    p.add_argument("taskflow", nargs="+")
    p.set_defaults(fn=cmd_targets)
    p = sub.add_parser("run", help="start a job from its job definition")
    p.add_argument("process", help="process type: Ingress, MatchMerge ...")
    p.add_argument("definition", help="job definition id")
    H.add_gate_args(p)
    p.set_defaults(fn=cmd_run)
    p = sub.add_parser("status", help="state and steps of a job")
    p.add_argument("job")
    p.add_argument("--wait", type=int, default=0, metavar="SECONDS", help="poll every 30 s, at most this long")
    p.set_defaults(fn=cmd_status)
    return ap


def main():
    H.safe_console()
    a = parser().parse_args()
    try:
        a.fn(Mdm(), a)
    except LoginError as e:
        H.die(str(e))


if __name__ == "__main__":
    main()
