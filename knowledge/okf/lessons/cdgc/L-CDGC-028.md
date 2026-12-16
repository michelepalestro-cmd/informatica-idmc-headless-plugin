---
type: "IDMC Lesson"
title: "Set Metadata Change Option = Delete before a rescan, or removed and renamed objects stay"
description: "With the default `Retain`, a rescan keeps catalog objects that no longer exist in the source: a renamed database or schema leaves both trees, and deleted objects linger (and confuse CLAIRE)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set Metadata Change Option = Delete before a rescan, or removed and renamed objects stay

With the default `Retain`, a rescan keeps catalog objects that no longer exist in the source: a renamed database or schema leaves both trees, and deleted objects linger (and confuse CLAIRE). Set `Metadata Change Option` to `Delete` in `capabilities` > "Metadata Extraction" > "Metadata Extraction OptionGroup" (multipart PUT, [L-CDGC-020](../cdgc/L-CDGC-020.md)) before rescanning, and extend a warehouse source's include filter to any datasets added since (e.g. CDC or real-time views) so they are cataloged too.

# Evidence

After Retain->Delete and a rescan, 0 stale assets were left (2026-09-29); a renamed database left only the new tree (2026-09-26)[^evidence]

[^evidence]: Field evidence
