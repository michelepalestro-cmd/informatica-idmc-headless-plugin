---
type: "IDMC Lesson"
title: "Choose a CLAIRE GPT sample's store by what the Data Gateway reads: BigQuery yes, PostgreSQL and ClickHouse no"
description: "'Query the data' executes through the Data Gateway on a Secure Agent (L-AGENT-051)."
tags: ["claire-mcp", "decision"]
x-idmc-id: "L-MCP-121"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Choose a CLAIRE GPT sample's store by what the Data Gateway reads: BigQuery yes, PostgreSQL and ClickHouse no

'Query the data' executes through the Data Gateway on a Secure Agent ([L-AGENT-051](../agent/L-AGENT-051.md)). Its documented sources ([L-MCP-114](../claire-mcp/L-MCP-114.md)) include BigQuery V2 but not PostgreSQL (refused live, [L-MCP-061](../claire-mcp/L-MCP-061.md)) and not ClickHouse, which has no native connector ([L-CONN-054](../connections/L-CONN-054.md)); a JDBC V2 connection is not a gateway source. Catalog, glossary, profiling, rule generation and recommendation, data quality scores and score, trust, glossary and lineage questions all work on a PostgreSQL-hosted sample: only the data-query scene needs a supported warehouse. Decide this before building the sample. If the data may not be copied into a supported warehouse (a data-residency or architecture decision), plan the CLAIRE GPT scene without 'Query the data' instead of staging a warehouse copy that breaks that decision.

# Evidence

Vendor data-exploration source list (June 2026); PostgreSQL refusal seen live twice; ClickHouse absent from the list (no live test)[^evidence]

[^evidence]: Field evidence
