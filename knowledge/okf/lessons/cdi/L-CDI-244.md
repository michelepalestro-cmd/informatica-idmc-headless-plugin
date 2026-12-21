---
type: "IDMC Lesson"
title: "Parse a document whose bytes sit in a column, with no file on the agent: DEC_BASE64 to a binary port, then a Structure Parser in BUFFER mode"
description: "When the document arrives as base64 text in a column (for example a CRM file body landed in a warehouse VARCHAR), parse it without writing a file."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-244"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parse a document whose bytes sit in a column, with no file on the agent: DEC_BASE64 to a binary port, then a Structure Parser in BUFFER mode

When the document arrives as base64 text in a column (for example a CRM file body landed in a warehouse VARCHAR), parse it without writing a file. Add an Expression output port `DEC_BASE64(<base64 column>)` with platform type binary and a precision at least the largest document (8,388,608 worked). Set the Structure Parser's `inputType` to `BUFFER`, give its Input_Group field `Data` (binary) and the data adapter's input field `Data` the same precision, and map the binary port onto `Data` in the parser's field mapping. Keep the base64 text out of the parser's input group (an exclude rule on the link): every incoming field is passed through to each parsed row, so a 1.3 MB text column would be repeated on every output row.

# Evidence

two PDFs (15 pages and 1 page) parsed from warehouse rows in one run each: 29 line rows and 1 form row (2026-10-13)[^evidence]

[^evidence]: Field evidence
