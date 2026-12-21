---
type: "IDMC Lesson"
title: "When egress is constrained, keep data on the agent host and meter the control plane"
description: "Keep loads, transforms and DQ local to the agent host (loopback database connections) so only control-plane calls leave the network, avoid heavy browser sessions (an admin UI session pulls megabytes of SaaS JavaScript),…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-092"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When egress is constrained, keep data on the agent host and meter the control plane

Keep loads, transforms and DQ local to the agent host (loopback database connections) so only control-plane calls leave the network, avoid heavy browser sessions (an admin UI session pulls megabytes of SaaS JavaScript), and keep an egress ledger (bytes per action, retries included). Uploading a file to a hosted DQ agent is egress too: use small synthetic or sampled data with no real PII, one dataset at a time.

# Evidence

Zero data egress for a database-to-database demo spine; about 1.6-1.9 MB of samples logged[^evidence]

[^evidence]: Field evidence
