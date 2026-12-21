---
type: "IDMC Lesson"
title: "What CLAIRE structure discovery makes of a PDF and a spreadsheet, and the types a Structure Parser emits"
description: "A PDF goes through the `PdfToModel` learner: the document becomes key/value records (header, details and footer groups) with dates typed as dates, and a free-text block that spans two lines is left out."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-229"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What CLAIRE structure discovery makes of a PDF and a spreadsheet, and the types a Structure Parser emits

A PDF goes through the `PdfToModel` learner: the document becomes key/value records (header, details and footer groups) with dates typed as dates, and a free-text block that spans two lines is left out. The Excel learner splits code-like values into a token and a number (`ABC-001` becomes `ABC` + `1`: the separator and leading zeros are lost, so such a code cannot be rebuilt), and a banner line above a table becomes a field NAME with an empty value. Structure Parser output ports take the model's types (bigint, decimal(10,2), string(n)), not string(255) everywhere; they load into VARCHAR target columns without complaint, with numbers re-rendered (40 becomes 40.0). Field names are cleaned to letters, digits and underscores (`Customer account no.` becomes `Customer_account_no_`). Fix names before building the mapping: the mapping copies them.

# Evidence

three models (a spreadsheet price list, a pricing addendum, a tax-form PDF) parsed in one mapping run; ports and values compared with the source files[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-225](../cdi/L-CDI-225.md)
