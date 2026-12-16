---
type: "IDMC Lesson"
title: "Flat-file connections need the flat-file connector enabled in the UI"
description: "APP_10519 on a FLATFILE connection and 'no connector with type' on a CCI 'Flat File' type were read as a missing flat-file connector that only Administrator could enable, and a demo moved its source to PostgreSQL."
tags: ["connections", "wall", "APP_10519"]
x-idmc-id: "L-CONN-081"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-065.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file connections need the flat-file connector enabled in the UI

APP_10519 on a FLATFILE connection and 'no connector with type' on a CCI 'Flat File' type were read as a missing flat-file connector that only Administrator could enable, and a demo moved its source to PostgreSQL. A `CSVFile` connection worked headless. Was believed 2026-09-20 to 2026-09-23; overturned by [L-CONN-065](../connections/L-CONN-065.md).

# Evidence

CSVFile test green and a run wrote rows (2026-09-24)[^evidence]

[^evidence]: Field evidence
