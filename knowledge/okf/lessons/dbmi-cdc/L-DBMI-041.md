---
type: "IDMC Lesson"
title: "DBMI entitlement is proven by agent engines and privileges, not by a 404"
description: "Check `GET /api/v2/agent/details/<agentId>` for the `Database_Ingestion` and `MassIngestionRuntime` engines in RUNNING state and the `create.dbmi.task` / `execute.dbmi.task` privileges, and enable the Mass Ingestion (da…"
tags: ["dbmi-cdc", "overturned", "404"]
x-idmc-id: "L-DBMI-041"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI entitlement is proven by agent engines and privileges, not by a 404

Check `GET /api/v2/agent/details/<agentId>` for the `Database_Ingestion` and `MassIngestionRuntime` engines in RUNNING state and the `create.dbmi.task` / `execute.dbmi.task` privileges, and enable the Mass Ingestion (databases) service on the runtime environment. A 404 on a DBMI path means the wrong host or path, not a missing license. Supersedes [L-DBMI-046](../dbmi-cdc/L-DBMI-046.md).

# Evidence

engines RUNNING and privileges present while every probed path returned 404 (2026-07-05 to 2026-07-09)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-DBMI-046](../dbmi-cdc/L-DBMI-046.md)
