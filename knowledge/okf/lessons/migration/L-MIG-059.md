---
type: "IDMC Lesson"
title: "Check which IDMC jobs write a dataset before renaming or retiring it"
description: "Before moving, renaming or deleting a warehouse dataset during a migration, read its IDMC run or audit tables (last write time) and the task and taskflow configurations that target it; naming conventions only hint at th…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-07"}]
stale_after: "2027-01-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check which IDMC jobs write a dataset before renaming or retiring it

Before moving, renaming or deleting a warehouse dataset during a migration, read its IDMC run or audit tables (last write time) and the task and taskflow configurations that target it; naming conventions only hint at the writer.

# Evidence

dataset inventory before a tier migration (2026-09-07)[^evidence]

[^evidence]: Field evidence
