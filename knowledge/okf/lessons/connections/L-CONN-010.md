---
type: "IDMC Lesson"
title: "Renaming a shared connection is risky"
description: "A rename is an update that re-sends the whole object: for key-based connections (BigQuery V2) a rewrite without the secret blanks the key, and other tools and sessions may reference the connection by name."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Renaming a shared connection is risky

A rename is an update that re-sends the whole object: for key-based connections (BigQuery V2) a rewrite without the secret blanks the key, and other tools and sessions may reference the connection by name. Rename only in a coordinated window, re-supply the secret, and re-test.

# Evidence

Decision note after a key was blanked (2026-09-24)[^evidence]

[^evidence]: Field evidence
