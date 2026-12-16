"""lic_rules.py: the cleaning rules of the local import-and-clean play, in ONE place.

The same table drives three things, so they can never drift apart:
  1. the IDMC expressions in the import mapping (lic_specs.py turns them into DECODE / REG_REPLACE expressions),
  2. the Python reference cleaner (expected()), which predicts what Salesforce must hold after the run,
  3. the rule list the Control Tower shows ("why this value changed").
IDMC does the cleaning at run time; Python only predicts and checks it (blueprint rule 5).
"""
from __future__ import annotations

import re

US_STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky",
    "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire",
    "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota",
    "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia",
    "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming",
}
# Indian states seen in CRM exports (Salesforce state picklists validate the full name)
IN_STATES = {"KA": "Karnataka", "MH": "Maharashtra", "TN": "Tamil Nadu", "TS": "Telangana", "TG": "Telangana",
             "DL": "Delhi", "HR": "Haryana", "UP": "Uttar Pradesh", "GJ": "Gujarat", "KL": "Kerala"}
COUNTRY = {  # upper-cased, punctuation-free spelling -> the Salesforce country picklist value
    "US": "United States", "USA": "United States", "UNITED STATES": "United States",
    "UNITED STATES OF AMERICA": "United States", "AMERICA": "United States",
    "IN": "India", "IND": "India", "INDIA": "India", "BHARAT": "India",
    "UK": "United Kingdom", "GB": "United Kingdom", "GREAT BRITAIN": "United Kingdom", "ENGLAND": "United Kingdom",
    "UNITED KINGDOM": "United Kingdom", "PL": "Poland", "POLAND": "Poland", "POLSKA": "Poland",
    "IL": "Israel", "ISRAEL": "Israel", "IE": "Ireland", "IRELAND": "Ireland", "FR": "France", "FRANCE": "France",
    "DE": "Germany", "GERMANY": "Germany", "DEUTSCHLAND": "Germany", "AE": "United Arab Emirates",
    "UAE": "United Arab Emirates", "UNITED ARAB EMIRATES": "United Arab Emirates", "CA": "Canada", "CANADA": "Canada",
}

RULES = [
    ("C01", "Names", "trim, collapse spaces; a name typed all lower or all upper is capitalised (JOHN -> John)"),
    ("C02", "Email", "trim and lower-case; must look like name@example.com, else the row is rejected"),
    ("C03", "Phone", "keep the digits; 10 digits (or 11 starting with 1) -> +1-NNN-NNN-NNNN, else rejected"),
    ("C04", "Country", "map spellings and codes to the Salesforce picklist value (USA -> United States)"),
    ("C05", "State", "map codes to the full name the picklist accepts (TX -> Texas, KA -> Karnataka)"),
    ("C06", "Title", "trim and collapse spaces"),
    ("C07", "Duplicates", "same e-mail twice in the file: the LAST row wins, the earlier ones are merged away"),
    ("C08", "Required", "LastName must be present; a new contact (no Id) needs an AccountId"),
]


def _sp(s):
    return re.sub(r"\s+", " ", (s or "").strip())


def initcap(s):
    """IDMC INITCAP: first letter of each word upper, the rest lower; words split on non-alphanumerics."""
    return re.sub(r"[A-Za-z0-9]+", lambda m: m.group(0)[0].upper() + m.group(0)[1:].lower(), s)


def recase(s):
    """Re-case a name only when it was typed all lower or all upper; McDonald or DeSouza stay as typed."""
    return initcap(s) if s in (s.upper(), s.lower()) else s


def country(v):
    k = re.sub(r"[^A-Z ]", "", _sp(v).upper()).strip()
    return COUNTRY.get(k, initcap(_sp(v)) if v and v.strip() else "")


def state(v, ctry):
    s = _sp(v)
    k = re.sub(r"[^A-Z]", "", s.upper())
    if ctry == "United States" and k in US_STATES:
        return US_STATES[k]
    if ctry == "India" and k in IN_STATES:
        return IN_STATES[k]
    return initcap(s) if s else ""


EMAIL_RE = re.compile(r"^[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]{2,}$")


def phone(v):
    d = re.sub(r"[^0-9]", "", v or "")
    if len(d) == 11 and d[0] == "1":
        d = d[1:]
    return (f"+1-{d[:3]}-{d[3:6]}-{d[6:]}", True) if len(d) == 10 else ("", not d)


