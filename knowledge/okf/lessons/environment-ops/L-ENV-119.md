---
type: "IDMC Lesson"
title: "An approved infrastructure change can still be impossible: test the identity's permission before promising it, and expect expired human tokens in non-interactive sessions"
description: "A disk resize the owner had approved could not be done: the automation service account and both VM service accounts lacked the resize permission, and every human cloud login on the workstation had expired, which cannot…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-119"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An approved infrastructure change can still be impossible: test the identity's permission before promising it, and expect expired human tokens in non-interactive sessions

A disk resize the owner had approved could not be done: the automation service account and both VM service accounts lacked the resize permission, and every human cloud login on the workstation had expired, which cannot be refreshed from a non-interactive session. The same expired token later blocked a cost report and a status check. Before committing to an infra change, call the cloud's read-only permission test (GCP testIamPermissions) for the exact permission on the exact resource, name the one human step if no identity has it, and keep a scoped automation identity for routine operations you expect (disk resize, billing read). Refines [L-ENV-070](../environment-ops/L-ENV-070.md).

# Evidence

compute.disks.resize missing on 3 service accounts; 'Reauthentication failed. cannot prompt during non-interactive execution' on 10-27, 10-29, 11-02 and 11-06; disk resize 600 -> 800 GB stayed blocked[^evidence]

[^evidence]: Field evidence
