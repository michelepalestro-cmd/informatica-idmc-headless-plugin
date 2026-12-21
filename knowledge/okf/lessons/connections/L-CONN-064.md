---
type: "IDMC Lesson"
title: "Export packages can carry connection secrets in plaintext"
description: "Connection passwords are masked in v3 exports, but CAI app connections authored with `encrypted=\"false\"` store values such as an OAuth client secret in clear, and every package that contains them does too."
tags: ["connections", "security"]
x-idmc-id: "L-CONN-064"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export packages can carry connection secrets in plaintext

Connection passwords are masked in v3 exports, but CAI app connections authored with `encrypted="false"` store values such as an OAuth client secret in clear, and every package that contains them does too. Keep packages in a private 0600 location (never a shared desktop, drive, ticket or repo), never print their contents, and rotate the affected secrets after the migration.

# Evidence

A Salesforce OAuth client secret found in plaintext in export packages (2026-09-28)[^evidence]

[^evidence]: Field evidence
