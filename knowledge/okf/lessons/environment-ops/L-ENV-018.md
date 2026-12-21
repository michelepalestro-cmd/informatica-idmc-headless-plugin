---
type: "IDMC Lesson"
title: "Scripts that shell out to bash wrappers can false-RED under git-bash"
description: "A Python gate that calls `bash <wrapper>.sh` from git-bash can have its `/c/...` drive paths rewritten into bogus Windows paths, so the wrapper fails and the gate reports RED while the data is fine."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-018"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scripts that shell out to bash wrappers can false-RED under git-bash

A Python gate that calls `bash <wrapper>.sh` from git-bash can have its `/c/...` drive paths rewritten into bogus Windows paths, so the wrapper fails and the gate reports RED while the data is fine. Run such gates from cmd or PowerShell, or call the tool directly without a shell wrapper.

# Evidence

The same gate went green from PowerShell[^evidence]

[^evidence]: Field evidence
