---
type: "IDMC Lesson"
title: "util:getProcessId() gives the CAI instance id for tracing"
description: "`util:getProcessId()` in an Assignment or a formula returns the running process instance id; a subprocess returns its own id."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-131"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# util:getProcessId() gives the CAI instance id for tracing

`util:getProcessId()` in an Assignment or a formula returns the running process instance id; a subprocess returns its own id. Write it into every tracking or audit event a process emits, so ledger rows join to the instances in the Application Integration Console.

# Evidence

a parent and two children returned their own ids (2026-10-08); 8,982 of 8,982 tracking events in 44 minutes carried it (2026-10-08)[^evidence]

[^evidence]: Field evidence
