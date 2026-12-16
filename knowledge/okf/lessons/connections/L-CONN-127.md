---
type: "IDMC Lesson"
title: "Databricks over JDBC V2: a Java 8 driver (2.6.x), catalog and schema in the URL, five connParams, and a test that stays red"
description: "The JDBC V2 connector runs on Java 8, so it needs databricks-jdbc 2.6.x in `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common` (3.x fails with a 'class version 55' error there; the catalog's metadata ser…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-127"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Databricks over JDBC V2: a Java 8 driver (2.6.x), catalog and schema in the URL, five connParams, and a test that stays red

The JDBC V2 connector runs on Java 8, so it needs databricks-jdbc 2.6.x in `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common` (3.x fails with a 'class version 55' error there; the catalog's metadata services take 3.x in their own driver folders). URL `jdbc:databricks://<host>:443/default;transportMode=http;ssl=1;AuthMech=3;httpPath=<path>;IgnoreTransactions=1;ConnCatalog=<catalog>;ConnSchema=<schema>`, user `token`, password = PAT. connParams `subtype` Others, `quoteChar` backtick, `schemaname`, `autocommit` true, `supportmixedcaseidentifier` false; a missing one surfaces as an NPE shown as 'null'. The connection Test stays red because the driver rejects setTransactionIsolation(READ_COMMITTED) and setAutoCommit(false), yet catalog scans through it complete; a thin wrapper driver that turns those two calls into no-ops makes the Test green and lets catalog Data Quality run. For cataloging, prefer the native Databricks source ([L-CDGC-206](../cdgc/L-CDGC-206.md)).

# Evidence

Scanner test COMPLETED with the red connection test; with the wrapper the test went green and catalog DQ scored 100% (2026-10-17)[^evidence]

[^evidence]: Field evidence
