---
type: "IDMC Lesson"
title: "Commit export trees with line-ending conversion off"
description: "Use a `.gitattributes` with `* -text`, `*.xml text eol=lf`, `*.json text eol=lf`, and `binary` for `*.bin`, `*.zip`, `*.png` and `*.jpg`."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-123"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Commit export trees with line-ending conversion off

Use a `.gitattributes` with `* -text`, `*.xml text eol=lf`, `*.json text eol=lf`, and `binary` for `*.bin`, `*.zip`, `*.png` and `*.jpg`. Automatic CRLF conversion rewrites the CAI XML, the IMF JSON in `bin/@<n>.bin` and the sidecar JSON, so any reuse of the original checksum lines would fail with MigrationSvc_073 and diffs would be noisy. Sorting connector actions, process objects and fields by `@name` with an XSLT before committing also keeps connector diffs readable, because the designer does not sort them.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
