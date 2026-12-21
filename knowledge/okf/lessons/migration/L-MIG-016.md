---
type: "IDMC Lesson"
title: "Imports drop tags: re-tag with TagObjects and read back"
description: "Imported objects arrive without their tags."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-016"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Imports drop tags: re-tag with TagObjects and read back

Imported objects arrive without their tags. `POST /public/core/v3/TagObjects` with `[{"id":"<frsGuid>","tags":["<tag>"]}]`, at most 50 items per call, answers 204 or a per-item status; folders and projects cannot be tagged ('of type: [Folder]'). Re-tag after every import, or tag-based audits and later exports miss the imported objects.

# Evidence

189 objects re-tagged and read back (2026-09-28)[^evidence]

[^evidence]: Field evidence
