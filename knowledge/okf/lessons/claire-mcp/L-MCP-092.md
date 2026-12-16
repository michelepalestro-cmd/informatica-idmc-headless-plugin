---
type: "IDMC Lesson"
title: "Catalog-wide classification search works: ask 'Which columns in the catalog are classified as <classification>?'"
description: "'Which columns in the catalog are classified as <classification>?' (for example Email, or a phone-number classification) returned 25+ matching columns across several sources; 'Which tables in the catalog contain email a…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-092"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog-wide classification search works: ask 'Which columns in the catalog are classified as <classification>?'

'Which columns in the catalog are classified as <classification>?' (for example Email, or a phone-number classification) returned 25+ matching columns across several sources; 'Which tables in the catalog contain email addresses?' still fails. The wording must name the classification as the catalog shows it. Per table, 'Which columns in the <system> table <table> contain personal data?' swung between pass and 'no columns classified as personal data' (2 of 4); 'List the columns of the <system> table <table> and say which of them contain personal data.' passed. When several tables share a prefix, CLAIRE asks which one: answer 'Use the table <table>.' 'Which datasets contain sensitive data elements in the <system> system?' still missed. This overturns the catalog-wide classification failure in [L-MCP-058](../claire-mcp/L-MCP-058.md) and the search miss in [L-MCP-089](../claire-mcp/L-MCP-089.md).

# Evidence

Classification wording passed 3 of 4 runs (two classifications); the 'which tables contain' wording failed every time; per-table wording 50/50 vs 1 of 1[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-058](../claire-mcp/L-MCP-058.md)
