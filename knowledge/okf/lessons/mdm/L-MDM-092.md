---
type: "IDMC Lesson"
title: "Reference 360 code values: POST /rdm-service/external/v2/search?showAssetDetails=true with page/pageSize/search"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/rdm-service/external/v2/search?showAssetDetails=true` with `{\"page\":0,\"pageSize\":1000,\"search\":\"*\"}` returns `{content:[{record:{codeValueFields:{Code,Name,...}}, co…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-092"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reference 360 code values: POST /rdm-service/external/v2/search?showAssetDetails=true with page/pageSize/search

`POST https://<pod>-mdm.<domain>.informaticacloud.com/rdm-service/external/v2/search?showAssetDetails=true` with `{"page":0,"pageSize":1000,"search":"*"}` returns `{content:[{record:{codeValueFields:{Code,Name,...}}, codeListDetails:{id,name}, referenceDataSetDetails:{name}}], lastPage}`. Page until `lastPage` is true. This is a working body for the R360 search, where the KB has only proven the v1 route's validator 400. Match codes to a business entity's LookupField through `codeListDetails.id`. Refines [L-MDM-026](../mdm/L-MDM-026.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
