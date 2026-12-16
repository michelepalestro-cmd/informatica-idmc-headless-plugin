---
type: "IDMC Lesson"
title: "Where CLAIRE GPT hallucinates: data dictionaries, coverage lists, governance counts, cleansing examples"
description: "'Write a data dictionary for <table>' either hung or produced a generic schema with none of the real columns."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-106"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where CLAIRE GPT hallucinates: data dictionaries, coverage lists, governance counts, cleansing examples

'Write a data dictionary for <table>' either hung or produced a generic schema with none of the real columns. 'Which business terms in the <domain> domain have no linked assets?' named linked terms and gave a different count on each run. Governance roll-ups ('datasets missing business descriptions', 'datasets missing DQ scores', 'critical data elements of a system') answered 'no relevant information' or contradicted prompts that work. A marketplace-availability claim for a table was unverified. A SaaS object whose name matches an MDM entity (a contact) was answered from the MDM entity. A file-cleansing run invented whitespace examples and a casing standard that were not in the file. Never demo these, and review any generated cleansing logic against the data.

# Evidence

Answers compared with the catalog and the source files[^evidence]

[^evidence]: Field evidence
