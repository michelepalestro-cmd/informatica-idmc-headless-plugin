---
type: "IDMC Lesson"
title: "A warehouse daily query quota used up by BI refreshes makes every IDMC task on that warehouse project fail with 'Custom quota exceeded'"
description: "Proven on BigQuery."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-133"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A warehouse daily query quota used up by BI refreshes makes every IDMC task on that warehouse project fail with 'Custom quota exceeded'

Proven on BigQuery. The project had a custom daily query-usage quota (per project per day), and dashboard extract refreshes on the same project used it up: BigQuery bills at least 10 MB per table referenced in a query, and each refresh ran about 40 queries. From then on, every IDMC mapping task that queried that project failed with 'Custom quota exceeded', including data-quality checks, a downstream enrichment check and the dashboard rebuild. Nothing was wrong with the IDMC connection, so read the task's error text before debugging IDMC. Fix: raise the cap, or keep pipeline and BI work under separate projects or quotas, and refresh BI less often. Read the cap headless first ([L-ENV-041](../environment-ops/L-ENV-041.md)). Usage resets daily (for BigQuery at midnight Pacific time), and a raised cap stays until someone sets it back. Warehouses with account-level spend or credit caps can fail IDMC tasks the same way: when every task on one target fails at once, check the warehouse's own limits. Newer evidence: [L-ENV-137](../environment-ops/L-ENV-137.md), [L-ENV-138](../environment-ops/L-ENV-138.md).

# Evidence

DQ tasks, an enrichment check and a dashboard rebuild all failed with 'Custom quota exceeded' at a 1 TiB/day cap; after the cap was raised to 2 TiB, the same five DQ tasks ran green and the report republished (2026-11-03)[^evidence]

[^evidence]: Field evidence
