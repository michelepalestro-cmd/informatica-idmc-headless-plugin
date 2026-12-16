#!/usr/bin/env python3
"""lic_play.py: run the local import-and-clean play end to end, narrated live in the Control Tower.

    python lic_play.py run --execute --expect-org <orgIdV3> [--edit scripted|excel|none]
    python lic_play.py mess <export.csv> <edited.csv>        offline: make the edited file from an export

  1. Export      IDMC reads Salesforce Contact through the agent on THIS PC -> lic_contacts_export.csv
  2. Edit        the export is edited the way people edit spreadsheets (scripted: 30+ realistic edits; or open it
                 in Excel yourself with --edit excel): case, spaces, phone formats, state codes, country
                 spellings, a duplicate row, real updates, new contacts, a few broken rows
  3. Predict     the same rules (lic_rules.py) predict what Salesforce must hold afterwards
  4. Import      IDMC cleans the edited file, updates matched contacts, inserts new ones, rejects the broken rows
                 into lic_rejects.csv on this PC
  5. Read back   IDMC exports Salesforce again -> lic_contacts_after.csv; every predicted value is compared
Runs count against the org's job limit: 3 jobs per play.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lic_build as B  # noqa: E402  (also puts the Script Library and the Control Tower on the path)
import lic_rules as R  # noqa: E402

H, S, ct, mt = B.H, B.S, B.ct, None
COLS = ["Id", "AccountId", "FirstName", "LastName", "Title", "Email", "Phone", "MailingCity", "MailingState",
        "MailingCountry"]
SHOW = ["FirstName", "LastName", "Title", "Email", "Phone", "MailingState", "MailingCountry"]


def read_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k: (v or "") for k, v in r.items()} for r in csv.DictReader(f)]


def write_csv(p, rows):
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in COLS})


def flow_of(spec):
    """The mapping as the Control Tower draws it: transformations in order, the router's branches at the end."""
    kind = {"source": "Source", "expression": "Expression", "sorter": "Sorter", "router": "Router",
            "target": "Target"}
    label = {"SRC_EDITED_FILE": "Your edited file", "EXP_CLEAN": "Clean rules C01-C08",
             "SRT_LATEST_FIRST": "Sort: newest row first", "EXP_DEDUP": "Merge duplicates",
             "RTR_ROUTE": "Route each row", "TGT_SF_UPDATE": "Salesforce: update", "TGT_SF_INSERT": "Salesforce: add new",
             "TGT_REJECTS": "Rejects file on your PC"}
    return [{"name": n["name"], "type": kind.get(n["type"], n["type"]), "label": label.get(n["name"], n["name"])}
            for n in spec["nodes"]]


