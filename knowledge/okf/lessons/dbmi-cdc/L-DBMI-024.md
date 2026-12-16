---
type: "IDMC Lesson"
title: "DBMI misreads PostgreSQL fractional seconds that end in zero"
description: "PostgreSQL text trims trailing zeros (`.46035`) and DBMI stores it as `.046035`, so about 10% of timestamps are off by less than 1 s, on both the initial-load and the CDC path; whole seconds and minute or day aggregates…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI misreads PostgreSQL fractional seconds that end in zero

PostgreSQL text trims trailing zeros (`.46035`) and DBMI stores it as `.046035`, so about 10% of timestamps are off by less than 1 s, on both the initial-load and the CDC path; whole seconds and minute or day aggregates are right. Fix it downstream: in the views over the CDC tables, take an exact batch copy's timestamp when it is within 1 s of the CDC value. Worth a support case.

# Evidence

parity 0/0 on the affected marts after the view fix (2026-09-26); still present after an org move (2026-09-29)[^evidence]

[^evidence]: Field evidence
