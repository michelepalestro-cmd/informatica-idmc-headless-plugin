---
type: "IDMC Lesson"
title: "Agent auto-upgrades re-ship the 5432 scripts: guard the port per agent directory"
description: "An auto-upgrade of the process engine installs a new version directory with the 5432 scripts again."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-072"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent auto-upgrades re-ship the 5432 scripts: guard the port per agent directory

An auto-upgrade of the process engine installs a new version directory with the 5432 scripts again. A root cron job (every 10 minutes) that re-applies the non-5432 port keeps the fix. It patches one agent's install path, so a second agent that runs its own process engine needs its own copy pointed at its directory, and its own engine ports.

# Evidence

guard installed after the repair (2026-09-26); coexistence notes on a two-agent host (2026-09-29)[^evidence]

[^evidence]: Field evidence
