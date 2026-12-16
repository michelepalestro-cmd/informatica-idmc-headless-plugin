---
type: "IDMC Lesson"
title: "CLAIRE GPT answers MDM and Data Marketplace questions in the same chat"
description: "'Show all business entities in Customer 360.' lists the entities; 'What are the match and survivorship rules of the Person business entity?' returns the fuzzy and exact match combinations, auto-merge vs manual review, a…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-113"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT answers MDM and Data Marketplace questions in the same chat

'Show all business entities in Customer 360.' lists the entities; 'What are the match and survivorship rules of the Person business entity?' returns the fuzzy and exact match combinations, auto-merge vs manual review, and survivorship by source rank. 'What data collections have never been requested in Data Marketplace?' and 'Show an overview of the data collection <collection>.' return real collections with category, contained tables, delivery target and lifecycle. Use bare names: the vendor samples use '@', which a harness cannot send ([L-MCP-055](../claire-mcp/L-MCP-055.md)). Ordering stays in Data Marketplace or the order-management MCP server.

# Evidence

MDM and marketplace prompts 7 of 7 in the UI; MDM match rules 2 of 2 over MCP[^evidence]

[^evidence]: Field evidence
