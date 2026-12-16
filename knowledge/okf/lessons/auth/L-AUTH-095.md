---
type: "IDMC Lesson"
title: "Each IDMC user carries its own lockout threshold (maxLoginAttempts): read it before pointing automation at a user"
description: "`GET /public/core/v3/users` returns `maxLoginAttempts` per user, as a string, and it differs inside one org: a newly created admin user had '3' while another admin had '10' and the CAI anonymous user '3'."
tags: ["auth", "fact", "IDS_086"]
x-idmc-id: "L-AUTH-095"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Each IDMC user carries its own lockout threshold (maxLoginAttempts): read it before pointing automation at a user

`GET /public/core/v3/users` returns `maxLoginAttempts` per user, as a string, and it differs inside one org: a newly created admin user had '3' while another admin had '10' and the CAI anonymous user '3'. With 3, one stale stored password in a */5 job locks the user within minutes (IDS_086, [L-AUTH-092](../auth/L-AUTH-092.md)). Check the value of any user that unattended jobs will use, raise it where policy allows, and keep people's interactive users out of automation.

# Evidence

Users read-back in a new org (2026-10-19)[^evidence]

[^evidence]: Field evidence
