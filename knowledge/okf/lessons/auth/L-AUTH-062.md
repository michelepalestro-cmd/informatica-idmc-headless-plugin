---
type: "IDMC Lesson"
title: "Roles and privileges are readable over v3; the privilege list is the REST proxy for entitlement"
description: "`GET /public/core/v3/roles` (for example 59 roles: 35 system and 24 custom; items carry `id` and `roleName`) and `GET /public/core/v3/privileges` (for example 897 effective privileges) return 200."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-062"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Roles and privileges are readable over v3; the privilege list is the REST proxy for entitlement

`GET /public/core/v3/roles` (for example 59 roles: 35 system and 24 custom; items carry `id` and `roleName`) and `GET /public/core/v3/privileges` (for example 897 effective privileges) return 200. Grep the privileges for a product's prefix before answering whether it is licensed, for example `create.dbmi.task`, `feature.cdam.*`, `create.mcp.CatalogSourceConfiguration` or `metering.admin`.

# Evidence

200 live (2026-07-25)[^evidence]

[^evidence]: Field evidence
