---
type: "IDMC Lesson"
title: "Health-check the Process Server on the agent host, not on the cloud host"
description: "`GET https://localhost:7443/process-engine/status` (or `http://<agentHost>:7080/process-engine/status`) returns 200 with body `2` when healthy, and `/process-engine/rt` returns 401 (alive and auth-gated, not 404)."
tags: ["cai", "overturned", "401", "404"]
x-idmc-id: "L-CAI-068"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Health-check the Process Server on the agent host, not on the cloud host

`GET https://localhost:7443/process-engine/status` (or `http://<agentHost>:7080/process-engine/status`) returns 200 with body `2` when healthy, and `/process-engine/rt` returns 401 (alive and auth-gated, not 404). Also confirm the java process launched from `apps/process-engine/*/conf`, the embedded PostgreSQL up with deployed BPEL plans (state 2), and agent details RUNNING. A 404 from a cloud host root says nothing about the Process Server. The agent polls the status itself every 60 s. Supersedes [L-CAI-107](../cai/L-CAI-107.md).

# Evidence

200 with 126 deployed plans (2026-07-04); 404 to 200 across a repair (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-107](../cai/L-CAI-107.md)
