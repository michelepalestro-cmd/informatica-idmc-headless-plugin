---
type: "IDMC Lesson"
title: "One source can run every capability in one scan; Data Quality also runs alone once its Scope groups carry a runtime environment"
description: "A source configured with Metadata Extraction, Lineage Discovery, Data Profiling, Data Quality and Data Observability produces catalog, lineage, profiles, DQ results and observability in one run when all are listed in `c…"
tags: ["cdgc", "recipe", "406"]
x-idmc-id: "L-CDGC-036"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One source can run every capability in one scan; Data Quality also runs alone once its Scope groups carry a runtime environment

A source configured with Metadata Extraction, Lineage Discovery, Data Profiling, Data Quality and Data Observability produces catalog, lineage, profiles, DQ results and observability in one run when all are listed in `capabilityNames`. Data Observability depends on profiling and is skipped when profiling fails. Submitting `{"capabilityNames":["Data Quality"]}` alone returned 406 in July, but it runs on its own (Rule Profiling, Batch Profiling and Score Propagation, about 15 min for a warehouse source) once the source's `typeCapabilities` carry the Data Profiling Scope and Data Quality Scope groups with a runtime environment ([L-CDGC-143](../cdgc/L-CDGC-143.md)).

# Evidence

One run produced catalog, profiling and DQ per source (2026-06-27); DQ-only run 406 (2026-07-09); DQ-only runs COMPLETED with Score Propagation after the Scope groups were added (2026-09-30)[^evidence]

[^evidence]: Field evidence
