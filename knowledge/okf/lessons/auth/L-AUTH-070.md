---
type: "IDMC Lesson"
title: "The login products[] list is a licensing label, not the entitlement map"
description: "The v3 login `products[]` list can name only \"Integration Cloud\" while the org is entitled to CAI, Database Ingestion, CDGC, MDM, DAM, CDQ, CLAIRE GPT and hundreds of connector types."
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-070"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The login products[] list is a licensing label, not the entitlement map

The v3 login `products[]` list can name only "Integration Cloud" while the org is entitled to CAI, Database Ingestion, CDGC, MDM, DAM, CDQ, CLAIRE GPT and hundreds of connector types. Read entitlement instead from the identity-service Login (roles, `effectivePrivileges`, `feature.<cap>.*` flags), the licence service `EffectiveLicenses()`, `agentEngines[]` per agent, the runtime-environment service selections, the managed MCP registry, the console app switcher, and whether a real create call validates.

# Evidence

59 roles, 897 privileges and 88 feature flags with products listing Integration Cloud only (2026-07-09); selections enabled for CAI, DBMI and governance (2026-09-23); CDGC writes in such an org (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-085](../auth/L-AUTH-085.md)
