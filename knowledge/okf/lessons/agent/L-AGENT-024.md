---
type: "IDMC Lesson"
title: "A confirmation is not a completion: engines deploy for many minutes"
description: "After services are enabled (UI toast or a selections PUT), engines sit DEPLOYING while installers download and unpack: 45+ minutes for a large set on a small host, about 18 minutes for a trimmed set (PUT at 22:10Z, engi…"
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-024"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A confirmation is not a completion: engines deploy for many minutes

After services are enabled (UI toast or a selections PUT), engines sit DEPLOYING while installers download and unpack: 45+ minutes for a large set on a small host, about 18 minutes for a trimmed set (PUT at 22:10Z, engines RUNNING 22:28Z). Poll `GET /api/v2/agent/details/<agentId>` and wait for a passing connection test before using the runtime.

# Evidence

45+ min DEPLOYING (2026-07-26); 18 min to RUNNING after a trimmed PUT (2026-09-28)[^evidence]

[^evidence]: Field evidence
