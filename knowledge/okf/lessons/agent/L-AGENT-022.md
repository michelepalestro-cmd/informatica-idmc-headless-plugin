---
type: "IDMC Lesson"
title: "readyToRun exists twice, and only catalog-source creation checks it"
description: "The agent object (`GET /api/v2/agent/<agentId>`) can say `readyToRun=true` while the nested `agents[].readyToRun` in `GET /api/v2/runtimeEnvironment/<reId>` still says false; they sync separately."
tags: ["agent", "gotcha", "500"]
x-idmc-id: "L-AGENT-022"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# readyToRun exists twice, and only catalog-source creation checks it

The agent object (`GET /api/v2/agent/<agentId>`) can say `readyToRun=true` while the nested `agents[].readyToRun` in `GET /api/v2/runtimeEnvironment/<reId>` still says false; they sync separately. Mapping-task runs (`POST /api/v2/job`) ignore both flags and complete. The CDGC create-catalog-source call validates the runtime-environment view and returned 500 'Error while validating Runtime Environment detail [<reId>] under global config option [Execution]' while the nested flag was false; existing catalog sources still scanned.

# Evidence

22 mapping tasks ran state=1 with both agents reading readyToRun false (2026-07-04); catalog-source create 500 (2026-06-27)[^evidence]

[^evidence]: Field evidence
