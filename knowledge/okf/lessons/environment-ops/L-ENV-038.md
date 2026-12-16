---
type: "IDMC Lesson"
title: "After a rename, a backup can keep 'succeeding' with a tiny dump"
description: "A backup script that targets a container or directory by its old name kept exiting OK after a rename while dumping nothing (a 20-byte dump, a 192-byte tar of a symlink)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After a rename, a backup can keep 'succeeding' with a tiny dump

A backup script that targets a container or directory by its old name kept exiting OK after a rename while dumping nothing (a 20-byte dump, a 192-byte tar of a symlink). Monitor backup size against a floor, update backup targets as part of every rename, and take a manual dump before risky work. Newer evidence: [L-ENV-113](../environment-ops/L-ENV-113.md).

# Evidence

A 20-byte nightly dump reported OK[^evidence]

[^evidence]: Field evidence
