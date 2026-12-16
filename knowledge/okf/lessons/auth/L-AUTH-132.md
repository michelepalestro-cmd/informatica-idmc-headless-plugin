---
type: "IDMC Lesson"
title: "logoutall ends every v2 REST session in the org, not just yours"
description: "`POST <serverUrl>/api/v2/user/logout` (icSessionId) ends only that v2 session (200)."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-132"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# logoutall ends every v2 REST session in the org, not just yours

`POST <serverUrl>/api/v2/user/logout` (icSessionId) ends only that v2 session (200). `POST https://<login-host>/ma/api/v2/user/logoutall` with the user's credentials in the body ends ALL v2 REST sessions for the organization, which kills every other script, agent-side caller and scheduler using v2 sessions. Never call it from shared automation; and never log out while your own requests are still executing.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
