---
type: "IDMC Lesson"
title: "Stop and resume a CDC job without a re-baseline: resume continues from the stored restart point"
description: "`job/stop` then `job/resume` (L-DBMI-003) on a running PostgreSQL-to-BigQuery CDC job continued from its stored restart token: no unload and no re-baseline, and every row written during the pause landed with no gaps and…"
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-056"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stop and resume a CDC job without a re-baseline: resume continues from the stored restart point

`job/stop` then `job/resume` ([L-DBMI-003](../dbmi-cdc/L-DBMI-003.md)) on a running PostgreSQL-to-BigQuery CDC job continued from its stored restart token: no unload and no re-baseline, and every row written during the pause landed with no gaps and no duplicates. The first apply after the resume came at the task's next cycle (about 15 minutes on that task), so plan the catch-up time by the cycle, not by the resume call.

# Evidence

a 4-minute stop: 3,074 rows written meanwhile all landed after the resume, target row count equal to distinct ids (2026-10-08)[^evidence]

[^evidence]: Field evidence
