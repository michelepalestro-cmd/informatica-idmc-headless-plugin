---
type: "IDMC Lesson"
title: "Stage third-party JDBC drivers in ext/connectors/thirdparty/informatica.jdbc_v2/common, then restart"
description: "The canonical directory for JDBC V2 third-party drivers is `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/` (Informatica drops its own DB2, MSSQL and Oracle drivers there, which confirms it)."
tags: ["connections", "route"]
x-idmc-id: "L-CONN-049"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stage third-party JDBC drivers in ext/connectors/thirdparty/informatica.jdbc_v2/common, then restart

The canonical directory for JDBC V2 third-party drivers is `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/` (Informatica drops its own DB2, MSSQL and Oracle drivers there, which confirms it). It exists only after the engine deploys, so stage the jar afterwards, owned by the agent user with mode 644, and restart Connector_Service or the agent, because the connector caches its classpath. `ext/jdbc/` and `apps/Data_Integration_Server/ext/drivers/` were ignored. The CAI process-engine reads JDBC jars from `<agent_home>/apps/process-engine/ext` when 'JDBC Jar Directory' is blank.

# Evidence

Driver invisible until Connector_Service restarted (2026-07-26); MySQL jar staged, 8/8 connections green (2026-09-28)[^evidence]

[^evidence]: Field evidence
