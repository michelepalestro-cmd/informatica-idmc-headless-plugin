---
type: "IDMC Lesson"
title: "Catalog Data Quality creates org schedules named DQ_Capability_Schedule_*; clone catalog sources with DQ automation off"
description: "In an org running catalog Data Quality scoring with CLAIRE rule recommendations, three schedules appeared in `GET /api/v2/schedule`: `DQ_Capability_Schedule_Daily_<epochMs>`, `..._Weekly_<epochMs>` and `..._Monthly_<epo…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-152"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog Data Quality creates org schedules named DQ_Capability_Schedule_*; clone catalog sources with DQ automation off

In an org running catalog Data Quality scoring with CLAIRE rule recommendations, three schedules appeared in `GET /api/v2/schedule`: `DQ_Capability_Schedule_Daily_<epochMs>`, `..._Weekly_<epochMs>` and `..._Monthly_<epochMs>`, created within one second of each other with the description 'Auto generated schedule for existing Rule Templates' and owned by the user who ran the job. A working warehouse catalog source's `Data Quality Scope` read `Run Rule Occurrence Frequency: true`, `Data Quality Automation: true` and `Data Quality Automation Scope: Apply on all Data Elements`, so a source cloned from that body ([L-CDGC-015](../cdgc/L-CDGC-015.md)) is set up to run accepted rule occurrences on IDMC-side schedules and to attach automation rules to every data element in scope. For a new estate set both switches to false unless you want IDMC-side scheduling, run Metadata Extraction alone first, and enable profiling, classification and DQ only once the asset list holds just the intended tables; re-read the schedules after each accept. Those runs are not in the v2 activity log: count them through the catalog jobs API ([L-IPU-055](../ipu-licensing/L-IPU-055.md)). How many jobs these schedules add was not measured.

# Evidence

GET /api/v2/schedule listed the three auto-generated schedules (created within one second, Daily at 05:00Z) next to the user-made ones; the catalog-source definition read back with the three switches above[^evidence]

[^evidence]: Field evidence
