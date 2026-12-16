---
type: "IDMC Lesson"
title: "A relational DBMI target needs no cloud staging; `selectionRules` take include and exclude"
description: "A PostgreSQL target is written through a local file and JDBC COPY, so no bucket is needed; an initial load (UNLOAD) of 24 tables and 682,385 rows completed in 43 s."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A relational DBMI target needs no cloud staging; `selectionRules` take include and exclude

A PostgreSQL target is written through a local file and JDBC COPY, so no bucket is needed; an initial load (UNLOAD) of 24 tables and 682,385 rows completed in 43 s. `selectionRules` honor both forms, for example `[{"include":"*"},{"exclude":"<table>"}]`.

# Evidence

job completed in 43 s with the row counts read back (2026-09-22)[^evidence]

[^evidence]: Field evidence
