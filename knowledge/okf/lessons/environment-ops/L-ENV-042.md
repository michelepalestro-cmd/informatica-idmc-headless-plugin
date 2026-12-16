---
type: "IDMC Lesson"
title: "Query a Microsoft Fabric warehouse directly for verification"
description: "Get a service-principal token from `https://login.microsoftonline.com/<tenant>/oauth2/v2.0/token` with scope `https://analysis.windows.net/powerbi/api/.default`, and connect with pyodbc and ODBC Driver 18 (server `<work…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-042"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Query a Microsoft Fabric warehouse directly for verification

Get a service-principal token from `https://login.microsoftonline.com/<tenant>/oauth2/v2.0/token` with scope `https://analysis.windows.net/powerbi/api/.default`, and connect with pyodbc and ODBC Driver 18 (server `<workspace>.datawarehouse.fabric.microsoft.com`, the token passed as the access-token connection attribute, `Encrypt=yes`). Load with multi-row `INSERT ... VALUES` batches (about 200 rows per statement) rather than executemany, and count with a real `COUNT(*)` (`sys.partitions` returned 0). Clients built on go-mssqldb (for example a BI tool's native SQL Server datasource) failed Fabric's Entra TDS handshake with "Read: EOF"; serve such tools through a small JSON sidecar. A Fabric capacity bills while Active even when idle: pause it when not in use.

# Evidence

CREATE, INSERT, SELECT and DROP succeeded over ODBC 18; 34,145 rows loaded in about 2 min; an idle F2 cost about $262 a month[^evidence]

[^evidence]: Field evidence
