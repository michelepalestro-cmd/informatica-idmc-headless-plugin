---
type: "IDMC Lesson"
title: "A redeploy creates a new job id and briefly gaps the target"
description: "After an import of changed settings, a deploy yields a new job id and a CDC_COMBINED task re-baselines; views over the target gapped for about 3 minutes."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-009"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A redeploy creates a new job id and briefly gaps the target

After an import of changed settings, a deploy yields a new job id and a CDC_COMBINED task re-baselines; views over the target gapped for about 3 minutes. For a clean initial load, stop and undeploy, drop the target tables and the source-side `public.infa_persistent_<task>_<jobId>` table, then deploy and start.

# Evidence

job id changed on each redeploy; about 3 minutes of view gap (2026-09-26)[^evidence]

[^evidence]: Field evidence
