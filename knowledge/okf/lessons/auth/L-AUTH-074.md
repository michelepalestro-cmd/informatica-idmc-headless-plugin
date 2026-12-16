---
type: "IDMC Lesson"
title: "Establish entitlement ground truth in six reads and classify each capability"
description: "(1) Identity-service Login: roles, `effectivePrivileges`, `feature.<cap>.*` flags."
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-074"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Establish entitlement ground truth in six reads and classify each capability

(1) Identity-service Login: roles, `effectivePrivileges`, `feature.<cap>.*` flags. (2) `GET /api/v2/agent/details/<agentId>` on every agent: engines and their status. (3) Runtime-environment selections: which services are enabled. (4) Licence service `EffectiveLicenses()`: active licences. (5) v3 object counts per type, as content only, because the `q=type==` filter is not validated. (6) A free create call that validates. Then classify each capability as HEADLESS (REST works), UI-ONLY (provisioned, no REST write) or PURCHASE (engine and privilege genuinely absent).

# Evidence

Procedure used to correct about 90 false licence escalations (2026-07-06) and re-applied in September orgs (2026-09-23/28)[^evidence]

[^evidence]: Field evidence
