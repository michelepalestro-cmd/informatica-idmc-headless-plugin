---
type: "IDMC Lesson"
title: "data_explore hand-off gate: rewrite the prompt with resolved measure, members and dates before sending"
description: "data_explore and master_data_explore route on the prompt string verbatim and have no structured field for resolved catalog facts, so a raw question makes the agent re-resolve terms itself: 'Q2 Sales Revenue for EMEA' pr…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-147"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# data_explore hand-off gate: rewrite the prompt with resolved measure, members and dates before sending

data_explore and master_data_explore route on the prompt string verbatim and have no structured field for resolved catalog facts, so a raw question makes the agent re-resolve terms itself: 'Q2 Sales Revenue for EMEA' produced WHERE LOWER(SALES_REGION)='emea', zero rows against country-valued data. Before every call check that the prompt names the measure column, the resolved member list (the actual countries, not 'EMEA'), an explicit start and end date, that it is not near-identical to the user's question, and that external_id/external_ids is present. Template: 'Sum <MEASURE> from <TABLE> where <DIM> in (<members>) and <DATE> between <start> and <end>. Use these exact filter values; do not re-derive the region or the period from the data.' Refines [L-MCP-134](../claire-mcp/L-MCP-134.md).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
