---
type: "IDMC Lesson"
title: "Identity-provider and connection-pool traps in test logins"
description: "Keycloak users created by CLI need required actions cleared, a non-temporary password and names before a password grant works; confidential clients need the client secret for password grants (a 401 otherwise looks like…"
tags: ["environment-ops", "gotcha", "401"]
x-idmc-id: "L-ENV-057"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Identity-provider and connection-pool traps in test logins

Keycloak users created by CLI need required actions cleared, a non-temporary password and names before a password grant works; confidential clients need the client secret for password grants (a 401 otherwise looks like a broken user); a `+` in a form-encoded username becomes a space unless URL-encoded; RBAC deny tests need a user holding only the role under test. pgbouncer in transaction mode handed out read-only sessions until `SERVER_RESET_QUERY_ALWAYS=1`, and it rejects some startup parameters, so harnesses that set them connect to Postgres directly.

# Evidence

Personas minted tokens after the fixes; passing tests went from 250 to 398 after the pool fix[^evidence]

[^evidence]: Field evidence
