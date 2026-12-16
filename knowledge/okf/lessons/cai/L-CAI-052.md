---
type: "IDMC Lesson"
title: "Run history of agent-deployed processes lives in the engine's embedded PostgreSQL"
description: "For processes that run on a Secure Agent's process engine, run history sits in the engine's embedded PostgreSQL on the agent host (database `activevos`, tables such as `aeprocess` and `aeplan`, default local port 5432,…"
tags: ["cai", "workaround"]
x-idmc-id: "L-CAI-052"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run history of agent-deployed processes lives in the engine's embedded PostgreSQL

For processes that run on a Secure Agent's process engine, run history sits in the engine's embedded PostgreSQL on the agent host (database `activevos`, tables such as `aeprocess` and `aeplan`, default local port 5432, default user `bpeluser`). Read it over SSH with psql and land it in a warehouse. It is empty for Cloud Server processes; for cloud-side reporting use Operational Insights.

# Evidence

tables read on an agent host (2026-07-04)[^evidence]

[^evidence]: Field evidence
