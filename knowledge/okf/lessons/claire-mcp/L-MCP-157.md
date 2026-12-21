---
type: "IDMC Lesson"
title: "Browse, describe and preview a JDBC V2 (ClickHouse) table over connectionmanagement"
description: "On JDBC V2 connections get_objects returns [] for every path form, and so does get_objects on a PostgreSQL schema path."
tags: ["claire-mcp", "recipe", "APP_105060", "APP_13400"]
x-idmc-id: "L-MCP-157"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Browse, describe and preview a JDBC V2 (ClickHouse) table over connectionmanagement

On JDBC V2 connections get_objects returns [] for every path form, and so does get_objects on a PostgreSQL schema path. Instead: browse_objects with path '<database>/TABLE' lists the tables as records inside nested containers (VIEW likewise). get_object_metadata and preview_object_data need objectName '<database>/TABLE/<table>'; '<database>/<table>' and the bare name fail APP_13400 'Failed to validate the data object because the entry [...] already exists in the collection [null]'. Preview returns 10 rows (1.6 s; 5.4 s for a 588-column table); metadata returns one field object per column. A connection whose database port is not reachable from the agent host fails test_connection_by_id with APP_105060 'Connection refused'.

# Evidence

Proven 2026-11-20: three ClickHouse JDBC V2 connections and one PostgreSQL connection; test, browse, metadata and preview read back[^evidence]

[^evidence]: Field evidence
