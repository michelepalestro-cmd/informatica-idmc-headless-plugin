---
type: "IDMC Lesson"
title: "An agent started through a cloud run-command lives in the extension's cgroup and dies on reboot"
description: "Starting the agent from `az vm run-command` puts agentcore in the run-command extension's transient scope (for example an `...RunCommandLinux.slice` / `enable_<n>.scope` cgroup)."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-011"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An agent started through a cloud run-command lives in the extension's cgroup and dies on reboot

Starting the agent from `az vm run-command` puts agentcore in the run-command extension's transient scope (for example an `...RunCommandLinux.slice` / `enable_<n>.scope` cgroup). Nothing supervises it, it is exposed to the extension's lifecycle, and it does not come back after a reboot. Start agents only through their systemd unit and check the cgroup (`systemctl status <unit>` or `/proc/<pid>/cgroup` showing `/system.slice/<unit>.service`).

# Evidence

cgroup inspection before and after moving the agent to its unit (2026-09-28)[^evidence]

[^evidence]: Field evidence
