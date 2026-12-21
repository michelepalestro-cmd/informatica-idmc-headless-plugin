---
type: "IDMC Lesson"
title: "Document-intake pattern in one mapping: per-flow check expressions, router OK / EXC / ALL, one exception union, per-document aggregates joined to a registry"
description: "For many small document feeds, one mapping keeps the cost to one job and one warehouse session per run."
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-219"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Document-intake pattern in one mapping: per-flow check expressions, router OK / EXC / ALL, one exception union, per-document aggregates joined to a registry

For many small document feeds, one mapping keeps the cost to one job and one warehouse session per run. Per flow: source -> expression (typing with IS_NUMBER / IS_DATE guards plus unconnected cached lookups on master data) -> expression of checks (rule = first failing check, nested IIF; detail = every failing check's text concatenated) -> router with OK (no rule), EXC (rule) and ALLROWS groups, all gated by a 'document already processed' lookup -> OK to the typed target, EXC to a Union feeding one exceptions table, ALLROWS to an Aggregator by document id (rows, loaded, review, rejected, one example reason). The per-flow aggregates go through a second Union into a Joiner (master outer) with the registry source, and an expression derives each document's status (PROCESSED / PARTIAL / NEEDS_REVIEW / REJECTED / DUPLICATE). In-batch duplicates: Sorter on the business key plus VARIABLE ports comparing with the previous row; history duplicates: a lookup on the loaded table. Grouped 'packet' rules (all required documents present): Aggregator by folder, then join the packet status back to a second read of the same file (no self-join). One unconnected lookup can be called from several pipelines of the same mapping.

# Evidence

One headless build of a multi-flow mapping (flat-file sources, Snowflake lookups and targets) on a Linux Secure Agent, adapter version 10.4 (build 872), five runs (2026-10-06)[^evidence]

[^evidence]: Field evidence
