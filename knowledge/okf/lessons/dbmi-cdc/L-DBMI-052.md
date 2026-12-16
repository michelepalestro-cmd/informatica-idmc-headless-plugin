---
type: "IDMC Lesson"
title: "Right after an agent restart a DBMI start can fail with 'could not find active agents': wait for the engine, then retry"
description: "For a few minutes after a Secure Agent restart (for example after installing driver jars, L-DBMI-033), a DBMI `job/start` or `task/deploy` can fail with 'Mass Ingestion service could not find active agents' while the Ma…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-052"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Right after an agent restart a DBMI start can fail with 'could not find active agents': wait for the engine, then retry

For a few minutes after a Secure Agent restart (for example after installing driver jars, [L-DBMI-033](../dbmi-cdc/L-DBMI-033.md)), a DBMI `job/start` or `task/deploy` can fail with 'Mass Ingestion service could not find active agents' while the Mass Ingestion engine is still starting. Poll `GET /api/v2/agent/details/<agentId>` until `Database_Ingestion` and `MassIngestionRuntime` read RUNNING ([L-DBMI-041](../dbmi-cdc/L-DBMI-041.md)), then retry once. The message alone is no reason to recreate or redeploy the task.

# Evidence

Seen after restarts of a newly installed agent; the same start succeeded a few minutes later with no other change (2026-10-03)[^evidence]

[^evidence]: Field evidence
