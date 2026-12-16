---
type: "IDMC Lesson"
title: "Stitch a mapping's flat-file reference to a File System catalog source"
description: "A mapping that reads or writes files through a flat-file connection shows up in the IICS source as a reference named after the file directory, slashes replaced by underscores (`<iicsSourceId>_<dir_with_underscores>://<d…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-160"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stitch a mapping's flat-file reference to a File System catalog source

A mapping that reads or writes files through a flat-file connection shows up in the IICS source as a reference named after the file directory, slashes replaced by underscores (`<iicsSourceId>_<dir_with_underscores>://<dir_with_underscores>~core.DataSource`). Catalog that directory with a File System catalog source on the same Secure Agent, then MERGE-assign the reference ([L-CDGC-159](../cdgc/L-CDGC-159.md)) to the File System root: target `{"externalId": "<fsSourceId>://FileServer~com.infa.odin.models.file.FileSystem", "origin": "<fsSourceId>", "isCaseSensitive": true, "location": "<fsSourceId>://<fsSourceId>/File Server"}`. Each file then appears upstream of the mapping task in lineage.

# Evidence

job completed; the staged files showed upstream of the mapping task in a table's lineage[^evidence]

[^evidence]: Field evidence
