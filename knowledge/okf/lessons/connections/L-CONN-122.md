---
type: "IDMC Lesson"
title: "Clone a connection into another org over v2: drop agentId, agentGroupId and orgId from connParams, set the target runtime, re-supply secrets"
description: "GET /api/v2/connection/<id> in the source org; build a body with `@type` connection, name, description, `runtimeEnvironmentId` = the target runtime's v2 id, and `type`, `instanceName`, `serviceUrl`, `username`, `timeout…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-122"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone a connection into another org over v2: drop agentId, agentGroupId and orgId from connParams, set the target runtime, re-supply secrets

GET /api/v2/connection/<id> in the source org; build a body with `@type` connection, name, description, `runtimeEnvironmentId` = the target runtime's v2 id, and `type`, `instanceName`, `serviceUrl`, `username`, `timeout` copied; copy `connParams` minus `agentId`, `agentGroupId` and `orgId` (they name the source org's agent and runtime), then put back every secret (reads come masked: tokens, client secrets, refresh tokens, passwords). POST /api/v2/connection, then GET /api/v2/connection/test/<newId>. Run the clone once per connection and look the name up first, so a rerun updates instead of duplicating.

# Evidence

Four connections (Salesforce, SharePoint Online, Snowflake, Databricks) cloned and tested 200 in a new org (2026-10-16)[^evidence]

[^evidence]: Field evidence
