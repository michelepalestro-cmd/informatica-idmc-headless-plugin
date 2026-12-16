---
type: "IDMC Lesson"
title: "'Unable to fetch Connector attributes [com.informatica.adapter.<x>]' means the adapter is not on the agent"
description: "The create validates in the cloud, so the connection saves fine, but Test and runs fail with this message until the connector's runtime package is enabled and deployed on the agent that serves the connection."
tags: ["connections", "error"]
x-idmc-id: "L-CONN-019"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Unable to fetch Connector attributes [com.informatica.adapter.<x>]' means the adapter is not on the agent

The create validates in the cloud, so the connection saves fine, but Test and runs fail with this message until the connector's runtime package is enabled and deployed on the agent that serves the connection. Enabling engines does not enable connectors. Check the agent's registry under `<agent_home>/apps/Connector_Service/<ver>/connectors/cci/plugins/` (the ADAPTER_HOME its log prints) and `<agent_home>/ext/connectors/thirdparty/`. Fix: select the connector on the runtime environment ([L-AGENT-039](../agent/L-AGENT-039.md)); in June 2026, creating one connection of that type in the UI also triggered the package download.

# Evidence

Adapter registry listed on-host without the connector (2026-07-26); 200 after the connector was re-added (2026-09-22)[^evidence]

[^evidence]: Field evidence
