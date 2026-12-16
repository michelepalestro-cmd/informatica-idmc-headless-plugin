---
type: "IDMC Lesson"
title: "Reach a firewalled agent VM through a cloud IAP jump host"
description: "When direct SSH to the agent VM is blocked (source-IP allowlists, rotating egress), hop through a jump VM: `gcloud compute ssh <jump-vm> --zone <zone> --tunnel-through-iap --account=<user> --command \"ssh -i <key-file> <…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-001"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reach a firewalled agent VM through a cloud IAP jump host

When direct SSH to the agent VM is blocked (source-IP allowlists, rotating egress), hop through a jump VM: `gcloud compute ssh <jump-vm> --zone <zone> --tunnel-through-iap --account=<user> --command "ssh -i <key-file> <user>@<vm-ip> 'sudo bash -s'"`, with the script base64-encoded inline. Move large files with `gcloud compute scp` to the jump host first, then `scp` them on. Pin `--account` (or `CLOUDSDK_CORE_ACCOUNT`) on every call: a peer session can switch the global gcloud account, and the hop then lands as a user without the key (`Permission denied (publickey)`).

# Evidence

Used by several lanes when direct SSH and the cloud run-command channel were blocked or jammed[^evidence]

[^evidence]: Field evidence
