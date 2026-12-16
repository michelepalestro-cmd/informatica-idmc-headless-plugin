#!/usr/bin/env python3
"""lic_sf_schema.py: add the golden-record fields to YOUR Salesforce org (dry run unless --execute).

  Contact.Golden_ID__c, DQ_Score__c, DQ_Issues__c, Golden_Survivor__c   written by m_lic_20_import
  Golden_Contact__c  (one row per real person; Golden_ID__c = unique external id, the Upsert key)
  Permission set LIC_Golden_Record (field + object access), assigned to the login user, so the IDMC
  connection (same user) can see and write the new fields: new fields are invisible until granted.

Uses the Metadata API upsertMetadata (idempotent: a rerun changes nothing) with the login in
~/.idmc_toolkit/lic/salesforce.txt. ONE login attempt; values are never printed.

    python lic_sf_schema.py              # plan
    python lic_sf_schema.py --execute    # create / update in Salesforce, then read back
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lic_build as B  # noqa: E402

API = "64.0"
OBJ = "Golden_Contact__c"
PERMSET = "LIC_Golden_Record"


def text(name, label, length, desc, extra=""):
    return (f"<fullName>{name}</fullName><label>{label}</label><type>Text</type><length>{length}</length>"
            f"<description>{escape(desc)}</description>{extra}")


CONTACT_FIELDS = [
    ("Contact.Golden_ID__c", text("Contact.Golden_ID__c", "Golden ID", 20,
                                  "The IDMC golden record this contact belongs to (same id on every duplicate).",
                                  "<externalId>false</externalId>")),
    ("Contact.DQ_Score__c", "<fullName>Contact.DQ_Score__c</fullName><label>DQ Score</label><type>Number</type>"
                            "<precision>3</precision><scale>0</scale><description>Percent of the IDMC data quality "
                            "rule specifications this record passes (0-100).</description>"),
    ("Contact.DQ_Issues__c", text("Contact.DQ_Issues__c", "DQ Issues", 255,
                                  "The IDMC rules this record failed before cleaning, or why it was set aside.")),
    ("Contact.Golden_Survivor__c", "<fullName>Contact.Golden_Survivor__c</fullName><label>Golden Survivor</label>"
                                   "<type>Checkbox</type><defaultValue>false</defaultValue><description>True on the "
                                   "contact whose values won survivorship for its golden record.</description>"),
]
GOLD_FIELDS = [
    (f"{OBJ}.Golden_ID__c", text(f"{OBJ}.Golden_ID__c", "Golden ID", 20, "Persistent IDMC golden id (Upsert key).",
                                 "<externalId>true</externalId><unique>true</unique><caseSensitive>false</caseSensitive>")),
    (f"{OBJ}.First_Name__c", text(f"{OBJ}.First_Name__c", "First Name", 40, "Survivor value.")),
    (f"{OBJ}.Last_Name__c", text(f"{OBJ}.Last_Name__c", "Last Name", 80, "Survivor value.")),
    (f"{OBJ}.Email__c", text(f"{OBJ}.Email__c", "Email", 80, "Survivor value (lower case, trimmed).")),
    (f"{OBJ}.Phone__c", text(f"{OBJ}.Phone__c", "Phone", 40, "Survivor value (+1-NNN-NNN-NNNN).")),
    (f"{OBJ}.City__c", text(f"{OBJ}.City__c", "City", 40, "Survivor value.")),
    (f"{OBJ}.State__c", text(f"{OBJ}.State__c", "State", 80, "Survivor value (full name).")),
    (f"{OBJ}.Country__c", text(f"{OBJ}.Country__c", "Country", 80, "Survivor value (standard name).")),
    (f"{OBJ}.Account_Id__c", text(f"{OBJ}.Account_Id__c", "Account Id", 18, "The survivor's Account.")),
    (f"{OBJ}.Survivor_Contact_Id__c", text(f"{OBJ}.Survivor_Contact_Id__c", "Survivor Contact Id", 18,
                                           "The Contact whose values won.")),
    (f"{OBJ}.Match_Rule__c", text(f"{OBJ}.Match_Rule__c", "Match Rule", 40, "How the members were matched.")),
    (f"{OBJ}.DQ_Score__c", f"<fullName>{OBJ}.DQ_Score__c</fullName><label>DQ Score</label><type>Number</type>"
                           "<precision>3</precision><scale>0</scale><description>DQ score of the golden record after "
                           "cleaning.</description>"),
]
OBJECT_XML = (f"<fullName>{OBJ}</fullName><label>Golden Contact</label><pluralLabel>Golden Contacts</pluralLabel>"
              "<nameField><label>Golden Contact Name</label><type>Text</type></nameField>"
              "<deploymentStatus>Deployed</deploymentStatus><sharingModel>ReadWrite</sharingModel>"
              "<description>One row per real person: the IDMC golden record (CDI + CDQ survivorship).</description>")


def permset_xml():
    fp = "".join(f"<fieldPermissions><editable>true</editable><field>{n}</field><readable>true</readable>"
                 "</fieldPermissions>" for n, _ in CONTACT_FIELDS + GOLD_FIELDS)
    op = (f"<objectPermissions><allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>"
          f"<allowRead>true</allowRead><modifyAllRecords>false</modifyAllRecords><object>{OBJ}</object>"
          "<viewAllRecords>true</viewAllRecords></objectPermissions>")
    return (f"<fullName>{PERMSET}</fullName><label>LIC Golden Record</label><description>Read/write the IDMC golden "
            f"record fields (local import-and-clean play).</description>{fp}{op}")


def soap(url, body, action=""):
    req = urllib.request.Request(url, data=body.encode("utf-8"), method="POST",
                                 headers={"Content-Type": "text/xml; charset=UTF-8", "SOAPAction": action or '""'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def tag(xml, name):
    m = re.search(rf"<(?:\w+:)?{name}>(.*?)</(?:\w+:)?{name}>", xml, re.S)
    return m and m.group(1)


def login(cfg, sf):
    base = cfg["salesforce"]["service_url"].split("/services/")[0]
    body = ('<?xml version="1.0" encoding="utf-8"?><env:Envelope xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" '
            'xmlns:urn="urn:partner.soap.sforce.com"><env:Body><urn:login>'
            f"<urn:username>{escape(sf['SF_USER'])}</urn:username>"
            f"<urn:password>{escape(sf['SF_PASS'] + sf.get('SF_TOKEN', ''))}</urn:password>"
            "</urn:login></env:Body></env:Envelope>")
    st, xml = soap(f"{base}/services/Soap/u/{API}", body, "login")
    if st != 200:
        sys.exit(f"Salesforce login refused (HTTP {st}): {tag(xml, 'faultstring') or xml[:200]} - fix salesforce.txt; "
                 "not retrying (lockout risk)")
    return {"sid": tag(xml, "sessionId"), "meta": tag(xml, "metadataServerUrl"), "user": tag(xml, "userId"),
            "inst": tag(xml, "serverUrl").split("/services/")[0], "org": tag(xml, "organizationId")}


def upsert(s, kind, items):
    """items: [inner xml]; Metadata API takes 10 per call"""
    out = []
    for i in range(0, len(items), 10):
        md = "".join(f'<met:metadata xsi:type="met:{kind}">{x}</met:metadata>' for x in items[i:i + 10])
        body = ('<?xml version="1.0" encoding="utf-8"?><env:Envelope xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:met="http://soap.sforce.com/2006/04/metadata">'
                f"<env:Header><met:SessionHeader><met:sessionId>{s['sid']}</met:sessionId></met:SessionHeader></env:Header>"
                f"<env:Body><met:upsertMetadata>{md}</met:upsertMetadata></env:Body></env:Envelope>")
        st, xml = soap(s["meta"], body, "upsertMetadata")
        for r in re.findall(r"<result>(.*?)</result>", xml, re.S):
            out.append((tag(r, "fullName"), tag(r, "success"), tag(r, "created"), tag(r, "message")))
        if st != 200:
            out.append((kind, "false", "", tag(xml, "faultstring") or xml[:200]))
    return out


def rest(s, method, path, body=None):
    req = urllib.request.Request(s["inst"] + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + s["sid"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"[]")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--execute", action="store_true")
    a = ap.parse_args()
    cfg = B.load(B.CFG)
    plan = [OBJ] + [n for n, _ in CONTACT_FIELDS + GOLD_FIELDS] + [f"PermissionSet {PERMSET} -> login user"]
    print("plan:\n  " + "\n  ".join(plan))
    if not a.execute:
        print("dry run: add --execute"); return 0
    s = login(cfg, B.sf_creds())
    print("Salesforce org", s["org"])
    res = upsert(s, "CustomObject", [OBJECT_XML])
    res += upsert(s, "CustomField", [x for _, x in CONTACT_FIELDS + GOLD_FIELDS])
    res += upsert(s, "PermissionSet", [permset_xml()])
    bad = [r for r in res if r[1] != "true"]
    for r in res:
        print(f"  {r[0]}: {'created' if r[2] == 'true' else 'updated' if r[1] == 'true' else 'FAILED ' + str(r[3])}")
    st, q = rest(s, "GET", f"/services/data/v{API}/query?q=SELECT+Id+FROM+PermissionSet+WHERE+Name='{PERMSET}'")
    ps = (q.get("records") or [{}])[0].get("Id")
    if ps:
        st, r = rest(s, "POST", f"/services/data/v{API}/sobjects/PermissionSetAssignment",
                     {"AssigneeId": s["user"], "PermissionSetId": ps})
        dup = st >= 400 and "DUPLICATE" in json.dumps(r)
        print("  permission set assigned" if st < 300 else "  permission set already assigned" if dup else f"  assign FAILED {r}")
    st, d = rest(s, "GET", f"/services/data/v{API}/sobjects/Contact/describe")
    have = {f["name"] for f in d.get("fields", [])}
    miss = [n.split(".")[1] for n, _ in CONTACT_FIELDS if n.split(".")[1] not in have]
    st2, d2 = rest(s, "GET", f"/services/data/v{API}/sobjects/{OBJ}/describe")
    print("read back: Contact fields", "all visible" if not miss else f"MISSING {miss}",
          f"| {OBJ} describe HTTP {st2}, {len(d2.get('fields', [])) if isinstance(d2, dict) else 0} fields")
    return 1 if bad or miss or st2 != 200 else 0


if __name__ == "__main__":
    sys.exit(main())
