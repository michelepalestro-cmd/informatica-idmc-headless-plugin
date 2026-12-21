---
type: "IDMC Lesson"
title: "A running CDC job kept working when the org's monthly job limit stopped every CDI run"
description: "When an org exceeded its monthly job limit, every CDI mapping-task start failed within seconds, while a running DBMI CDC job (and the CAI runtime) kept working, probably because a continuous job is started once rather t…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A running CDC job kept working when the org's monthly job limit stopped every CDI run

When an org exceeded its monthly job limit, every CDI mapping-task start failed within seconds, while a running DBMI CDC job (and the CAI runtime) kept working, probably because a continuous job is started once rather than per cycle. Prefer CDC for per-event freshness and budget the batch jobs.

# Evidence

CDC healthy through a job-cap outage of several hours (2026-09-28)[^evidence]

[^evidence]: Field evidence
