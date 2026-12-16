---
type: "IDMC Lesson"
title: "A process started through run-command dies on reboot: use systemd"
description: "A process launched with Azure run-command lives in the run-command extension's transient cgroup (a `...RunCommandLinux.slice` scope), not under systemd: nothing supervises it, it is exposed to the extension's lifecycle,…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-005"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A process started through run-command dies on reboot: use systemd

A process launched with Azure run-command lives in the run-command extension's transient cgroup (a `...RunCommandLinux.slice` scope), not under systemd: nothing supervises it, it is exposed to the extension's lifecycle, and it does not survive a reboot. Start the Secure Agent and any daemon through its systemd unit and check the cgroup (`/system.slice/<unit>.service`) after starting.

# Evidence

An agent ran in the extension scope for hours until moved under its systemd unit (cgroup inspection)[^evidence]

[^evidence]: Field evidence
