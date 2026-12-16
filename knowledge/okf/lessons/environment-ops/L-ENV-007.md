---
type: "IDMC Lesson"
title: "Move code to a VM as base64, never through heredocs, scp or remote editors"
description: "Heredocs, scp, terminal editors and inline run-command scripts mangle backslashes and strip quotes in regexes and nested f-strings."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move code to a VM as base64, never through heredocs, scp or remote editors

Heredocs, scp, terminal editors and inline run-command scripts mangle backslashes and strip quotes in regexes and nested f-strings. Write the file locally, base64-encode it, send the text, decode it on the VM (`base64 -d > file` or python3) and verify with a checksum or `od -c` before running it. Avoid inline f-strings with nested quotes in commands shipped over SSH.

# Evidence

Scripts ran unmodified after base64 transfer; SyntaxErrors before[^evidence]

[^evidence]: Field evidence
