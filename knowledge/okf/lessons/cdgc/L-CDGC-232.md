---
type: "IDMC Lesson"
title: "Check a lineage link before you share it: walk upstream from the BI asset, require every root to be the system of record and nothing downstream of the BI end, then link the BI asset"
description: "People judge a lineage page by its two ends, so automate the check."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-232"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check a lineage link before you share it: walk upstream from the BI asset, require every root to be the system of record and nothing downstream of the BI end, then link the BI asset

People judge a lineage page by its two ends, so automate the check. Seed it on the end asset: the BI dashboard, or the gold table if BI is not cataloged yet. Walk inbound with `GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<identity>?scheme=internal&segments=all` (the lineage segment gives distance-1 hops, [L-CDGC-181](../cdgc/L-CDGC-181.md)), asset by asset up to a node cap. Map each node to a system by its core.classType; for generic core.DataSet references, use core.location (the catalog source id prefix). FAIL the link if any root (a node with no inbound edge) is not the source system, if nodes from other projects appear, if an expected middle system is missing, or if the end asset is not the BI asset or has outbound edges. Re-run the check on a loop while scans and merges land. Share `https://cdgc.<domain>.informaticacloud.com/asset/<id>?tabId=lineage` seeded on the BI asset, so both ends are on screen. A typical failure: after a fresh Tableau scan, the dashboard's upstream stops at the warehouse view until the Tableau source's warehouse reference is MERGEd ([L-CDGC-201](../cdgc/L-CDGC-201.md)).

# Evidence

two links failed the check (first the end asset was a warehouse view, then the upstream stopped at the view) and passed about 10 minutes after the Tableau reference MERGE on 2026-10-26; three gold and DQ tables passed the same check, with 23-30 nodes and 33-54 edges each (2026-10-29)[^evidence]

[^evidence]: Field evidence
