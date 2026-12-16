---
type: "IDMC Lesson"
title: "JDBC V2 connection body: instanceName JDBCV2 with lowercase driver and URL keys"
description: "Use `type:\"TOOLKIT_CCI\"`, `instanceName:\"JDBCV2\"` (connector GUID `com.informatica.adapter.jdbc_v2`); `\"JDBC_V2\"` and `\"JDBC V2\"` return 403 'There is no connector with type='."
tags: ["connections", "recipe", "403"]
x-idmc-id: "L-CONN-046"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 connection body: instanceName JDBCV2 with lowercase driver and URL keys

Use `type:"TOOLKIT_CCI"`, `instanceName:"JDBCV2"` (connector GUID `com.informatica.adapter.jdbc_v2`); `"JDBC_V2"` and `"JDBC V2"` return 403 'There is no connector with type='. `connParams` take all-lowercase `jdbcdriverclassname` (for example `com.clickhouse.jdbc.ClickHouseDriver`) and `connectionstring` (the JDBC URL). The object stores `connectionstring` and `jdbcUrl`; host, port and database read back empty, which is correct and not a half-written record. The driver jar must be on the agent before the connection can open.

# Evidence

200 live (2026-06-27, 2026-07-26)[^evidence]

[^evidence]: Field evidence
