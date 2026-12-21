#!/usr/bin/env python3
"""lic_build.py: build the local import-and-clean play in your IDMC org (dry run unless --execute).

    python lic_build.py init                                   write ~/.idmc_toolkit/lic/config.json to fill in
    python lic_build.py check                                  read-only: org, local agent, folder, connections
    python lic_build.py build --execute --expect-org <orgIdV3> project + folder + 2 connections + 3 mappings/tasks

What it creates (names from config.json):
  project / folder             POST v3 /public/core/v3/projects, /projects/<id>/folders          (L-CDI-055)
  "<files>" connection         CSVFile on the LOCAL runtime, directory = a folder on this PC       (L-CONN-065, L-CONN-067)
  "<crm>" connection           Salesforce, API 64, user + password + security token, LOCAL runtime (L-CONN-058, L-CONN-110)
  m_lic_10/20/30 + mt_lic_*    mapgen deploy (lint -> package -> v3 import -> mapping task)        (L-CDI-020)
Every step is also written to the Control Tower (ct.py), with the lesson that justifies it.
Secrets: the Salesforce login is read from ~/.idmc_toolkit/lic/salesforce.txt (SF_USER, SF_PASS, SF_TOKEN) and is
never printed or written anywhere else.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
KB = HERE.parents[2]
sys.path.insert(0, str(KB / "lib"))
sys.path.insert(0, str(KB / "okf_tower"))
sys.path.insert(0, str(HERE))
import idmc_http as H  # noqa: E402
import idmc_session as S  # noqa: E402
import ct  # noqa: E402

HOME = Path(os.environ.get("IDMC_TOOLKIT_HOME", Path.home() / ".idmc_toolkit")) / "lic"
CFG, STATE, SFCREDS = HOME / "config.json", HOME / "state.json", HOME / "salesforce.txt"
MAPGEN = KB / "mapgen" / "mapgen.py"
DEFAULT = {
    "_readme": "The local import-and-clean play. No secrets here: the Salesforce login goes in salesforce.txt next "
               "to this file (SF_USER=, SF_PASS=, SF_TOKEN=).",
    "expect_org": "<22-char v3 org id: python idmc_session.py whoami>",
    "project": "Local Import Clean", "folder": "CRM Play",
    "runtime_environment": "<the Secure Agent group of the agent installed on THIS computer>",
    "local_dir": str(Path.home() / "idmc-local" / "crm"),
    "connections": {"files": "LIC - Local Files", "crm": "LIC - Salesforce"},
    "salesforce": {"service_url": "https://login.salesforce.com/services/Soap/u/64.0",
                   "contact_filter": "Email LIKE '%.example'"},
}


def load(p, default=None):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else (default if default is not None else {})


def save_state(st):
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1), encoding="utf-8")


def sf_creds():
    if not SFCREDS.is_file():
        H.die(f"no Salesforce login: create {SFCREDS} with SF_USER=, SF_PASS=, SF_TOKEN= (Salesforce: Settings > "
              "Reset My Security Token)")
    kv = dict(ln.split("=", 1) for ln in SFCREDS.read_text(encoding="utf-8").splitlines() if "=" in ln
              and not ln.startswith("#"))
    miss = [k for k in ("SF_USER", "SF_PASS") if not kv.get(k, "").strip()]
    if miss:
        H.die(f"{SFCREDS}: {', '.join(miss)} empty")
    return {k: v.strip() for k, v in kv.items()}


def runtime(ses, name):
    res = ses.get("v2", "/api/v2/runtimeEnvironment").json([]) or []
    rt = next((r for r in res if r.get("name") == name), None)
    if not rt:
        return None, f"no runtime environment named '{name}' (have: {', '.join(r['name'] for r in res)})"
    agents = ses.get("v2", "/api/v2/agent").json([]) or []
    mine = [a for a in agents if a.get("id") in {x.get("id") for x in rt.get("agents", [])}]
    up = [a for a in mine if a.get("active") and a.get("readyToRun")]
    if not up:
        return rt, f"runtime '{name}' has no active, ready agent ({[(a.get('name'), a.get('active'), a.get('readyToRun')) for a in mine]})"
    return rt, f"runtime '{name}' ready: agent {up[0]['name']} on {up[0].get('platform')}"


def conn_by_name(ses, name):
    r = ses.get("v2", "/api/v2/connection/name/" + urllib.parse.quote(name, safe=""))
    return r.json({}) if r.ok else None


def cmd_init(_):
    HOME.mkdir(parents=True, exist_ok=True)
    if not CFG.exists():
        CFG.write_text(json.dumps(DEFAULT, indent=1), encoding="utf-8")
    if not SFCREDS.exists():
        SFCREDS.write_text("# Salesforce login for the IDMC connection (never commit this file)\nSF_USER=\nSF_PASS=\nSF_TOKEN=\n",
                           encoding="utf-8")
    Path(DEFAULT["local_dir"]).mkdir(parents=True, exist_ok=True)
    print(f"fill in {CFG} and {SFCREDS}; the local file folder is {DEFAULT['local_dir']}")


def cmd_check(a):
    cfg, st = load(CFG), load(STATE)
    ses = S.Session()
    w = ses.whoami(with_v3=False)
    ct.emit("step", f"Proved the org: {w['orgName']}", why="Never write to an org you have not proven (L-AUTH-050)",
            call="GET /api/v2/org", proof=f"org v3 id {w['orgIdV3']}", status="ok", lessons=["L-AUTH-050"])
    rt, msg = runtime(ses, cfg["runtime_environment"])
    ct.emit("step", "Checked the Secure Agent on this PC", why="the files live on this PC, so only an agent "
            "installed here can read them (L-CONN-067)", call="GET /api/v2/runtimeEnvironment, /api/v2/agent",
            proof=msg, status="ok" if rt and "ready" in msg else "fail", lessons=["L-CONN-067", "L-AGENT-001"])
    print(msg)
    for key in ("files", "crm"):
        c = conn_by_name(ses, cfg["connections"][key])
        if not c:
            print(f"connection '{cfg['connections'][key]}': missing")
            continue
        t = ses.get("v2", "/api/v2/connection/test/" + c["id"])
        ok = t.ok
        ct.emit("step", f"Tested connection {c['name']}", why="a free metadata handshake before any run (L-CONN-014)",
                call=f"GET /api/v2/connection/test/{c['id']}", proof=f"HTTP {t.status} {t.head(120)}",
                status="ok" if ok else "fail", lessons=["L-CONN-014"] + (["L-CONN-110"] if key == "crm" else []))
        print(f"connection '{c['name']}': test HTTP {t.status} {t.head(160)}")
    print(json.dumps({"state": st}, indent=1))


def ensure_project(ses, gate, cfg, st):
    objs = ses.get("v3", "/public/core/v3/objects?q=" + urllib.parse.quote("type=='PROJECT'") + "&limit=200").json({})
    proj = next((o for o in (objs or {}).get("objects", []) if o.get("path") == cfg["project"]), None)
    pid = proj and proj["id"]
    if not pid:
        r = gate.send("create project", "v3", "POST", "/public/core/v3/projects",
                      body={"name": cfg["project"], "description": "Local import-and-clean play (idmc-mp)"})
        pid = r and r.ok and (r.json({}) or {}).get("id")
    q = urllib.parse.quote(f"type=='FOLDER' and location=='{cfg['project']}'")
    fobjs = ses.get("v3", f"/public/core/v3/objects?q={q}&limit=200").json({}) or {}
    fold = next((o for o in fobjs.get("objects", []) if o.get("path") == f"{cfg['project']}/{cfg['folder']}"), None)
    fid = fold and fold["id"]
    if not fid and pid:
        r = gate.send("create folder", "v3", "POST", f"/public/core/v3/projects/{pid}/folders",
                      body={"name": cfg["folder"], "description": "export -> clean -> import -> read back"})
        fid = r and r.ok and (r.json({}) or {}).get("id")
    st.update(project_id=pid, folder_id=fid)
    ct.emit("step", f"Project and folder {cfg['project']}/{cfg['folder']}",
            why="create idempotently over v3 and keep the ids (L-CDI-055); no dots in the names (L-MIG-078)",
            call="POST /public/core/v3/projects, /projects/<id>/folders", proof=f"project {pid}, folder {fid}",
            status="ok" if fid or not gate.execute else "fail", lessons=["L-CDI-055", "L-MIG-078"])


def ensure_connections(ses, gate, cfg, st, rt):
    files = {"@type": "connection", "name": cfg["connections"]["files"], "type": "CSVFile",
             "runtimeEnvironmentId": rt["id"], "database": cfg["local_dir"], "codepage": "UTF-8",
             "dateFormat": "yyyy-MM-dd", "description": "Local import-and-clean play: a folder on this PC"}
    sf = sf_creds()
    crm = {"@type": "connection", "name": cfg["connections"]["crm"], "type": "Salesforce",
           "runtimeEnvironmentId": rt["id"], "serviceUrl": cfg["salesforce"]["service_url"],
           "username": sf["SF_USER"], "password": sf["SF_PASS"], "securityToken": sf.get("SF_TOKEN", ""),
           "description": "Local import-and-clean play: the Salesforce org, through the agent on this PC"}
    Path(cfg["local_dir"]).mkdir(parents=True, exist_ok=True)
    for key, body, lessons in (("files", files, ["L-CONN-065", "L-CONN-067"]),
                               ("crm", crm, ["L-CONN-058", "L-CONN-110", "L-CDI-170"])):
        cur = conn_by_name(ses, body["name"])
        if cur:
            body = dict(body, id=cur["id"])
            r = gate.send(f"update connection {body['name']}", "v2", "POST", f"/api/v2/connection/{cur['id']}", body=body)
        else:
            r = gate.send(f"create connection {body['name']}", "v2", "POST", "/api/v2/connection", body=body)
        cid = (cur or {}).get("id") or (r is not None and r.ok and (r.json({}) or {}).get("id"))
        test = ses.get("v2", f"/api/v2/connection/test/{cid}") if cid and gate.execute else None
        st.setdefault("connections", {})[key] = {"id": cid, "name": body["name"]}
        ct.emit("step", f"Connection {body['name']} ({body['type']})",
                why={"files": "CSVFile is the flat-file type that works headless; the directory is read by the agent "
                              "on this PC (L-CONN-065, L-CONN-067)",
                     "crm": "user, password and token are top-level fields on API 64+; a password login depends on "
                            "the agent's egress IP, so the token matters on a laptop (L-CONN-058, L-CONN-110)"}[key],
                call=("POST /api/v2/connection/" + cid) if cur else "POST /api/v2/connection",
                proof=(f"test HTTP {test.status} {test.head(100)}" if test else "dry run"),
                status="ok" if (test is None or test.ok) else "fail", lessons=lessons)
        if test is not None and not test.ok:
            H.die(f"connection test failed for {body['name']}: HTTP {test.status} {test.head(300)} "
                  "(see L-CONN-110 for LOGIN_MUST_USE_SECURITY_TOKEN)")


def profile(cfg, st, rt, w):
    p = {"org": {"v2Id": w["orgIdV2"], "guid": w["orgIdV3"], "name": w.get("orgName") or ""},
         "auth": {"loginUrl": "https://" + S.load_config()["IDMC_LOGIN_HOST"], "userEnv": "IDMC_USER",
                  "passwordEnv": "IDMC_PASS", "loginUrlEnv": "IDMC_LOGIN_URL", "envFile": None},
         "runtimeEnvironment": {"name": rt["name"], "id": rt["id"]},
         "folder": {"project": cfg["project"], "projectGuid": st.get("project_id"), "name": cfg["folder"],
                    "guid": st.get("folder_id")},
         "connections": {"SF": {"name": cfg["connections"]["crm"], "kind": "SF", "typeSystem": "Salesforce"},
                         "FF": {"name": cfg["connections"]["files"], "kind": "FF"}},
         "vars": {},
         "guards": {"protectedFolders": [f"^(?!{cfg['project']}/{cfg['folder']}$)"],
                    "protectedTargets": ["^FF:(?!lic_)", "^SF:(?!(Contact|Golden_Contact__c)$)"], "busyTaskPrefixes": []},
         "sourceControl": {"enabled": False}, "workDir": str(HOME / "build")}
    path = HOME / "mapgen_profile.json"
    path.write_text(json.dumps(p, indent=1), encoding="utf-8")
    return path


def deploy(cfg, st, prof, execute):
    subprocess.run([sys.executable, str(HERE / "lic_specs.py"), "--filter", cfg["salesforce"]["contact_filter"]],
                   check=True)
    env = dict(os.environ)
    c = S.load_config()
    env.update(IDMC_USER=c["IDMC_USER"], IDMC_PASS=c["IDMC_PASS"], IDMC_LOGIN_URL="https://" + c["IDMC_LOGIN_HOST"])
    r = subprocess.run([sys.executable, str(MAPGEN), "--profile", str(prof), "resolve", "--write"], env=env,
                       capture_output=True, text=True)
    print(r.stdout[-800:], r.stderr[-400:])
    for name in ("m_lic_00_seed", "m_lic_05_make_dirty", "m_lic_10_export", "m_lic_20_import", "m_lic_30_readback",
                 "m_lic_35_golden_readback"):
        spec = HERE / "specs" / f"{name}.json"
        args = [sys.executable, str(MAPGEN), "--profile", str(prof), "deploy", str(spec), "--mode", "OVERWRITE"]
        if not execute:
            args.append("--dry-run")
        r = subprocess.run(args, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        out = r.stdout + r.stderr
        print(out[-1500:])
        task = next((ln.split()[-1] for ln in out.splitlines() if "task" in ln.lower() and "id" in ln.lower()
                     and ln.split()[-1].startswith(st.get("org_v2", "")[:6])), None)
        st.setdefault("tasks", {})[name] = {"task_name": "mt_" + name[2:], "task_id": task}
        ct.emit("step", f"Deployed {name} + its mapping task",
                why="no REST call creates a mapping; the generator builds an import package (L-CDI-020) and a "
                    "rebuild is an OVERWRITE under the same id (L-CDI-050)",
                call="mapgen deploy (lint -> package -> POST v3 import -> mttask)",
                proof=(f"task {task}" if task else out.strip().splitlines()[-1][:200] if out.strip() else "no output"),
                status="ok" if r.returncode == 0 else "fail", lessons=["L-CDI-020", "L-CDI-050"])
        if r.returncode:
            H.die(f"deploy of {name} failed")


def cmd_build(a):
    cfg, st = load(CFG), load(STATE)
    if not cfg:
        H.die(f"no {CFG}: run `python lic_build.py init` first")
    if not ct.run_id():
        ct.cmd_goal(argparse.Namespace(text="Build the local import-and-clean play in IDMC"))
    ses = S.Session()
    gate = H.WriteGate(a, ses)
    gate.guard()
    w = ses.whoami(with_v3=False)
    st["org_v2"] = w["orgIdV2"]
    rt, msg = runtime(ses, cfg["runtime_environment"])
    if not rt:
        H.die(msg)
    print(msg)
    ensure_project(ses, gate, cfg, st)
    ensure_connections(ses, gate, cfg, st, rt)
    save_state(st)
    # Salesforce schema for the golden record, then the CDQ assets the import mapping uses
    for script, extra in (("lic_sf_schema.py", ["--execute"] if gate.execute else []),
                          ("lic_dq.py", ["--execute", "--expect-org", a.expect_org] if gate.execute else [])):
        r = subprocess.run([sys.executable, str(HERE / script)] + extra)
        ct.emit("step", {"lic_sf_schema.py": "Salesforce: Golden ID, DQ Score fields + Golden_Contact__c",
                         "lic_dq.py": "CDQ: 5 rule specifications + 1 cleanse asset"}[script],
                why={"lic_sf_schema.py": "the golden record lives in Salesforce; new fields are invisible to the "
                                         "connection user until a permission set grants them",
                     "lic_dq.py": "rule specs score each record and the cleanse builds the match key (L-DQ-010)"}[script],
                call=script, proof=f"exit {r.returncode}", status="ok" if r.returncode == 0 else "fail",
                lessons=["L-DQ-010"] if script == "lic_dq.py" else [])
        if r.returncode:
            H.die(f"{script} failed")
        st = load(STATE) or st
    prof = profile(cfg, st, rt, w)
    deploy(cfg, st, prof, gate.execute)
    save_state(st)
    print(json.dumps(st, indent=1))


def main():
    H.safe_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("init").set_defaults(f=cmd_init)
    sp.add_parser("check").set_defaults(f=cmd_check)
    p = sp.add_parser("build")
    H.add_gate_args(p)
    p.set_defaults(f=cmd_build)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
