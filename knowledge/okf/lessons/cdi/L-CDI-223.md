---
type: "IDMC Lesson"
title: "Create an intelligent structure model headless from a sample file: six calls, about 4 s"
description: "All on `https://<pod>.<domain>.informaticacloud.com`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-223"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create an intelligent structure model headless from a sample file: six calls, about 4 s

All on `https://<pod>.<domain>.informaticacloud.com`. (1) `GET /saas/api/v2/intelligentstructure/getAtlanticWidget` (header `icSessionId`). (2) `POST /structurediscovery-service/atlweb/api/v3.0/validateWidget`, empty body, with cookie `USER_SESSION=<session>` and header `IDS-SESSION-ID: <session>`: `{"valid": true}` plus the service cookies (`JSESSIONID`, `XSRF-TOKEN`, ...). (3) `POST /structurediscovery-service/upload?<resumable params>`: multipart, the same params as form fields and the sample as part `file`, headers `X-CSRF-TOKEN: <XSRF-TOKEN cookie>`, `X-CSRF-PARAM: _csrf`, `X-Ajax-call: true` (all later POSTs too); it returns `inputText` and the learner used. (4) `POST .../RunDataPreview` with form `runData` (fileName, text = inputText, key, learnerUse, treeType horizontal) returns `aModelString`, the CLAIRE-discovered model, in under a second. (5) `POST .../getStructure` with form `formData` (name, description, learnerUse, fileName, aModelString) returns the model JSON. (6) `POST /saas/api/v2/intelligentstructure/create?containerId=<v3 folder id>` (header `icSessionId`) with `{"orgId": "<v3 org id>", "@type": "structureDefinition", "name", "modelName", "description", "amodel": <the step-5 JSON as a string>}` returns the structureDefinition and its v2 id. The model reads back on v2 and v3 and opens in the designer like a UI-made one. Newer evidence: [L-CDI-297](../cdi/L-CDI-297.md).

# Evidence

two models created from a spreadsheet and a PDF; read back on v2 and v3; per-call responses kept[^evidence]

[^evidence]: Field evidence
