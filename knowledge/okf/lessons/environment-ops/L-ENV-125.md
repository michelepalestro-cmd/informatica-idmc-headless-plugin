---
type: "IDMC Lesson"
title: "Azure actual cost headless: when the costmanagement CLI extension has no query, POST the Cost Management query API with az rest, once, with no retry loop"
description: "Some Azure CLI builds' `costmanagement` extension exposes only `export`, so `az costmanagement query` fails."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-125"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-15"}]
stale_after: "2027-01-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure actual cost headless: when the costmanagement CLI extension has no query, POST the Cost Management query API with az rest, once, with no retry loop

Some Azure CLI builds' `costmanagement` extension exposes only `export`, so `az costmanagement query` fails. Call the REST API: `az rest --method post --url https://management.azure.com/subscriptions/<sub>/providers/Microsoft.CostManagement/query?api-version=2023-11-01 --body @q.json` with `{"type":"ActualCost","timeframe":"MonthToDate","dataset":{"granularity":"Daily","aggregation":{"totalCost":{"name":"PreTaxCost","function":"Sum"}},"grouping":[{"type":"Dimension","name":"ResourceGroupName"}]}}` (or timeframe Custom with timePeriod from/to). It throttles hard with 429: after back-to-back calls every retry of a backoff loop stayed at 429, so make single calls minutes apart and cache the result. Month-to-date cost by resource group still lists groups that were deleted, which shows a teardown and lets you read the forward run-rate from the falling daily total. `az disk list` returned empty without `-g`.

# Evidence

2026-09-15: query subcommand absent; a daily query got 429 on every retry; deleted groups still billed month-to-date; the daily total fell from about $39 to about $12 as residuals rolled off[^evidence]

[^evidence]: Field evidence
