---
type: "IDMC Lesson"
title: "Link a term to an asset headless: PATCH segment glossary"
description: "`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<assetIdentity>?scheme=internal` with `[{\"operation\":\"add\",\"segment\":\"glossary\",\"items\":[{\"core.identity\":\"<termIdentity>\"}]}]` returns 200…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-056"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Link a term to an asset headless: PATCH segment glossary

`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<assetIdentity>?scheme=internal` with `[{"operation":"add","segment":"glossary","items":[{"core.identity":"<termIdentity>"}]}]` returns 200 or 204. Resolve the asset identity from its externalId by search first ([L-CDGC-057](../cdgc/L-CDGC-057.md)) and log each pair (term|externalId > linked, missing-asset or error) so re-runs skip finished links. This overturns the July 2026 verdict that term-to-column binding was UI-only.

# Evidence

11 links (2026-09-24), 47 links (2026-09-28) and 42 links in a second org (2026-09-29), each visible on the asset[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-126](../cdgc/L-CDGC-126.md)
