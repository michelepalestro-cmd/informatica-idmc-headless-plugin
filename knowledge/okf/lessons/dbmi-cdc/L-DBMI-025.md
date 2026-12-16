---
type: "IDMC Lesson"
title: "DBMI skips no-op UPDATEs: test CDC with a real change and revert it"
description: "An UPDATE that changes nothing is not replicated, so it proves nothing."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI skips no-op UPDATEs: test CDC with a real change and revert it

An UPDATE that changes nothing is not replicated, so it proves nothing. Make a real change and revert it (for example shift a timestamp by one microsecond and back) and time both directions.

# Evidence

22 s each way (2026-09-26)[^evidence]

[^evidence]: Field evidence
