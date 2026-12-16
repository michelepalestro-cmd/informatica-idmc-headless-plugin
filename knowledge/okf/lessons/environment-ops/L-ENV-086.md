---
type: "IDMC Lesson"
title: "Tableau connected apps: Direct Trust secrets cannot be rotated over the API, EAS token rules, and an embed token reaches every view its user can see"
description: "Rotation: a Direct Trust connected app cannot get a new secret over the API (secret creation has no JWT scope; 9 scope and version combinations returned 401), so move consumers to an External Authorization Server (EAS)…"
tags: ["environment-ops", "security", "409"]
x-idmc-id: "L-ENV-086"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau connected apps: Direct Trust secrets cannot be rotated over the API, EAS token rules, and an embed token reaches every view its user can see

Rotation: a Direct Trust connected app cannot get a new secret over the API (secret creation has no JWT scope; 9 scope and version combinations returned 401), so move consumers to an External Authorization Server (EAS) connected app with your own RSA key and a public JWKS. Its JWT `aud` must be `tableau:<site-luid>` (plain 'tableau' gives 10084), an embed token must not carry a header `iss` (409 'UUID string too large'), and deleting an old Direct Trust secret needs the scope `tableau:connected_app_direct_trust_secrets:delete`. Embedding: a `tableau:views:embed` token is not limited to one view; the JWT subject can open any view that user can see, so use a dedicated viewer user or restrict the connected app's project access, and mint tokens server-side only for a known referer. Headless Chromium with `--network host` on a busy Docker host loses the long bootstrapSession call to ERR_NETWORK_CHANGED (container veth churn): time and test pages from a bridge network or another machine.

# Evidence

Each code reproduced during extract-copy and key-rotation work; after the EAS switch the old secret's sign-in returned 401 (10090) and every consumer authenticated (2026-09-30 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
