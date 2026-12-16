---
type: "IDMC Lesson"
title: "IDS_086 is the only lock code; IDS_085, UI_10000 and a 400 mean the credential or the host is wrong"
description: "`IDS_086` \"User account is locked."
tags: ["auth", "error", "400", "401", "403", "IDS_085", "IDS_086", "UI_10000"]
x-idmc-id: "L-AUTH-034"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDS_086 is the only lock code; IDS_085, UI_10000 and a 400 mean the credential or the host is wrong

`IDS_086` "User account is locked. Contact your organization administrator." (401 on the v3 login) means locked. `IDS_085` "User name or password is not valid" (400 on the v3 login) means a bad or placeholder password, a truncated user name, or valid credentials sent to the wrong login domain; the v2 login answers the same case with `403 UI_10000` and the identity-service Login with 400. Once a lock ages out, a wrong stored password flips the code from `IDS_086` to `IDS_085`.

# Evidence

IDS_086 until an admin unlock (2026-08-18/19, 2026-09-28); IDS_085 at the wrong domain (2026-09-22); v2 403 UI_10000, v3 400 and identity 400 for one rejected credential (2026-08-18); truncated user name (2026-09-20)[^evidence]

[^evidence]: Field evidence
