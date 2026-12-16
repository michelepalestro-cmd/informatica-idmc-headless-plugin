---
type: "IDMC Lesson"
title: "Hierarchical mapper (h2h) API: create, run synchronously with a buffer or file, read metadata"
description: "Hierarchical mappers (XSD-to-XSD transforms, e.g."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-324"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Hierarchical mapper (h2h) API: create, run synchronously with a buffer or file, read metadata

Hierarchical mappers (XSD-to-XSD transforms, e.g. EDI) are on `<serverUrl>/h2h/api/v1/` with `IDS-SESSION-ID`. Create: `POST .../create/<mapperId>` {name, description, projectName, projectFolderPath, sourceXsd, sourceXsdDependencies[], targetXsd}. Run: `POST .../service/run/<mapperId>` {agentGroupId (omit = runs on the Cloud Server), input:{type: buffer|file, value: <XML/JSON or agent path>}, output:{type: buffer|file, value: "" or path}} returns {output, message} synchronously. Metadata: `GET .../idsm/metadata/<mapperId>`. The mapper id is the last path segment of the designer URL `.../integrationDesign/main/idsm/<id>/read`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
