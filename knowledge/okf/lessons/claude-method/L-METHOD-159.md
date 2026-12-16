---
type: "IDMC Lesson"
title: "Tell 'plain SQL', 'SQL inside IDMC' and 'real IDMC transformations' apart from ClickHouse system.query_log: user, client_name, interface and initial_address of every write"
description: "Query `system.query_log WHERE type='QueryFinish' AND query_kind NOT IN ('Select','Show','Describe')`, filter on the statement text `INSERT INTO <database>.<table>` (not on `has(tables, ...)`, which also lists tables an…"
tags: ["claude-method", "recipe"]
x-idmc-id: "L-METHOD-159"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tell 'plain SQL', 'SQL inside IDMC' and 'real IDMC transformations' apart from ClickHouse system.query_log: user, client_name, interface and initial_address of every write

Query `system.query_log WHERE type='QueryFinish' AND query_kind NOT IN ('Select','Show','Describe')`, filter on the statement text `INSERT INTO <database>.<table>` (not on `has(tables, ...)`, which also lists tables an INSERT ... SELECT only reads, [L-ENV-116](../environment-ops/L-ENV-116.md)), and group by user, client_name, client_hostname, initial_address and interface. IDMC JDBC V2 writes arrive as the IDMC database user over HTTP (interface 2) from the agent host's address with an empty client_name; scripts run through `docker exec ... clickhouse-client` arrive as the default user, client_name 'ClickHouse client', native TCP (interface 1) from 127.0.0.1. 'SQL inside IDMC' (logic in a mapping's source query, Pre/Post SQL or an SQL task) shows the IDMC user while the rule logic is SQL text: confirm by exporting the mapping and measuring source-query length. Answer per table and per pipeline stage, because one master can mix all three. Refines [L-METHOD-043](../claude-method/L-METHOD-043.md).

# Evidence

Thousands of create/insert/delete statements on 5 golden tables: 100% default user, ClickHouse client, interface 1, 127.0.0.1; IDMC user: millions of inserts from the agent address over interface 2, none into a golden table; an earlier stage: over a billion rows written by IDMC but with 16 MB of SQL in source queries[^evidence]

[^evidence]: Field evidence
