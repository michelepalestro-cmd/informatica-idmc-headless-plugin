---
type: "IDMC Lesson"
title: "Flat-file source attributes on a task, and reading the header at run time"
description: "On a cloned flat-file landing task set `$Source$.srcFFAttrs = {\"@type\":\"flatFileAttrs\",\"delimiter\":\",\",\"textQualifier\":\"\\\"\",\"escapeChar\":\"\",\"headerLineNo\":1,\"firstDataRow\":2,\"consecutiveDelimiterAsOne\":false}`, put the…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-068"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-27"}]
stale_after: "2027-01-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file source attributes on a task, and reading the header at run time

On a cloned flat-file landing task set `$Source$.srcFFAttrs = {"@type":"flatFileAttrs","delimiter":",","textQualifier":"\"","escapeChar":"","headerLineNo":1,"firstDataRow":2,"consecutiveDelimiterAsOne":false}`, put the file name in `extendedObject.object` / `objects[].name` and label, and set `fetchMode: "RUNTIME"` on `$Source$` and `$Target$` so the columns come from the file header at run time.

# Evidence

Runs of the file lanes (2026-09-24 to 2026-09-27)[^evidence]

[^evidence]: Field evidence
