---
type: "IDMC Lesson"
title: "Cut a legacy pipeline over to IDMC with a cheap rollback"
description: "Snapshot the affected warehouse tables into a backup dataset with an expiry (for example 30 days) and export the view DDL; point the scheduler at the IDMC runner; stop the legacy service with a no-restart policy rather…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-053"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cut a legacy pipeline over to IDMC with a cheap rollback

Snapshot the affected warehouse tables into a backup dataset with an expiry (for example 30 days) and export the view DDL; point the scheduler at the IDMC runner; stop the legacy service with a no-restart policy rather than removing it. Rollback = remove the scheduler entry and start the legacy service again. Keep tables that consumers MERGE into as real tables, and verify each downstream consumer after the switch.

# Evidence

first scheduled run 46/46 SUCCESS with consumers healthy (2026-09-23)[^evidence]

[^evidence]: Field evidence
