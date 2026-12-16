---
type: "IDMC Lesson"
title: "Turn off out-of-the-box DaaS enrichment on a Supplier entity: it bills per external lookup"
description: "The stock Supplier business entity ships DUNS, SSN, tax and bank enrichment providers that bill per lookup."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Turn off out-of-the-box DaaS enrichment on a Supplier entity: it bills per external lookup

The stock Supplier business entity ships DUNS, SSN, tax and bank enrichment providers that bill per lookup. Deactivate the enrichment you have no source data for, verify by re-exporting the model and checking that fields such as `dunsNumber`, `identifier`, `tax` and `bankDetails` are gone, and keep DaaS providers off on optional match/merge runs.

# Evidence

suppression verified by re-export (2026-07-04/08)[^evidence]

[^evidence]: Field evidence
