---
type: "IDMC Lesson"
title: "Microsoft Fabric Data Warehouse and Lakehouse connections"
description: "Fabric DW (connector `com.informatica.adapter.fabricdw`) writes over JDBC to `<workspace>.datawarehouse.fabric.microsoft.com:1433` with a service principal (`clientId`, `clientSecret`, `tenantId`), `WorkspaceName` and `…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-071"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Microsoft Fabric Data Warehouse and Lakehouse connections

Fabric DW (connector `com.informatica.adapter.fabricdw`) writes over JDBC to `<workspace>.datawarehouse.fabric.microsoft.com:1433` with a service principal (`clientId`, `clientSecret`, `tenantId`), `WorkspaceName` and `Database`. Mapping runs fail with 'Staging Lakehouse Name is not set' until `StagingLakehouseName` names an existing lakehouse (set it with an update POST). IDMC tasks do write Fabric natively: a PostgreSQL source with a create-new-at-runtime Fabric target landed rows (prove it by truncating outside IDMC and running only the task). Pushdown into Fabric needs the source and Fabric connectors on the same agent and an ADLS Gen2 staging container; one source says plain DW inserts needed no ADLS staging. Always verify target row counts: a drop test once reported SUCCESS with 0 rows. The Lakehouse connector needs a workspace and lakehouse, an Entra app (client id, tenant id, secret) with Contributor, and the `<server>.lakehouse.pbidedicated.windows.net` SQL endpoint (documented).

# Evidence

0 -> 10 rows written by the IDMC task alone (2026-07-09); staging lakehouse error cleared by an update (2026-07-07)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-085](../connections/L-CONN-085.md)
