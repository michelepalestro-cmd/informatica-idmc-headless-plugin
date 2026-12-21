---
type: "IDMC Lesson"
title: "Read privileges and roles to answer 'is this licensed?'"
description: "`POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login` returns the user's `effectivePrivileges`, roles and `feature.*` flags; `GET <serverUrl>/public/core/v3/privileges` (for example 897 effective pr…"
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-032"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read privileges and roles to answer 'is this licensed?'

`POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login` returns the user's `effectivePrivileges`, roles and `feature.*` flags; `GET <serverUrl>/public/core/v3/privileges` (for example 897 effective privileges) and `GET /public/core/v3/roles` (for example 59) return 200 too. Count privileges by product prefix (MDM/B360, CDGC/catalog, Marketplace, API Manager/apim, DBMI such as `create.dbmi.task`, DQ/VERIFIER, DAM/cdam, CLAIRE GPT, metering such as `metering.admin`) and list roles such as Customer360, CLAIRE GPT User or Data Marketplace Admin, then combine with the agent engine list.

# Evidence

Privilege counts on two orgs (2026-07-06, 2026-07-25)[^evidence]

[^evidence]: Field evidence
