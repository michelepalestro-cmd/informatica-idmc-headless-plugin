---
type: "IDMC Lesson"
title: "A contract-checking REST API in CAI: a Milestone step with an HTTP status returns 400 or 503 with the output fields"
description: "Validate the inputs in an Assignment (for example a `string-join` of the problems found), then a Decision."
tags: ["cai", "recipe", "400", "503"]
x-idmc-id: "L-CAI-144"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A contract-checking REST API in CAI: a Milestone step with an HTTP status returns 400 or 503 with the output fields

Validate the inputs in an Assignment (for example a `string-join` of the problems found), then a Decision. Problems: set the outputs (status, reasons), then a Milestone step `<milestone><title>...</title><httpStatus>400</httpStatus></milestone>`, which sends the reply with every output field, then End. Valid: do the work and end in a Milestone with 200, or with 503 in the fault branch when the downstream system refused the message. The caller gets the reasons in the body of the 400 and retries only a 503. Measured: a broken contract answered 400 with its field list in 4 ms of process time.

# Evidence

one process: 400 with the reasons in 4 ms, 200 after the downstream accepted; the 503 branch authored, not drilled (2026-10-09)[^evidence]

[^evidence]: Field evidence
