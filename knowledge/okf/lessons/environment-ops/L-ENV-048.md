---
type: "IDMC Lesson"
title: "Old .env backups keep old credentials and are often world-readable"
description: "Dated `.env` backups accumulate older credentials and are often created world-readable (0644)."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-048"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Old .env backups keep old credentials and are often world-readable

Dated `.env` backups accumulate older credentials and are often created world-readable (0644). Restrict them to 0600 at once, copy them to the approved backup location (or confirm every value has been rotated), then delete them from the host.

# Evidence

Eight backups changed from 0644 to 0600[^evidence]

[^evidence]: Field evidence
