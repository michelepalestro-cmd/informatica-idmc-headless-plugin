---
type: "IDMC Lesson"
title: "What CLAIRE structure discovery makes of a PDF and a spreadsheet: review the names before building the mapping"
description: "A PDF goes through the `PdfToModel` learner: the document becomes key/value records (header, details and footer groups) with dates typed as dates, and a free-text block that spans two lines is left out (it reaches the U…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-225"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-229.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What CLAIRE structure discovery makes of a PDF and a spreadsheet: review the names before building the mapping

A PDF goes through the `PdfToModel` learner: the document becomes key/value records (header, details and footer groups) with dates typed as dates, and a free-text block that spans two lines is left out (it reaches the Unidentified port). The Excel learner splits code-like values such as `ABC-123` into `_token` and `_number` fields and can name a table-row group with a semantic guess unrelated to the content. Field names keep their spaces in the model; Structure Parser ports are cleaned to letters, digits and underscores, and every output field is a string(255) (the real types stay in the model). Fix names before the mapping is built, because the mapping copies them (the service exposes `singleNodeModification`, `mergeNodes` and `splitNode`; not exercised). Was believed 2026-10-06; overturned by [L-CDI-229](../cdi/L-CDI-229.md).

# Evidence

a tax-form PDF and a price-list spreadsheet discovered; the extracted fields compared with the source documents[^evidence]

[^evidence]: Field evidence
