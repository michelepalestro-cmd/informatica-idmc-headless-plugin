---
type: "IDMC Lesson"
title: "CAI publish: PROCESS_OBJECT items come back UNSUPPORTED, and big process batches outrun a 5-minute poll"
description: "A publish job given `.PROCESS_OBJECT.xml` paths marks each of them `itemState` UNSUPPORTED (no detail) and the job ends ERROR, so leave process objects out of publish lists; a missing asset is NOT_FOUND (job WARNING) an…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-165"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI publish: PROCESS_OBJECT items come back UNSUPPORTED, and big process batches outrun a 5-minute poll

A publish job given `.PROCESS_OBJECT.xml` paths marks each of them `itemState` UNSUPPORTED (no detail) and the job ends ERROR, so leave process objects out of publish lists; a missing asset is NOT_FOUND (job WARNING) and a path without `.xml` is BAD_REQUEST 'Invalid asset path.'. `jobStatusDetail.itemStateSummary` gives counts per state (e.g. `{"SUCCESS":32,"NOT_FOUND":1}`) and `processedCount`/`totalCount` give progress. Throughput seen: connectors and connections about 1-3 s each (38 assets in 41 s), but a 199-process batch had only 72 done after 5 minutes, so size the poll deadline to the batch (well beyond 300 s for large process sets). Refines [L-CAI-002](../cai/L-CAI-002.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
