---
type: "IDMC Lesson"
title: "Catalog Data Quality scores need a runtime environment in typeCapabilities; without it Rule Profiling fails in 0 s"
description: "A catalog source has two config layers."
tags: ["cdgc", "fix"]
x-idmc-id: "L-CDGC-143"
x-idmc-kind: "FIX"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog Data Quality scores need a runtime environment in typeCapabilities; without it Rule Profiling fails in 0 s

A catalog source has two config layers. `capabilities[]` holds the run switches (for Data Quality: `Run Rule Occurrence Frequency`, `Data Quality Automation`, `Data Quality Automation Scope`, `Data Quality Run Scope`, `Data Quality Remediation`, `Create Data Quality Failure Ticket`, `Cache Result`; the PUT validator names the mandatory ones). `typeCapabilities[]` holds the filters plus a Scope group (`Data Profiling Scope`, `Data Quality Scope`) that carries `Sampling Type`, `Runtime Environment` and `Text Qualifier`. The type-configuration endpoint `.../type/<type>/capability/<cap>/configuration` describes the typeCapabilities layer, not the capabilities layer. With no Runtime Environment in those Scope groups, a Data Quality run shows Rule Generation COMPLETED and Rule Profiling FAILED within a second, with no error text anywhere in the job API. Add both Scope groups with the runtime environment id (multipart PUT, read back), rerun `capabilityNames: ['Data Quality']`: Rule Profiling, Batch Profiling and Score Propagation then complete (about 15 min for a warehouse source) and the scores become visible to CLAIRE.

# Evidence

Two runs FAILED in 0-1 s; after adding the Scope groups the run COMPLETED with Score Propagation (2026-09-30)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-DQ-044](../dq-profiling/L-DQ-044.md)
