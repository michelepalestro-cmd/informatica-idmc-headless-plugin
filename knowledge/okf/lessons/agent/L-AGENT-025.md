---
type: "IDMC Lesson"
title: "After an enablement the agent pulls packages itself; no reinstall"
description: "After a licence change or service enablement the agent polls IDMC and downloads the new engine packages on its own, with no restart or reinstall: one agent went from 1 engine to 22-23 engines, all DEPLOYING within minut…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After an enablement the agent pulls packages itself; no reinstall

After a licence change or service enablement the agent polls IDMC and downloads the new engine packages on its own, with no restart or reinstall: one agent went from 1 engine to 22-23 engines, all DEPLOYING within minutes.

# Evidence

1 -> 23 engines, 9 RUNNING and 14 DEPLOYING (2026-07-26)[^evidence]

[^evidence]: Field evidence
