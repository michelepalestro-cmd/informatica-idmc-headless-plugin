---
type: "IDMC Lesson"
title: "Batch asset details: body shape differs between clients; unresolved ids vanish, unclassified columns omit the key"
description: "POST .../data360/search/v1/assets/details?scheme=internal&segments=<list> reads several assets at once; one client sends {\"assetIds\":[...]}, another a bare JSON array of ids in chunks of 5, so test both."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-265"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Batch asset details: body shape differs between clients; unresolved ids vanish, unclassified columns omit the key

POST .../data360/search/v1/assets/details?scheme=internal&segments=<list> reads several assets at once; one client sends {"assetIds":[...]}, another a bare JSON array of ids in chunks of 5, so test both. An id CDGC cannot resolve is simply absent from the batch reply (a single GET returns an empty {} body, not 404), and an unclassified column omits the dataClassification key entirely rather than returning [] (confirmed live by that client). Treat 'missing' as a resolution error and 'key absent on a resolved column' as unclassified.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
