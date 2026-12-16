---
type: "IDMC Lesson"
title: "What the managed MCP servers can and cannot do"
description: "Seen in one org's registry: jobmanagement (run mapping, synchronization, replication, linear and published taskflows, masking; monitor, stop, terminate), connectionmanagement (create, update and test connections), secur…"
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-002"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What the managed MCP servers can and cannot do

Seen in one org's registry: jobmanagement (run mapping, synchronization, replication, linear and published taskflows, masking; monitor, stop, terminate), connectionmanagement (create, update and test connections), secureagentmanagement (update_runtime_environment_selections enables services and connectors), diassetpromotion (export and import of asset definitions), cdgccatalogenrichment (glossary, classification and business-metadata writes), cdgcsearchmetadata and cdgccatalogdiscovery (natural-language search, get_asset_details with lineage), cdgcdataqualityscore (get_asset_score), dataqualityagent (the DQ agent), dqverifyaddress, searchcustomer (MDM fuzzy match), dataprovisioning (checkout_data_order), usermanagement (users, roles, groups), ipumanagement (metering exports), troubleshooting, logmanagement and auditmanagement (read-only diagnostics), datamanagementorchestrator (orchestrate) and dataexplorationagent (data_explore). The writes that the old 'MCP can't write' list denied (connections, connector enablement, glossary, roles, imports) all exist.

# Evidence

Tool lists read first-hand with tools/list per server[^evidence]

[^evidence]: Field evidence
