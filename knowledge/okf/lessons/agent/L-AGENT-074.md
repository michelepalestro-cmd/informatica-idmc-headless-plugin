---
type: "IDMC Lesson"
title: "A stopped Process Server whose binaries are on the host can be started on the host"
description: "In July there was no REST call to start an agent service, but when a service's engine binaries were already on the host, the installed-but-stopped Process Server could be started from the agent host itself (or toggled i…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-074"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A stopped Process Server whose binaries are on the host can be started on the host

In July there was no REST call to start an agent service, but when a service's engine binaries were already on the host, the installed-but-stopped Process Server could be started from the agent host itself (or toggled in the Administrator console). Verify by its listening ports (7080 and 7443) and the status URL ([L-AGENT-070](../agent/L-AGENT-070.md)).

# Evidence

7080 and 7443 LISTENING after the start (2026-07-05)[^evidence]

[^evidence]: Field evidence
