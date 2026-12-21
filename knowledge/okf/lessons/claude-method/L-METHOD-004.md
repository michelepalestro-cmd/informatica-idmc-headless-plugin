---
type: "IDMC Lesson"
title: "Lockout guard: serialize logins and block on a rejected login until the creds change"
description: "Take an exclusive `fcntl.flock` on a lock file before logging in, then re-check the session cache (another process may just have logged in)."
tags: ["claude-method", "security", "429"]
x-idmc-id: "L-METHOD-004"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lockout guard: serialize logins and block on a rejected login until the creds change

Take an exclusive `fcntl.flock` on a lock file before logging in, then re-check the session cache (another process may just have logged in). If the server rejects the login (HTTP 4xx other than 429), write a block file holding the SHA-256 fingerprint of the creds file; while the fingerprint still matches, every process refuses to log in ("fix the creds or delete the block file"). 5xx and 429 do not block. A long-running service whose scheduler ticks every few seconds pauses logins for hours after an auth rejection (for example 21,600 s) and for about 60 s after a transient failure, and shows the block on its health endpoint. A password-rotation script writes the new value in place, deletes the block file and the caches, and verifies with exactly one login.

# Evidence

Mocked-network tests 11/11 for the host helper and 14/14 for the service: a rejected login followed by 10-20 attempts made 0 network calls; a 503 did not block[^evidence]

[^evidence]: Field evidence
