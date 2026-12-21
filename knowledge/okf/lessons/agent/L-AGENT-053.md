---
type: "IDMC Lesson"
title: "Memory cost of the agent and of the CAI Process Server"
description: "An idle, freshly registered agent uses about 1 GB RAM."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-053"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Memory cost of the agent and of the CAI Process Server

An idle, freshly registered agent uses about 1 GB RAM. The CAI process-engine adds about 1.8-2 GB (it ran with `-Xmx1536M`); check free memory before enabling it and watch for a first-start crash loop. For scale: an agent without CAI showed 8 base engines and a fully enabled one 17.

# Evidence

Measured on two agents (2026-07-01, 2026-07-04)[^evidence]

[^evidence]: Field evidence
