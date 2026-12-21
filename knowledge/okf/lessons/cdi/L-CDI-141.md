---
type: "IDMC Lesson"
title: "Consolidation parity: parity-only dataset, original SQL at the same moment, idempotency double run"
description: "Build the new mappings in a separate folder, writing only to a parity dataset, and check at run time that no task target points at a live dataset."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-141"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Consolidation parity: parity-only dataset, original SQL at the same moment, idempotency double run

Build the new mappings in a separate folder, writing only to a parity dataset, and check at run time that no task target points at a live dataset. Compare each new target with the **original** task SQL run at the same moment (upstream references repointed), using two-way `EXCEPT DISTINCT`. Then run everything twice in stage order and compare run 1 with run 2, run-time columns excluded. Exclude parity datasets and `_v2` names from freshness and health checks meanwhile. Count a parity verdict only from runs that ended in state 1 AND rewrote the compared table: check that each table's `last_modified_time` is at or after the start of the run that should have produced it, record run id, state, start time and the table's last-modified time next to each diff, and treat a missing or older last-modified as 'not tested', never as 'no difference'. A mapping that failed with Java heap OOM on both test runs was reported idempotent and 0-diff because the compare read the tables of an earlier good run; it then failed 3 of 3 live runs.

# Evidence

11 mappings: two-way EXCEPT DISTINCT = 0, and run 1 = run 2; a false 0-diff read from stale tables caught (2026-09-29)[^evidence]

[^evidence]: Field evidence
