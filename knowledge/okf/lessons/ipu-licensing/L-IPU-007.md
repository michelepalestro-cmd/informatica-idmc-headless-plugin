---
type: "IDMC Lesson"
title: "Data Integration and Data Quality meter separately but draw one pool"
description: "DI and DQ have distinct meters (both compute hours), and both draw the same IPU balance with no double metering."
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-007"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-14"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-14"}]
stale_after: "2026-12-12"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Integration and Data Quality meter separately but draw one pool

DI and DQ have distinct meters (both compute hours), and both draw the same IPU balance with no double metering. DQ has no run engine of its own: DQ assets run inside a CDI mapping on the agent, billed as DQ hours. Adding CDI to a DQ deal grows consumption from the same pool rather than competing for budget.

# Evidence

Vendor metering documentation (2026-08-14)[^evidence]

[^evidence]: Field evidence
