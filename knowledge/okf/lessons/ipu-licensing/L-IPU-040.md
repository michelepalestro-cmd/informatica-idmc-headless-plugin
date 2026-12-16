---
type: "IDMC Lesson"
title: "Database Ingestion priced as a fixed floor plus 24x7 runtime is unverified"
description: "One July source described DBMI pricing as a fixed floor plus 24x7 runtime rather than volume, and advised against CDC when batch met the cadence."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Database Ingestion priced as a fixed floor plus 24x7 runtime is unverified

One July source described DBMI pricing as a fixed floor plus 24x7 runtime rather than volume, and advised against CDC when batch met the cadence. That structure came from a tracker task title and was never verified; the CPDS meters Database Ingestion CDC per million rows processed (tiered) and bulk loads per GB. Size CDC from the CPDS rates.

# Evidence

Tracker task-title claim (2026-07-05) vs CPDS v39.1 matrix[^evidence]

[^evidence]: Field evidence
