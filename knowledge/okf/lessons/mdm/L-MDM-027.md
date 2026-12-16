---
type: "IDMC Lesson"
title: "Fuzzy master-record lookup: the Customer Identification MCP server"
description: "The managed Customer Identification MCP server offers `search_master_record` (fuzzy identity match that returns the business id of the best master record) and `get_master_record_details` (the consolidated master record)."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-027"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fuzzy master-record lookup: the Customer Identification MCP server

The managed Customer Identification MCP server offers `search_master_record` (fuzzy identity match that returns the business id of the best master record) and `get_master_record_details` (the consolidated master record). Use it when you need fuzzy matching, which the record API does not offer.

# Evidence

vendor MCP guide (April 2026); listed in the managed registry [doc][^evidence]

[^evidence]: Field evidence
