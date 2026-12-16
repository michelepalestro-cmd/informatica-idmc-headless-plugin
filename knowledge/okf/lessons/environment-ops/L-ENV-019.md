---
type: "IDMC Lesson"
title: "git-bash mangles brace JMESPath queries and cmd builtins"
description: "git-bash brace-expands `az ..."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-019"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# git-bash mangles brace JMESPath queries and cmd builtins

git-bash brace-expands `az ... --query '{a:b}'`, which gives "invalid jmespath_type" errors: use `-o tsv` with a brace-free query (`--query 'value[0].message'`), `-o table`, or omit `--query` (`-o none`). Calling cmd builtins such as `cmd //c "mklink /J ..."` from git-bash can fail with "The filename, directory name, or volume label syntax is incorrect" even with `MSYS_NO_PATHCONV=1`: write the command into a `.bat` file and run that (directory junctions need no elevation).

# Evidence

The .bat approach succeeded where direct calls failed[^evidence]

[^evidence]: Field evidence
