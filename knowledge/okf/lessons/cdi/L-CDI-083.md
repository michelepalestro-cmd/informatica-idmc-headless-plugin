---
type: "IDMC Lesson"
title: "The pipeline generator contract: plan + SQL -> tasks idempotent by name -> folder -> taskflows -> schedules"
description: "**Inputs:** a directory of SQL files (one per curated table), a spec (`name, sql, target, reads, kind`, optional `materialization: view`), a landing table list and a mode (live|shadow)."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-083"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The pipeline generator contract: plan + SQL -> tasks idempotent by name -> folder -> taskflows -> schedules

**Inputs:** a directory of SQL files (one per curated table), a spec (`name, sql, target, reads, kind`, optional `materialization: view`), a landing table list and a mode (live|shadow). **Order of work:** 1. Ensure the project and folder. 2. Upsert one landing task per source table, then the raw layer (a task, or a view for long-text tables). 3. Upsert the medallion tasks in topological order of `reads`, with views emitted as DDL. 4. Add the special shapes (reverse-ETL, SaaS, files, snapshots). 5. Write the plan file. 6. Build one linear taskflow per lane (keeping its schedule), and bind schedules created unbound.

# Evidence

generators re-run many times in shadow and live modes without duplicates; 159 tasks built[^evidence]

[^evidence]: Field evidence
