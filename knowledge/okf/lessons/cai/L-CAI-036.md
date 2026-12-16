---
type: "IDMC Lesson"
title: "CAI leaves empty-string outputs out of the response: read a missing key as ''"
description: "An output whose value is the empty string does not appear in the JSON response."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-036"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI leaves empty-string outputs out of the response: read a missing key as ''

An output whose value is the empty string does not appear in the JSON response. Callers and verifiers must treat a missing key the same as `''`; a strict null-versus-empty comparison produced a false failure and an unnecessary rollback.

# Evidence

one verifier rollback caused only by null versus '' (2026-09-28)[^evidence]

[^evidence]: Field evidence
