---
type: "IDMC Lesson"
title: "validSessionId: timeUntilExpire drops to 0 under one minute; re-login at 0, not at isValidToken=false"
description: "`POST <serverUrl>/api/v2/user/validSessionId` body {\"@type\":\"validatedToken\",\"userName\",\"icToken\":<session id or JWT>} returns timeUntilExpire in whole minutes and isValidToken."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-126"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# validSessionId: timeUntilExpire drops to 0 under one minute; re-login at 0, not at isValidToken=false

`POST <serverUrl>/api/v2/user/validSessionId` body {"@type":"validatedToken","userName","icToken":<session id or JWT>} returns timeUntilExpire in whole minutes and isValidToken. The vendor note: timeUntilExpire becomes 0 when less than one minute remains, and isValidToken only turns false after expiry, so re-authenticate when timeUntilExpire is 0. The same call validates JWT-type sessions. Refines [L-AUTH-117](../auth/L-AUTH-117.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
