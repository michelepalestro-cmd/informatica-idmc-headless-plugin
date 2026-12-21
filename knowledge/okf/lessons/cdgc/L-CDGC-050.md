---
type: "IDMC Lesson"
title: "Create a glossary domain through data360 content"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets` with the identity headers and `{\"core.classType\":\"com.infa.ccgf.models.governance.Domain\",\"summary\":{\"core.name\":\"<name>\",\"core.description…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-050"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a glossary domain through data360 content

`POST https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets` with the identity headers and `{"core.classType":"com.infa.ccgf.models.governance.Domain","summary":{"core.name":"<name>","core.description":"<description>"}}`. The response carries `core.identity` (the internal UUID used in later calls) and `core.externalId` (`DOM-<n>`). A status of 300 or more is a failure; read the domain back by search.

# Evidence

Domains created in two orgs and read back by search[^evidence]

[^evidence]: Field evidence
