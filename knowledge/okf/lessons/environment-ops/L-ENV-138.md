---
type: "IDMC Lesson"
title: "A BigQuery service key without bigquery.jobs.list/listAll cannot read INFORMATION_SCHEMA.JOBS_BY_PROJECT or JOBS_BY_USER, so it cannot measure the quota it is spending"
description: "When checking how much of a project's daily query quota IDMC tasks and dashboard refreshes used, both `region-us.INFORMATION_SCHEMA.JOBS_BY_PROJECT` and `JOBS_BY_USER` returned 403 accessDenied for the pipeline's key (n…"
tags: ["environment-ops", "gotcha", "403"]
x-idmc-id: "L-ENV-138"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery service key without bigquery.jobs.list/listAll cannot read INFORMATION_SCHEMA.JOBS_BY_PROJECT or JOBS_BY_USER, so it cannot measure the quota it is spending

When checking how much of a project's daily query quota IDMC tasks and dashboard refreshes used, both `region-us.INFORMATION_SCHEMA.JOBS_BY_PROJECT` and `JOBS_BY_USER` returned 403 accessDenied for the pipeline's key (needs bigquery.jobs.listAll at project level, or bigquery.jobs.list). Either grant a read-only monitoring identity those permissions, or estimate from your own logs (bytes per build x builds) and cap the callers (for example 24 refresh builds an hour at about 3.8 GB each against a shared 2 TiB/day quota). Refines [L-CONN-133](../connections/L-CONN-133.md).

# Evidence

ERR 403 Access Denied ... 'bigquery.jobs.listAll' / 'bigquery.jobs.list' permission(s) at the project level[^evidence]

[^evidence]: Field evidence
