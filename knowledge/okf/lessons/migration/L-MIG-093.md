---
type: "IDMC Lesson"
title: "Reading a live production database for a migration: use a dedicated reader login so one KILL stops every lane, and stream instead of grouping"
description: "Eleven capture lanes that grouped wide rows on the live source pushed its server memory to the limit and production queries started failing."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-093"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reading a live production database for a migration: use a dedicated reader login so one KILL stops every lane, and stream instead of grouping

Eleven capture lanes that grouped wide rows on the live source pushed its server memory to the limit and production queries started failing. Because all lanes used one dedicated migration reader login, a single `KILL QUERY WHERE user = '<reader>'` freed the memory in seconds without touching production sessions. Use a separate login per migration so you can kill it as a unit, stream rows (no GROUP BY over wide rows) on a live source, cap memory per query and run at most about 3 heavy lanes. Refines [L-CDI-292](../cdi/L-CDI-292.md).

# Evidence

Source memory 63.7 of 64 GB; 3 production queries hit the memory limit; after the kill memory fell to 2.2 GB (2026-11-01)[^evidence]

[^evidence]: Field evidence
