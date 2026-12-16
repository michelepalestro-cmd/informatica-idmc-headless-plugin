---
type: "IDMC Lesson"
title: "An agent reaches only what its own network reaches"
description: "A connection test from an agent in one cloud to another cloud's private (RFC1918) address never succeeds without a VPN or peering, and a database whose port is open only to tagged hosts or subnets needs the agent on one…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An agent reaches only what its own network reaches

A connection test from an agent in one cloud to another cloud's private (RFC1918) address never succeeds without a VPN or peering, and a database whose port is open only to tagged hosts or subnets needs the agent on one of those hosts; tests from elsewhere time out whatever the credentials. Point environment mirrors at sources local to the agent's network (containers on the same host network, a local pooler) or provide a VPN or an allowlisted replica.

# Evidence

Cross-cloud tests timed out; mirrors repointed to local sources tested green (2026-06-27 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
