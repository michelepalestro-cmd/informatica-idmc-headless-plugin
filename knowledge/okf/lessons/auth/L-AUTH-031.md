---
type: "IDMC Lesson"
title: "Share one cached session under a file lock rather than a fresh login per agent"
description: "Parallel agents sharing an unguarded session file overwrite or expire each other's session and produce confusing 401s."
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-031"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Share one cached session under a file lock rather than a fresh login per agent

Parallel agents sharing an unguarded session file overwrite or expire each other's session and produce confusing 401s. The fix that held is one shared cache per org, written under a file lock and re-checked after locking, not a fresh login per agent or per script: the extra logins are themselves a lockout risk.

# Evidence

401s from overwritten caches (2026-06-27); a lock attributed to per-script login volume (2026-08-20); no lockouts across dozens of sessions with one shared cache (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-081](../auth/L-AUTH-081.md)
