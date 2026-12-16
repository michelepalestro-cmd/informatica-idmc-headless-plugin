---
type: "IDMC Lesson"
title: "Rename or redefine terms and domains with PATCH by external id"
description: "`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<externalId>?scheme=external` (slash-free ids such as `BT-<n>` or `DOM-<n>`) or `.../assets/<identity>?scheme=internal`, body `[{\"operation…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-053"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rename or redefine terms and domains with PATCH by external id

`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<externalId>?scheme=external` (slash-free ids such as `BT-<n>` or `DOM-<n>`) or `.../assets/<identity>?scheme=internal`, body `[{"operation":"replace","segment":"summary","attributes":{"core.name":"<new name>","core.description":"<new definition>"}}]`. Save the old values first. Catalog readers (CLAIRE, read-back feeds) pick the change up on their next refresh; no UI rename is needed.

# Evidence

Several terms and one domain renamed and redefined, confirmed on read-back[^evidence]

[^evidence]: Field evidence
