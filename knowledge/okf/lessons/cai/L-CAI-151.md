---
type: "IDMC Lesson"
title: "A CAI Jump must sit in a top-level Decision and point at a sibling step; a deeply nested jump fails publish with 'Plan .pdd is invalid'"
description: "A polling loop authored as a Jump inside nested containers failed to publish with 'Plan .pdd is invalid'."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-151"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI Jump must sit in a top-level Decision and point at a sibling step; a deeply nested jump fails publish with 'Plan .pdd is invalid'

A polling loop authored as a Jump inside nested containers failed to publish with 'Plan .pdd is invalid'. Moving the Jump into a Decision at the top level of the flow, targeting a step at the same level (for example the Wait before the poll), published and looped. Assignment targets are written `temp.<field>` / `output.<field>` (no $), while expressions read `$temp.<field>` and `$input.<field>`.

# Evidence

Publish error with the nested jump; the flattened loop published and polled up to 60 times (2026-10-16)[^evidence]

[^evidence]: Field evidence
