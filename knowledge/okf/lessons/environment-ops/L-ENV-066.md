---
type: "IDMC Lesson"
title: "Delete Mailpit messages through its HTTP API and verify the count"
description: "A `wget --method=DELETE` to Mailpit's search endpoint from inside another container returned without an error but deleted nothing."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-066"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete Mailpit messages through its HTTP API and verify the count

A `wget --method=DELETE` to Mailpit's search endpoint from inside another container returned without an error but deleted nothing. `DELETE /api/v1/messages` with the JSON body `{"IDs": [...]}`, taking the IDs from `GET /api/v1/search?query=to:<address>`, works. Re-run the search afterwards and expect 0.

# Evidence

44, 10 and 2 test messages survived the in-container call; the API delete left 0 (2026-09-30)[^evidence]

[^evidence]: Field evidence
