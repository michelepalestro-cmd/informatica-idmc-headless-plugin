---
type: "IDMC Lesson"
title: "Store a credential in a secret manager by streaming it, and verify by hash"
description: "Create the secret by streaming the existing credential file into the secret manager without printing it (labels for app and purpose, automatic replication), then verify that the stored version is byte-identical by compa…"
tags: ["environment-ops", "security", "403"]
x-idmc-id: "L-ENV-047"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Store a credential in a secret manager by streaming it, and verify by hash

Create the secret by streaming the existing credential file into the secret manager without printing it (labels for app and purpose, automatic replication), then verify that the stored version is byte-identical by comparing length and SHA-256, never by displaying it. Keep one vault item per role, so a 403 becomes a choice of login rather than a debugging session.

# Evidence

The stored version matched in length and SHA-256[^evidence]

[^evidence]: Field evidence
