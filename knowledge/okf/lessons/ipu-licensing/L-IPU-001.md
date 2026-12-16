---
type: "IDMC Lesson"
title: "An IPU is one fungible consumption credit spent across eligible services"
description: "The CPDS defines the Informatica Processing Unit as 'a unit of capacity that can be used across eligible Cloud Services'."
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IPU is one fungible consumption credit spent across eligible services

The CPDS defines the Informatica Processing Unit as 'a unit of capacity that can be used across eligible Cloud Services'. A subscription is one pool (aggregated across the customer's orgs and sub-orgs), and each service draws it down per its own scalar (compute hours, rows, GB, API calls, daily assets, events, queries) at a published, usually tiered, IPU-per-metric-unit rate. Consumption is measured monthly. Cross-service rules: a job that uses another service's components is charged at the highest applicable rate, and a natural-language query that triggers another service also consumes that service's IPUs. Compute Units assume a minimum of four CPU cores. New eligible services are activated for the pool automatically.

# Evidence

Documented (CPDS v39.1, pricing pages, accessed 2026-09-03)[^evidence]

[^evidence]: Field evidence
