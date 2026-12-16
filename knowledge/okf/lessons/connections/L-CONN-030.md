---
type: "IDMC Lesson"
title: "Use the native PostgreSQL connector, not JDBC V2, for ingestion, CDC and cataloging"
description: "Per the Product Availability Matrix (v39.1) JDBC V2 supports Data Integration and Data Quality but not Database Ingestion and Replication."
tags: ["connections", "law"]
x-idmc-id: "L-CONN-030"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Use the native PostgreSQL connector, not JDBC V2, for ingestion, CDC and cataloging

Per the Product Availability Matrix (v39.1) JDBC V2 supports Data Integration and Data Quality but not Database Ingestion and Replication. The native PostgreSQL connector supports DBMI/CDC and gives richer catalog metadata; JDBC-based catalog scans of PostgreSQL ended COMPLETED WITH ERRORS because the JDBC scanner cannot read the system catalogs (and dropped sequences, constraints and foreign keys).

# Evidence

PAM lookup (2026-06-27); JDBC scans completed with errors (2026-07-08)[^evidence]

[^evidence]: Field evidence
