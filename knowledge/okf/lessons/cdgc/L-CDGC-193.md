---
type: "IDMC Lesson"
title: "A view-SQL lineage chain breaks at any object outside the warehouse source's include filter"
description: "When a narrow include filter (for example a table prefix) leaves out a shared table and the views that read it, the downstream view's lineage shows the missing view as a dead end, and a mapping task that writes the shar…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-193"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A view-SQL lineage chain breaks at any object outside the warehouse source's include filter

When a narrow include filter (for example a table prefix) leaves out a shared table and the views that read it, the downstream view's lineage shows the missing view as a dead end, and a mapping task that writes the shared table is not linked to anything downstream. Add the shared table and every view between it and your objects to the Metadata Filter Config `Filter Value` (a PUT of the source), rescan Metadata Extraction, then rescan the IICS source. The chain table > view > view > mapping task then reads through.

# Evidence

after adding 1 table + 2 views to the include filter and rescanning, the walk ran from the writing task through both views to the reading tasks (2026-10-12)[^evidence]

[^evidence]: Field evidence
