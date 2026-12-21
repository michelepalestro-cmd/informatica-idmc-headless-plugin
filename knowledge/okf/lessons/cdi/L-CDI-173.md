---
type: "IDMC Lesson"
title: "Flat-file connections: CSVFile type, placeholders for empty fields, agent-readable directory"
description: "- Create flat-file connections with type `CSVFile`; the native `FLATFILE` type gave `APP_10519`."
tags: ["cdi", "gotcha", "APP_10519", "FR_3085"]
x-idmc-id: "L-CDI-173"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file connections: CSVFile type, placeholders for empty fields, agent-readable directory

- Create flat-file connections with type `CSVFile`; the native `FLATFILE` type gave `APP_10519`. - The directory must be readable by the agent's OS user. - That reader rejected empty fields (`FR_3085` null character). Write a placeholder such as `(blank)` for empty cells and turn it back into NULL in the cleanse step. - Write files to a temp name and rename them into place atomically.

# Evidence

the file lane landed every rehearsed file; the cleanse step showed the restored NULLs[^evidence]

[^evidence]: Field evidence
