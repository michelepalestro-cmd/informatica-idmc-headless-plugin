---
type: "IDMC Lesson"
title: "Flat-file target in a generated mapping: name the new file and declare the upstream fields; the run creates it and every run overwrites it"
description: "A target on a CSVFile flat-file connection needs only `object` = the file name (written in the connection's directory on the Secure Agent) and its fields declared in the spec, the same as the upstream fields."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-274"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file target in a generated mapping: name the new file and declare the upstream fields; the run creates it and every run overwrites it

A target on a CSVFile flat-file connection needs only `object` = the file name (written in the connection's directory on the Secure Agent) and its fields declared in the spec, the same as the upstream fields. A file that does not exist yet has nothing to browse or describe before the first run, so do not look it up: the first run creates it, with or without `createTarget`. The writer puts a header line first and double-quotes every value; a re-run overwrites the file (one header, no appended rows), unlike a create-new-at-runtime table target in Insert mode ([L-CDI-166](../cdi/L-CDI-166.md)). The generator writes its generic target adapter (it has a flat-file branch for sources only) and the engine picks the file writer from the connection. A connector the docs describe only as a source is not proof that it cannot be a target: build one small passthrough and run it.

# Evidence

FF -> FF passthrough 189/189 rows in 8 s, session log 'Writing output to: <dir>/<file>.csv'; re-run: the file still held header + 189 rows; the same mapping without createTarget created its new file, 189/189 (2026-11-03)[^evidence]

[^evidence]: Field evidence
