---
type: "IDMC Lesson"
title: "Host-script lockout guard: file lock, re-check, and a block file keyed to the creds fingerprint"
description: "Serialize logins with `fcntl.flock` on a lock file and re-check the session cache after taking the lock, because another process may just have logged in."
tags: ["auth", "security", "401", "429"]
x-idmc-id: "L-AUTH-041"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Host-script lockout guard: file lock, re-check, and a block file keyed to the creds fingerprint

Serialize logins with `fcntl.flock` on a lock file and re-check the session cache after taking the lock, because another process may just have logged in. When the server rejects a login (any 4xx other than 429), write a block file holding the SHA-256 fingerprint of the creds file; while the fingerprint matches, every process refuses to log in ("fix the creds or delete the block file"). A 5xx or 429 does not block, and an API 401 triggers exactly one re-login. Test it against a mocked network: after a rejected login, 10 further attempts must make 0 network logins, and changing the creds file must lift the block.

# Evidence

Mocked-network tests 11/11 (2026-09-28)[^evidence]

[^evidence]: Field evidence
