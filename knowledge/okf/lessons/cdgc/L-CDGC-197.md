---
type: "IDMC Lesson"
title: "The IICS catalog source reads each mapping task's run metadata: a mapping change reaches lineage only after the task runs again"
description: "The scanner's task reader (`LdmTaskReader`) downloads, per mapping task, the metadata IDMC writes when the task runs (a PowerMart-style XML, cached on the agent under `<agent_home>/apps/Metadata_Foundation_Agent/data/wo…"
tags: ["cdgc", "fact", "406"]
x-idmc-id: "L-CDGC-197"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The IICS catalog source reads each mapping task's run metadata: a mapping change reaches lineage only after the task runs again

The scanner's task reader (`LdmTaskReader`) downloads, per mapping task, the metadata IDMC writes when the task runs (a PowerMart-style XML, cached on the agent under `<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-*/jobs/<job>/cache/iics/<task>.xml`). A task that never ran is skipped ("cannot be downloaded because there is no corresponding metadata ... might not have metadata because it has never been run"), and after a mapping is changed and redeployed the catalog keeps showing the old definition (old filters, old sources) until the task has run once with the new mapping. Saving a change in a cataloged project starts an automatic job of type 'Catalog Source Sync' named '<source>_IICS_sync' within seconds; it re-applies the connection assignments (Merge Operation), and a manual scan of that source meanwhile is refused with 406 'Job is in progress'. Diagnose lineage gaps from `<workspace>/logs/*.log` (search 'Converting source', 'ERROR', 'cannot be processed').

# Evidence

a redeployed mapping's task XML in the sync cache still carried the old SOQL filter; the never-run task warning; the sync job started 14 s after the redeploy and listed Merge Operation and Connection Assignment tasks (2026-10-13)[^evidence]

[^evidence]: Field evidence
