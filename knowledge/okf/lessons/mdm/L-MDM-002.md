---
type: "IDMC Lesson"
title: "Build the MDM host by adding -mdm to the pod label and stripping /saas"
description: "The MDM runtime is `https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/...` (also `/search/public/api/v1/...` and `/rdm-service/...`): take the pod base URL from the login, add `-mdm` to the p…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-002"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build the MDM host by adding -mdm to the pod label and stripping /saas

The MDM runtime is `https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/...` (also `/search/public/api/v1/...` and `/rdm-service/...`): take the pod base URL from the login, add `-mdm` to the pod label and drop the trailing `/saas`. The unprefixed `mdm.<domain>` has no DNS, and `<pod>-mdm-model`, `<pod>-b360` and `<pod>-cs` do not resolve either.

# Evidence

live on two pods (2026-07-26)[^evidence]

[^evidence]: Field evidence
