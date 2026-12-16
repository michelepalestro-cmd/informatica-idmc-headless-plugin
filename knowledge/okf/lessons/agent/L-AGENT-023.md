---
type: "IDMC Lesson"
title: "Licensed, assigned, deploying and running-and-resolvable are four different states"
description: "1 LICENSED: Administrator > Licenses (no licence inventory API)."
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-023"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Licensed, assigned, deploying and running-and-resolvable are four different states

1 LICENSED: Administrator > Licenses (no licence inventory API). 2 ASSIGNED: the service is selected on the runtime environment ([L-AGENT-039](../agent/L-AGENT-039.md)). 3 DEPLOYING: `agentEngines[].agentEngineStatus.status` sits at DEPLOYING while packages download. 4 RUNNING and resolvable: only a passing connection test or a job proves it. The API can say RUNNING while the agent log says UNKNOWN and the cloud router still answers 'No running service found of type ...'. Engine versions (for example DIS 77.x, Connector_Service 21.x) move independently of the agent core version (76.x).

# Evidence

API RUNNING while the router refused (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-083](../agent/L-AGENT-083.md)
