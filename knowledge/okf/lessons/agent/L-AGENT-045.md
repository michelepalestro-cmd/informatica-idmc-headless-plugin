---
type: "IDMC Lesson"
title: "Re-test connections after an agent is re-provisioned: adapter walls go stale"
description: "After an agent was re-provisioned on a newer agent core, connections that had failed with 403 APP_105060 ('adapter not enabled') or 'connector not registered' all tested green."
tags: ["agent", "overturned", "403", "APP_105060"]
x-idmc-id: "L-AGENT-045"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-test connections after an agent is re-provisioned: adapter walls go stale

After an agent was re-provisioned on a newer agent core, connections that had failed with 403 APP_105060 ('adapter not enabled') or 'connector not registered' all tested green. A wall that depends on agent state is a state, not a platform limit: re-run the connection test (`GET /api/v2/connection/test/<connId>` or the managed MCP `connectionmanagement.test_connection_by_id`) before escalating. An agent restart alone did not bring back a connector that had been disabled at the control plane; re-enable it in the selections.

# Evidence

4 of 4 connection tests successful after re-provisioning (2026-09-23); APP_105060 then 200 after the connector was re-added (2026-09-22)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-087](../agent/L-AGENT-087.md)
