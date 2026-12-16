#!/usr/bin/env python3
"""lic_dq.py: the play's Data Quality assets (CDQ) in <project>/<folder> (dry run unless --execute).

  5 rule specifications  LIC - Email format valid | Phone usable | Last name present | Country is standard |
                         State is a full name      (Output = VALID / INVALID, advanced mode)
  1 cleanse asset        LIC - Standardize name for matching   (trim + repeated spaces + upper case)

Headless authoring = CLONE (L-DQ-010): no REST call creates a rule spec or cleanse from scratch, so this exports one
rule spec and one cleanse that already exist in YOUR org as templates, rewrites id, name, script and test data, and
imports the clones into the play's folder. Ids persist in state.json (a rebuild overwrites the same objects).

    python lic_dq.py                 # find templates, build the package, print the plan
    python lic_dq.py --execute --expect-org <v3 org id>
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import secrets
import string
import subprocess
import sys
import urllib.parse
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lic_build as B  # noqa: E402
from lic_rules import COUNTRY, IN_STATES, US_STATES  # noqa: E402

H, S, ct = B.H, B.S, B.ct
LIB = B.KB / "lib"
sys.path.insert(0, str(B.KB / "mapgen"))
from idmc_mapgen.package import checksum_key  # noqa: E402

PKG = B.HOME / "build" / "lic_dq.zip"
EMPTY = "ISNULL(Text) OR LENGTH(LTRIM(RTRIM(Text))) = 0"
T = "LTRIM(RTRIM(Text))"


def alt(vals):
    esc = lambda v: "".join("\\" + c if c in ".^$*+?()[]{}|\\/" else "." if c == "'" else c for c in v)
    return "(" + "|".join(sorted(esc(v) for v in vals)) + ")"


def validity(c, cond):
    return (f"// {c}\nIF\n {EMPTY}\nTHEN Output = 'VALID'\nELSEIF\n {cond}\nTHEN Output = 'VALID'\n"
            "ELSE Output = 'INVALID'\nENDIF")


# short name, dimension, description, script, test data   (same rules as lic_rules.py C01-C08)
RULES = [
    ("Email format valid", "VALIDITY", "VALID when the e-mail is well formed and has no spaces; empty is judged by "
     "the completeness rules.",
     validity("e-mail format", f"REG_MATCH({T}, '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[.][A-Za-z]{{2,}}$') AND "
                               "NOT REG_MATCH(Text, '.*\\s.*')"),
     ["jordan.sample@example.com", " jordan.sample@example.com ", "jordan@", "jordan sample@example.com"]),
    ("Phone usable", "VALIDITY", "VALID when the phone is written +1-NNN-NNN-NNNN (the CRM standard). INVALID when "
     "it is another layout or not a usable number.",
     validity("phone standard", "REG_MATCH(Text, '^[+]1-[0-9]{3}-[0-9]{3}-[0-9]{4}$')"),
     ["+1-555-343-8614", "1 555 343 8614", "(555) 343-8614", "N/A"]),
    ("Last name present", "COMPLETENESS", "VALID when the last name is filled in (Salesforce requires it).",
     f"// last name required\nIF\n {EMPTY}\nTHEN Output = 'INVALID'\nELSE Output = 'VALID'\nENDIF",
     ["Dongre", "", "   "]),
    ("Country is standard", "VALIDITY", "VALID when the country is written as a standard name (United States, "
     "India). INVALID for codes and variants (USA, U.S.A., india).",
     validity("country standard name", f"REG_MATCH(Text, '^{alt(set(COUNTRY.values()))}$')"),
     ["United States", "USA", "india", "India"]),
    ("State is a full name", "CONSISTENCY", "VALID when the state is the full name for its country (California, "
     "Karnataka). INVALID for codes (CA, KA) and other case (TEXAS).",
     validity("state full name", f"REG_MATCH(Text, '^{alt(set(US_STATES.values()) | set(IN_STATES.values()))}$')"),
     ["California", "CA", "Karnataka", "KA"]),
]
CLEANSE = ("Standardize name for matching", "Trims leading, trailing and repeated spaces and converts to upper case: "
           "the person-name part of the golden-record match key.")


def fresh():
    return "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(22))


def find_template(ses, kind, ok):
    q = urllib.parse.quote(f"type=='{kind}'")
    objs = (ses.get("v3", f"/public/core/v3/objects?q={q}&limit=50").json({}) or {}).get("objects", [])
    for o in objs:
        out = B.HOME / "build" / f"tpl_{kind}_{o['id']}.zip"
        out.parent.mkdir(parents=True, exist_ok=True)
        if not out.is_file():
            r = subprocess.run([sys.executable, str(LIB / "idmc_export_import.py"), "export", "--id", o["id"], "--no-deps",
                                "--out", str(out)], capture_output=True, text=True)
            if r.returncode:
                continue
        z = zipfile.ZipFile(out)
        name = next((n for n in z.namelist() if n.endswith(f".{kind}.json")), None)
        if name and ok(json.loads(z.read(name))):
            return out, o
    H.die(f"no usable {kind} template in this org: create ONE in the Data Quality UI (any name), then rerun "
          "(the workaround-ladder rung 'clone a UI-made object', L-DQ-010)")


def is_adv_rule(d):
    rm = json.loads(json.loads(d["nativeData"]["documentBlob"])["ruleModel"])
    return bool((rm.get("alternateDefinition") or {}).get("script") is not None)


def is_spaces_cleanse(d):
    b = json.loads(d["nativeData"]["documentBlob"])
    return len(b.get("inputs", [])) == 1 and any(s.get("strategySubType") == "CLEANSE_REMOVE_SPACES"
                                                for s in b["instances"][0]["steps"])


def retarget_container(files, em, cfg, st, dst):
    """the template package's Project/Folder entries -> the play's project and folder"""
    objs = []
    for n in [n for n in files if n.endswith(".Project.json") or n.endswith(".Folder.json")]:
        j = json.loads(files[n])
        is_proj = n.endswith(".Project.json")
        new_id = st["project_id"] if is_proj else st["folder_id"]
        new_name = cfg["project"] if is_proj else cfg["folder"]
        old = next(p["value"] for p in j["properties"] if p["name"] == "id")
        j["id"] = j["id"].replace(old, new_id)
        for p in j["properties"]:
            if p["name"] in ("id", "name"):
                p["value"] = new_id if p["name"] == "id" else new_name
        key = f"Explore/{cfg['project']}.Project.json" if is_proj else f"Explore/{cfg['project']}/{cfg['folder']}.Folder.json"
        dst[key] = json.dumps(j, ensure_ascii=False).encode("utf-8")
        m = copy.deepcopy(next(x for x in em["exportedObjects"] if x["objectGuid"] == old))
        m.update(objectGuid=new_id, objectName=new_name, path="/Explore" if is_proj else f"/Explore/{cfg['project']}")
        objs.append(m)
    return objs


def build(cfg, st, rule_tpl, cl_tpl):
    ids = st.setdefault("dq_ids", {})
    out, metas = {}, []
    for tpl_zip, kind in ((rule_tpl, "RULE_SPECIFICATION"), (cl_tpl, "CLEANSE")):
        z = zipfile.ZipFile(tpl_zip)
        files = {n: z.read(n) for n in z.namelist()}
        em = json.loads(files["exportMetadata.v2.json"])
        if not metas:
            metas += retarget_container(files, em, cfg, st, out)
        tname = next(n for n in files if n.endswith(f".{kind}.json"))
        tpl = json.loads(files[tname])
        tmeta = next(x for x in em["exportedObjects"] if x["objectGuid"] == tpl["id"])
        items = RULES if kind == "RULE_SPECIFICATION" else [CLEANSE]
        for it in items:
            name = "LIC - " + it[0]
            gid = ids.get(name) or fresh()
            d = copy.deepcopy(tpl)
            desc = (f"Local import-and-clean play ({it[1].lower()}): {it[2]}" if kind == "RULE_SPECIFICATION"
                    else f"Local import-and-clean play: {it[1]}")
            d.update(id=gid, name=name, description=desc)
            d["repoInfo"]["repoHandle"] = gid
            d["nativeData"]["id"] = gid
            blob = json.loads(d["nativeData"]["documentBlob"])
            if kind == "RULE_SPECIFICATION":
                for a in d.get("customAttributes", {}).get("stringAttrs", []):
                    if a["name"] == "DIMENSION":
                        a["value"] = it[1]
                rm = json.loads(blob["ruleModel"])
                rm.update(name=name, description=desc)
                rm["alternateDefinition"]["script"] = it[3]
                for f in rm.get("inputs", []) or []:
                    f.update(name="Text") if isinstance(f, dict) else None
                for td in rm.get("testData", []):
                    td["testData"] = it[4]
                blob["ruleModel"] = json.dumps(rm, ensure_ascii=False)
            else:
                blob.update(name=name, description=desc)
                for f in blob["inputs"] + blob["outputs"]:
                    f.update(name="Text", precision=255)
                blob["fieldTestData"] = [{"cleanseFieldId": 1, "testData": ["  aashoo   SAXENA ", "Rajat Kumar  Pandey"]}]
                for s in blob["instances"][0]["steps"]:
                    if s.get("strategySubType") == "CLEANSE_REMOVE_SPACES":
                        s.update(removeMultipleSpaces=True, trim=True)
            d["nativeData"]["documentBlob"] = json.dumps(blob, ensure_ascii=False)
            out[f"Explore/{cfg['project']}/{cfg['folder']}/{name}.{kind}.json"] = json.dumps(d, ensure_ascii=False).encode("utf-8")
            m = copy.deepcopy(tmeta)
            m.update(objectGuid=gid, objectName=name, path=f"/Explore/{cfg['project']}/{cfg['folder']}")
            m["metadata"]["repoInfo"] = {"repoHandle": gid}
            m["metadata"].setdefault("additionalInfo", {})["description"] = desc[:250]
            metas.append(m)
            ids[name] = gid
    em["exportedObjects"], em["name"] = metas, "lic_dq"
    out["exportMetadata.v2.json"] = json.dumps(em, ensure_ascii=False, indent=1).encode("utf-8")
    csv = "ContentsofExportPackage_lic_dq.csv"
    out[csv] = ("objectPath,objectName,objectType,id\n" + "".join(
        f"{o['path']},{o['objectName']},{o['objectType']},{o['objectGuid']}\n" for o in metas)).encode("utf-8")
    keys = [n for n in out if n != csv]
    out["exportPackage.chksum"] = ("#\n#lic dq package\n" + "".join(
        f"{checksum_key(p)}={hashlib.sha256(out[p]).hexdigest().upper()}\n" for p in keys)).encode()
    PKG.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(PKG, "w", zipfile.ZIP_DEFLATED) as zz:
        for n in keys + ["exportPackage.chksum", csv]:
            zz.writestr(n, out[n])
    return ids


def readback(ses, cfg):
    q = urllib.parse.quote(f"location=='{cfg['project']}/{cfg['folder']}'")
    objs = (ses.get("v3", f"/public/core/v3/objects?q={q}&limit=200").json({}) or {}).get("objects", [])
    return {o["path"].rsplit("/", 1)[-1]: o["id"] for o in objs if o.get("type") in ("RULE_SPECIFICATION", "CLEANSE")}


def main():
    H.safe_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    H.add_gate_args(ap)
    a = ap.parse_args()
    cfg, st = B.load(B.CFG), B.load(B.STATE)
    if not st.get("folder_id"):
        H.die("no project/folder yet: run lic_build.py build first")
    ses = S.Session()
    gate = H.WriteGate(a, ses)
    gate.guard()
    rt, ct_ = find_template(ses, "RULE_SPECIFICATION", is_adv_rule), find_template(ses, "CLEANSE", is_spaces_cleanse)
    ids = build(cfg, st, rt[0], ct_[0])
    B.save_state(st)
    print("templates:", rt[1]["path"], "|", ct_[1]["path"])
    print("package", PKG)
    for n, g in ids.items():
        print("  ", n, g)
    cmd = [sys.executable, str(LIB / "idmc_export_import.py"), "import", str(PKG), "--mode", "OVERWRITE"]
    if gate.execute:
        cmd += ["--execute", "--expect-org", a.expect_org]
    rc = subprocess.call(cmd)
    live = readback(ses, cfg) if gate.execute else {}
    if gate.execute:
        miss = [n for n in ids if n not in live]
        st["dq_ids"] = {n: live.get(n, g) for n, g in ids.items()}
        B.save_state(st)
        print("read back:", "all 6 assets in the folder" if not miss else f"MISSING {miss}")
        rc = rc or (1 if miss else 0)
    ct.emit("step", "Data Quality assets: 5 rule specs + 1 cleanse",
            why="rule specs score every record and the cleanse builds the match key; no REST create exists, so "
                "clone a UI-made object (L-DQ-010)", call="POST /public/core/v3/import (OVERWRITE)",
            proof=f"{len(live) if gate.execute else 'dry run'} assets read back", status="ok" if rc == 0 else "fail",
            lessons=["L-DQ-010"])
    return rc


if __name__ == "__main__":
    sys.exit(main())
