---
type: "IDMC Lesson"
title: "Hard-coded ids and hosts in builders go stale after an org move"
description: "Resolve per-org ids (template task, connections, runtime environment, project and folder) by name inside the target org at start-up."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-097"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Hard-coded ids and hosts in builders go stale after an org move

Resolve per-org ids (template task, connections, runtime environment, project and folder) by name inside the target org at start-up. Derive hosts from the login answer: the pod base comes from `serverUrl`/`baseApiUrl`, and the CAI host is `https://<pod>-cai.<rest of the pod host>`. A string replace of one pod literal silently stops working when the org moves pods.

# Evidence

builders still held the previous org's template, connection and runtime ids; one controller image had 72 ids baked in[^evidence]

[^evidence]: Field evidence