def generate_mapping(cfg):
    """Stage 3, live: the generator turns the spec into a real CDI mapping and task in IDMC."""
    prof = B.HOME / "mapgen_profile.json"
    spec_path = HERE / "specs" / "m_lic_20_import.json"
    subprocess.run([sys.executable, str(HERE / "lic_specs.py"), "--filter", cfg["salesforce"]["contact_filter"]],
                   check=True, capture_output=True)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    env = dict(os.environ)
    c = S.load_config()
    env.update(IDMC_USER=c["IDMC_USER"], IDMC_PASS=c["IDMC_PASS"], IDMC_LOGIN_URL="https://" + c["IDMC_LOGIN_HOST"])
    rows = [{"Step": "1 Spec", "What it does": "the mapping written as data: 8 transformations, 7 links",
             "Result": f"{len(spec['nodes'])} nodes, {len(spec['links'])} links"}]
    story(3, "running", "", "Claude is generating the CDI mapping with mapgen", rows, ["Step", "What it does", "Result"],
          flow=flow_of(spec))

    def mg(*args):
        r = subprocess.run([sys.executable, str(B.MAPGEN), "--profile", str(prof), *args], env=env,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return r.returncode, (r.stdout + r.stderr).strip().splitlines()

    for step, what, args in (("2 Check", "lint: catches the mistakes IDMC would only report at run time", ["lint", str(spec_path)]),
                             ("3 Build", "compile the spec into IDMC's own mapping format and a package", ["build", str(spec_path)]),
                             ("4 Import", "import the package into IDMC (overwrite: same mapping id) and update the task",
                              ["deploy", str(spec_path), "--mode", "OVERWRITE"])):
        if args[0] == "deploy" and not ct.ask("Import the generated mapping into IDMC",
                                              "Overwrites mapping m_lic_20_import and updates task mt_lic_20_import "
                                              f"in {cfg['project']}/{cfg['folder']}", risk="IDMC write"):
            H.die("mapping import rejected in the Control Tower")
        rc, out = mg(*args)
        last = next((ln for ln in reversed(out) if ln.strip()), "")
        rows.append({"Step": step, "What it does": what, "Result": ("OK  " if rc == 0 else "FAILED  ") + last[:110]})
        story(3, "running" if rc == 0 else "fail", "", "Claude is generating the CDI mapping with mapgen", rows,
              ["Step", "What it does", "Result"], flow=flow_of(spec))
        if rc:
            H.die(f"mapgen {args[0]} failed: {last}")
    rows.append({"Step": "5 Ready", "What it does": "mapping task mt_lic_20_import points at the agent on your PC",
                 "Result": f"folder {cfg['project']}/{cfg['folder']}"})
    story(3, "ok", "1 mapping, 0 errors", "The CDI mapping was generated, checked, built and imported into IDMC",
          rows, ["Step", "What it does", "Result"], flow=flow_of(spec))


def story(n, status, metric, line, rows=None, cols=None, flow=None, score=None):
    """The plain-language view of the Control Tower: 5 stages, where each runs, one number, a few example rows."""
    name, where = R.STAGES[n]
    ct.emit("story", name, stage=n, where=where, status=status, metric=metric, line=line, rows=rows, cols=cols,
            flow=flow, score=score)


def examples(edited, cleaned, limit=10):
    """Before -> rule -> after rows for the Clean stage, one per changed field."""
    by = {r["Email"].strip().lower(): r for r in edited}
    out = []
    for c in cleaned:
        raw = by.get(c["Email"])
        if not raw:
            continue
        for k, rule in R.RULE_OF.items():
            a, b = raw.get(k) or "", c.get(k) or ""
            if a != b:
                out.append({"Contact": f"{c['FirstName']} {c['LastName']}", "Field": k, "Your file": a,
                            "Rule": rule, "Clean": b})
    seen, pick = set(), []
    for r in out:                      # one example per rule first, then the rest
        if r["Rule"] not in seen:
            seen.add(r["Rule"]); pick.append(r)
    pick += [r for r in out if r not in pick]
    return pick[:limit], len(out)


# ------------------------------------------------------------------ 2. the edits people make
def mess(rows, seed=62):
    """Return (edited_rows, edit_log). Deterministic for a given export."""
    rnd = random.Random(seed)
    rows = [dict(r) for r in rows]
    log = []
    idx = list(range(len(rows)))
    rnd.shuffle(idx)
    take = lambda k: [idx.pop() for _ in range(min(k, len(idx)))]

    def edit(i, field, val, why):
        log.append({"row": i + 1, "field": field, "from": rows[i].get(field, ""), "to": val, "edit": why})
        rows[i][field] = val

    for i in take(4):
        edit(i, "Email", "  " + rows[i]["Email"].upper() + " ", "e-mail pasted in capitals with spaces")
    for i in take(3):
        edit(i, "FirstName", rows[i]["FirstName"].lower(), "typed in lower case")
        edit(i, "LastName", rows[i]["LastName"].upper(), "typed in capitals")
    for i in take(2):
        edit(i, "LastName", " " + rows[i]["LastName"] + "  ", "stray spaces")
    fmts = [lambda d: f"({d[0:3]}) {d[3:6]}-{d[6:]}", lambda d: f"{d[0:3]}.{d[3:6]}.{d[6:]}", lambda d: d,
            lambda d: f"1 {d[0:3]} {d[3:6]} {d[6:]}"]
    for n, i in enumerate(take(6)):
        d = "".join(ch for ch in rows[i]["Phone"] if ch.isdigit())[-10:]
        if len(d) == 10:
            edit(i, "Phone", fmts[n % 4](d), "phone typed another way")
    us = [i for i in idx if rows[i]["MailingCountry"] == "United States" and rows[i]["MailingState"]]
    rev = {v: k for k, v in R.US_STATES.items()}
    for i in us[:4]:
        idx.remove(i)
        edit(i, "MailingState", rev.get(rows[i]["MailingState"], rows[i]["MailingState"]), "state as a code")
        edit(i, "MailingCountry", rnd.choice(["USA", "US", "U.S.A."]), "country abbreviated")
    ind = [i for i in idx if rows[i]["MailingCountry"] == "India"]
    for i in ind[:3]:
        idx.remove(i)
        edit(i, "MailingCountry", rnd.choice(["india", "IN", "INDIA"]), "country typed another way")
        if rows[i]["MailingState"] == "Karnataka":
            edit(i, "MailingState", "KA", "state as a code")
    for i in take(1):
        edit(i, "MailingCountry", "UK" if rows[i]["MailingCountry"] == "United Kingdom" else
             rows[i]["MailingCountry"].upper(), "country abbreviated")
    promos = take(3)
    for i in promos:
        t = rows[i]["Title"]
        up = (t.replace("Senior Director", "Vice President") if "Senior Director" in t else
              t.replace("Director", "Senior Director") if "Director" in t else
              t.replace("Senior Manager", "Director") if "Senior Manager" in t else
              t.replace("Manager", "Senior Manager") if "Manager" in t else "Lead " + t)
        edit(i, "Title", up, "real update: promotion")
    # a duplicate: the same person pasted twice, the later row has the newer title
    if promos:
        i = promos[0]
        dup = dict(rows[i])
        rows.append(dict(dup, Title=dup["Title"] + "  ", Phone=dup["Phone"]))
        rows[i]["Title"] = "Director"            # the stale earlier copy
        log.append({"row": len(rows), "field": "(row)", "from": "", "to": dup["Email"],
                    "edit": "duplicate row pasted at the bottom (newer title)"})
    # broken rows: IDMC must reject, never load
    for i in take(1):
        edit(i, "Email", rows[i]["Email"].split(".example")[0], "e-mail cut off (no domain ending)")
    for i in take(1):
        edit(i, "Phone", "555-01", "phone cut off")
    # new contacts typed at the bottom
    acct = rows[0]["AccountId"]
    acct2 = rows[min(len(rows) - 1, 10)]["AccountId"]
    dom = rows[0]["Email"].split("@")[-1].strip().lower()
    dom2 = rows[min(len(rows) - 1, 10)]["Email"].split("@")[-1].strip().lower()
    new = [
        dict(Id="", AccountId=acct, FirstName="jordan", LastName="REYES", Title="Product Manager",
             Email=f"Jordan.Reyes@{dom}", Phone="(415) 555-0142", MailingCity="San Francisco", MailingState="CA",
             MailingCountry="USA"),
        dict(Id="", AccountId=acct2, FirstName="Priya ", LastName="nair", Title="Senior Product Manager",
             Email=f"priya.nair@{dom2} ", Phone="+1 512 555 0177", MailingCity="Austin", MailingState="tx",
             MailingCountry="united states"),
        dict(Id="", AccountId=acct, FirstName="Sam", LastName="Okafor", Title="Product Analyst",
             Email=f"sam.okafor@{dom}", Phone="555.214.0199", MailingCity="Bangalore", MailingState="KA",
             MailingCountry="IN"),
        dict(Id="", AccountId="", FirstName="Alex", LastName="Moreau", Title="Product Manager",
             Email="alex.moreau@example.org", Phone="555-301-0122", MailingCity="Paris", MailingState="",
             MailingCountry="FR"),
        dict(Id="", AccountId=acct2, FirstName="Lee", LastName="", Title="Intern", Email=f"lee@{dom2}",
             Phone="", MailingCity="", MailingState="", MailingCountry=""),
    ]
    for r in new:
        rows.append(r)
        log.append({"row": len(rows), "field": "(new)", "from": "", "to": r["Email"].strip(),
                    "edit": "new contact typed at the bottom" + ("" if r["AccountId"] and r["LastName"] else
                                                               " (incomplete)")})
    return rows, log


# ------------------------------------------------------------------ IDMC runs
def task_id(ses, name):
    ts = ses.get("v2", "/api/v2/task?type=MTT").json([]) or []
    t = [x for x in ts if x.get("name") == name]
    if len(t) != 1:
        H.die(f"expected one mapping task named {name}, found {len(t)}: run lic_build.py build first")
    return t[0]["id"]


def run(ses, gate, name, why, lessons):
    import idmc_mttask as MT
    tid = task_id(ses, name)
    ct.emit("step", f"Running {name}", why=why, call=f"POST /api/v2/job {{taskId: {tid}, taskType: MTT}}",
            status="running", lessons=lessons)
    t0 = time.time()
    row = MT.run_job(ses, gate, tid)
    if row is None:
        return None
    ok = row.get("state") == 1
    ct.emit("step", f"{name} finished", why="a run counts only when the activity-log row has OUR runId, an endTime "
            "and state 1 (L-CDI-059)", call=f"GET /api/v2/activity/activityLog?taskId={tid}",
            proof=f"runId {row.get('runId')} state {row.get('state')} rows ok={row.get('successTargetRows')} "
                  f"failed={row.get('failedTargetRows')} in {int(time.time() - t0)} s",
            status="ok" if ok else "fail", lessons=["L-CDI-059"],
            data={"table": [{"target": e.get("objectName") or e.get("targetName") or "", "ok rows": e.get("successTargetRows"),
                             "failed rows": e.get("failedTargetRows")} for e in (row.get("entries") or [])][:6]}
            if row.get("entries") else None)
    if not ok:
        H.die(f"{name} did not succeed: {row.get('errorMsg', '')[:400]}")
    return row


def cmd_run(a):
    cfg = B.load(B.CFG)
    d = Path(cfg["local_dir"])
    ct.cmd_goal(argparse.Namespace(text="Ingest contacts from Salesforce, clean them in IDMC, push the fixed records back"))
    ct.cmd_plan(argparse.Namespace(steps=["Dirty CRM", "Ingest from Salesforce", "Generate the mapping",
                                          "Transform + DQ", "Push back to Salesforce", "Prove"]))
    for lid, why in (("L-CONN-067", "the agent's OS user must read the local folder"),
                     ("L-CONN-110", "a laptop agent's egress IP is not trusted by Salesforce: the token matters"),
                     ("L-CDI-170", "Salesforce targets: API 64+"),
                     ("L-CONN-075", "a Developer Edition org has a few MB of storage")):
        ct.cmd_lesson(argparse.Namespace(ids=[lid], why=why))
    ses = S.Session()
    gate = H.WriteGate(a, ses)
    gate.guard()
    w = ses.whoami(with_v3=False)
    rt, msg = B.runtime(ses, cfg["runtime_environment"])
    ct.emit("step", "Proved the org and the agent on this PC", why="never write to an unproven org (L-AUTH-050)",
            proof=f"org {w['orgName']} ({w['orgIdV3']}); {msg}", status="ok" if rt and "ready" in msg else "fail",
            lessons=["L-AUTH-050", "L-CONN-067"])
    if not rt or "ready" not in msg:
        H.die(msg)

    # 1. a dirty CRM (rehearsal setup; skip with --keep-crm to clean whatever you changed in Salesforce yourself)
    if a.keep_crm:
        story(1, "ok", "as you left it", "Using Salesforce exactly as it is now, including your own edits")
    else:
        story(1, "running", "", "Making the CRM messy the way real CRMs are")
        run(ses, gate, "mt_lic_10_export", "snapshot of Salesforce before the rehearsal", ["L-CDI-217"])
        clean0 = read_csv(d / "lic_contacts_export.csv")
        dirty, log = mess(clean0)
        dirty = [r for r in dirty if (r.get("Id") or "").strip()]           # only existing contacts are changed
        seen = set()
        dirty = [r for r in dirty if not (r["Id"] in seen or seen.add(r["Id"]))]
        # real duplicates IN Salesforce (same person entered again, other spelling): the golden record merges them
        for src in [r for r in clean0 if r.get("AccountId") and r.get("Email")][:3]:
            dirty.append(dict(src, Id="", Email="  " + src["Email"].upper() + " ", FirstName=src["FirstName"].lower(),
                              Phone=R.phone(src.get("Phone", ""))[0].replace("+1-", "(").replace("-", ") ", 1)
                              if src.get("Phone") else ""))
            log.append({"row": len(dirty), "field": "(duplicate)", "from": "", "to": src["Email"],
                        "edit": "the same person entered again as a new contact"})
        write_csv(d / "lic_contacts_dirty.csv", dirty)
        if not ct.ask(f"Write {len(log)} messy values into Salesforce (rehearsal)",
                      f"Updates {sum(1 for r in dirty if r['Id'])} contacts and inserts {sum(1 for r in dirty if not r['Id'])} duplicates in Salesforce, so the CRM really is dirty", risk="Salesforce write"):
            H.die("rejected in the Control Tower")
        run(ses, gate, "mt_lic_05_make_dirty", "write the messy values into Salesforce, so the CRM really is dirty",
            ["L-CDI-282"])
        log = [x for x in log if x["field"] not in ("(row)", "(new)")]  # (duplicate) rows stay in the list
        story(1, "ok", f"{len(log)} messy values", "Salesforce now holds messy contacts, like a real CRM",
              [{"What happened": x["edit"], "Field": x["field"], "Now in Salesforce": x["to"]} for x in log[:8]],
              ["What happened", "Field", "Now in Salesforce"])

    # 2. ingest
    story(2, "running", "", "IDMC is reading the contacts from Salesforce through the agent on this PC")
    run(ses, gate, "mt_lic_10_export", "ingest: what Salesforce holds now (kept on this PC as the 'before')",
        ["L-CDI-217", "L-CONN-108"])
    before = read_csv(d / "lic_contacts_export.csv")
    upd, ins, rej, merged = R.expected(before)
    ex, nchg = examples(before, upd)
    story(2, "ok", f"{len(before)} contacts", f"Before snapshot on this PC: {d / 'lic_contacts_export.csv'}",
          [{k: r[k] for k in SHOW} for r in before[:5]], SHOW, score=R.score(before))

    # 3. generate the mapping (live)
    generate_mapping(cfg)

    # 4-5. transform + DQ, push back
    story(4, "running", "", "The CDI mapping is cleaning and checking every contact, on the agent on this PC")
    story(5, "running", "", "Waiting for the clean records")
    if not ct.ask(f"Push {len(upd)} fixed contacts back to Salesforce",
                  f"{nchg} field fixes; rows that fail DQ are held back on this PC", risk="Salesforce write"):
        H.die("push-back rejected in the Control Tower")
    row = run(ses, gate, "mt_lic_20_import", "ingest -> rules C01-C08 -> DQ checks -> update Salesforce on Id; "
              "rows that fail DQ stay on this PC", ["L-CDI-170", "L-CONN-061", "L-CDI-282"])
    rejects = read_csv(d / "lic_rejects.csv") if (d / "lic_rejects.csv").exists() else []
    story(4, "ok", f"{nchg} fixes · {len(rejects)} failed DQ", "Each fix and the rule that made it", ex,
          ["Contact", "Field", "Your file", "Rule", "Clean"])
    story(5, "ok", f"{len(upd)} records pushed back", f"Fixed records written to Salesforce (job ok rows: "
          f"{row.get('successTargetRows') if row else '?'}). Rows that failed DQ stay on this PC in lic_rejects.csv",
          [{"Row": r.get("row_no"), "DQ result": r.get("reject_reason"), "E-mail": r.get("raw_Email")}
           for r in rejects[:8]], ["Row", "DQ result", "E-mail"])

    # 6. prove
    story(6, "running", "", "IDMC is reading Salesforce back to check every value")
    run(ses, gate, "mt_lic_30_readback", "read back after every write: the CRM is the proof", ["L-CDI-059"])
    after = {r["Id"]: r for r in read_csv(d / "lic_contacts_after.csv")}
    bef = {r["Id"]: r for r in before}
    fails, ba = [], []
    for c in upd:
        got = after.get(c["Id"])
        if not got:
            fails.append({"contact": c["Email"], "field": "(missing)", "expected": "present", "got": ""})
            continue
        for k in SHOW:
            if (got.get(k) or "") != (c.get(k) or ""):
                fails.append({"contact": c["Email"], "field": k, "expected": c.get(k), "got": got.get(k)})
            if (bef[c["Id"]].get(k) or "") != (got.get(k) or ""):
                ba.append({"Contact": f"{got.get('FirstName', '')} {got.get('LastName', '')}", "Field": k,
                           "Before (Salesforce)": bef[c["Id"]].get(k, ""), "After (Salesforce)": got.get(k, "")})
    total = len(upd)
    after_rows = read_csv(d / "lic_contacts_after.csv")
    story(6, "ok" if not fails else "fail", f"{total - len({f['contact'] for f in fails})}/{total} match",
          "Every value in Salesforce now equals the clean value" if not fails else "Some values differ: see the table",
          fails[:10] if fails else ba[:14],
          ["contact", "field", "expected", "got"] if fails else ["Contact", "Field", "Before (Salesforce)", "After (Salesforce)"],
          score=R.score(after_rows))
    # 7. golden record: one per real person, in Salesforce
    story(7, "running", "", "IDMC is reading the golden records back from Salesforce")
    run(ses, gate, "mt_lic_35_golden_readback", "read back the golden records the mapping upserted", ["L-CDI-059"])
    gold = read_csv(d / "lic_golden_after.csv")
    members = {}
    for r in after_rows:
        if r.get("Golden_ID__c"):
            members.setdefault(r["Golden_ID__c"], []).append(r)
    no_gid = [r for r in after_rows if not r.get("Golden_ID__c") and r.get("Id") in {c["Id"] for c in upd}]
    story(7, "ok" if gold and not no_gid else "fail",
          f"{len(after_rows)} contacts -> {len(gold)} golden",
          f"Every contact carries its Golden ID; duplicates point at the same golden record"
          + (f" ({len(no_gid)} contacts without one)" if no_gid else ""),
          [{"Golden ID": g.get("Golden_ID__c"), "Name": g.get("Name"), "E-mail": g.get("Email__c"),
            "Contacts": len(members.get(g.get("Golden_ID__c"), [])), "Match": g.get("Match_Rule__c"),
            "DQ": g.get("DQ_Score__c")} for g in sorted(gold, key=lambda g: -len(members.get(g.get("Golden_ID__c"), [])))[:12]],
          ["Golden ID", "Name", "E-mail", "Contacts", "Match", "DQ"])
    (B.HOME / "last_play.json").write_text(json.dumps({"pushed_back": len(upd), "failed_dq": len(rejects),
                                                       "mismatches": fails}, indent=1))
    ct.cmd_done(argparse.Namespace(text=f"{len(upd)} contacts fixed in Salesforce, {len(rejects)} held back by DQ, "
                                        f"{len(fails)} mismatches", status="ok" if not fails else "fail"))
    print("mismatches:", len(fails))


def cmd_seed(a):
    """Only for an org without demo contacts: load infra/sample_contacts.csv through the local agent."""
    import shutil
    cfg = B.load(B.CFG)
    shutil.copy(HERE.parent / "infra" / "sample_contacts.csv", Path(cfg["local_dir"]) / "lic_sample_contacts.csv")
    if not ct.run_id():
        ct.cmd_goal(argparse.Namespace(text="Seed the sample contacts into Salesforce"))
    ses = S.Session()
    gate = H.WriteGate(a, ses)
    gate.guard()
    run(ses, gate, "mt_lic_00_seed", "the org has no demo contacts yet; set config contact_filter to "
        "\"Email LIKE '%@example.com'\" and rebuild so the play reads them", ["L-CONN-075"])


def cmd_mess(a):
    rows, log = mess(read_csv(a.export))
    write_csv(a.out, rows)
    print(f"{len(log)} edits -> {a.out}")


def main():
    H.safe_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("run")
    p.add_argument("--keep-crm", action="store_true", help="skip the rehearsal mess; clean Salesforce as it is now")
    H.add_gate_args(p)
    p.set_defaults(f=cmd_run)
    p = sp.add_parser("seed"); H.add_gate_args(p); p.set_defaults(f=cmd_seed)
    p = sp.add_parser("mess"); p.add_argument("export"); p.add_argument("out"); p.set_defaults(f=cmd_mess)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
