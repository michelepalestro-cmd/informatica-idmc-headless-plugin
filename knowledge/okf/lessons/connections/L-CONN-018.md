---
type: "IDMC Lesson"
title: "403 APP_105060 is a family: read the message to know which gate failed"
description: "The same code carries different causes, and the connection definition is usually fine."
tags: ["connections", "error", "403", "APP_105060"]
x-idmc-id: "L-CONN-018"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 403 APP_105060 is a family: read the message to know which gate failed

The same code carries different causes, and the connection definition is usually fine. 'Unable to resolve channel service. No running service found of type <Engine> <ver>.* service for AgentGroup: <reId>' means that engine is not selected, still deploying or down on that runtime environment ([L-AGENT-076](../agent/L-AGENT-076.md)). 'Unable to fetch Connector attributes, Ensure adapter ID is valid and the service is enabled [com.informatica.adapter.<x>]' means the connector adapter is not enabled or not deployed on that agent ([L-CONN-019](../connections/L-CONN-019.md)). 'No running service found of type Connector_Service' usually means the connection is bound to another runtime environment ([L-CONN-023](../connections/L-CONN-023.md)). Check `agentEngines[]` and the runtime-environment selections before touching the connection.

# Evidence

Each message seen on live tests (2026-07-26 to 2026-09-22)[^evidence]

[^evidence]: Field evidence
