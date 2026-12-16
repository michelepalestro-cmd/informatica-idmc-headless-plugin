---
type: "IDMC Lesson"
title: "The IICS catalog source stores a user password: rotation breaks it and its JSON is secret-bearing"
description: "An IICS source keeps `IICS URL`, `IICS User` and `IICS Password` in `typeOptions` and signs in as that user, so its scans fail when that password rotates."
tags: ["cdgc", "security"]
x-idmc-id: "L-CDGC-030"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The IICS catalog source stores a user password: rotation breaks it and its JSON is secret-bearing

An IICS source keeps `IICS URL`, `IICS User` and `IICS Password` in `typeOptions` and signs in as that user, so its scans fail when that password rotates. Use a dedicated service login you own (never a personal or borrowed login) and put the source on the rotation checklist. A GET returns the password option as a long opaque string (about 300 characters, probably encrypted; not verified), so treat saved source JSON backups as secret-bearing files.

# Evidence

Cutover rotation list item; inspection of saved GET bodies (value length only, never printed)[^evidence]

[^evidence]: Field evidence
