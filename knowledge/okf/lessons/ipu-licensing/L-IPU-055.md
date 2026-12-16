---
type: "IDMC Lesson"
title: "Profile runs are not in the v2 activity log: count profiling and catalog jobs where they run"
description: "Paging `GET /api/v2/activity/activityLog` over a window in which Data Profiling runs completed returned only MTT, WORKFLOW and MAPPING rows: no PROFILE-type row appeared."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-055"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Profile runs are not in the v2 activity log: count profiling and catalog jobs where they run

Paging `GET /api/v2/activity/activityLog` over a window in which Data Profiling runs completed returned only MTT, WORKFLOW and MAPPING rows: no PROFILE-type row appeared. Catalog scans and catalog Data Quality capability jobs are listed by the catalog's own jobs API, not there. Rule-specification previews do appear (`PreviewMapping_RULE_SPECIFICATION`). A budget or job-cap guard that reads only the activity log therefore under-counts a profiling-heavy workload: count profile runs from the profiling service's run history for the profiles you own, catalog jobs from the catalog jobs API filtered by your catalog-source id, and previews and mapping tasks from the activity log by name. Whether profile runs and their subtasks count toward the hidden monthly job cap ([L-IPU-041](../ipu-licensing/L-IPU-041.md)) is not known; until it is measured, weight one profile run as 1 + 3 + ceil((columns + rules) / 50) jobs ([L-DQ-098](../dq-profiling/L-DQ-098.md)).

# Evidence

One org's activity log read in full (about 3,700 rows over 4 days) while two profiles ran to COMPLETED inside the same window[^evidence]

[^evidence]: Field evidence
