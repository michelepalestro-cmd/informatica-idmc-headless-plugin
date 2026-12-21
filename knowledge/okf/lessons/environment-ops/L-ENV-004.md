---
type: "IDMC Lesson"
title: "Managed run-commands run beside a jammed singleton, but are capped and may be undeletable"
description: "`vm run-command create -g <rg> --vm-name <vm> --name <n> --script \"...\"` creates a named child resource that does not share the invoke singleton; read its output with `vm run-command show -g <rg> --vm-name <vm> --run-co…"
tags: ["environment-ops", "workaround"]
x-idmc-id: "L-ENV-004"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed run-commands run beside a jammed singleton, but are capped and may be undeletable

`vm run-command create -g <rg> --vm-name <vm> --name <n> --script "..."` creates a named child resource that does not share the invoke singleton; read its output with `vm run-command show -g <rg> --vm-name <vm> --run-command-name <n> --instance-view --query instanceView.output -o tsv` (create returns no output, so fold create and show into one call). Output is tail-capped at ~4 KB and front-truncates, so a big base64 blob loses its head (chunk with `split -b 3000`, or use `--output-blob-uri`). Managed run-commands are capped at 25 per VM, and a `CanNotDelete` resource lock stops them from being deleted (`ScopeLocked`), so the slots eventually fill; then fall back to invoke. `docker exec -i <container> python manage.py shell < /tmp/x.py` works through a managed run-command.

# Evidence

Managed run-commands ran while invoke stayed locked; all 25 slots were full on a locked VM[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-ENV-055](../environment-ops/L-ENV-055.md)
