---
type: "IDMC Lesson"
title: "Connection test and catalog scans read JDBC drivers from different folders"
description: "On a minimal agent without the PostgreSQL jar, place the driver (for example `postgresql-42.7.4.jar`) in the JDBC V2 folder used by Test (`<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/`) and in the…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-031"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connection test and catalog scans read JDBC drivers from different folders

On a minimal agent without the PostgreSQL jar, place the driver (for example `postgresql-42.7.4.jar`) in the JDBC V2 folder used by Test (`<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common/`) and in the scanner folders: `Metadata_Foundation_Agent/.../data/browse/drivers/` (plus a `postgresql` subfolder), `Metadata_Platform_Service/.../lib/drivers/` and `Database_Ingestion/.../dbmi_libs/libs/`. If a scanner still cannot find the driver, drop the jar into the `drivers/` directory of every engine.

# Evidence

Test and scan both succeeded after placement (2026-06-27)[^evidence]

[^evidence]: Field evidence
