---
type: "IDMC Lesson"
title: "Anti-pattern: a second task per table that only casts to STRING"
description: "A raw-layer task that only CASTs every column to STRING doubles the task count, and with it the fixed cost and the jobs."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-116"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anti-pattern: a second task per table that only casts to STRING

A raw-layer task that only CASTs every column to STRING doubles the task count, and with it the fixed cost and the jobs. Do the STRING projection in an Expression inside the ingest pipeline (one read, two writes), or as a view.

# Evidence

10 tables × 2 tasks in an audited design[^evidence]

[^evidence]: Field evidence
