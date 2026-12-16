---
type: "IDMC Lesson"
title: "%VAR% does not expand in bash"
description: "Writing to `%LOCALAPPDATA%/...` from bash created a folder literally named `%LOCALAPPDATA%` inside the working tree, and a plaintext cloud key landed in it."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-020"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# %VAR% does not expand in bash

Writing to `%LOCALAPPDATA%/...` from bash created a folder literally named `%LOCALAPPDATA%` inside the working tree, and a plaintext cloud key landed in it. Use `$LOCALAPPDATA` (or `cygpath`) or an absolute path, and after such a mistake search for stray literal folders and key files.

# Evidence

A stray literal folder holding a key was found during a cleanup and quarantined for rotation[^evidence]

[^evidence]: Field evidence
