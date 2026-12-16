---
type: "IDMC Lesson"
title: "A monthly job limit (seen at 10,000 jobs) stops every Data Integration job and cannot be read over the API"
description: "An org can carry a monthly job limit."
tags: ["ipu-licensing", "wall"]
x-idmc-id: "L-IPU-041"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A monthly job limit (seen at 10,000 jobs) stops every Data Integration job and cannot be read over the API

An org can carry a monthly job limit. At the cap every Data Integration start (mapping tasks, taskflows, DQ, reverse-ETL, read-backs) fails within about 5 s with 'You have exceeded your monthly limit of 10,000 jobs.', while an already running DBMI CDC job, CAI processes and address verification through its MCP tool keep working. The limit, its reset date and the month-to-date count are not readable: `GET /api/v2/org` shows only `maxLogRows`, `subOrgLimit` and `restApiSessionLimit`; the v3 licence lookup shows `customLimits: []`; `EffectiveLicenses()` shows every limit as -1; the v2 audit log recorded nothing when the cap was lifted; and the activity log retained only about 3-4 days. The cap was lifted about 8.5 hours later by Informatica (reset or raise unknown). Count jobs yourself and ask Informatica or check Administrator > Licenses before relying on a cadence.

# Evidence

Error text on every run 04:24-11:55Z, jobs succeeding again from 12:39Z (2026-09-28); API reads in two orgs[^evidence]

[^evidence]: Field evidence
