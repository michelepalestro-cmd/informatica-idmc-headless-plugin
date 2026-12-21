---
type: "IDMC Lesson"
title: "With no column classifications in the catalog, CLAIRE GPT's personal-data answer falls back to column names"
description: "'Which columns in the <warehouse> table <table> contain personal data' named the e-mail column only 'based on its column name'."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-129"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-27"}]
stale_after: "2027-02-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# With no column classifications in the catalog, CLAIRE GPT's personal-data answer falls back to column names

'Which columns in the <warehouse> table <table> contain personal data' named the e-mail column only 'based on its column name'. It stated that none of the table's 17 columns had a populated classification or sensitivity level. The same answer also printed 'Looks like CLAIRE GPT encountered an error. Can you try again?' partway through and then completed. A newly provisioned catalog tenant can start without data element classifications ([L-CDGC-204](../cdgc/L-CDGC-204.md)). So run data classification on the source, and check that the columns carry classifications, before you show a PII answer. Treat a mid-answer error line as noise when the answer then completes.

# Evidence

One run on a table with no classified columns: the answer took 75 s, named 1 column by name pattern, and printed an error line before completing (2026-10-27)[^evidence]

[^evidence]: Field evidence
