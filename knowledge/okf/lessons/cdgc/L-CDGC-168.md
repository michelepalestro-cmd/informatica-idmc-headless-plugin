---
type: "IDMC Lesson"
title: "A Snowflake extraction ends PARTIAL_COMPLETED when the role cannot read tags, although every table and view was extracted"
description: "The agent-side scanner log (`<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-.../logs/*_Sync.log`) showed 'Unable to resolve TAGS objects from SNOWFLAKE for filter ...' and 'Total objects processed…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-168"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Snowflake extraction ends PARTIAL_COMPLETED when the role cannot read tags, although every table and view was extracted

The agent-side scanner log (`<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-.../logs/*_Sync.log`) showed 'Unable to resolve TAGS objects from SNOWFLAKE for filter ...' and 'Total objects processed count N is the same as objects count with errors. Status will be altered to Partially completed', while its 'Overwriting table definition' lines showed every table and view (with view SQL) extracted and the new tables appeared in search. The job tree carries no message for it: read the scanner log before treating a partial as a failure.

# Evidence

a PARTIAL_COMPLETED job with those log lines; the new tables and views were in search right after it[^evidence]

[^evidence]: Field evidence
