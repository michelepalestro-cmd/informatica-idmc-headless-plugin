---
type: "IDMC Lesson"
title: "Read invoke status codes as reachability markers"
description: "200: the process ran."
tags: ["cai", "error", "403", "500"]
x-idmc-id: "L-CAI-037"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read invoke status codes as reachability markers

200: the process ran. 500 carrying a downstream error (an invalid test key, a target rejecting the write): the process ran and reached the external system. 403 "User not authorized": the runtime access list blocked the caller. 404: no published process of that name for that tenant (unpublished, renamed, wrong org id or path). 400: the input contract does not match. 429: the rate window or the 10,000-activity limit. A smoke test should assert reachability rather than business success; an orchestration process that returns 200 plus a job id proves outbound CDI orchestration.

# Evidence

500, 403 and 200 edge tests (2026-07-04); 404 on a renamed process until callers switched (2026-09-26)[^evidence]

[^evidence]: Field evidence
