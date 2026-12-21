---
type: "IDMC Lesson"
title: "Find every writer of a target field before changing a rule"
description: "One SaaS field can be written by several Informatica steps: a CAI cleanse, a CAI upsert and a batch mapping task that runs minutes later."
tags: ["cai", "law"]
x-idmc-id: "L-CAI-085"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Find every writer of a target field before changing a rule

One SaaS field can be written by several Informatica steps: a CAI cleanse, a CAI upsert and a batch mapping task that runs minutes later. Fixing only the real-time step is undone by the next batch run. List all writers, apply the same rule in each (prove the batch change with a full old-versus-new diff), and verify after the next batch run.

# Evidence

batch diff 701/701 rows with 0 changed columns, 12/12 synthetic cases, 15/15 name cases read back from the CRM (2026-09-28)[^evidence]

[^evidence]: Field evidence
