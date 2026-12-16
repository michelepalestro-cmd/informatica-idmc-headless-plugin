---
type: "IDMC Lesson"
title: "Catalog PostgreSQL with the native connector, not JDBC"
description: "JDBC-based PostgreSQL scans cannot read the system catalogs (`Object(s) [pg_sequence/pg_constraint/pg_foreign_server/...] not found`), finish COMPLETED WITH ERRORS and miss sequences, constraints and foreign keys."
tags: ["cdgc", "decision"]
x-idmc-id: "L-CDGC-023"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog PostgreSQL with the native connector, not JDBC

JDBC-based PostgreSQL scans cannot read the system catalogs (`Object(s) [pg_sequence/pg_constraint/pg_foreign_server/...] not found`), finish COMPLETED WITH ERRORS and miss sequences, constraints and foreign keys. Native PostgreSQL scans (connectorGuid `com.informatica.adapter.postgres`) read them, parse PL/pgSQL function bodies and finish Success. Use the native connector for cataloging (it is also the one DBMI/CDC needs) and retire JDBC catalog sources.

# Evidence

Native Sync logs Success with failed:0; JDBC runs COMPLETED WITH ERRORS[^evidence]

[^evidence]: Field evidence
