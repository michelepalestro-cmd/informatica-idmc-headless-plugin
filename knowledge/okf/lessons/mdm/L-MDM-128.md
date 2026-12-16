---
type: "IDMC Lesson"
title: "Re-key retired source ids onto a live id only one-to-one: one live id with two or more retired ids at the same key were all distinct entities"
description: "A re-key rule that moved a retired source id onto the only live id at the same address was right for single losers but wrong for groups: 50 of 50 cases with one live id and two or more retired ids were distinct units or…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-128"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-key retired source ids onto a live id only one-to-one: one live id with two or more retired ids at the same key were all distinct entities

A re-key rule that moved a retired source id onto the only live id at the same address was right for single losers but wrong for groups: 50 of 50 cases with one live id and two or more retired ids were distinct units or separate records. The same rule also produced 22 false merges on addresses without a house number. Apply the retire-to-live re-key only when exactly one retired id maps to exactly one live id at a numbered key; send everything else to review, and keep the old id in a cross-reference instead of overwriting it where downstream joins still use it.

# Evidence

a production mastering build, 2026-10: hand check of 50 multi-loser groups and a merge audit[^evidence]

[^evidence]: Field evidence
