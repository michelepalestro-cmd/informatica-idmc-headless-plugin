---
type: "IDMC Lesson"
title: "Host map: log in at the domain host, then use the pod, per-pod service and shared domain hosts"
description: "Login and identity-service: `https://<domain>.informaticacloud.com`."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-002"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Host map: log in at the domain host, then use the pod, per-pod service and shared domain hosts

Login and identity-service: `https://<domain>.informaticacloud.com`. Platform: `https://<pod>.<domain>.informaticacloud.com` with v2 under `/saas/api/v2`, v3 under `/saas/public/core/v3` and, without `/saas`, FRS (`/frs/...`), runtime selections (`/runtime/api/v2/...`) and the licence service (`/license-service/api/v1/...`). Per-pod services: `<pod>-cai` (CAI), `<pod>-mdm` (MDM runtime, no `/saas`), `<pod>-ing` (Database Ingestion), `<pod>-dqprofile` (profiling), `<pod>-dqcloud-api` (CDQ dictionaries). Shared: `idmc-api.<domain>` (CDGC `data360`, Marketplace, MDM control), `cdgc-api.<domain>` (CDGC write plane), `hdm.<domain>` (MCP asset management), `mcp.<domain>` (managed MCP servers). A route sent to the wrong host 404s, which is not a capability signal.

# Evidence

200s per host with the matching header on pods under two domain labels, 2026-07-06 to 2026-09-29[^evidence]

[^evidence]: Field evidence
