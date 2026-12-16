---
type: "IDMC Lesson"
title: "View-level lineage answers; job-level and SaaS lineage need the integration lineage setup"
description: "Downstream lineage of a warehouse table or view returns the dependent views with a LINEAGE card, and upstream lineage through views can span several hops ('Expand 5 Hops')."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-107"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# View-level lineage answers; job-level and SaaS lineage need the integration lineage setup

Downstream lineage of a warehouse table or view returns the dependent views with a LINEAGE card, and upstream lineage through views can span several hops ('Expand 5 Hops'). 'Show the lineage of the mapping <mapping>', upstream lineage into a table loaded by jobs, lineage of SaaS objects and lineage of source-database tables all answered 'This asset has no lineage' or '0 upstream assets'. Those need a Data Integration (IICS) catalog source scanned with Lineage Discovery and its connection assignments accepted ([L-CDGC-148](../cdgc/L-CDGC-148.md)), and lineage from custom-query loads can stay empty even then. Impact answers are therefore view-level only until the job layer produces lineage. Newer evidence: [L-MCP-128](../claire-mcp/L-MCP-128.md).

# Evidence

View-to-view lineage 2 of 2 and a 25-asset, 4-hop upstream lineage of a DQ view; job-level, SaaS and source-database lineage 0 of 9[^evidence]

[^evidence]: Field evidence
