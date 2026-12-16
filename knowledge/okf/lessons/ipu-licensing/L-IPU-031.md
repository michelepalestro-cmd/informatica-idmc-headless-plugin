---
type: "IDMC Lesson"
title: "Entitlement ground truth: privileges, feature flags, licences, engines and selections, never products[] or a bare 404"
description: "The v3 login `products[]` may name only the base entitlement ('Integration Cloud') while CDGC, MCC, CDQ, DAM, Data Prep, DBMI, CAI, MDM, CLAIRE GPT and API Manager ride under it."
tags: ["ipu-licensing", "overturned", "404"]
x-idmc-id: "L-IPU-031"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Entitlement ground truth: privileges, feature flags, licences, engines and selections, never products[] or a bare 404

The v3 login `products[]` may name only the base entitlement ('Integration Cloud') while CDGC, MCC, CDQ, DAM, Data Prep, DBMI, CAI, MDM, CLAIRE GPT and API Manager ride under it. Verify each capability against: the identity-service Login (roles, `effectivePrivileges`, `feature.<cap>.*` flags; [L-IPU-032](../ipu-licensing/L-IPU-032.md)); `EffectiveLicenses()` `active[]` ([L-IPU-030](../ipu-licensing/L-IPU-030.md)); the engines deployed on each agent (`GET /api/v2/agent/details/<agentId>`); the runtime-environment selections (what can be enabled); and real design objects of the type in `GET /public/core/v3/objects`. A bare 404 on a guessed path means wrong path or host; `objects?q=type=='X'` returning 0 proves nothing (the filter is not validated); the connector catalog is not entitlement. With no agent installed, entitlement is unresolved, not disproven. This retired about 90 false 'buy a licence' escalations on one org.

# Evidence

Capabilities proven usable on orgs whose products[] said only Integration Cloud (2026-07-04 to 2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-IPU-049](../ipu-licensing/L-IPU-049.md)
* [L-IPU-050](../ipu-licensing/L-IPU-050.md)
