---
type: "IDMC Lesson"
title: "Create automation users as identityType 2 (non-human); users list caps at limit 200 and is dynamically rate limited"
description: "`POST /public/core/v3/users` accepts `identityType`: 1 = human, 2 = non-human account for integrations and APIs; it is required when the org enforces multi-factor authentication, so service users for scripts should be c…"
tags: ["auth", "fact"]
x-idmc-id: "L-AUTH-134"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create automation users as identityType 2 (non-human); users list caps at limit 200 and is dynamically rate limited

`POST /public/core/v3/users` accepts `identityType`: 1 = human, 2 = non-human account for integrations and APIs; it is required when the org enforces multi-factor authentication, so service users for scripts should be created as 2. Other documented fields: forcePasswordChange, maxLoginAttempts, authentication (non-zero = SAML, then aliasName required), and roles or groups (one of them required). Omit password and IDMC emails an activation link. `GET /public/core/v3/users?q=userName=="<n>"&limit=<<=200>&skip=<n>` (default 100); the users resource answers 'too many requests' under load, so throttle bulk loops. Refines [L-AUTH-057](../auth/L-AUTH-057.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