def clean_row(r):
    c = dict(r)
    c["FirstName"] = recase(_sp(r.get("FirstName")))
    c["LastName"] = recase(_sp(r.get("LastName")))
    c["Email"] = (r.get("Email") or "").strip().lower()
    c["Title"] = _sp(r.get("Title"))
    c["MailingCountry"] = country(r.get("MailingCountry"))
    c["MailingState"] = state(r.get("MailingState"), c["MailingCountry"])
    c["MailingCity"] = _sp(r.get("MailingCity"))
    c["Phone"], phone_ok = phone(r.get("Phone"))
    reasons = []
    if not EMAIL_RE.match(c["Email"]):
        reasons.append("R02_EMAIL_INVALID")
    if not phone_ok:
        reasons.append("R03_PHONE_UNUSABLE")
    if not c["LastName"]:
        reasons.append("R01_LASTNAME_MISSING")
    if not (r.get("Id") or "").strip() and not (r.get("AccountId") or "").strip():
        reasons.append("R04_NEW_WITHOUT_ACCOUNT")
    return c, reasons


def expected(rows):
    """rows = the edited file in order. Returns (updates, inserts, rejects, merged) as the import mapping must."""
    cleaned = []
    for i, r in enumerate(rows, 1):
        c, why = clean_row(r)
        cleaned.append((i, c, why, r))
    last = {}
    for i, c, why, _ in cleaned:
        if c["Email"]:
            last[c["Email"]] = i
    updates, inserts, rejects, merged = [], [], [], []
    for i, c, why, raw in cleaned:
        if c["Email"] and last[c["Email"]] != i:
            merged.append({"row": i, "Email": c["Email"], "kept_row": last[c["Email"]]})
            continue
        if why:
            rejects.append({"row": i, "reason": why[0], **{k: raw.get(k, "") for k in ("Id", "FirstName", "LastName", "Email", "Phone")}})
        elif (c.get("Id") or "").strip():
            updates.append(c)
        else:
            inserts.append(c)
    return updates, inserts, rejects, merged


RULE_OF = {"FirstName": "Fix name case and spaces", "LastName": "Fix name case and spaces",
           "Email": "Lower-case, trim e-mail", "Phone": "One phone format", "MailingCountry": "Standard country name",
           "MailingState": "Full state name", "Title": "Trim title / newer value wins"}
STAGES = {  # stage -> (name, where it happens)
    1: ("Dirty CRM", "Salesforce"),
    2: ("Ingest", "Salesforce  ->  agent on your PC"),
    3: ("Generate the mapping", "Claude + mapgen on your PC  ->  IDMC"),
    4: ("Transform + DQ", "CDI mapping on the agent on your PC"),
    5: ("Push back", "Agent on your PC  ->  Salesforce"),
    6: ("Prove", "Salesforce read back: before and after"),
    7: ("Golden record", "CDQ match + survivorship -> Salesforce Golden_Contact__c"),
}


PHONE_STD = re.compile(r"^\+1-\d{3}-\d{3}-\d{4}$")


def score(rows):
    """Data-quality scorecard: % of contacts that pass each check (the same rules the mapping enforces)."""
    n = len(rows) or 1
    std_c = set(COUNTRY.values())
    emails = [(r.get("Email") or "") for r in rows]
    dup = sum(1 for e in emails if e and emails.count(e) + sum(1 for x in emails if x.strip().lower() == e.strip().lower() and x != e) > 1)
    checks = {
        "E-mail valid": lambda r: bool(EMAIL_RE.match(r.get("Email") or "")),
        "Phone standard": lambda r: not r.get("Phone") or bool(PHONE_STD.match(r["Phone"])),
        "Name case + spaces": lambda r: all(recase(_sp(r.get(k))) == (r.get(k) or "") for k in ("FirstName", "LastName")),
        "Country standard": lambda r: not r.get("MailingCountry") or r["MailingCountry"] in std_c,
        "State full name": lambda r: state(r.get("MailingState"), r.get("MailingCountry")) == (r.get("MailingState") or ""),
        "Required fields": lambda r: bool((r.get("LastName") or "").strip()),
    }
    out = [{"dim": k, "pct": round(100 * sum(1 for r in rows if f(r)) / n)} for k, f in checks.items()]
    out.append({"dim": "No duplicates", "pct": round(100 * (n - dup) / n)})
    return out
