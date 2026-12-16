---
type: "IDMC Lesson"
title: "Count agent JVMs with pgrep -c -f and the full class name"
description: "Use `pgrep -c -f 'agentcore.impls.MainApp'` and expect exactly 1 per install directory (per agent)."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Count agent JVMs with pgrep -c -f and the full class name

Use `pgrep -c -f 'agentcore.impls.MainApp'` and expect exactly 1 per install directory (per agent). The form `pgrep -af 'agentcore.*MainApp' | wc -l` also counts your own SSH command line, returns 2 on a healthy host and invents a lock conflict.

# Evidence

Phantom conflict reproduced 2026-07-26; one MainApp per install dir confirmed with two agents on one host 2026-09-28[^evidence]

[^evidence]: Field evidence
