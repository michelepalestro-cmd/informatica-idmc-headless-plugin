---
type: "IDMC Lesson"
title: "Host guards keyed on the old agent's service name or path will stop or confuse a replacement agent: give it a new unit name, user and directory"
description: "The retired agent on a database VM was kept stopped by a window-enforcer job keyed on its service name, and a port-guard cron referenced its install path."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Host guards keyed on the old agent's service name or path will stop or confuse a replacement agent: give it a new unit name, user and directory

The retired agent on a database VM was kept stopped by a window-enforcer job keyed on its service name, and a port-guard cron referenced its install path. Installing the replacement under the same unit name would have let the enforcer stop it. Read every cron, timer and guard that names the old unit or path, give the new agent a distinct unit name, OS user and install directory (on the data disk if the root disk is nearly full), check that each old guard exits cleanly once the old directory is moved aside, and do heavy steps (install, first full run) outside the host's backup window. Refines [L-AGENT-111](../agent/L-AGENT-111.md).

# Evidence

Old agent window config 0-0 enforced by a guard; root disk 92% full so the install went to the data disk; install waited for the 03:00-07:00 UTC backup window; old 39 GB install moved aside, not deleted[^evidence]

[^evidence]: Field evidence
