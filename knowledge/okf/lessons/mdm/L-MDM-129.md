---
type: "IDMC Lesson"
title: "Record every merge, re-key and repair as a bitemporal change event, so any value can be reproduced as of a date and as known at a time"
description: "Write one event row per change with entity id, field, old value, new value, source, run id, valid_from (the source's own as-of date, such as the assessment or transaction date) and recorded_at (when you first loaded it,…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-129"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Record every merge, re-key and repair as a bitemporal change event, so any value can be reproduced as of a date and as known at a time

Write one event row per change with entity id, field, old value, new value, source, run id, valid_from (the source's own as-of date, such as the assessment or transaction date) and recorded_at (when you first loaded it, set once and never updated by re-runs). A merge is itself an event (type identity_merge: loser id, survivor id, rule, run id). With that in place, 'the value as of date X, as known at time Y' is one query, a model or report can reproduce exactly the inputs it saw, and undo tables become views over the events. An existing fix log with field/old/new columns already has the shape and can be folded in.

# Evidence

a production mastering build, 2026-10: events table backfilled with a few million rows and certified with a zero natural-key-violation test[^evidence]

[^evidence]: Field evidence
