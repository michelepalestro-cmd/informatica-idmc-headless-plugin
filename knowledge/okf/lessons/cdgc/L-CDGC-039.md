---
type: "IDMC Lesson"
title: "A started scan is not a governed catalog"
description: "201 or 406 only mean a run was accepted or is active."
tags: ["cdgc", "law", "406"]
x-idmc-id: "L-CDGC-039"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A started scan is not a governed catalog

201 or 406 only mean a run was accepted or is active. Report success only when every capability task in the job hierarchy is COMPLETED and sampled assets show the results you expect: `core.profiled=True`, a `lastProfiledState` other than "Not Profiled", non-empty `patternStatistics`, classifications, and a fresh `lastScanned`. Report metadata extraction separately from profiling, DQ, lineage, observability and classification. PARTIAL_COMPLETED (UI "Completed with Errors") means published with some assets skipped: read the task log.

# Evidence

About 3,900 assets indexed while every sampled column was unprofiled (2026-06-28)[^evidence]

[^evidence]: Field evidence
