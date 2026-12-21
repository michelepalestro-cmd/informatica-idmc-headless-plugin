---
type: "IDMC Lesson"
title: "git-bash swallows az: call python -m azure.cli"
description: "Under git-bash the `az.cmd` wrapper can lose its stdout handle: `-o json` output and file redirects come back empty (0 bytes) with exit code 0, so a failed create looks successful."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-016"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# git-bash swallows az: call python -m azure.cli

Under git-bash the `az.cmd` wrapper can lose its stdout handle: `-o json` output and file redirects come back empty (0 bytes) with exit code 0, so a failed create looks successful. Call the CLI as a module (`python -m azure.cli <args>`), set `AZURE_CORE_USE_PAGER=false` and `PYTHONUTF8=1`, never treat an empty result as "no data", and read the resource back after creating it. Do not write az JSON to a POSIX temp path and read it with Windows Python; parse stdin instead. Newer evidence: [L-ENV-127](../environment-ops/L-ENV-127.md).

# Evidence

A VM create 'succeeded' while only an empty resource group existed; the module form showed the real error[^evidence]

[^evidence]: Field evidence
