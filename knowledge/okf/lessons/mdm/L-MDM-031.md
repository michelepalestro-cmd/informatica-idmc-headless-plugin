---
type: "IDMC Lesson"
title: "Records show in the UI only once search-indexed; a stuck Search Reindex job leaves search empty"
description: "Records appear in Customer 360 browse and search only once they are SEARCH_INDEXED."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-031"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Records show in the UI only once search-indexed; a stuck Search Reindex job leaves search empty

Records appear in Customer 360 browse and search only once they are SEARCH_INDEXED. If search shows "No records found" although MatchMerge jobs succeeded, check the Search Reindex job (`c360.search.index`) on My Jobs: stuck in Running (a zombie), it never populates the index, its Stop and Restart can both be disabled, and there is no reindex-now button. A fresh reindex comes from a publish-time trigger, a job schedule or the API.

# Evidence

search 0 results with six successful MatchMerge runs; the reindex job Running for days with Stop/Restart disabled (2026-07-06)[^evidence]

[^evidence]: Field evidence
