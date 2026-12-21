---
type: "IDMC Lesson"
title: "Login host per region code (v3 login URL table)"
description: "`POST https://<login host>/saas/public/core/v3/login`, where the login host by region is: US, USE2, USE4, USE6, USW1, USW3, USW5 -> dm-us; USW1-1, USW3-1 -> dm1-us; USW1-2 -> dm2-us; CAC1 -> dm-na; EMEA, EMWE1 -> dm-em;…"
tags: ["auth", "fact"]
x-idmc-id: "L-AUTH-103"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Login host per region code (v3 login URL table)

`POST https://<login host>/saas/public/core/v3/login`, where the login host by region is: US, USE2, USE4, USE6, USW1, USW3, USW5 -> dm-us; USW1-1, USW3-1 -> dm1-us; USW1-2 -> dm2-us; CAC1 -> dm-na; EMEA, EMWE1 -> dm-em; EMC1 -> dm1-em; UK1 -> dm-uk; APJ, APSE1 -> dm-ap; APNE1 -> dm1-ap; APNE2 -> dm-apne; APSE2 -> dm1-apse; APAUC1 -> dm1-apau (all `.informaticacloud.com`). The org's working host is still the `products[].baseApiUrl` the login returns, not this table.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
