---
type: "IDMC Lesson"
title: "A service that logs in on its own must back off for hours after an auth rejection"
description: "A scheduler that ticks every few seconds locks the account within a minute if it retries a rejected login."
tags: ["auth", "security"]
x-idmc-id: "L-AUTH-042"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A service that logs in on its own must back off for hours after an auth rejection

A scheduler that ticks every few seconds locks the account within a minute if it retries a rejected login. After a 4xx answer other than 429, block logins for hours (a 6-hour default, 21,600 s); after a network failure or 5xx, block for 60 s; show the block on the service's health endpoint and clear it on a good login. To retry sooner, fix the creds and recreate the service. Test it in a throwaway container with `--network none` against a fake login server.

# Evidence

14/14 offline tests; 20 retries during a block made 0 network calls (2026-09-28)[^evidence]

[^evidence]: Field evidence
