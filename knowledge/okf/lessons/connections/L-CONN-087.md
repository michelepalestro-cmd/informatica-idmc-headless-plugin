---
type: "IDMC Lesson"
title: "An older ClickHouse -all jar plus slf4j needed a UI connection test"
description: "A JDBC V2 connection using `clickhouse-jdbc-0.4.6-all.jar` plus slf4j failed its headless test on an slf4j classloading problem and was left for a UI test."
tags: ["connections", "error"]
x-idmc-id: "L-CONN-087"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-054.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An older ClickHouse -all jar plus slf4j needed a UI connection test

A JDBC V2 connection using `clickhouse-jdbc-0.4.6-all.jar` plus slf4j failed its headless test on an slf4j classloading problem and was left for a UI test. The shaded 0.6.5 jar with `http_connection_provider=HTTP_URL_CONNECTION` works headless. Was believed 2026-07-13; overturned by [L-CONN-054](../connections/L-CONN-054.md).

# Evidence

Later connections SUCCESSFUL (2026-08-19/20)[^evidence]

[^evidence]: Field evidence
