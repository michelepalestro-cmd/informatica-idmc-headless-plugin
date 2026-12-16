---
type: "IDMC Lesson"
title: "A failed scan start can be transient: wait 60-90 s and retry once"
description: "When the run call fails for a source that has no active job, wait 60-90 s and retry once before investigating; a queue helper that did this cleared failed starts."
tags: ["cdgc", "gotcha", "406"]
x-idmc-id: "L-CDGC-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A failed scan start can be transient: wait 60-90 s and retry once

When the run call fails for a source that has no active job, wait 60-90 s and retry once before investigating; a queue helper that did this cleared failed starts. Do not loop: a 406 means a job holds the lock ([L-CDGC-040](../cdgc/L-CDGC-040.md)).

# Evidence

Queue helper retry succeeded on the second attempt[^evidence]

[^evidence]: Field evidence
