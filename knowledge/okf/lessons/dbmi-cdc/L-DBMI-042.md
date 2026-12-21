---
type: "IDMC Lesson"
title: "Where CDC lives in IDMC and what it competes with"
description: "CDC runs on the integration and ingestion runtime (Database Ingestion and Replication with PowerExchange readers), not on the Data Quality service."
tags: ["dbmi-cdc", "law"]
x-idmc-id: "L-DBMI-042"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-14"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-14"}]
stale_after: "2026-12-12"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where CDC lives in IDMC and what it competes with

CDC runs on the integration and ingestion runtime (Database Ingestion and Replication with PowerExchange readers), not on the Data Quality service. Cloud-native tools (AWS DMS, GCP Datastream, Databricks Lakeflow Connect, Snowflake Openflow, Fabric Mirroring) also do log-based CDC but only replicate rows; Informatica's distinct edge is mainframe and legacy CDC (DB2 z/OS, VSAM, IMS, IDMS, Adabas through PowerExchange).

# Evidence

fact-checked against vendor sources (2026-08-14)[^evidence]

[^evidence]: Field evidence
