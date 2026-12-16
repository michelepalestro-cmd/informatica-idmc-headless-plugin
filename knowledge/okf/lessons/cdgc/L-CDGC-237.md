---
type: "IDMC Lesson"
title: "An IICS rescan does not resolve a mapping's reference to a newly cataloged database: merge the connection assignment onto the new source yourself"
description: "After a new CDI mapping wrote to an Oracle target and a new Oracle catalog source was scanned, the IICS catalog source rescan still left the mapping's Oracle connection reference unresolved: that source's lineage filter…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-237"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IICS rescan does not resolve a mapping's reference to a newly cataloged database: merge the connection assignment onto the new source yourself

After a new CDI mapping wrote to an Oracle target and a new Oracle catalog source was scanned, the IICS catalog source rescan still left the mapping's Oracle connection reference unresolved: that source's lineage filter and its existing assignments only covered the endpoints known when it was set up (the warehouse and the ledger database). The hop appeared only after a connection-assignment MERGE of the Oracle connection reference onto the new Oracle catalog source. When you add a new endpoint system to an existing lineage story, plan four steps: scan the new source, rescan IICS, assign the connection, then read the lineage segment to prove the hop. Refines [L-CDGC-146](../cdgc/L-CDGC-146.md).

# Evidence

IICS rescan COMPLETED with the Oracle reference unresolved; connection-assignment merge done 5 minutes later; scanner lineage gold -> mapping task -> 5 Oracle tables (2026-10-08)[^evidence]

[^evidence]: Field evidence
