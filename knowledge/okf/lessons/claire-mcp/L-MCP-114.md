---
type: "IDMC Lesson"
title: "'Query the data' sources, preview cap and prerequisites (documented)"
description: "Documented sources for data exploration: Amazon Redshift (v2), Databricks (PAT), Google BigQuery V2 (service account), Azure Synapse SQL, Azure SQL Server, Microsoft SQL Server, Oracle and Snowflake."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-114"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Query the data' sources, preview cap and prerequisites (documented)

Documented sources for data exploration: Amazon Redshift (v2), Databricks (PAT), Google BigQuery V2 (service account), Azure Synapse SQL, Azure SQL Server, Microsoft SQL Server, Oracle and Snowflake. PostgreSQL is not on the list, which matches the live refusal ('this data source is currently not supported', [L-MCP-061](../claire-mcp/L-MCP-061.md)). A preview shows at most 100 rows x 100 columns, and the cap is in the generated SQL itself: every 'Query the data' statement in Show Code ends in `LIMIT 100`, even single-row aggregates, so a list question returns at most the first 100 qualifying rows with no truncation warning (the downloadable card holds the same capped result). Ask for aggregates, counts or an explicit top-N of 100 or fewer; for full extracts take the SQL from Show Code, remove the LIMIT and run it in the warehouse or a mapping. Prerequisites: connections enabled on the Secure Agent group, the Data Gateway Service, PK/FK constraints for inferred joins (for BigQuery and Synapse through a custom catalog source in Metadata Command Center), and profiling for value-level accuracy. Documented caveats: names with special characters, or columns containing ': \ ~ .', are not previewable; Oracle and SQL Server exploration can fail until the gateway service is restarted after the Data Integration service is up.

# Evidence

Vendor data-exploration prerequisites page (June 2026); the PostgreSQL refusal and the table-or-view question observed live; 8 of 8 Show Code captures (group-bys, CASE buckets, window functions, single-row counts) ended in LIMIT 100[^evidence]

[^evidence]: Field evidence
