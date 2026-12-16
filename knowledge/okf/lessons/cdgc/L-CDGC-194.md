---
type: "IDMC Lesson"
title: "A Tableau catalog source needs a 'Tableau V3' connection on an agent that can reach the Tableau server"
description: "`datasourceTypes` lists type Tableau with one option, `ConnectionId` (iicsConnectionTypes 'Tableau V3'), versions 2019.x through 2023.x, username/password or token authentication, and filters by Path pattern."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-194"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau catalog source needs a 'Tableau V3' connection on an agent that can reach the Tableau server

`datasourceTypes` lists type Tableau with one option, `ConnectionId` (iicsConnectionTypes 'Tableau V3'), versions 2019.x through 2023.x, username/password or token authentication, and filters by Path pattern. Its scanner runs on the Secure Agent, so a Tableau Server that only allows the corporate network cannot be scanned from cloud-hosted agents (requests time out). Until an agent inside that network exists, read the catalog lineage over REST and show it in the BI tool itself.

# Evidence

datasourceTypes + type capability configuration read; curl from two cloud agents to the server timed out while a corporate laptop got 200 (2026-10-12)[^evidence]

[^evidence]: Field evidence
