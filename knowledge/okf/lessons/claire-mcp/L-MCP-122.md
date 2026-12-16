---
type: "IDMC Lesson"
title: "'Query the data' wording: ask the count and its business impact in one prompt, name the platform and object type, never pin the dataset"
description: "For a data question whose answer must carry business meaning, put both asks in one prompt in a new conversation: 'How many <entities> in the <warehouse> table <T> have <condition>?"
tags: ["claire-mcp", "pattern"]
x-idmc-id: "L-MCP-122"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Query the data' wording: ask the count and its business impact in one prompt, name the platform and object type, never pin the dataset

For a data question whose answer must carry business meaning, put both asks in one prompt in a new conversation: 'How many <entities> in the <warehouse> table <T> have <condition>? Query the data and explain the business impact on <business process>.' That shape returned the exact warehouse numbers plus a grounded impact paragraph every time. A separate follow-up ('What is the business impact of this for <process>, and what should we fix first?') is routed to the product-help agent unless the turn itself queries data: it answered 'No relevant information was found in the product documentation', or answered from vendor product docs instead of the numbers just computed, and a statement-style prompt ('Phone numbers in <asset> are not stored in ...') went to the docs as well. Do not add 'in the <dataset> dataset' to a 'Query the data' prompt: CLAIRE can treat the dataset name as an asset to find ('the asset <dataset> is not found in the limited set of 25 results') and then answer from another asset that shares the bare name (a view instead of the table), with plausible but different numbers. Name the platform, the object type and the bare name ('the <warehouse> table <T>'), answer 'table or view?' with 'The Table' or 'The View', confirm the asset in Show Code (it shows the fully qualified name that ran), and remove or rename stale same-name copies in other datasets ([L-CDGC-090](../cdgc/L-CDGC-090.md)): with seven same-name assets CLAIRE sometimes stopped with 'missing scope or asset details'. A mid-chain 'connection issue with the <warehouse> source system' was transient: re-ask the same turn. Saved and pinned conversations drop query results ('no longer available due to privacy guidelines'), so only catalog answers can be kept as pinned fallbacks ([L-UI-029](../ui-automation/L-UI-029.md)). This narrows [L-MCP-054](../claire-mcp/L-MCP-054.md)'s dataset anchor to catalog and DQ-score questions.

# Evidence

Timed UI runs in fresh conversations on one warehouse table: one-prompt count plus impact 3 of 3 with warehouse-identical counts; count turns without a dataset name 6 of 7 and 8 of 9 (the misses were a transient source-connection error); separate impact follow-ups 2 of 4 and 2 of 5; a dataset-pinned count 1 of 2 (the miss searched for the dataset as an asset and returned the same-named view's numbers); 55-95 s per turn[^evidence]

[^evidence]: Field evidence
