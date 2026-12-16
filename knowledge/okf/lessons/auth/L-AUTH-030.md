---
type: "IDMC Lesson"
title: "Session cache that held: one 0600 file per org, grant time, 25-minute refresh, one retry on 401"
description: "Cache `{sid, serverUrl, orgId, t}` in a mode-0600 file per org and reuse it across every script and browser run; log in again when it is older than 1,500 s."
tags: ["auth", "recipe", "401", "500"]
x-idmc-id: "L-AUTH-030"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Session cache that held: one 0600 file per org, grant time, 25-minute refresh, one retry on 401

Cache `{sid, serverUrl, orgId, t}` in a mode-0600 file per org and reuse it across every script and browser run; log in again when it is older than 1,500 s. Keep the v3 session in its own cache (also about 25 minutes) and the CDGC JWT for about 20 minutes, renewing on 401. Serialize logins with a file lock and re-check the cache after taking the lock, treat an HTML 200 as an expired session, and on an API 401 drop the cache and log in exactly once more. Wrappers that return `(status, body)` without raising need callers that check the status.

# Evidence

Stable across the September tooling and a full org migration (2026-09-28)[^evidence]

[^evidence]: Field evidence
