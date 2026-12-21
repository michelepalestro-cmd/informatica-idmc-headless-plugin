---
type: "IDMC Lesson"
title: "Windows MAX_PATH makes deep paths look missing"
description: "Paths longer than the Windows MAX_PATH limit (260 characters) make `os.path.exists()` return false negatives."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-17"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Windows MAX_PATH makes deep paths look missing

Paths longer than the Windows MAX_PATH limit (260 characters) make `os.path.exists()` return false negatives. Use the `\\?\` extended-length prefix, or `cd` into the directory and work with short relative names.

# Evidence

False negatives on deeply nested folders[^evidence]

[^evidence]: Field evidence
