---
type: "IDMC Lesson"
title: "The managed Job Management MCP server wraps run, status and stop"
description: "The managed Job Management MCP server exposes `run_mapping_task` (wraps `POST /api/v2/job`), `get_job_status` (wraps the activity log, one job) and `stop_running_job`."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-068"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The managed Job Management MCP server wraps run, status and stop

The managed Job Management MCP server exposes `run_mapping_task` (wraps `POST /api/v2/job`), `get_job_status` (wraps the activity log, one job) and `stop_running_job`. It can also run taskflows and replications. REST is equivalent and returns full history. No managed MCP verb authors a mapping or a mapping task.

# Evidence

Documented, not live-proven: reference corpus action list; REST equivalents proven[^evidence]

[^evidence]: Field evidence
