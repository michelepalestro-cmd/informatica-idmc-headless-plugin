---
type: "IDMC Lesson"
title: "Whether truncateTarget=true on a PostgreSQL target truncates or is ignored"
description: "Do not rely on either reading."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-194"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-331.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Whether truncateTarget=true on a PostgreSQL target truncates or is ignored

Do not rely on either reading. Never set `truncateTarget=true` on a system-of-record table, and make postings idempotent in the database ([L-CDI-169](../cdi/L-CDI-169.md)).

# Evidence

one source states the PostgreSQL target ignores truncateTarget; another flags a task with it as a wipe risk; no observed wipe[^evidence]

[^evidence]: Field evidence
