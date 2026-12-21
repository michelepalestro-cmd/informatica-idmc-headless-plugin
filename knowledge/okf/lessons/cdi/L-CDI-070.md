---
type: "IDMC Lesson"
title: "Advanced taskflows generated or copied by API import but cannot be published"
description: "Advanced taskflow XML can be generated and imported with OVERWRITE: - a `parallel` container per wave; - Data Tasks as `ICSExecuteDataTask` services inside `eventContainer`s; - a temp field per task with a `processObjec…"
tags: ["cdi", "wall"]
x-idmc-id: "L-CDI-070"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Advanced taskflows generated or copied by API import but cannot be published

Advanced taskflow XML can be generated and imported with OVERWRITE: - a `parallel` container per wave; - Data Tasks as `ICSExecuteDataTask` services inside `eventContainer`s; - a temp field per task with a `processObject` dependency; - the step title equal to the field name, and no inner description. But a taskflow created by the API, or copied with FRS CopyEntities, could not be **published** through `active-bpel/asset/v1/publish` with its `.TASKFLOW.xml` path. Its REST/SOAP run URL is minted only by a designer Publish (July). Use linear taskflows, or a controller that runs tasks concurrently.

# Evidence

publish faults `AvrEntryNotFoundFault` / "File format was not recognized"; July: imported taskflows stayed documentState INVALID[^evidence]

[^evidence]: Field evidence
