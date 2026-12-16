---
type: "IDMC Lesson"
title: "Read big cloud-storage objects with bounded byte ranges only"
description: "Spot-check large archive objects with a bounded range read (`gsutil cat -r 0-5242879 gs://<bucket>/<object>`)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-039"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read big cloud-storage objects with bounded byte ranges only

Spot-check large archive objects with a bounded range read (`gsutil cat -r 0-5242879 gs://<bucket>/<object>`). Never stream with `gcloud storage cp <object> - | head -c N`: gcloud retry-loops on the broken pipe and re-downloads the whole object; on a 143 GB object this IO-saturated the VM until sshd stopped returning its banner and the host needed a reset.

# Evidence

A VM reset was required to clear the IO saturation[^evidence]

[^evidence]: Field evidence
