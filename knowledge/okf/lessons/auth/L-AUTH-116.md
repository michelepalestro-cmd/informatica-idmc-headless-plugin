---
type: "IDMC Lesson"
title: "An org guard after every login accepts both org-id forms and fails closed"
description: "When prod and dev share a login URL, the credential alone decides the org."
tags: ["auth", "security", "401"]
x-idmc-id: "L-AUTH-116"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An org guard after every login accepts both org-id forms and fails closed

When prod and dev share a login URL, the credential alone decides the org. After each login, compare against an expected org id. Accept either form: v3 login reports the 22-character orgUUID, while v2 login and `GET /api/v2/org` report the short orgId (the org record carries `orgId`, `id` and `orgUUID`). Call /api/v2/org directly, not through the retrying wrapper, so a 401 cannot recurse into login. If the org cannot be proven, discard the session and raise. Refines [L-AUTH-047](../auth/L-AUTH-047.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
