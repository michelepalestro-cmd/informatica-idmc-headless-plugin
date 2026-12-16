---
type: "IDMC Lesson"
title: "Set fetchMode RUNTIME or new target columns silently land NULL"
description: "A mapping task keeps the field list it had when it was created."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-049"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set fetchMode RUNTIME or new target columns silently land NULL

A mapping task keeps the field list it had when it was created. If the target table or the source query gains columns later, the task silently writes NULL into them. Set `fetchMode:"RUNTIME"` on `$Source$` and `$Target$` so field metadata is read at run time, or rebuild the task after the schema changes.

# Evidence

NULL columns observed after columns were added; populated after the change[^evidence]

[^evidence]: Field evidence
