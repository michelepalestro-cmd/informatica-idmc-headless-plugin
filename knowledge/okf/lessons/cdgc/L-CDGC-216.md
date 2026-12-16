---
type: "IDMC Lesson"
title: "The catalog Data Quality scope needs Maximum Precision of String Fields as well; the Data Profiling scope also needs a Profiling Run Scope"
description: "A catalog-source PUT that enables Data Quality was refused until the `Data Quality Scope` group in typeCapabilities carried Sampling Type, Runtime Environment, Maximum Precision of String Fields and Text Qualifier (L-CD…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-216"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The catalog Data Quality scope needs Maximum Precision of String Fields as well; the Data Profiling scope also needs a Profiling Run Scope

A catalog-source PUT that enables Data Quality was refused until the `Data Quality Scope` group in typeCapabilities carried Sampling Type, Runtime Environment, Maximum Precision of String Fields and Text Qualifier ([L-CDGC-143](../cdgc/L-CDGC-143.md) lists three of them); the Data Profiling scope additionally needs Profiling Run Scope. Copy the full groups from a source of the same type that already scores, change only the runtime id, and read the source back by capabilityName ([L-CDGC-212](../cdgc/L-CDGC-212.md)). Refines [L-CDGC-143](../cdgc/L-CDGC-143.md).

# Evidence

PUT validator refusals until all fields were present; DQ capability then COMPLETED on two sources (2026-10-17)[^evidence]

[^evidence]: Field evidence
