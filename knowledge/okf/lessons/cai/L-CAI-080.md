---
type: "IDMC Lesson"
title: "A CAI 500 can simply be the target rejecting the write"
description: "CAI surfaces a downstream failure as a plain 500 from the process endpoint."
tags: ["cai", "error", "500"]
x-idmc-id: "L-CAI-080"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI 500 can simply be the target rejecting the write

CAI surfaces a downstream failure as a plain 500 from the process endpoint. Check the target system's response first; in one case every insert failed with Salesforce `STORAGE_LIMIT_EXCEEDED` because the target org was full, and the process answered 500 for about two hours until space was freed.

# Evidence

500s with STORAGE_LIMIT_EXCEEDED behind them (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
