---
type: "IDMC Lesson"
title: "The profiling service is scriptable, and on some pods it needs the v3 session"
description: "`https://<pod>-dqprofile.<domain>.informaticacloud.com/profiling-service/api/v1` answered to `IDS-SESSION-ID` from September 2026."
tags: ["auth", "overturned", "401"]
x-idmc-id: "L-AUTH-026"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The profiling service is scriptable, and on some pods it needs the v3 session

`https://<pod>-dqprofile.<domain>.informaticacloud.com/profiling-service/api/v1` answered to `IDS-SESSION-ID` from September 2026. On one pod it returned 401 "Exception encountered while processing JWT" to the v2 `icSessionId` and worked with the v3 login `sessionId` in the same header (8 of 8 profile jobs completed); another pod accepted the v2 id. Make the helper pick the session per org. This overturns the July reading that the profiling routes are SPA-session-only.

# Evidence

401 with the v2 id and 8/8 COMPLETED with the v3 id (2026-09-28); headless profiles with IDS-SESSION-ID (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-079](../auth/L-AUTH-079.md)
