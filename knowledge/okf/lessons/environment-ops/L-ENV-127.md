---
type: "IDMC Lesson"
title: "Azure tag writes from git-bash can silently no-op, and az resource tag without -i replaces every tag: address by -g/-n, merge with -i, read back after a few seconds"
description: "`az tag update --resource-id <long ARM id> --operation Merge` and `az resource tag --ids <long ARM id>` returned no error but did not change a VM's tags under git-bash (the az.cmd wrapper mangles the long `--ids` value…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure tag writes from git-bash can silently no-op, and az resource tag without -i replaces every tag: address by -g/-n, merge with -i, read back after a few seconds

`az tag update --resource-id <long ARM id> --operation Merge` and `az resource tag --ids <long ARM id>` returned no error but did not change a VM's tags under git-bash (the az.cmd wrapper mangles the long `--ids` value and drops large JSON output), and `az vm update --set tags.k=v` did not land either. What worked: `az group update -n <rg> --set tags.k=v` for a resource group, and `az resource tag -g <rg> -n <name> --resource-type Microsoft.Compute/virtualMachines -i --tags k=v` for a resource. Without `-i`, `az resource tag` replaces the whole tag set, so pass `-i` or resend the existing tags. Tag reads lag writes by a few seconds: wait about 6 s before the read-back, and capture stdout and stderr through python instead of redirecting az straight to a file. Refines [L-ENV-016](../environment-ops/L-ENV-016.md).

# Evidence

2026-09-16: three write forms were silent no-ops with unchanged read-backs; the short -g/-n -i form landed and read back after a 6 s wait[^evidence]

[^evidence]: Field evidence
