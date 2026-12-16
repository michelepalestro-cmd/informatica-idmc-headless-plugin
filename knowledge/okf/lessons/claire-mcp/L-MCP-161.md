---
type: "IDMC Lesson"
title: "A connection tool that says 'Unable to resolve channel service' means the agent is down, not MCP"
description: "test_connection_by_id and browse_objects on connections whose Secure Agent stopped reporting answer APP_105060 'Unable to resolve channel service."
tags: ["claire-mcp", "gotcha", "APP_105060"]
x-idmc-id: "L-MCP-161"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A connection tool that says 'Unable to resolve channel service' means the agent is down, not MCP

test_connection_by_id and browse_objects on connections whose Secure Agent stopped reporting answer APP_105060 'Unable to resolve channel service. - No running service found of type Connector_Service' (or Data_Integration_Server), while the same tools on a hosted-agent connection pass. troubleshooting.ts_get_agents shows active=false and ts_get_agent_health_summary lists every engine as NEED_RUNNING: call these first. The agent process can still be running on the host while IDMC marks it inactive.

# Evidence

Proven 2026-11-20: five connections on an inactive agent failed and a hosted-agent connection passed, in one org[^evidence]

[^evidence]: Field evidence
