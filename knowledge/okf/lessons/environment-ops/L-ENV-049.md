---
type: "IDMC Lesson"
title: "Rotate a shared credential in one coordinated window with every consumer listed"
description: "Before rotating, list every consumer: service env files, host creds files, IDMC connections, CDC tasks, BI data sources, admin tools, pipelines, secret-manager copies, catalog scanners that store the password, and OAuth…"
tags: ["environment-ops", "process"]
x-idmc-id: "L-ENV-049"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rotate a shared credential in one coordinated window with every consumer listed

Before rotating, list every consumer: service env files, host creds files, IDMC connections, CDC tasks, BI data sources, admin tools, pipelines, secret-manager copies, catalog scanners that store the password, and OAuth clients that store the user's password (those must be recreated). Rotate after critical events such as demos rather than before; change the credential at the source, update every consumer within minutes, clear the lockout-guard block, verify with exactly one login, restart the consumers and run the end-to-end rehearsal.

# Evidence

Rotation plans with full consumer lists; a rotation script re-armed the login guard with one verified login[^evidence]

[^evidence]: Field evidence
