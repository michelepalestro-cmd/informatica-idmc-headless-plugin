---
type: "IDMC Lesson"
title: "Grow a GCP persistent disk online, with the right identity, before a backup that needs twice the space"
description: "A backup that copies the data before archiving (for example an application backup in copy mode) needs about 2x the data size free on the same disk."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-070"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Grow a GCP persistent disk online, with the right identity, before a backup that needs twice the space

A backup that copies the data before archiving (for example an application backup in copy mode) needs about 2x the data size free on the same disk. Grow the disk online: `gcloud compute disks resize <disk> --size <GB> --zone <zone> --account <identity-with-compute.disks.resize>` (an ops service account without `compute.disks.resize` was refused, so pin an identity that has it, [L-ENV-009](../environment-ops/L-ENV-009.md)), then on the VM rescan the device and `resize2fs /dev/<dev>`; no reboot or unmount was needed. Disk growth is spend: get the approvals first, and remember that weekly instance archives to object storage grow with the data too. Newer evidence: [L-ENV-119](../environment-ops/L-ENV-119.md).

# Evidence

One data disk grown online and the filesystem extended without downtime[^evidence]

[^evidence]: Field evidence
