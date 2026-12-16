---
type: "IDMC Lesson"
title: "dbt-to-IDMC staged method and the one-technique mart migration"
description: "1."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-099"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# dbt-to-IDMC staged method and the one-technique mart migration

1. Rebuild every mart from the old tool's **compiled** SQL into a scratch schema with zero changes, and require a byte-identical match of the existing DQ gate. That proves the tool was only an orchestrator, and makes the per-mart SQL the spec. 2. Migrate each mart the same way: a Query source with the mart's SELECT verbatim, executed by the warehouse; the same table name in a scratch schema as target; Insert with a manual TRUNCATE per run; poll by `runId`; exact parity plus `SHOW CREATE`. 3. Keep the legacy pipeline live until IDMC produces the tables.

# Evidence

a DQ gate 21/21 byte-identical; 16/16 marts at parity 0/0 with identical `SHOW CREATE`[^evidence]

[^evidence]: Field evidence
