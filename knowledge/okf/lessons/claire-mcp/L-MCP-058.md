---
type: "IDMC Lesson"
title: "What CLAIRE GPT answers reliably, and what fails"
description: "Several 'fails' fell on 2026-10-01: catalog-wide classification search (with the right wording), mappings by name, product how-to and view lineage now pass; the current list is L-MCP-091."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-058"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-094.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What CLAIRE GPT answers reliably, and what fails

Several 'fails' fell on 2026-10-01: catalog-wide classification search (with the right wording), mappings by name, product how-to and view lineage now pass; the current list is [L-MCP-091](../claire-mcp/L-MCP-091.md). Original text: Worked: glossary domains and terms; PII columns of a named table; upstream and downstream lineage and impact of a named table (including SaaS objects when cataloged); NL-to-SQL ending in '... Query the data.' on a warehouse table or view; executive summaries and simple charts. Failed: DQ scores or profiles when no rule occurrences are published in CDGC ('No Data Quality information'); rule recommend/generate after 'proceed' (nothing in 8-10 min; OVERTURNED 2026-09-30 by [L-MCP-079](../claire-mcp/L-MCP-079.md): the button only fills the input, press Send); catalog-wide column or classification searches; dotted names; 'catalog source' in the prompt; classic mapping tasks by name; 'which tables implement `<term>`'; lineage of views or terms; column impact on a PG table; stakeholder or certification questions when none are assigned; product how-to questions. Tell a DQ story through a cataloged, queryable DQ results view. Was believed 2026-09-28 to 2026-09-30; overturned by [L-MCP-091](../claire-mcp/L-MCP-091.md), [L-MCP-092](../claire-mcp/L-MCP-092.md), [L-MCP-093](../claire-mcp/L-MCP-093.md), [L-MCP-094](../claire-mcp/L-MCP-094.md), [L-MCP-107](../claire-mcp/L-MCP-107.md).

# Evidence

70 recorded prompt runs with a pass/fail log; overturned by L-MCP-091, L-MCP-092, L-MCP-093, L-MCP-094, L-MCP-107 (2026-10-01)[^evidence]

[^evidence]: Field evidence
