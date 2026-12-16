---
type: "IDMC Lesson"
title: "Database Ingestion to BigQuery needs the Simba JDBC jars on the agent, then a restart"
description: "A DBMI task with a BigQuery target fails to deploy with 'Failed to load driver class com.simba.googlebigquery.jdbc.Driver' on an agent without the Simba BigQuery JDBC set."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-045"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Database Ingestion to BigQuery needs the Simba JDBC jars on the agent, then a restart

A DBMI task with a BigQuery target fails to deploy with 'Failed to load driver class com.simba.googlebigquery.jdbc.Driver' on an agent without the Simba BigQuery JDBC set. Copy the set (about 73 jars) into `<agent_home>/apps/Database_Ingestion/ext/connectors/thirdparty` and `GoogleBigQueryJDBC42.jar` into `<agent_home>/apps/Database_Ingestion/<ver>/dbmi_libs/libs`, then restart the agent, because the classloader caches at start. The DBMI connection then needs its own key format ([L-CONN-035](../connections/L-CONN-035.md)).

# Evidence

The CDC task deployed and ran after the copy and restart (2026-09-28)[^evidence]

[^evidence]: Field evidence
