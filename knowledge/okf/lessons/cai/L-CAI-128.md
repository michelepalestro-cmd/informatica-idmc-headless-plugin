---
type: "IDMC Lesson"
title: "A REST service-connector action's requestTimeout is in seconds"
description: "The action attribute `requestTimeout` is the designer's 'Request Timeout in seconds': `requestTimeout=\"10000\"` means 10,000 s, so effectively no timeout (a 12 s answer was simply waited for)."
tags: ["cai", "gotcha", "HTTP 500"]
x-idmc-id: "L-CAI-128"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A REST service-connector action's requestTimeout is in seconds

The action attribute `requestTimeout` is the designer's 'Request Timeout in seconds': `requestTimeout="10000"` means 10,000 s, so effectively no timeout (a 12 s answer was simply waited for). With `requestTimeout="10"` a 15 s answer timed out after 10 s and the step returned HTTP 500 (with failOnError false, [L-CAI-129](../cai/L-CAI-129.md)), which a retry loop treats like any 5xx; the idempotent target answered the retry as a duplicate because the first call had been applied.

# Evidence

a 12 s answer accepted with 10000; a 10 s timeout, a retry and a duplicate answer with 10 (2026-10-08)[^evidence]

[^evidence]: Field evidence
