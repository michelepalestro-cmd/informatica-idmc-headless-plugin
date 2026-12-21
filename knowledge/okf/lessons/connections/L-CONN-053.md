---
type: "IDMC Lesson"
title: "Verify a downloaded JDBC jar before staging it"
description: "The `-all` classifier is not necessarily shaded: clickhouse-jdbc 0.6.5 `-all` omits `com.clickhouse.client.*` and throws `NoClassDefFoundError ClickHouseClient`; the `-shaded` build is right."
tags: ["connections", "gotcha", "404"]
x-idmc-id: "L-CONN-053"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify a downloaded JDBC jar before staging it

The `-all` classifier is not necessarily shaded: clickhouse-jdbc 0.6.5 `-all` omits `com.clickhouse.client.*` and throws `NoClassDefFoundError ClickHouseClient`; the `-shaded` build is right. Check with `unzip -l <jar> | grep -c client/`, and check size and type: one failed download was a 554-byte HTML 404 page saved with a `.jar` name.

# Evidence

554-byte jar found; class-count check (2026-07-26)[^evidence]

[^evidence]: Field evidence
