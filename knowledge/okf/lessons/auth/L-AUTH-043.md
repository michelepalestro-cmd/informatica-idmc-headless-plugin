---
type: "IDMC Lesson"
title: "Rotate a password by updating every stored copy, clearing the guard, and verifying with one login"
description: "After a human changes the password: prompt for it without echo; write it in place into every creds file (same inode, backups kept, mode 600); delete the lockout block file and the session caches; verify with exactly one…"
tags: ["auth", "security"]
x-idmc-id: "L-AUTH-043"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rotate a password by updating every stored copy, clearing the guard, and verifying with one login

After a human changes the password: prompt for it without echo; write it in place into every creds file (same inode, backups kept, mode 600); delete the lockout block file and the session caches; verify with exactly one login; only then restart the dependent services. Inventory the touchpoints first: host creds files, service env files, catalog sources that store the user's password (the CDI lineage source keeps a user and password in its options), and MCP OAuth clients created with that password; each must be updated or recreated, or it fails or re-locks the account.

# Evidence

Rotation script and a cutover report listing four touchpoints (2026-09-29)[^evidence]

[^evidence]: Field evidence
