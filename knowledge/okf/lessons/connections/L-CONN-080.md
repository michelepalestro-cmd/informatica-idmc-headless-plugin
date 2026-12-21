---
type: "IDMC Lesson"
title: "Fix a BigQuery JSON-column failure by flipping the connection from Simple to Hybrid"
description: "Planned as a one-dropdown fix."
tags: ["connections", "workaround"]
x-idmc-id: "L-CONN-080"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-042.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fix a BigQuery JSON-column failure by flipping the connection from Simple to Hybrid

Planned as a one-dropdown fix. Hybrid broke every full-pushdown mapping (4005); recasting the column to STRING was the fix. Was believed 2026-07-04 (plan); overturned by [L-CONN-042](../connections/L-CONN-042.md).

# Evidence

Plan cancelled after 4005 failures (2026-07-04)[^evidence]

[^evidence]: Field evidence
