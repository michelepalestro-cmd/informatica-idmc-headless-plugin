---
type: "IDMC Lesson"
title: "Move a CDC stream to another org on the same slot: stop the old job, start the new one, keep the old for rollback"
description: "Deploy the new org's task ahead of time without starting it."
tags: ["dbmi-cdc", "process"]
x-idmc-id: "L-DBMI-020"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move a CDC stream to another org on the same slot: stop the old job, start the new one, keep the old for rollback

Deploy the new org's task ahead of time without starting it. At the switch, stop (do not undeploy) the old job, then start the new job on the same slot and publication. A CDC_COMBINED task with LATEST re-runs the initial unload into the existing target tables and then streams, and the merge apply keeps parity. Verify one consumer, 0 errors, and a source audit maximum equal to the warehouse's. Rollback = stop the new job and resume the old one on the same slot.

# Evidence

about 70 s to the first target write and 3 min 13 s until all 13 tables were in continuous CDC (2026-09-28)[^evidence]

[^evidence]: Field evidence
