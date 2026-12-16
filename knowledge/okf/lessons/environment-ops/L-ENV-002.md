---
type: "IDMC Lesson"
title: "Never pipe stdin through gcloud compute ssh on Windows"
description: "On Windows, `gcloud compute ssh` shells out to plink.exe rather than OpenSSH, and piping a script on stdin through it injects a stray \"y\" (the host-key prompt answer) into the stream."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-002"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never pipe stdin through gcloud compute ssh on Windows

On Windows, `gcloud compute ssh` shells out to plink.exe rather than OpenSSH, and piping a script on stdin through it injects a stray "y" (the host-key prompt answer) into the stream. Copy the script with `gcloud compute scp` or inline it base64-encoded in `--command`, then run it. IAP tunnels from Windows are also slow, so run long ones in the background.

# Evidence

Repeated observations on a Windows workstation[^evidence]

[^evidence]: Field evidence
