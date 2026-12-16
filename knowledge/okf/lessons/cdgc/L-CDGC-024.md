---
type: "IDMC Lesson"
title: "Catalog scanners read JDBC drivers from their own folders"
description: "A JDBC driver jar that makes the connection Test pass (`<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/`) is not seen by the catalog scanners."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-024"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog scanners read JDBC drivers from their own folders

A JDBC driver jar that makes the connection Test pass (`<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/`) is not seen by the catalog scanners. Also place it under `Metadata_Foundation_Agent/.../data/browse/drivers/` (plus a per-database subfolder) and `Metadata_Platform_Service/.../lib/drivers/` (and `Database_Ingestion/.../dbmi_libs/libs/` for DBMI), then restart the agent.

# Evidence

Connection test and scan both succeeded only after placement in all folders[^evidence]

[^evidence]: Field evidence
