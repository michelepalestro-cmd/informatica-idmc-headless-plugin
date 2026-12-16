---
type: "IDMC Lesson"
title: "Move a published process to another project without losing its endpoint: unpublish, move, republish from the new path"
description: "1."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-115"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move a published process to another project without losing its endpoint: unpublish, move, republish from the new path

1. Unpublish in dependency order: process, then app connection, then service connector. Call `POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/unpublish` with `Explore/<path>.<TYPE>.xml` asset paths and poll `/unpublish/<id>/Status`. 2. Move the assets with FRS `MoveEntities`. 3. Publish them from their NEW Explore paths in reverse order (connector, connection, process) with `/active-bpel/asset/v1/publish` and poll `/publish/<id>/Status`. Every job ended SUCCESS and the process kept its runtime endpoint. Never move a published CAI asset without unpublishing it first: a runtime catalog row that points at the old path is how assets get stuck, with publish and unpublish both faulting. A process can use an app connection that lives in another project: leave that connection published.

# Evidence

3 unpublish and 3 publish jobs SUCCESS; v3 publicationStatus 'published' at the new path[^evidence]

[^evidence]: Field evidence
