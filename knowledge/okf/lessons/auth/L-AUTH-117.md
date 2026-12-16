---
type: "IDMC Lesson"
title: "Check a v2 session before reuse: POST /api/v2/user/validSessionId"
description: "POST <serverUrl>/api/v2/user/validSessionId with header icSessionId and body {\"@type\":\"validatedToken\",\"userName\":\"<user>\",\"icToken\":\"<sessionId>\"} returns isValidToken and timeUntilExpire (minutes)."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-117"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check a v2 session before reuse: POST /api/v2/user/validSessionId

POST <serverUrl>/api/v2/user/validSessionId with header icSessionId and body {"@type":"validatedToken","userName":"<user>","icToken":"<sessionId>"} returns isValidToken and timeUntilExpire (minutes). A long-running client calls it at most every few minutes and re-logs in only when isValidToken is false, which avoids a login per request.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
