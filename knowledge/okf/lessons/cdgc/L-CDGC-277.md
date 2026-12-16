---
type: "IDMC Lesson"
title: "Build a data contract (ODCS) from a catalog table: segments=all on the table, then each hierarchy column, reading the relational attributes"
description: "`GET https://cdgc.<domain>.informaticacloud.com/data360/search/v1/assets/<tableId>?scheme=internal&segments=all` (Bearer JWT from identity-service jwt/Token, client_id idmc_api)."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-277"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build a data contract (ODCS) from a catalog table: segments=all on the table, then each hierarchy column, reading the relational attributes

`GET https://cdgc.<domain>.informaticacloud.com/data360/search/v1/assets/<tableId>?scheme=internal&segments=all` (Bearer JWT from identity-service jwt/Token, client_id idmc_api). Check `systemAttributes['core.classType']` is `com.infa.odin.models.relational.Table` or `.View`; table name is selfAttributes `core.name`, schema `com.infa.odin.models.relational.Owner`, row count `...NumberOfRows`, technology `core.resourceType` (SqlServer, Oracle, PostgreSQL, Snowflake, BigQuery, Databricks, ...), catalog source `core.resourceName`. Column ids are `hierarchy[].core.identity`; fetch each the same way and read selfAttributes `core.Position` (sort key), `com.infa.odin.models.relational.Datatype`, `DatatypeLength`, `DatatypeScale`, `Nullable` (string 'true'/'false'), `PrimaryKeyColumn` (string), and summary `core.name` / `core.description`. The IBM tool fetches columns with 10 parallel threads; on busy orgs data360 answers 429, so cap concurrency and back off.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
