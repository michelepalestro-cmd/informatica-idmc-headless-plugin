---
type: "IDMC Lesson"
title: "Fill-only merges invert survivorship when the losing record is newer: rank per field first, then recency, and store the winning source per field"
description: "Early merges were fill-only: the survivor kept every non-null value and only empty fields were filled from the loser."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-125"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fill-only merges invert survivorship when the losing record is newer: rank per field first, then recency, and store the winning source per field

Early merges were fill-only: the survivor kept every non-null value and only empty fields were filled from the loser. For cross-source duplicates that was wrong in 12 of 31 cases, where the newer source described the entity after a real change and the older one described it before; an audit of earlier merges also found 17 inverted survivorships. Rank sources per field, let the newer as-of date win within one rank, never overwrite a non-null with a lower-ranked source, and keep the survivor's authoritative anchor id while the other source's id moves to a cross-reference. Store the winning source (and as-of date) per field, so an inversion can be found and undone.

# Evidence

a production mastering build, 2026-10: 31 confirmed cross-source duplicates and an audit of earlier merges[^evidence]

[^evidence]: Field evidence
