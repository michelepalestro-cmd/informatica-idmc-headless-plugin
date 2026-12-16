---
type: "IDMC Lesson"
title: "Make Docker wait for its data disk, which also makes a hard reset safe"
description: "If Docker's data-root is on a separate mount, add a systemd drop-in with `RequiresMountsFor=<mount>` to `docker.service`; enabling docker alone raced the mount and the stack did not start after a reboot."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-032"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make Docker wait for its data disk, which also makes a hard reset safe

If Docker's data-root is on a separate mount, add a systemd drop-in with `RequiresMountsFor=<mount>` to `docker.service`; enabling docker alone raced the mount and the stack did not start after a reboot. With the drop-in, `gcloud compute instances reset <vm>` is a safe recovery when a VM is IO-saturated and sshd no longer returns its banner (the reset needs an operator cloud login, not the VM's service account). Newer evidence: [L-ENV-101](../environment-ops/L-ENV-101.md).

# Evidence

A reboot outage fixed on four VMs; a banner-dead VM recovered by reset[^evidence]

[^evidence]: Field evidence
