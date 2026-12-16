---
type: "IDMC Lesson"
title: "Unlock with an admin or a password reset, then make one confirmed attempt"
description: "An org admin can unlock the user (Administrator > Users > the user > Unlock); a password reset also unlocks, either through \"Forgot your password?\" at `https://<domain>.informaticacloud.com/identity-service/home` or Res…"
tags: ["auth", "process"]
x-idmc-id: "L-AUTH-037"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unlock with an admin or a password reset, then make one confirmed attempt

An org admin can unlock the user (Administrator > Users > the user > Unlock); a password reset also unlocks, either through "Forgot your password?" at `https://<domain>.informaticacloud.com/identity-service/home` or Reset password in Administrator. A second admin is needed when the locked user is the only admin; otherwise open an Informatica support case. The org's lockout policy (Administrator > Organization > Security) may auto-unlock after a window, but sources disagree on whether locks expire and one was still active after 40 minutes. After the unlock, confirm the password in a browser once, then let one session make one attempt.

# Evidence

Reset unlocked the account and the next single login returned 200 within a minute (2026-09-28)[^evidence]

[^evidence]: Field evidence
