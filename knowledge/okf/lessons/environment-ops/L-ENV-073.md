---
type: "IDMC Lesson"
title: "Push host backups to Azure Blob with curl and a SAS, sending the SAS base64-encoded through run-command"
description: "Prefer no secret at all: give the VM a managed identity with Storage Blob Data Contributor on one private container and upload with `az storage blob upload --auth-mode login` (or `azcopy login --identity`), then remove…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-073"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Push host backups to Azure Blob with curl and a SAS, sending the SAS base64-encoded through run-command

Prefer no secret at all: give the VM a managed identity with Storage Blob Data Contributor on one private container and upload with `az storage blob upload --auth-mode login` (or `azcopy login --identity`), then remove the role. If a SAS is unavoidable, make it create-and-write only (`cw`), container-scoped and expiring within hours, copy it to the VM as a root-only 0600 file, and never send it through `az vm run-command`: run-command scripts and parameters persist on the VM and in Azure logs, and base64 is not protection. A single Put Blob was enough for dumps of about 300 MB. When `az vm run-command` scripts without secrets break on spaces from Windows, base64 the whole script and pass `--scripts 'echo${IFS}'"$B64"'|base64${IFS}-d|bash'`, single-quoting `${IFS}` ([L-ENV-003](../environment-ops/L-ENV-003.md)). For recurring backups use the managed identity from `/etc/cron.d`, add a lifecycle rule (for example delete after 90 days), and list the cron entry and script for removal at decommission.

# Evidence

3.3 GB in 429 files uploaded; the daily cron produced fresh dated backups the next night; raw-SAS quoting gave 409s and azcopy failed the same way[^evidence]

[^evidence]: Field evidence
