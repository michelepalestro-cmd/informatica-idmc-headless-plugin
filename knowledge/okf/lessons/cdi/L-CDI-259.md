---
type: "IDMC Lesson"
title: "In a multi-flow mapping (flowOrder), an earlier flow saw a table empty that a later flow of the same mapping rewrites"
description: "Targets of a mapping are emptied when the mapping starts, not when their flow runs, so a source or lookup in an EARLIER flow that reads a table a LATER flow truncates finds it empty."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-259"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In a multi-flow mapping (flowOrder), an earlier flow saw a table empty that a later flow of the same mapping rewrites

Targets of a mapping are emptied when the mapping starts, not when their flow runs, so a source or lookup in an EARLIER flow that reads a table a LATER flow truncates finds it empty. Flows may read what earlier flows wrote (that worked: a hierarchy flow read the golden table the flow before it wrote). When consolidating dependent steps, read 'last run' state from a table the mapping only appends to (a merge log: latest event per source key), or keep the steps in separate mappings. Check by fingerprinting every output table before and after the consolidated run; BigQuery time travel (copy `<table>@<epoch-ms>` over the table) restores a bad run.

# Evidence

A consolidated match + merge mapping whose match flow looked up the previous identifiers in the cross-reference table that the merge flow writes with truncate gave all 167,440 records new identifiers; with the previous identifiers read from the append-only merge log instead, 167,430 of 167,440 kept theirs and the rest were logged rule changes (2026-10-29)[^evidence]

[^evidence]: Field evidence
