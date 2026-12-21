---
type: "IDMC Lesson"
title: "A BigQuery DBMI target needs the Simba BigQuery JDBC driver set on the agent, then a restart"
description: "A deploy fails with 'Failed to load driver class com.simba.googlebigquery.jdbc.Driver' until the Simba BigQuery JDBC set is installed: about 73 jars in `<agent_home>/apps/Database_Ingestion/ext/connectors/thirdparty/`,…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-033"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery DBMI target needs the Simba BigQuery JDBC driver set on the agent, then a restart

A deploy fails with 'Failed to load driver class com.simba.googlebigquery.jdbc.Driver' until the Simba BigQuery JDBC set is installed: about 73 jars in `<agent_home>/apps/Database_Ingestion/ext/connectors/thirdparty/`, and `GoogleBigQueryJDBC42.jar` also in `<agent_home>/apps/Database_Ingestion/<version>/dbmi_libs/libs/`, owned by the agent's OS user. Restart the agent afterwards, because the classloader caches the classpath at start. Copying the set from another agent that already ran DBMI to BigQuery worked.

# Evidence

deploy failure, then success after the copy, the restart and a key fix (2026-09-28)[^evidence]

[^evidence]: Field evidence
