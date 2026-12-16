---
type: "IDMC Lesson"
title: "An unlock does not stick while a scheduled client still holds the old password: find it from the failed-login cadence in the security log"
description: "After a password reset, an IDMC user re-locked (IDS_086) minutes after an admin unlock."
tags: ["auth", "gotcha", "IDS_086"]
x-idmc-id: "L-AUTH-092"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An unlock does not stick while a scheduled client still holds the old password: find it from the failed-login cadence in the security log

After a password reset, an IDMC user re-locked (IDS_086) minutes after an admin unlock. GET /public/core/v3/securityLog?limit=100..1000 (limit below 100 is a 400) showed USER_LOGIN_FAILED by 'System built-in user' twice every 5 minutes at hh:m0:02 and hh:m5:02, then ACCOUNT_LOCKED: the fingerprint of a */5 cron that logs in twice per run. Comparing SHA-256 prefixes of the stored passwords (never the values) located every copy of the stale one: a monitor's env file, a container env_file (needs a container recreate, not just a file edit), and a CAI app connection secret (asset/v1/update, then republish the connection). Pause the scheduled client first, then unlock, then update every copy, then re-enable; confirm with zero USER_LOGIN_FAILED afterwards. Prefer a dedicated integration user so a person's password reset cannot lock the automation.

# Evidence

failed-login cadence matched a */5 cron; after updating 3 copies and re-enabling: 0 failures, all runs green (2026-10-19)[^evidence]

[^evidence]: Field evidence
