---
type: "IDMC Lesson"
title: "Run automation from a private scratch directory"
description: "Other sessions writing scripts into a shared folder such as `%TEMP%` can leave files like `inspect.py` that shadow standard-library modules and break imports (Playwright stopped importing)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run automation from a private scratch directory

Other sessions writing scripts into a shared folder such as `%TEMP%` can leave files like `inspect.py` that shadow standard-library modules and break imports (Playwright stopped importing). Run automation from a private scratch directory.

# Evidence

The import broke until the stray file was avoided[^evidence]

[^evidence]: Field evidence
