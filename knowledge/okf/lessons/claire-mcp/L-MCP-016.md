---
type: "IDMC Lesson"
title: "Expose databases to an AI agent through MCP Toolbox for Databases with read-only identities"
description: "Run MCP Toolbox for Databases as your own MCP server with tools such as `<x>_pg_list_tables`, `<x>_pg_execute_sql`, `<x>_bq_list_dataset_ids`, `<x>_bq_list_table_ids`, `<x>_bq_get_table_info` and `<x>_bq_execute_sql`."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-016"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Expose databases to an AI agent through MCP Toolbox for Databases with read-only identities

Run MCP Toolbox for Databases as your own MCP server with tools such as `<x>_pg_list_tables`, `<x>_pg_execute_sql`, `<x>_bq_list_dataset_ids`, `<x>_bq_list_table_ids`, `<x>_bq_get_table_info` and `<x>_bq_execute_sql`. Give it read-only identities (a Postgres role with default_transaction_read_only and a 30 s statement timeout; a GCP service account with bigquery.dataViewer and bigquery.jobUser) and verify that DELETE and CREATE are rejected. Toolbox runs as uid 65532 (chown its config and key files); its /api endpoints are disabled, so clients use JSON-RPC on /mcp (tools/list, tools/call); put it behind TLS with bearer or Basic auth.

# Evidence

Reads work; DELETE and CREATE rejected[^evidence]

[^evidence]: Field evidence
