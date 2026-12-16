---
type: "IDMC Lesson"
title: "Export packages can hold plaintext secrets: treat the zip as a secret"
description: "Connection passwords are masked, but a CAI app connection authored with `encrypted=\"false\"` carries its OAuth client id and secret in clear, so every package containing it does too."
tags: ["migration", "security"]
x-idmc-id: "L-MIG-018"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export packages can hold plaintext secrets: treat the zip as a secret

Connection passwords are masked, but a CAI app connection authored with `encrypted="false"` carries its OAuth client id and secret in clear, so every package containing it does too. Keep packages in a private 0600 location (not a desktop, share or repository), never print their contents in logs, and rotate the exposed secret after the migration.

# Evidence

found by package inspection (2026-09-28)[^evidence]

[^evidence]: Field evidence
