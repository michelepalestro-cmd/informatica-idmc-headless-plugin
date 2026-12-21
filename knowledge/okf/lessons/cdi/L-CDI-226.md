---
type: "IDMC Lesson"
title: "A Structure Parser stores the model's v2 id and a copy of the model: model edits arrive only after Synchronize"
description: "In a mapping, a Structure Parser transformation keeps `isdModelId` = the intelligent structure model's v2 id (the export's `repoInfo.repoHandle`, not the v3 id) and `modelString` = a copy of the model, with `parserMode`…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-226"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-230.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Structure Parser stores the model's v2 id and a copy of the model: model edits arrive only after Synchronize

In a mapping, a Structure Parser transformation keeps `isdModelId` = the intelligent structure model's v2 id (the export's `repoInfo.repoHandle`, not the v3 id) and `modelString` = a copy of the model, with `parserMode` isdMode, `inputType` FILE, `outputType` Relational and an empty `connectionId` for the CLAIRE engine. Its input group takes `FilePath` (string 4096) and `Data` (binary); it has one output group per model group plus `Unidentified`. Because the model is copied, a later edit of the model reaches the mapping only after Synchronize. The designer reads the detail from `GET /da/web.saas.service/saasinfo/structureDiscoveryDetail?id=<v2 id>`, which needs a designer session. Was believed 2026-10-06; overturned by [L-CDI-230](../cdi/L-CDI-230.md).

# Evidence

read from the designer code and an export package of a model; detail JSON captured for three models[^evidence]

[^evidence]: Field evidence
