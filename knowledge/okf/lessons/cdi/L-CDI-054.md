---
type: "IDMC Lesson"
title: "Tag objects in batches of 50; projects and folders cannot be tagged; imports drop tags"
description: "`POST /public/core/v3/TagObjects` with `[{\"id\":\"<frsGuid>\",\"tags\":[\"<tag>\"]}, ...]`, at most 50 per call."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-054"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tag objects in batches of 50; projects and folders cannot be tagged; imports drop tags

`POST /public/core/v3/TagObjects` with `[{"id":"<frsGuid>","tags":["<tag>"]}, ...]`, at most 50 per call. Read the status of every item (200/201/204/207). Items of type Folder or Project fail ("of type: [Folder]"), so let the project name mark the scope. Imports do not carry tags: re-tag after every import.

# Evidence

189 objects re-tagged after an import and read back[^evidence]

[^evidence]: Field evidence
