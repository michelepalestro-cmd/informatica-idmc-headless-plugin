---
type: "IDMC Lesson"
title: "'Query the data' picks the BigQuery connection itself: the gateway tries the project's connections in turn and runs on the first whose key it can open"
description: "For a BigQuery table, the Data Gateway behind CLAIRE GPT 'Query the data' and the `dataexplorationagent` `data_explore` tool does not simply use the connection of the asset's catalog source."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-125"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Query the data' picks the BigQuery connection itself: the gateway tries the project's connections in turn and runs on the first whose key it can open

For a BigQuery table, the Data Gateway behind CLAIRE GPT 'Query the data' and the `dataexplorationagent` `data_explore` tool does not simply use the connection of the asset's catalog source. Its log (`<agent_home>/apps/IDMC_Data_Gateway_Service/<ver>/log/system/log/`) shows it trying the org's BigQuery V2 connections for the table's project one after another ('Received request to get connection connectionId: <id>', then 'Error occurred while creating connection ...') and executing the SQL on the first one it can open: connections whose privateKey held the header-less PEM body that the CDI connector needs on some pods failed, and a connection holding the full PEM worked ([L-CONN-035](../connections/L-CONN-035.md)). A correct answer can therefore come through another team's connection, and deleting or re-keying that connection silently breaks the data prompt for every catalog source of the project. Read the gateway log once for each new source to see which connection served it, and if it must be your own, give your own connection the gateway's key form (keeping a separate one for CDI). `data_explore` with `name` and `external_id` answered 2 minutes after the source's first Metadata Extraction finished (chat discovery can lag far longer, [L-CDGC-090](../cdgc/L-CDGC-090.md)); the generated SQL was project-qualified and ended in LIMIT 100 ([L-MCP-114](../claire-mcp/L-MCP-114.md)), and a COUNT(*) billed 0 bytes.

# Evidence

One data_explore call (33 s, correct row count) on a freshly scanned BigQuery source: the gateway log shows three connections tried within 3 s, two failing to open (header-less PEM key form) and the third (full PEM) executing the query; the warehouse job list shows one job by the connections' service account with 0 bytes billed (2026-10-04)[^evidence]

[^evidence]: Field evidence
