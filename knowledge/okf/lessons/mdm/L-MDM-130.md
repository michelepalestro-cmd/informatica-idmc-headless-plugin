---
type: "IDMC Lesson"
title: "Keep every source that asserts the same event as corroboration instead of first-writer-wins deduplication, and never count two labels of one upstream source as corroboration"
description: "A dedupe key on events (entity, type, date, amount) kept the first source that wrote an event and discarded the others, which threw away the evidence that two independent sources agree."
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-130"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-07-15"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep every source that asserts the same event as corroboration instead of first-writer-wins deduplication, and never count two labels of one upstream source as corroboration

A dedupe key on events (entity, type, date, amount) kept the first source that wrote an event and discarded the others, which threw away the evidence that two independent sources agree. Union the asserting sources into a sources list on the one event row and report a corroboration share; in one build about 23 % of events were confirmed by a second source family. Group sources into families first: two feeds that both repackage the same upstream record are one source, and counting them twice inflates confidence.

# Evidence

a production mastering build, 2026-10: events backfill with per-event source lists[^evidence]

[^evidence]: Field evidence
