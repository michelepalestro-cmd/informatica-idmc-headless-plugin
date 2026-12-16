---
type: "IDMC Lesson"
title: "A Structure Parser stores '@<v3 id>' of its model plus a copy of the model; the designer resolves the model by its v2 id"
description: "In an exported mapping the Structure Parser carries `isdModelId: \"@<v3 id of the model>\"`, `isdLastModify`, `modelString` (a copy of the model, so a later model edit reaches the mapping only after Synchronize) and a `pa…"
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-230"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Structure Parser stores '@<v3 id>' of its model plus a copy of the model; the designer resolves the model by its v2 id

In an exported mapping the Structure Parser carries `isdModelId: "@<v3 id of the model>"`, `isdLastModify`, `modelString` (a copy of the model, so a later model edit reaches the mapping only after Synchronize) and a `passthrough` flag per output group. The designer looks the model up by its v2 id: `GET /frs/api/v1/Documents?$filter=documentType eq 'SAAS_STRUCTURE_DISCOVERY' and repoInfo/repoHandle eq '<v2 id>'`, `GET /da/web.saas.service/saasinfo/structureDiscoveryDetail?id=<v2 id>` (needs a designer session), and fills the Output Fields tab from `POST /structurediscovery-service/groupsWithXpath` (form body `aModelString=<model string>`). Input group `Input_Group` takes `FilePath` (string 4096) or `Data` (binary); there is one output group per model group plus `Unidentified`. Newer evidence: [L-CDI-298](../cdi/L-CDI-298.md).

# Evidence

the export of a three-flow parsing mapping (isdModelId = '@' + the models' v3 ids) and the designer request log[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-226](../cdi/L-CDI-226.md)
