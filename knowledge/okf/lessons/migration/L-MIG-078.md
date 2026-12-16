---
type: "IDMC Lesson"
title: "The v3 project create refuses a dot in the name; create it without, then rename through FRS"
description: "`POST /public/core/v3/projects` with a name like '<Demo> 4.0' answers 400 V3API_ContainerError_004 'Project name attribute contains illegal characters: #?`|{}\"^&[]/\\\\..'."
tags: ["migration", "gotcha", "400"]
x-idmc-id: "L-MIG-078"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v3 project create refuses a dot in the name; create it without, then rename through FRS

`POST /public/core/v3/projects` with a name like '<Demo> 4.0' answers 400 V3API_ContainerError_004 'Project name attribute contains illegal characters: #?`|{}"^&[]/\\..'. Create '<Demo> 4_0', then `PATCH .../frs/api/v1/Projects('<id>')` with `{"name": "<Demo> 4.0"}` (204): the project shows the dotted name in Explore, folders are created under it with `POST /public/core/v3/projects/<id>/folders`, and package imports address it by that path. Renaming existing projects and folders the same way also accepts dots ([L-MIG-075](../migration/L-MIG-075.md)).

# Evidence

v3 create 400 with the dot, 201 without; FRS rename 204; 5 folders created and 9 packages imported under it[^evidence]

[^evidence]: Field evidence
