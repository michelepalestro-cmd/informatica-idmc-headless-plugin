---
type: "IDMC Lesson"
title: "Measurement over inference before any delete"
description: "Every delete decision rests on an enumeration, not an inference: \"no VMs, so the project is empty\" (it held live warehouse datasets), \"same size, so identical\" (different checksums), \"unmounted, so stale\" (it held the f…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-048"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measurement over inference before any delete

Every delete decision rests on an enumeration, not an inference: "no VMs, so the project is empty" (it held live warehouse datasets), "same size, so identical" (different checksums), "unmounted, so stale" (it held the fuller copy) and "the job reported success" (0-byte objects) were all false. Confirm dormant or orphan objects with a live read-only count; try to refute orphanhood by grepping every producer and consumer (other services, pipeline SQL, IDMC tasks, governance builders) and by checking task-level schedules, which only the task detail GET shows, and app endpoints that read the output. Inability to enumerate (a 403) means not deletable.

# Evidence

Four false delete verdicts overturned by measurement; 37 of 90 flagged tables refuted; one 'orphan' task had its own hourly schedule and fed an app API[^evidence]

[^evidence]: Field evidence
