---
type: "IDMC Lesson"
title: "Test Connection proves only that a delegated token renews: prove access with an object browse"
description: "For OAuth connectors that renew a delegated token, a successful Test Connection says the refresh worked, not that the token can read metadata."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test Connection proves only that a delegated token renews: prove access with an object browse

For OAuth connectors that renew a delegated token, a successful Test Connection says the refresh worked, not that the token can read metadata. Prove access by browsing objects: the designer's object picker, or `GET https://<pod>.<domain>.informaticacloud.com/da/w3.model/object/cloud/saas:<v2ConnId>@com.informatica.metadata.saas.Connection/search/?connKind=READ&searchRequest={"pageNumber":1,"maxRecordsCount":200,"context":{"txType":"SOURCE_TYPE","engineType":"CLOUD_NATIVE"}}` with a designer session (`totalRecords`, `records[].attributes`).

# Evidence

a passing Test Connection beside an empty picker; the browse returned the objects after the token fix[^evidence]

[^evidence]: Field evidence
