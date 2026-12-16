---
type: "IDMC Lesson"
title: "Flat-file ingest task: srcFFAttrs, file name in the object, header read at run time"
description: "Clone a proven flat-file landing task."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-095"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file ingest task: srcFFAttrs, file name in the object, header read at run time

Clone a proven flat-file landing task. Set `$Source$.srcFFAttrs = {"@type":"flatFileAttrs","delimiter":",","textQualifier":"\"","escapeChar":"","headerLineNo":1,"firstDataRow":2,"consecutiveDelimiterAsOne":false}`, put the file name in `extendedObject.object`/`objects[].name` and `label`, and set `fetchMode:"RUNTIME"` on `$Source$` and `$Target$` so the columns come from the file header at run time.

# Evidence

the file lane landed every rehearsed file[^evidence]

[^evidence]: Field evidence
