---
type: "IDMC Lesson"
title: "Verify that the Process Server really runs, not just that it is enabled"
description: "Application Integration showing `enabled:true` in the selections does not mean the Process Server serves."
tags: ["agent", "recipe", "401", "404"]
x-idmc-id: "L-AGENT-070"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify that the Process Server really runs, not just that it is enabled

Application Integration showing `enabled:true` in the selections does not mean the Process Server serves. On the agent host, `https://localhost:7443/process-engine/status` (or `:7080`) must return 200 (body `2` = healthy) and `/process-engine/rt` 401 (alive and auth-gated), and `GET /api/v2/agent/details/<agentId>` must show process-engine RUNNING/RUNNING. A restart loop shows as repeated RESTARTING events in agentcore.log. A 404 from the cloud host root says nothing about the Process Server.

# Evidence

Status 404 before and 200 after a repair; 355 RESTARTING events seen during the loop (2026-09-23/24)[^evidence]

[^evidence]: Field evidence
