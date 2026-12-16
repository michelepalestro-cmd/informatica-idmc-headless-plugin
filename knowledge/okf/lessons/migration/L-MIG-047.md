---
type: "IDMC Lesson"
title: "Cutover sequence: snapshot, unbind the source, flip callers, switch CDC, bind the target, verify"
description: "On the owner's GO: (1) snapshot every source workflow binding and body, once (the rollback baseline); (2) unbind the source schedules (`POST /api/v2/workflow/<id>` with `scheduleId:null`) and read back; (3) flip the cal…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-047"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cutover sequence: snapshot, unbind the source, flip callers, switch CDC, bind the target, verify

On the owner's GO: (1) snapshot every source workflow binding and body, once (the rollback baseline); (2) unbind the source schedules (`POST /api/v2/workflow/<id>` with `scheduleId:null`) and read back; (3) flip the callers in groups; (4) stop the source CDC job and start the target job; (5) bind the target schedules, created unbound beforehand; (6) watch the first scheduled target runs; (7) scan every task detail in both orgs for task-level schedules.

# Evidence

cutover done in 21 minutes with each step read back (2026-09-28)[^evidence]

[^evidence]: Field evidence
