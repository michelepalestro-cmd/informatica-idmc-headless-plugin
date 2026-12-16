---
type: "IDMC Lesson"
title: "With JWT-on-login enabled, the v3 sessionId itself can serve as the CDGC Bearer"
description: "When Administrator > Authentication sets the org's authentication type to JWT, `POST /saas/public/core/v3/login` returns a JWT in `userInfo.sessionId` (starts with `ey`, about 1,700 characters)."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-004"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# With JWT-on-login enabled, the v3 sessionId itself can serve as the CDGC Bearer

When Administrator > Authentication sets the org's authentication type to JWT, `POST /saas/public/core/v3/login` returns a JWT in `userInfo.sessionId` (starts with `ey`, about 1,700 characters). CDGC accepted that value as `Authorization: Bearer` (with the same value in `IDS-SESSION-ID` and the org id in `X-INFA-ORG-ID`) for reads and for content/publish writes. Where the org is not on JWT-on-login, mint the Bearer through `jwt/Token` ([L-CDGC-001](../cdgc/L-CDGC-001.md)).

# Evidence

sessionId began with ey and was accepted by CDGC GETs (2026-06-27) and by reads plus publish writes (2026-08-20)[^evidence]

[^evidence]: Field evidence
