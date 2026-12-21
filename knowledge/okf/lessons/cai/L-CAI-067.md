---
type: "IDMC Lesson"
title: "enabled:true in the selections does not mean the Process Server runs"
description: "Application Integration can read `enabled:true` in the runtime-environment selections while the process engine restart-loops and never serves."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-067"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# enabled:true in the selections does not mean the Process Server runs

Application Integration can read `enabled:true` in the runtime-environment selections while the process engine restart-loops and never serves. Verify on the agent host ([L-CAI-068](../cai/L-CAI-068.md)) and in `GET <serverUrl>/api/v2/agent/details/<agentId>`, where the `process-engine` "Process Server" entry must read RUNNING/RUNNING. A restart loop shows as repeated RESTARTING events in `agentcore.log` (hundreds of events and over a thousand failed boots in two days in one case).

# Evidence

status endpoint 404 and RESTARTING loop until the repair, 200 and RUNNING after (2026-09-23/24)[^evidence]

[^evidence]: Field evidence
