---
type: "IDMC Lesson"
title: "Azure run-command invoke: root, a per-VM singleton and a 4 KB output tail"
description: "`python -m azure.cli vm run-command invoke -g <rg> -n <vm> --command-id RunShellScript --scripts @file.sh --query \"value[0].message\" -o tsv` runs as root through the Azure control plane, needs no SSH key and is the brea…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-003"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure run-command invoke: root, a per-VM singleton and a 4 KB output tail

`python -m azure.cli vm run-command invoke -g <rg> -n <vm> --command-id RunShellScript --scripts @file.sh --query "value[0].message" -o tsv` runs as root through the Azure control plane, needs no SSH key and is the break-glass path when SSH times out. It is a per-VM singleton: concurrent sessions get `Conflict: Run command extension execution is in progress`, sometimes for more than 5 minutes (retry with 25-60 s backoff). Output keeps only the last ~4 KB, so print small filtered results and write big dumps to a file on the VM to read back in chunks. `HOME` is `/root`, so `~` paths resolve wrong (use `sudo -u <user>` or set `HOME=/home/<user>`). Pass scripts as `--scripts @file` (inline multi-line scripts get mangled and a Windows command line caps at 32 KB); output arrives as `[stdout]...[stderr]...` inside `value[0].message`.

# Evidence

Conflicts and truncated output seen repeatedly across a week of shared use[^evidence]

[^evidence]: Field evidence
