---
type: "IDMC Lesson"
title: "ClickHouse has no native connector: use JDBC V2 with the shaded driver and an explicit HTTP provider"
description: "Use `instanceName:\"JDBCV2\"`, the `clickhouse-jdbc-<ver>-shaded.jar`, driver class `com.clickhouse.jdbc.ClickHouseDriver` and `jdbc:clickhouse://<host>:8123/<db>?http_connection_provider=HTTP_URL_CONNECTION`; a bare URL…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-054"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse has no native connector: use JDBC V2 with the shaded driver and an explicit HTTP provider

Use `instanceName:"JDBCV2"`, the `clickhouse-jdbc-<ver>-shaded.jar`, driver class `com.clickhouse.jdbc.ClickHouseDriver` and `jdbc:clickhouse://<host>:8123/<db>?http_connection_provider=HTTP_URL_CONNECTION`; a bare URL picks the Apache HTTP client, which needs slf4j and fails on the agent. No Java install is needed on the host; the agent's bundled JRE runs the driver. ClickHouse 24.x rejects the `default` user with an empty password over HTTP, so give IDMC a dedicated user ([L-CONN-012](../connections/L-CONN-012.md)).

# Evidence

Live JDBC test against ClickHouse 24.8, connection tests SUCCESSFUL and mapping runs landed rows (2026-08-18 to 2026-08-20)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-087](../connections/L-CONN-087.md)
