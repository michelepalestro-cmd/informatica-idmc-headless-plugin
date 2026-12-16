---
type: "IDMC Lesson"
title: "The deployed engine list says what is actually running, and what each engine is for"
description: "`GET /api/v2/agent/details/<agentId>` lists `agentEngines[].appname`."
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-048"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The deployed engine list says what is actually running, and what each engine is for

`GET /api/v2/agent/details/<agentId>` lists `agentEngines[].appname`. Seen: `Data_Integration_Server` (CDI and CDQ runtime), `Connector_Service`, `Common_Integration_Components`, `OpsInsightsDataCollector`, `Database_Ingestion` and `MassIngestionRuntime` (Database Ingestion/CDC), `process-engine` (display name 'Process Server', the on-agent CAI runtime), `Metadata_Foundation_Agent` and `Metadata_Platform_Service` (on-agent catalog scans), `Data_Access_Management_Agent` and `_Proxy`, `DataServiceApiMgmt` (API management), `B2BProcessor`, `CIHProcessor` (Cloud Integration Hub), `Streaming_Ingestion_Agent`, `At_Scale_Server`, `FileIntegrationService`, `AIAgentRuntime`. A deployed engine proves the capability is provisioned; the login `products[]` list does not. Application Integration comes bundled with Integration Cloud; a Process Server in the list means the CAI runtime is provisioned.

# Evidence

17-20 engines listed per agent on three orgs (2026-07-05 to 2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-086](../agent/L-AGENT-086.md)
