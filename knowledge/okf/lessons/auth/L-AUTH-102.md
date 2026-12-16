---
type: "IDMC Lesson"
title: "Retry policy for IDMC REST: one re-login on 401, bounded 429 backoff, resend only read-only calls after a dropped connection"
description: "A maintained client does: on 401, log in once and resend; if that login fails, stop and tell the user (never loop, to avoid lockout)."
tags: ["auth", "pattern", "429"]
x-idmc-id: "L-AUTH-102"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retry policy for IDMC REST: one re-login on 401, bounded 429 backoff, resend only read-only calls after a dropped connection

A maintained client does: on 401, log in once and resend; if that login fails, stop and tell the user (never loop, to avoid lockout). On 429, wait `Retry-After` (seconds or HTTP date) or `ratelimit-reset` (seconds), capped at 60 s, up to 3 times; Informatica documents neither header for v3, so without one back off 2, 4, 8 s plus up to 25% jitter. On EOF or connection reset (IDMC drops connections now and then in long call runs) resend only GETs and read-only POSTs such as `/public/core/v3/lookup`, at most twice (1 s, 2 s); never resend writes, which may already have been applied. A lookup still rate-limited after retries should leave the asset in the deploy set rather than drop it.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
