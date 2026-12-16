---
type: "IDMC Lesson"
title: "Anti-pattern: two task families reading the same source tables on separate schedules"
description: "When one pipeline lands a source table into the warehouse and a second one lands the same table into another store, each on its own schedule, the source is read twice and the copies drift in time."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-117"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anti-pattern: two task families reading the same source tables on separate schedules

When one pipeline lands a source table into the warehouse and a second one lands the same table into another store, each on its own schedule, the source is read twice and the copies drift in time. One mapping can read once and write both targets.

# Evidence

a warehouse landing family and a second-warehouse landing family (12–17 tasks) read the same tables[^evidence]

[^evidence]: Field evidence
