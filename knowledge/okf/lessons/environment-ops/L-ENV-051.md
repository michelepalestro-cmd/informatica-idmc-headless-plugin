---
type: "IDMC Lesson"
title: "Export packages and design objects can carry plaintext secrets"
description: "Connection passwords are masked in v3 exports, but a CAI app connection whose attributes were written with `encrypted=\"false\"` stores client ids, client secrets and passwords in plaintext, and every export package that…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-051"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export packages and design objects can carry plaintext secrets

Connection passwords are masked in v3 exports, but a CAI app connection whose attributes were written with `encrypted="false"` stores client ids, client secrets and passwords in plaintext, and every export package that contains it does too. Mark secret attributes masked or encrypted when authoring; treat every package zip as a secret (store it 0600, off shared folders and tickets, and leave a README where it used to be); never print package contents into logs; rotate the affected credential after a migration.

# Evidence

Package inspection found an OAuth client secret in plaintext[^evidence]

[^evidence]: Field evidence
