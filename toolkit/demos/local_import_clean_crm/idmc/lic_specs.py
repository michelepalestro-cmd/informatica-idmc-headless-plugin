#!/usr/bin/env python3
"""lic_specs.py: write the three mapgen specs of the play into idmc/specs/ (offline, no login).

  m_lic_10_export     Salesforce Contact  -> lic_contacts_export.csv   (the export: what is in the CRM today)
  m_lic_20_import     lic_contacts_edited.csv -> clean (C01-C08) -> dedupe -> Router
                          UPDATE -> Salesforce Contact (Update on Id)
                          INSERT -> Salesforce Contact (Insert)
                          REJECT -> lic_rejects.csv (reason-coded; merged duplicates too)
  m_lic_30_readback   Salesforce Contact  -> lic_contacts_after.csv    (the proof: what the CRM holds now)

    python lic_specs.py [--filter "Email LIKE '%.example'"]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))   # lic_rules sits next to this file (also under python -I)
from lic_rules import COUNTRY, IN_STATES, US_STATES

STATE = Path.home() / ".idmc_toolkit" / "lic" / "state.json"
# the CDQ assets of lic_dq.py (rule input/output = Text / Output); ids from state.json once lic_dq.py has run
DQ_RULES = [("email", "Email format valid", "Email", "e-mail"), ("phone", "Phone usable", "Phone", "phone"),
            ("last", "Last name present", "LastName", "last name"),
            ("country", "Country is standard", "MailingCountry", "country"),
            ("state", "State is a full name", "MailingState", "state")]
GOLD_SF = [("Golden_ID__c", "STRING", 20, "string"), ("DQ_Score__c", "NUMERIC", 3, "double"),
           ("DQ_Issues__c", "STRING", 255, "string"), ("Golden_Survivor__c", "STRING", 5, "boolean")]
GOLD_OBJ = [("Golden_ID__c", "STRING", 20, "string"), ("Name", "STRING", 80, "string"),
            ("First_Name__c", "STRING", 40, "string"), ("Last_Name__c", "STRING", 80, "string"),
            ("Email__c", "STRING", 80, "string"), ("Phone__c", "STRING", 40, "string"),
            ("City__c", "STRING", 40, "string"), ("State__c", "STRING", 80, "string"),
            ("Country__c", "STRING", 80, "string"), ("Account_Id__c", "STRING", 18, "string"),
            ("Survivor_Contact_Id__c", "STRING", 18, "string"), ("Match_Rule__c", "STRING", 40, "string"),
            ("DQ_Score__c", "NUMERIC", 3, "double")]


def dq_ids():
    ids = (json.loads(STATE.read_text(encoding="utf-8")) if STATE.is_file() else {}).get("dq_ids", {})
    return ids

HERE = Path(__file__).resolve().parent
OUT = HERE / "specs"

SF_FIELDS = [  # name, platform type, precision, Salesforce native type
    ("Id", "STRING", 18, "id"), ("AccountId", "STRING", 18, "reference"), ("FirstName", "STRING", 40, "string"),
    ("LastName", "STRING", 80, "string"), ("Title", "STRING", 128, "string"), ("Email", "STRING", 80, "email"),
    ("Phone", "STRING", 40, "phone"), ("MailingCity", "STRING", 40, "string"), ("MailingState", "STRING", 80, "string"),
    ("MailingCountry", "STRING", 80, "string"),
]
COLS = [f[0] for f in SF_FIELDS]


def q(s):
    return "'" + s.replace("'", "''") + "'"


def nz(f):
    return f"IIF(ISNULL({f}), '', {f})"


def sp(x):
    return f"LTRIM(RTRIM(REG_REPLACE({x}, '\\s+', ' ')))"


def export_spec(name, filename, filt):
    return {
        "name": name, "taskName": "mt_" + name[2:],
        "description": f"[local import-and-clean play] Salesforce Contact -> {filename} on the local Secure Agent.",
        "nodes": [
            {"type": "source", "name": "SRC_SF_CONTACT", "conn": "SF", "object": "Contact", "sfObject": True,
             "filter": filt, "fields": [[n, t, p, nt, 0] for n, t, p, nt in SF_FIELDS]},
            {"type": "target", "name": "TGT_FILE", "conn": "FF", "object": filename, "createTarget": True,
             "fields": [[n, "STRING", 255] for n in COLS]},
        ],
        "links": [["SRC_SF_CONTACT", "TGT_FILE"]],
    }


def import_spec(filt="Email LIKE '%.example'"):
    cdec = ", ".join(f"{q(k)}, {q(v)}" for k, v in COUNTRY.items())
    sdec = ", ".join([f"{q('United States:' + k)}, {q(v)}" for k, v in US_STATES.items()]
                     + [f"{q('India:' + k)}, {q(v)}" for k, v in IN_STATES.items()])
    V = lambda n, e, t="STRING", p=255: {"name": n, "type": t, "expr": e, "kind": "VARIABLE", "prec": p}
    O = lambda n, e, t="STRING", p=255: {"name": n, "type": t, "expr": e, "prec": p}
    std = [
        V("v_n", "v_n + 1", "INTEGER", 10),
        V("v_first", sp(nz("r_FirstName"))), V("v_last", sp(nz("r_LastName"))),
        V("v_email", f"LOWER(LTRIM(RTRIM({nz('r_Email')})))"),
        V("v_email_ok", "IIF(REG_MATCH(v_email, '^[a-z0-9._%+\\-]+@[a-z0-9.\\-]+\\.[a-z]{2,}$'), 1, 0)", "INTEGER", 10),
        V("v_digits", f"REG_REPLACE({nz('r_Phone')}, '[^0-9]', '')", "STRING", 64),
        V("v_d10", "IIF(LENGTH(v_digits) = 11 AND SUBSTR(v_digits, 1, 1) = '1', SUBSTR(v_digits, 2), v_digits)", "STRING", 64),
        V("v_phone_ok", "IIF(LENGTH(v_d10) = 10 OR LENGTH(v_digits) = 0, 1, 0)", "INTEGER", 10),
        V("v_c", sp(nz("r_MailingCountry"))),
        V("v_ckey", "LTRIM(RTRIM(REG_REPLACE(UPPER(v_c), '[^A-Z ]', '')))"),
        V("v_country", f"DECODE(v_ckey, {cdec}, IIF(v_c = '', '', INITCAP(v_c)))"),
        V("v_s", sp(nz("r_MailingState"))),
        V("v_skey", "v_country || ':' || REG_REPLACE(UPPER(v_s), '[^A-Z]', '')"),
        V("v_state", f"DECODE(v_skey, {sdec}, IIF(v_s = '', '', INITCAP(v_s)))"),
        V("v_id", f"LTRIM(RTRIM({nz('r_Id')}))", "STRING", 18),
        V("v_acct", f"LTRIM(RTRIM({nz('r_AccountId')}))", "STRING", 18),
        V("v_reason", "DECODE(TRUE, v_email_ok = 0, 'R02_EMAIL_INVALID', v_phone_ok = 0, 'R03_PHONE_UNUSABLE', "
                      "v_last = '', 'R01_LASTNAME_MISSING', v_id = '' AND v_acct = '', 'R04_NEW_WITHOUT_ACCOUNT', '')"),
        O("row_no", "v_n", "INTEGER", 10),
        O("Id", "IIF(v_id = '', NULL, v_id)", "STRING", 18), O("AccountId", "IIF(v_acct = '', NULL, v_acct)", "STRING", 18),
        O("FirstName", "IIF(v_first = UPPER(v_first) OR v_first = LOWER(v_first), INITCAP(v_first), v_first)", "STRING", 40),
        O("LastName", "IIF(v_last = UPPER(v_last) OR v_last = LOWER(v_last), INITCAP(v_last), v_last)", "STRING", 80),
        O("Title", sp(nz("r_Title")), "STRING", 128), O("Email", "v_email", "STRING", 80),
        O("Phone", "IIF(LENGTH(v_d10) = 10, '+1-' || SUBSTR(v_d10, 1, 3) || '-' || SUBSTR(v_d10, 4, 3) || '-' || "
                   "SUBSTR(v_d10, 7, 4), NULL)", "STRING", 40),
        O("MailingCity", sp(nz("r_MailingCity")), "STRING", 40),
        O("MailingState", "v_state", "STRING", 80), O("MailingCountry", "v_country", "STRING", 80),
        O("email_key", "IIF(v_email = '', NULL, v_email)", "STRING", 80),
        O("reason", "v_reason", "STRING", 40),
        O("raw_FirstName", "r_FirstName"), O("raw_LastName", "r_LastName"), O("raw_Email", "r_Email"),
        O("raw_Phone", "r_Phone"),
    ]
    prev = [
        {"name": "v_is_dup", "type": "INTEGER", "expr": "IIF(NOT ISNULL(email_key) AND email_key = v_prev_key, 1, 0)",
         "kind": "VARIABLE", "prec": 10},
        {"name": "v_prev_key", "type": "STRING", "expr": "IIF(ISNULL(email_key), '', email_key)", "kind": "VARIABLE",
         "prec": 80},
        {"name": "is_dup", "type": "INTEGER", "expr": "v_is_dup", "prec": 10},
        {"name": "reject_reason", "type": "STRING", "prec": 40,
         "expr": "IIF(v_is_dup = 1, 'M01_MERGED_INTO_LATER_ROW', reason)"},
    ]
    sf_t = lambda names: [[n, t, p, nt] for n, t, p, nt in SF_FIELDS if n in names]
    upd = ["Id", "FirstName", "LastName", "Title", "Email", "Phone", "MailingCity", "MailingState", "MailingCountry"]
    ins = ["AccountId"] + upd[1:]
    rej = ["row_no", "reject_reason", "Id", "raw_FirstName", "raw_LastName", "raw_Email", "raw_Phone"]
    return {
        "name": "m_lic_20_import", "taskName": "mt_lic_20_import",
        "description": "[local import-and-clean play] Salesforce Contact (dirty) -> IDMC cleaning rules C01-C08 "
                       "-> the fixed records pushed back to Salesforce (update on Id) + a reason-coded reject file on this PC.",
        "nodes": [
            {"type": "source", "name": "SRC_SF_CONTACT", "conn": "SF", "object": "Contact", "sfObject": True,
             "filter": filt, "fields": [[n, t, p, nt, 0] for n, t, p, nt in SF_FIELDS]},
            {"type": "expression", "name": "EXP_IN", "fields": [
                {"name": "r_" + n, "type": "STRING", "expr": n, "prec": p} for n, t, p, nt in SF_FIELDS]},
            {"type": "expression", "name": "EXP_CLEAN", "fields": std},
            {"type": "sorter", "name": "SRT_LATEST_FIRST", "keys": ["email_key", "-row_no"]},
            {"type": "expression", "name": "EXP_DEDUP", "fields": prev},
            {"type": "router", "name": "RTR_ROUTE", "groups": [
                ["UPDATE", "is_dup = 0 AND reason = '' AND NOT ISNULL(Id)"],
                ["INSERT", "is_dup = 0 AND reason = '' AND ISNULL(Id)"]]},
            {"type": "target", "name": "TGT_SF_UPDATE", "conn": "SF", "object": "Contact", "op": "Update",
             "updateColumns": ["Id"], "fields": sf_t(upd)},
            {"type": "target", "name": "TGT_SF_INSERT", "conn": "SF", "object": "Contact", "op": "Insert",
             "fields": sf_t(ins)},
            {"type": "target", "name": "TGT_REJECTS", "conn": "FF", "object": "lic_rejects.csv", "createTarget": True,
             "fields": [[n, "STRING", 255] for n in rej]},
        ],
        "links": [
            ["SRC_SF_CONTACT", "EXP_IN"], ["EXP_IN", "EXP_CLEAN", ["r_" + n for n in COLS]], ["EXP_CLEAN", "SRT_LATEST_FIRST"], ["SRT_LATEST_FIRST", "EXP_DEDUP"],
            ["EXP_DEDUP", "RTR_ROUTE"],
            ["RTR_ROUTE.UPDATE", "TGT_SF_UPDATE", upd],
            ["RTR_ROUTE.INSERT", "TGT_SF_INSERT", ins],
            ["RTR_ROUTE.DEFAULT1", "TGT_REJECTS", rej],
        ],
    }


def golden_spec(filt="Email LIKE '%.example'"):
    """m_lic_20_import with CDQ + golden record: clean (C01-C08) -> cleanse asset (name key) -> 5 rule specs on the
    raw values (what was wrong) and 5 on the clean values (DQ score) -> match key -> survivorship -> golden id,
    all written back to Salesforce: Contact (+ Golden_ID__c, DQ_Score__c, DQ_Issues__c, Golden_Survivor__c) and
    Golden_Contact__c (Upsert on Golden_ID__c). Duplicates are tagged with their golden id, never deleted."""
    base = import_spec(filt)
    ids = dq_ids()
    nodes = {n["name"]: n for n in base["nodes"]}
    clean = nodes["EXP_CLEAN"]["fields"]
    clean += [{"name": "raw_MailingState", "type": "STRING", "expr": "r_MailingState", "prec": 255},
              {"name": "raw_MailingCountry", "type": "STRING", "expr": "r_MailingCountry", "prec": 255},
              {"name": "Text", "type": "STRING", "expr": "v_first || ' ' || v_last", "prec": 255}]
    O = lambda n, e, t="STRING", p=255: dict({"name": n, "type": t, "expr": e, "prec": p}, **({"scale": 0} if t == "NUMERIC" else {}))
    V = lambda n, e, t="STRING", p=255: dict(O(n, e, t, p), kind="VARIABLE")
    cfg = json.loads((STATE.parent / "config.json").read_text(encoding="utf-8")) if (STATE.parent / "config.json").is_file() else {}
    path = f"/Explore/{cfg.get('project', 'Local Import Clean')}/{cfg.get('folder', 'CRM Play')}"
    asset = lambda short, kind="RULE_SPECIFICATION": {"guid": ids.get("LIC - " + short, "<run lic_dq.py>"),
                                                     "name": "LIC - " + short, "type": kind, "path": path}
    out, links, assets = [], [], [asset("Standardize name for matching", "CLEANSE")]
    out.append({"type": "cleanse", "name": "CLN_NAME", "asset": assets[0]["guid"],
                "fields": [["Text", "STRING", 255]]})
    prev = "CLN_NAME"
    links += [["EXP_CLEAN", "CLN_NAME"]]
    i = 0
    for when, pre in (("b", "raw_"), ("a", "")):
        for key, short, field, _ in DQ_RULES:
            i += 1
            rs, ex = f"RS_{when.upper()}_{key.upper()}", f"EXP_{when.upper()}_{key.upper()}"
            src = pre + field if pre and field in ("Email", "Phone", "LastName", "MailingState", "MailingCountry") else field
            out.append({"type": "rulespec", "name": rs, "asset": asset(short)["guid"], "inputs": [["Text", "STRING", 255]],
                        "map": {"Text": src}})
            out.append({"type": "expression", "name": ex, "fields": [O(f"{when}_{key}", "Output", p=10)]})
            links.append([prev, rs] if i == 1 else [prev, rs, {"exclude": ["Output"]}])
            links.append([rs, ex])
            prev = ex
            if asset(short) not in assets:
                assets.append(asset(short))
    n_ok = " + ".join(f"IIF(a_{k} = 'VALID', 1, 0)" for k, *_ in DQ_RULES)
    issues = " || ".join(f"IIF(b_{k} = 'INVALID', '; {lbl}', '')" for k, _, _, lbl in DQ_RULES)
    fill = " + ".join(f"IIF(ISNULL({f}) OR {f} = '', 0, 1)" for f in ("FirstName", "LastName", "Email", "Phone",
                                                                      "MailingCity", "MailingState", "MailingCountry"))
    out.append({"type": "expression", "name": "EXP_GOLDEN_KEYS", "fields": [
        V("v_iss", issues), V("v_name_key", "LTRIM(RTRIM(REG_REPLACE(Text_CLN_NAME, '[^A-Z ]', '')))"),
        O("dq_score", f"ROUND(100 * ({n_ok}) / {len(DQ_RULES)})", "NUMERIC", 3),
        O("dq_found", "IIF(LENGTH(v_iss) > 0, 'Fixed: ' || SUBSTR(v_iss, 3), 'No issues')"),
        O("completeness", fill, "INTEGER", 10),
        O("match_rule", "IIF(ISNULL(email_key), 'Same name + account', 'Same e-mail')", p=40),
        O("match_key", "IIF(ISNULL(email_key), 'N:' || v_name_key || '|' || IIF(ISNULL(AccountId), '', AccountId), "
                       "'E:' || email_key)", p=200),
        O("golden_id", "'G-' || UPPER(SUBSTR(MD5(IIF(ISNULL(email_key), 'N:' || v_name_key || '|' || "
                       "IIF(ISNULL(AccountId), '', AccountId), 'E:' || email_key)), 1, 10))", p=20)]})
    links.append([prev, "EXP_GOLDEN_KEYS"])
    # survivorship: per match key the latest row wins (same rule as lic_rules.expected), ties -> most complete
    srt = dict(nodes["SRT_LATEST_FIRST"], name="SRT_SURVIVORSHIP", keys=["match_key", "-row_no", "-completeness"])
    dedup = nodes["EXP_DEDUP"]
    dedup["fields"] = [
        V("v_is_dup", "IIF(match_key = v_prev_key, 1, 0)", "INTEGER", 10), V("v_prev_key", "match_key", p=200),
        O("is_dup", "v_is_dup", "INTEGER", 10),
        O("reject_reason", "IIF(v_is_dup = 1, 'M01_MERGED_INTO_' || golden_id, reason)", p=60),
        O("Golden_ID__c", "golden_id", p=20), O("DQ_Score__c", "dq_score", "NUMERIC", 3),
        O("DQ_Issues__c", "IIF(v_is_dup = 1, 'Duplicate of golden record ' || golden_id || '; ' || dq_found, dq_found)"),
        O("Golden_Survivor__c", "IIF(v_is_dup = 1, 'false', 'true')", p=5),
        O("Name", "SUBSTR(FirstName || ' ' || LastName, 1, 80)", p=80), O("First_Name__c", "FirstName", p=40),
        O("Last_Name__c", "LastName", p=80), O("Email__c", "Email", p=80), O("Phone__c", "Phone", p=40),
        O("City__c", "MailingCity", p=40), O("State__c", "MailingState", p=80), O("Country__c", "MailingCountry", p=80),
        O("Account_Id__c", "AccountId", p=18), O("Survivor_Contact_Id__c", "Id", p=18),
        O("Match_Rule__c", "match_rule", p=40)]
    sf_t = lambda names: [[n, t, p, nt] + ([0] if t == "NUMERIC" else []) for n, t, p, nt in SF_FIELDS + GOLD_SF
                          if n in names]
    g = [f[0] for f in GOLD_SF]
    upd = ["Id", "FirstName", "LastName", "Title", "Email", "Phone", "MailingCity", "MailingState", "MailingCountry"] + g
    ins = ["AccountId"] + upd[1:]
    mrg = ["Id"] + g
    gold = [f[0] for f in GOLD_OBJ]
    rej = ["row_no", "reject_reason", "Id", "Golden_ID__c", "raw_FirstName", "raw_LastName", "raw_Email", "raw_Phone"]
    rtr = {"type": "router", "name": "RTR_ROUTE", "groups": [
        ["UPDATE", "is_dup = 0 AND reason = '' AND NOT ISNULL(Id)"],
        ["INSERT", "is_dup = 0 AND reason = '' AND ISNULL(Id)"],
        ["MERGED", "is_dup = 1 AND NOT ISNULL(Id)"],
        ["GOLDEN", "is_dup = 0 AND reason = ''"]]}
    tg = [
        {"type": "target", "name": "TGT_SF_UPDATE", "conn": "SF", "object": "Contact", "op": "Update",
         "updateColumns": ["Id"], "fields": sf_t(upd)},
        {"type": "target", "name": "TGT_SF_INSERT", "conn": "SF", "object": "Contact", "op": "Insert", "fields": sf_t(ins)},
        {"type": "target", "name": "TGT_SF_TAG_DUPLICATE", "conn": "SF", "object": "Contact", "op": "Update",
         "updateColumns": ["Id"], "fields": sf_t(mrg)},
        {"type": "target", "name": "TGT_SF_GOLDEN", "conn": "SF", "object": "Golden_Contact__c", "op": "Upsert",
         "updateColumns": ["Golden_ID__c"], "fields": [[n, t, p, nt] + ([0] if t == "NUMERIC" else []) for n, t, p, nt in GOLD_OBJ]},
        {"type": "target", "name": "TGT_REJECTS", "conn": "FF", "object": "lic_rejects.csv", "createTarget": True,
         "fields": [[n, "STRING", 255] for n in rej]}]
    base["nodes"] = [nodes["SRC_SF_CONTACT"], nodes["EXP_IN"], nodes["EXP_CLEAN"]] + out + [srt, dedup, rtr] + tg
    base["links"] = ([["SRC_SF_CONTACT", "EXP_IN"], ["EXP_IN", "EXP_CLEAN", ["r_" + n for n in COLS]]] + links +
                     [["EXP_GOLDEN_KEYS", "SRT_SURVIVORSHIP"], ["SRT_SURVIVORSHIP", "EXP_DEDUP"], ["EXP_DEDUP", "RTR_ROUTE"],
                      ["RTR_ROUTE.UPDATE", "TGT_SF_UPDATE", upd], ["RTR_ROUTE.INSERT", "TGT_SF_INSERT", ins],
                      ["RTR_ROUTE.MERGED", "TGT_SF_TAG_DUPLICATE", mrg], ["RTR_ROUTE.GOLDEN", "TGT_SF_GOLDEN", gold],
                      ["RTR_ROUTE.DEFAULT1", "TGT_REJECTS", rej]])
    base["assets"] = assets
    base["description"] = ("[local import-and-clean play] Salesforce Contact (dirty) -> CDI cleaning C01-C08 -> CDQ "
                           "cleanse (name key) + 10 rule-spec checks (before/after) -> match + survivorship -> golden "
                           "id -> Salesforce: Contact (clean values + Golden ID + DQ score), duplicates tagged, "
                           "Golden_Contact__c upserted; rejects to a file on this PC.")
    return base


def readback_spec(filt):
    s = export_spec("m_lic_30_readback", "lic_contacts_after.csv", filt)
    s["nodes"][0]["fields"] += [[n, t, p, nt, 0] for n, t, p, nt in GOLD_SF]
    s["nodes"][1]["fields"] += [[n, "STRING", 255] for n, *_ in GOLD_SF]
    return s


def golden_readback_spec():
    return {
        "name": "m_lic_35_golden_readback", "taskName": "mt_lic_35_golden_readback",
        "description": "[local import-and-clean play] proof: Salesforce Golden_Contact__c -> lic_golden_after.csv.",
        "nodes": [
            {"type": "source", "name": "SRC_SF_GOLDEN", "conn": "SF", "object": "Golden_Contact__c", "sfObject": True,
             "fields": [[n, t, p, nt, 0] for n, t, p, nt in GOLD_OBJ]},
            {"type": "target", "name": "TGT_FILE", "conn": "FF", "object": "lic_golden_after.csv", "createTarget": True,
             "fields": [[n, "STRING", 255] for n, *_ in GOLD_OBJ]}],
        "links": [["SRC_SF_GOLDEN", "TGT_FILE"]],
    }


def seed_spec():
    """Optional: load the generic sample (infra/sample_contacts.csv, copied into the local folder) into Salesforce."""
    cols = [n for n in COLS if n not in ("Id", "AccountId")]
    return {
        "name": "m_lic_00_seed", "taskName": "mt_lic_00_seed",
        "description": "[local import-and-clean play] optional seed: the generic sample contacts -> Salesforce Contact.",
        "nodes": [
            {"type": "source", "name": "SRC_SAMPLE", "conn": "FF", "object": "lic_sample_contacts.csv",
             "fields": [[n, "STRING", 255] for n in cols]},
            {"type": "target", "name": "TGT_SF_CONTACT", "conn": "SF", "object": "Contact", "op": "Insert",
             "fields": [[n, t, p, nt] for n, t, p, nt in SF_FIELDS if n in cols]},
        ],
        "links": [["SRC_SAMPLE", "TGT_SF_CONTACT"]],
    }


def dirty_spec():
    """Rehearsal setup: write the messy values (lic_contacts_dirty.csv on this PC) INTO Salesforce, so the CRM
    really holds dirty data that the import mapping then ingests and fixes."""
    upd = ["Id", "FirstName", "LastName", "Title", "Email", "Phone", "MailingCity", "MailingState", "MailingCountry"]
    return {
        "name": "m_lic_05_make_dirty", "taskName": "mt_lic_05_make_dirty",
        "description": "[local import-and-clean play] rehearsal setup: messy values from this PC -> Salesforce Contact.",
        "nodes": [
            {"type": "source", "name": "SRC_DIRTY", "conn": "FF", "object": "lic_contacts_dirty.csv",
             "fields": [[n, "STRING", 255] for n in COLS]},
            {"type": "router", "name": "RTR_EXISTING_OR_DUPLICATE", "groups": [
                ["EXISTING", "LENGTH(LTRIM(RTRIM(Id))) > 0"]]},
            {"type": "target", "name": "TGT_SF_UPDATE", "conn": "SF", "object": "Contact", "op": "Update",
             "updateColumns": ["Id"], "fields": [[n, t, p, nt] for n, t, p, nt in SF_FIELDS if n in upd]},
            {"type": "target", "name": "TGT_SF_INSERT_DUPLICATE", "conn": "SF", "object": "Contact", "op": "Insert",
             "fields": [[n, t, p, nt] for n, t, p, nt in SF_FIELDS if n != "Id"]},
        ],
        "links": [["SRC_DIRTY", "RTR_EXISTING_OR_DUPLICATE"], ["RTR_EXISTING_OR_DUPLICATE.EXISTING", "TGT_SF_UPDATE", upd],
                  ["RTR_EXISTING_OR_DUPLICATE.DEFAULT1", "TGT_SF_INSERT_DUPLICATE", [c for c in COLS if c != "Id"]]],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--filter", default="Email LIKE '%.example'",
                    help="SOQL WHERE condition that selects the demo contacts")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    specs = [seed_spec(), dirty_spec(), export_spec("m_lic_10_export", "lic_contacts_export.csv", a.filter),
             golden_spec(a.filter),
             readback_spec(a.filter), golden_readback_spec()]
    for s in specs:
        (OUT / f"{s['name']}.json").write_text(json.dumps(s, indent=1), encoding="utf-8")
        print("wrote", OUT / f"{s['name']}.json")


if __name__ == "__main__":
    main()
