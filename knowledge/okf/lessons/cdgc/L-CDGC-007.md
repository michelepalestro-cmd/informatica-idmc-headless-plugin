---
type: "IDMC Lesson"
title: "CDGC entitlement truth: RE services, agent engines, privileges and a real create, never products[] or guessed 404s"
description: "Do not conclude CDGC is unavailable from the login `products[]` list (it often shows only \"Integration Cloud\") or from 404s on guessed paths."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-007"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC entitlement truth: RE services, agent engines, privileges and a real create, never products[] or guessed 404s

Do not conclude CDGC is unavailable from the login `products[]` list (it often shows only "Integration Cloud") or from 404s on guessed paths. Check the runtime environment's service selections (`Data Governance and Catalog` enabled:true in `GET .../runtime/api/v2/runtimeEnvironment/<reId>/selections/ui`), the agent engines `Metadata_Platform_Service` and `Metadata_Foundation_Agent` RUNNING (`GET /api/v2/agent/details/<agentId>`), privileges such as `create.mcp.CatalogSourceConfiguration`, `execute.mcp.CatalogSourceConfiguration` and `create.PROFILE` with the Governance Owner/Administrator roles, and whether a real catalog-source create validates. An empty catalog means unpopulated, not unentitled.

# Evidence

Catalog sources created and scans COMPLETED, glossary written, on an org whose login listed only Integration Cloud[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-129](../cdgc/L-CDGC-129.md)
