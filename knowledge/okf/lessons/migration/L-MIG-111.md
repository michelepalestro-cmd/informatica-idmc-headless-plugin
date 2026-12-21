---
type: "IDMC Lesson"
title: "commitHistory paginates with page/perPage (not limit/skip) and filters by id and branch; results are under commits[]"
description: "`GET /public/core/v3/commitHistory?page=<n>&perPage=<size>&q=id==\"<frsId>\" and branch==\"<branch>\"` pages by a 1-based `page` and `perPage`, unlike the limit/skip paging of other v3 lists."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-111"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# commitHistory paginates with page/perPage (not limit/skip) and filters by id and branch; results are under commits[]

`GET /public/core/v3/commitHistory?page=<n>&perPage=<size>&q=id=="<frsId>" and branch=="<branch>"` pages by a 1-based `page` and `perPage`, unlike the limit/skip paging of other v3 lists. Each page returns `{"commits":[...]}`; stop when `commits` is empty. `branch` is needed only when it differs from the org's configured branch. A `q=id==` filter works as well as the path==/type== form the KB records. Refines [L-MIG-097](../migration/L-MIG-097.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
