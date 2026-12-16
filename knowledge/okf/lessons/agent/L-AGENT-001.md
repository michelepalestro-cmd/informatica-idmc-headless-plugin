---
type: "IDMC Lesson"
title: "Get the installer URL and an org-scoped install token headless"
description: "`GET <serverUrl>/api/v2/agent/installerInfo/linux64` (or `/api/v2/agent/installerInfo/<platform>`), header `icSessionId: <v2 session>`, returns `downloadUrl` and a 122-character `installToken`."
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-001"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Get the installer URL and an org-scoped install token headless

`GET <serverUrl>/api/v2/agent/installerInfo/linux64` (or `/api/v2/agent/installerInfo/<platform>`), header `icSessionId: <v2 session>`, returns `downloadUrl` and a 122-character `installToken`. The token pins the agent to the org whose session minted it, so mint it in the target org and use it fresh: the vendor guide says install tokens expire after 24 hours, and a saved token was found expired weeks later. The v3 agent paths return 404; use the v2 route. Installing still needs a shell on the host.

# Evidence

200 on three orgs (2026-07-01, 2026-07-25, 2026-09-28); a saved token found expired (2026-08-15)[^evidence]

[^evidence]: Field evidence
