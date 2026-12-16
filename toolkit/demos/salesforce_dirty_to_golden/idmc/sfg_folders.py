#!/usr/bin/env python3
"""sfg_folders.py: create the project and its run-order step folders, write their ids into idmc/profile.json vars,
and (after the mappings exist) move each mapping + mapping task + the taskflow + the DQ assets into place and give
each mapping and its task one 'Step N of 4' description.  Dry run unless --execute --expect-org <orgIdV3>.

    python sfg_folders.py folders                 # plan the project + 6 folders
    python sfg_folders.py folders --execute --expect-org <orgIdV3>
    python sfg_folders.py tidy    --execute --expect-org <orgIdV3>   # move + describe + delete emptied folders

Lessons: L-CDI-055 (project/folder create), L-CDI-016 + L-MIG-079 (MoveEntities, check XFER_200), L-CDI-332 (recipe),
L-MIG-133 (delete an empty folder), L-CDI-333 (retarget the generator profile).  Status: ADAPTED from a PROVEN run.
"""
from __future__ import annotations
import json, sys, time, urllib.parse as U
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "lib"))
import idmc_session as S  # noqa: E402

CFG = json.loads((HERE.parent / "config.json").read_text(encoding="utf-8"))
PROFILE = HERE / "profile.json"
STEP = {   # folder key -> (assets, description)
    "0": (["tf_sfg_nightly_clean"], "Runs the 4 steps in order: 1 Account master -> 2 Re-link contacts and deals -> "
                                    "3 Contact DQ and golden contacts -> 4 Account rollup."),
    "1": (["m_sfg_1_account_master", "mt_sfg_1_account_master"],
          "Step 1 of 4. Salesforce Account -> standardize name and web domain -> match key (normalized name) -> "
          "survivorship (has website, has phone, oldest Id) -> golden account id + duplicate count -> Salesforce Account (update)."),
    "2": (["m_sfg_2_relink", "mt_sfg_2_relink"],
          "Step 2 of 4. Salesforce Contact + Opportunity -> join the golden account (by account, else by e-mail domain) -> "
          "move onto the master account, set master account id + link status, deal checks -> Salesforce Contact, Opportunity (update)."),
    "3": (["m_sfg_3_contact_dq", "mt_sfg_3_contact_dq"],
          "Step 3 of 4. Salesforce Contact -> fix e-mail, phone, state, names -> CDQ rule specs + cleanse -> DQ score -> "
          "match (e-mail, else name + account) -> survivorship -> golden record id -> Salesforce Contact (update)."),
    "4": (["m_sfg_4_account_rollup", "mt_sfg_4_account_rollup"],
          "Step 4 of 4. Salesforce Opportunity + golden Contacts -> per-account rollup (deal count, open pipeline, won, lost; "
          "$0 when none) -> Salesforce Account (update)."),
    "5": ("SFG - ", None),   # every rule spec / cleanse whose name starts with this
}
TYPES = ("DTEMPLATE", "MTT", "WORKFLOW", "RULE_SPECIFICATION", "CLEANSE", "DICTIONARY")


def objs(s, q):
    out, skip = [], 0
    while True:
        page = (s.get("v3", f"/public/core/v3/objects?q={U.quote(q)}&limit=200&skip={skip}").json({}) or {}).get("objects", [])
        out += page
        if len(page) < 200:
            return out
        skip += 200


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "folders"
    ex = "--execute" in sys.argv
    s = S.Session()
    org = s.whoami(with_v3=True).get("orgIdV3")
    if ex and ("--expect-org" not in sys.argv or sys.argv[sys.argv.index("--expect-org") + 1] != org):
        sys.exit(f"STOP: logged in to {org}; pass --expect-org {org} to write")
    P = CFG["project"]
    proj = next((p for p in objs(s, "type=='PROJECT'") if p["path"] == P), None)
    if not proj:
        print("create project", P)
        if ex:
            r = s.call("v3", "POST", "/public/core/v3/projects", body={"name": P, "description": "Salesforce dirty-to-golden demo"})
            assert r.ok, r.text[:300]; time.sleep(2)
            proj = next(p for p in objs(s, "type=='PROJECT'") if p["path"] == P)
    folders = {f["path"].split("/", 1)[1]: f for f in objs(s, "type=='FOLDER'") if f["path"].startswith(P + "/")}
    if cmd == "folders":
        for k, name in CFG["folders"].items():
            if name in folders:
                print("folder exists", name); continue
            print("create folder", name)
            if ex:
                r = s.call("v3", "POST", f"/public/core/v3/projects/{proj['id']}/folders", body={"name": name, "description": f"{P}: {name}"})
                assert r.ok, r.text[:300]
        if ex:
            time.sleep(2)
            folders = {f["path"].split("/", 1)[1]: f for f in objs(s, "type=='FOLDER'") if f["path"].startswith(P + "/")}
            prof = json.loads(PROFILE.read_text(encoding="utf-8")) if PROFILE.exists() else \
                json.loads((HERE / "profile.example.json").read_text(encoding="utf-8"))
            for k in "1234":
                prof["vars"][f"FOLDER_{k}_GUID"] = folders[CFG["folders"][k]]["id"]
            PROFILE.write_text(json.dumps(prof, indent=1), encoding="utf-8")
            print("folder ids written to", PROFILE)
        return
    # tidy: move + describe
    allx = [x for t in TYPES for x in objs(s, f"type=='{t}'") if x["path"].startswith(P + "/")]
    by = {x["path"].rsplit("/", 1)[1]: x for x in allx}
    for k, (names, desc) in STEP.items():
        f = folders[CFG["folders"][k]]
        group = [x for x in allx if x["path"].rsplit("/", 1)[1].startswith(names)] if isinstance(names, str) else [by[n] for n in names if n in by]
        move = [x for x in group if x["path"].split("/")[1] != f["path"].split("/", 1)[1]]
        print(f"[{f['path']}] move {len(move)}, describe {0 if not desc else len(group)}")
        if ex and move:
            r = s.call("frs", "POST", "/frs/api/v1/MoveEntities", body={"xferSpec": {"targetLocationId": f["id"],
                       "sourceSpecArr": [{"sourceEntityId": x["id"], "mergeTags": ""} for x in move]}})
            bad = [v for v in (r.json({}) or {}).get("value", []) if v.get("resultValue") != "XFER_200"]
            assert r.ok and not bad, (r.status, bad or r.text[:300])          # L-MIG-079: 200 can hide XFER_500
        for x in group if desc else []:
            if ex and (x.get("description") or "") != desc:
                r = s.call("frs", "PATCH", f"/frs/v1/Documents('{x['id']}')", body={"description": desc})
                assert r.ok, r.text[:300]
    if ex:
        time.sleep(3)
        used = {x["path"].split("/")[1] for t in TYPES + ("PROFILE",) for x in objs(s, f"type=='{t}'") if x["path"].startswith(P + "/")}
        for name, f in folders.items():
            if name not in CFG["folders"].values() and name not in used:
                r = s.call("frs", "DELETE", f"/frs/v1/Folders('{f['id']}')")   # L-MIG-133
                print("deleted empty folder", name, r.status)
    else:
        print("DRY RUN. Re-run with --execute --expect-org", org)


if __name__ == "__main__":
    main()
