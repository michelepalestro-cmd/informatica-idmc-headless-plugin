---
type: "IDMC Lesson"
title: "Rank every source system; define attribute-level best-version rules; treat match-model edits as change-controlled"
description: "If the Source Ranking survivorship rule lists only one source, precedence between sources is undefined."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-039"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rank every source system; define attribute-level best-version rules; treat match-model edits as change-controlled

If the Source Ranking survivorship rule lists only one source, precedence between sources is undefined. In the Modeler rank every contributing source system, then set attribute-level best-version-of-truth rules (most trusted source for email, most recent for name, non-null for external ids, earliest for first-seen dates, recompute for derived scores). Editing a published match model creates a new model version and a re-index, so schedule it like a change.

# Evidence

ranking authored and saved in the Modeler (2026-07-04)[^evidence]

[^evidence]: Field evidence
