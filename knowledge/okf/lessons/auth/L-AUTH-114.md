---
type: "IDMC Lesson"
title: "Detect the JWT switch from the token's shape and refresh before exp"
description: "No org field shows whether the org issues JWTs or session ids (the v2 org record has no auth-type field)."
tags: ["auth", "pattern", "403"]
x-idmc-id: "L-AUTH-114"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Detect the JWT switch from the token's shape and refresh before exp

No org field shows whether the org issues JWTs or session ids (the v2 org record has no auth-type field). A token with three base64url segments whose payload decodes to a dict is a JWT. Read `exp` without verifying the signature (a scheduling decision, not authorization) and re-login 60 s before it. Persist the last-seen mode and alert once when it flips: a parent-org admin can flip it. Under JWT, also treat 403 from active-bpel and dbmi as possible expiry (re-auth once). Under session ids, keep 403 failing fast. Refines [L-AUTH-032](../auth/L-AUTH-032.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
