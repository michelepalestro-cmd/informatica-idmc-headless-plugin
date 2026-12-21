---
type: "IDMC Lesson"
title: "SUM(NULL) in an Aggregator fails the run: TE_7002 'constant operand evaluated to NULL not allowed'"
description: "An Aggregator output written as `SUM(NULL)` (meant as 'no value for this row type') validated but the run failed: `TE_7002 Transformation stopped due to a fatal error in the mapping."
tags: ["cdi", "error", "TE_7002"]
x-idmc-id: "L-CDI-299"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SUM(NULL) in an Aggregator fails the run: TE_7002 'constant operand evaluated to NULL not allowed'

An Aggregator output written as `SUM(NULL)` (meant as 'no value for this row type') validated but the run failed: `TE_7002 Transformation stopped due to a fatal error in the mapping. The expression [SUM(NULL)] contains the following errors [<<PM Parse Error>> [NULL]: constant operand evaluated to NULL not allowed]`. Aggregate a real port, or emit the null outside the aggregate (for example an Expression after the Aggregator, or `IIF(<cond>, <port>, NULL)` inside SUM over a port).

# Evidence

Run FAILED with TE_7002; summing the real price port instead ran SUCCESS (2026-10-07)[^evidence]

[^evidence]: Field evidence
