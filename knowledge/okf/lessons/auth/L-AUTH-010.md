---
type: "IDMC Lesson"
title: "Route families mount per pod and per licensed engine, not per org"
description: "Probed the same week on a `dm-us` org and a `dmp-us` sub-org: `GET /api/v2/license`, `/api/v2/loginAudit`, `/api/v2/{dss,dtemplate,dmask,dreplicate,plan,fileListener}`, `/public/core/v3/runtimeEnvironments` (also with `…"
tags: ["auth", "gotcha", "404"]
x-idmc-id: "L-AUTH-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Route families mount per pod and per licensed engine, not per org

Probed the same week on a `dm-us` org and a `dmp-us` sub-org: `GET /api/v2/license`, `/api/v2/loginAudit`, `/api/v2/{dss,dtemplate,dmask,dreplicate,plan,fileListener}`, `/public/core/v3/runtimeEnvironments` (also with `?limit=1`) and `/public/core/v3/{agent,agentGroups,tags,licenses,orgs,permissions}` answered 200 on the first and 404 on the second, while `/api/v2/runtimeEnvironment` and `/api/v2/agent` answered on both. Prefer the v2 admin forms and never generalise a route inventory from one org.

# Evidence

Live A/B; runtimeEnvironments retested three ways (2026-07-26)[^evidence]

[^evidence]: Field evidence
