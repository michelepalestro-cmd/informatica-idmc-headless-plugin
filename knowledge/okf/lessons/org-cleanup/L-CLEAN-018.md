---
type: "IDMC Lesson"
title: "'Objects Listing Failed: null' (500) while another session writes: retry"
description: "`GET /public/core/v3/objects` returned a one-off 500 'Objects Listing Failed: null' while a peer session was importing into the same org, and a retry worked."
tags: ["org-cleanup", "error", "500"]
x-idmc-id: "L-CLEAN-018"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Objects Listing Failed: null' (500) while another session writes: retry

`GET /public/core/v3/objects` returned a one-off 500 'Objects Listing Failed: null' while a peer session was importing into the same org, and a retry worked. Retry list calls once or twice before treating the error as real, and do not run large deletes during another session's import or cutover.

# Evidence

500, then 200 on retry (2026-09-28)[^evidence]

[^evidence]: Field evidence
