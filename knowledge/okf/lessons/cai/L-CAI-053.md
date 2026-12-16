---
type: "IDMC Lesson"
title: "Record CAI run evidence yourself: from the caller, inside the process, or with a Shell Service step"
description: "Neither the scheduler nor the Data Integration activity log records CAI runs for you."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-053"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Record CAI run evidence yourself: from the caller, inside the process, or with a Shell Service step

Neither the scheduler nor the Data Integration activity log records CAI runs for you. Write one row per call from the caller, or from the process itself (a service step that posts to your own endpoint or table). For agent-bound processes a "Run a Shell Command" step pinned to a Secure Agent can run a script, after a one-time UI enablement of the Shell Service (Console > Server Configuration > System Services > Shell Service) on that agent. Warning: the Shell Service lets any process published to that agent run operating-system commands as the agent user. Enable it only on a dedicated agent, limit who can publish processes there, and prefer a service step that posts to your own endpoint.

# Evidence

design notes from the Monitor and Design guides (2026-07-09); caller-side decision tables in use (2026-09-24 onward)[^evidence]

[^evidence]: Field evidence
