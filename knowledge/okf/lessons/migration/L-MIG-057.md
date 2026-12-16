---
type: "IDMC Lesson"
title: "Crosswalk catalog assets from a retired source to the live one by column-set similarity"
description: "Score each old table against the live tables by column-set Jaccard similarity, auto-map only above a threshold, list ambiguous candidates by name instead of guessing, and publish the residual that has no counterpart wit…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-057"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-13"}]
stale_after: "2026-11-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Crosswalk catalog assets from a retired source to the live one by column-set similarity

Score each old table against the live tables by column-set Jaccard similarity, auto-map only above a threshold, list ambiguous candidates by name instead of guessing, and publish the residual that has no counterpart with the reason. This gives an honest floor instead of forced matches.

# Evidence

attached tables grew from 519 to 592 (2026-07-13)[^evidence]

[^evidence]: Field evidence
