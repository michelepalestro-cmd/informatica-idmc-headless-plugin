---
type: "IDMC Lesson"
title: "v3 export start accepts includeTagInformation=true, and the synchronous start call can exceed 60 s"
description: "`POST /public/core/v3/export?includeTagInformation=true` (body `{\"name\",\"objects\":[{\"id\",\"includeDependencies\":true}]}`) exports object tags in the package."
tags: ["migration", "fact"]
x-idmc-id: "L-MIG-104"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 export start accepts includeTagInformation=true, and the synchronous start call can exceed 60 s

`POST /public/core/v3/export?includeTagInformation=true` (body `{"name","objects":[{"id","includeDependencies":true}]}`) exports object tags in the package. With a large artifact list plus tags the start call itself took over 60 s before returning the job id, so a client with a 60 s HTTP timeout fails with 'context deadline exceeded' before polling begins; use a per-request timeout of 120 s or more, separate from the job's polling deadline (10 s interval, 300 s default here).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
