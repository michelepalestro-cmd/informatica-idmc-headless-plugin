---
type: "IDMC Lesson"
title: "client_id=idmc_api and client_id=cdlg_app are both in use; each is recorded only where it worked"
description: "`client_id=idmc_api` is the vendor-documented value and worked for the managed MCP servers and the hosted Data Quality agent MCP; `client_id=cdlg_app` was used for CDGC (catalog-source management on `cdgc-api`, `data360…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# client_id=idmc_api and client_id=cdlg_app are both in use; each is recorded only where it worked

`client_id=idmc_api` is the vendor-documented value and worked for the managed MCP servers and the hosted Data Quality agent MCP; `client_id=cdlg_app` was used for CDGC (catalog-source management on `cdgc-api`, `data360` on `idmc-api`) and for MDM record search on `<pod>-mdm`. The CLAIRE agent MCP shim reads its `client_id` from configuration. Which services refuse the other value was never isolated, so copy the value recorded for the service you are calling.

# Evidence

MCP, CDGC and MDM calls answered with the respective JWTs (2026-09-21 to 09-29)[^evidence]

[^evidence]: Field evidence
