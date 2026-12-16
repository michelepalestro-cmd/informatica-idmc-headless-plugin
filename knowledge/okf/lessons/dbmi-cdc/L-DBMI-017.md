---
type: "IDMC Lesson"
title: "CDC_COMBINED task settings for PostgreSQL log-based capture"
description: "Use load type CDC_COMBINED (initial load, then incremental), plugin `pgoutput`, the publication and slot, restart point LATEST, a continuous job, and a BigQuery target typed and merged on the primary key."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-017"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDC_COMBINED task settings for PostgreSQL log-based capture

Use load type CDC_COMBINED (initial load, then incremental), plugin `pgoutput`, the publication and slot, restart point LATEST, a continuous job, and a BigQuery target typed and merged on the primary key. The target holds current state (MERGE), not a change log, so build views over it. When CDC takes over a table, retire any truncate-and-reload batch job writing the same target, because a full reload fights the stream.

# Evidence

design 2026-06-28; live 2026-09-26[^evidence]

[^evidence]: Field evidence
