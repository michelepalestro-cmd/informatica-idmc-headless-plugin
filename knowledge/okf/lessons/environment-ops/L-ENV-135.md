---
type: "IDMC Lesson"
title: "Park demo pipelines that spend warehouse credits without deleting anything: point their shared IDMC connection at a warehouse that does not exist"
description: "To guarantee that old pipelines, their schedules, external watchers and catalog scans cannot spend credits, after unbinding schedules and stopping triggers, change the warehouse attribute of the IDMC connection they sha…"
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-135"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Park demo pipelines that spend warehouse credits without deleting anything: point their shared IDMC connection at a warehouse that does not exist

To guarantee that old pipelines, their schedules, external watchers and catalog scans cannot spend credits, after unbinding schedules and stopping triggers, change the warehouse attribute of the IDMC connection they share to a name that does not exist (re-supply the secret on the update, [L-CONN-007](../connections/L-CONN-007.md)) and log the old value as the undo. Any job or catalog scan on that connection then fails at connect time before a warehouse resumes. Combine with a resource monitor ([L-ENV-096](../environment-ops/L-ENV-096.md)) and check afterwards with SHOW WAREHOUSES that every warehouse is SUSPENDED. Keep the live demo on its own connection so it is unaffected. Refines [L-ENV-096](../environment-ops/L-ENV-096.md).

# Evidence

Four older demos parked this way, each change with an undo line; all three warehouses read SUSPENDED afterwards and only manual runs spent credits (2026-10-13)[^evidence]

[^evidence]: Field evidence
