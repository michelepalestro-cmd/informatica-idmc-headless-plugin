---
type: "IDMC Lesson"
title: "One org has two id shapes: 6 characters on v2, 22 characters on v3 and identity"
description: "The v2 plane reports a 6-character org id (`<orgIdV2>`) and prefixes every v2 object id with it, followed by a type code (`0B` connection, `08` agent, `25` runtime environment; `0Z` was seen on mapping tasks)."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-048"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One org has two id shapes: 6 characters on v2, 22 characters on v3 and identity

The v2 plane reports a 6-character org id (`<orgIdV2>`) and prefixes every v2 object id with it, followed by a type code (`0B` connection, `08` agent, `25` runtime environment; `0Z` was seen on mapping tasks). The v3 and identity planes use a 22-character id (`<orgIdV3>`, returned as `orgUUID` by `/api/v2/org`). Both are correct for the same org. Use the 22-character form for `X-INFA-ORG-ID`, for CAI URN paths and the anonymous CAI tenant, and for licence lookups (`GET /public/core/v3/license/org/<id>` with the 6-character id returns `V3API_016`).

# Evidence

Read live from both planes (2026-07-26); V3API_016 with the 6-character id (2026-09-28)[^evidence]

[^evidence]: Field evidence
