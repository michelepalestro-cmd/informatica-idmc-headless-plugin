---
type: "IDMC Lesson"
title: "Claim protocol v1: a wip label plus a self-expiring claim comment"
description: "A claim moved the issue to In Progress, added a `wip:<agent>` label and posted an `[[AGENTCLAIM agent=<a> exp=<isoZ>]]` comment with a 45-minute TTL, released by a sign-out command and a reaper cron."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-100"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
status: "deprecated"
superseded_by: "/lessons/claude-method/L-METHOD-064.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Claim protocol v1: a wip label plus a self-expiring claim comment

A claim moved the issue to In Progress, added a `wip:<agent>` label and posted an `[[AGENTCLAIM agent=<a> exp=<isoZ>]]` comment with a 45-minute TTL, released by a sign-out command and a reaper cron. It coexisted with two other schemes, which caused double claims and a reaper that could not see foreign leases. Was believed 2026-07-04; overturned by [L-METHOD-064](../claude-method/L-METHOD-064.md).

# Evidence

The fleet drained a board to 241 of 391 without double claims before the schemes multiplied[^evidence]

[^evidence]: Field evidence
