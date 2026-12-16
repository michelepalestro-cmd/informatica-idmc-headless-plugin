---
type: "IDMC Lesson"
title: "JDBC V2 cannot import ClickHouse object metadata (JDBC_V2_ERROR_205) although the driver's own metadata is clean"
description: "With a ClickHouse JDBC V2 connection that tests OK (L-CONN-054), every object or field fetch for a profile failed with `JDBC_V2_ERROR_205 'entry [<database>] already exists in the collection [null]'`: with the URL's def…"
tags: ["connections", "error"]
x-idmc-id: "L-CONN-089"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 cannot import ClickHouse object metadata (JDBC_V2_ERROR_205) although the driver's own metadata is clean

With a ClickHouse JDBC V2 connection that tests OK ([L-CONN-054](../connections/L-CONN-054.md)), every object or field fetch for a profile failed with `JDBC_V2_ERROR_205 'entry [<database>] already exists in the collection [null]'`: with the URL's default database set, with `databaseTerm=schema`, and without a schema name. The driver's DatabaseMetaData for the same table was clean, so the fault sits in the connector's catalog builder, not in the driver or the grants. Do not plan direct profiling or cataloging of ClickHouse through JDBC V2: stage a sample in a natively supported database (for example PostgreSQL) and profile that (a catalog source needs a native scanner anyway). Untested fixes: `databaseTerm=catalog` in the URL, or a profile created over REST with hand-built fields.

# Evidence

Three URL variants, each failing on every object fetch; the driver's metadata read on the same table returned one table row and every column [disputed 2026-11-03 by L-DQ-128: profiles on a JDBC V2 ClickHouse connection imported their objects and completed, so the metadata wall does not hold for profiling][^evidence]

[^evidence]: Field evidence
