---
type: "IDMC Lesson"
title: "The profiling exclude filter is a Profiling Filter Config group with Filter Pivot 'Exclude Metadata'"
description: "In a catalog source's `typeCapabilities` > Data Profiling, an exclude is a `Profiling Filter Config` group with `Filter Pivot` [\"Exclude Metadata\"], `Filter Type` [\"Tables\"] and `Filter Value` [\"<schema>.<table>\"], plac…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-172"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The profiling exclude filter is a Profiling Filter Config group with Filter Pivot 'Exclude Metadata'

In a catalog source's `typeCapabilities` > Data Profiling, an exclude is a `Profiling Filter Config` group with `Filter Pivot` ["Exclude Metadata"], `Filter Type` ["Tables"] and `Filter Value` ["<schema>.<table>"], placed next to the include groups (`Include Metadata`, `<schema>.*`). The string was read from a source whose exclude had been set in the UI and then sent in a multipart create: it persisted on read-back and the excluded tables got no profiling session. Use it for tables the reading role may not select, which would otherwise end the run PARTIAL_COMPLETED.

# Evidence

exclude groups for 4, 4 and 14 tables in three new sources persisted on read-back; no profiling session for any excluded table[^evidence]

[^evidence]: Field evidence
