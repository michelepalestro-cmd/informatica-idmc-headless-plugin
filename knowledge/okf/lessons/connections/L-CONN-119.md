---
type: "IDMC Lesson"
title: "Databricks connection headless: TOOLKIT_CCI 'Databricks Delta' with a SQL-warehouse JDBC URL, PAT and a Unity Catalog volume for staging"
description: "POST /api/v2/connection with type `TOOLKIT_CCI`, instanceName `Databricks Delta` (shown as 'Databricks'; connectorGuid com.informatica.adapter.databricksdelta) and connParams: `sqlEndpointUrl` = `jdbc:databricks://<work…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-119"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Databricks connection headless: TOOLKIT_CCI 'Databricks Delta' with a SQL-warehouse JDBC URL, PAT and a Unity Catalog volume for staging

POST /api/v2/connection with type `TOOLKIT_CCI`, instanceName `Databricks Delta` (shown as 'Databricks'; connectorGuid com.informatica.adapter.databricksdelta) and connParams: `sqlEndpointUrl` = `jdbc:databricks://<workspace-host>:443/default;transportMode=http;ssl=1;AuthMech=3;httpPath=/sql/1.0/warehouses/<id>;`, `AuthenticationMode` = `PAT`, the token (next lesson: in both token fields), `unityCatalog` = <catalog>, `Database` = the default schema, `jdbcDriverClassName` = `com.databricks.client.jdbc.Driver`, `clusterEnvironment` = `Volume` and `volumePath` = `/Volumes/<catalog>/<schema>/<volume>` (the staging volume the writer uses). It tested 200 on a Secure Agent and on the Hosted Agent, and mapping tasks read tables, views and metric views (custom query) and wrote tables through it, against a serverless SQL warehouse.

# Evidence

Connections created and tested 200 in two orgs; read and write runs succeeded (2026-10-10, 2026-10-16)[^evidence]

[^evidence]: Field evidence
