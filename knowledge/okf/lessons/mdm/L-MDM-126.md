---
type: "IDMC Lesson"
title: "A 1:1 pair-merge tool pointed at a group of three or more writes competing survivor versions: merge groups as clusters with a per-field winner across all members"
description: "A merge script written for survivor/loser pairs was a hazard on groups: each pair produced its own survivor version, so one entity ended up with several competing golden versions."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-126"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 1:1 pair-merge tool pointed at a group of three or more writes competing survivor versions: merge groups as clusters with a per-field winner across all members

A merge script written for survivor/loser pairs was a hazard on groups: each pair produced its own survivor version, so one entity ended up with several competing golden versions. Build clusters first (union-find over the accepted pairs), pick one survivor per cluster (for example the most complete record, ties to the smallest id), and take each field's winner across all members in one pass. Keep the pair tool for true pairs only and make it refuse a cluster with more than two members.

# Evidence

a production mastering build, 2026-10[^evidence]

[^evidence]: Field evidence
